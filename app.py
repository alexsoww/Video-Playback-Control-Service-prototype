from flask import Flask, request, jsonify
import threading
import subprocess
import os

app = Flask(__name__)

# --- System State Management ---
state_lock = threading.Lock()
current_state = "IDLE"
current_video = None
player_process = None

def monitor_playback(process, filename):
    """
    Waits for the external video player process to finish, 
    then resets the system state back to IDLE.
    """
    global current_state, current_video, player_process
    
    # This blocks until the video player closes naturally
    process.wait() 
    
    with state_lock:
        # Only reset if this is still the active process 
        # (prevents race conditions if /stop was called)
        if player_process == process:
            print(f"[SYSTEM] Playback of '{filename}' finished naturally.")
            current_state = "IDLE"
            current_video = None
            player_process = None

# --- API Endpoints ---

@app.route('/status', methods=['GET'])
def get_status():
    """Returns the current state of the video playback system."""
    with state_lock:
        return jsonify({
            "state": current_state,
            "current_video": current_video
        }), 200

@app.route('/play', methods=['POST'])
def play_video():
    """Triggers playback of a local video file."""
    global current_state, current_video, player_process

    data = request.get_json()
    if not data or 'video_filename' not in data:
        return jsonify({"error": "Missing 'video_filename' in request body"}), 400
    
    filename = data['video_filename']

    # 1. Validate the file exists
    if not os.path.exists(filename):
        return jsonify({"error": f"Video file not found: {filename}"}), 404

    with state_lock:
        # 2. Check state to prevent overlapping videos
        if current_state == "PLAYING":
            return jsonify({
                "error": "System is currently playing. Call /stop first.",
                "current_video": current_video
            }), 409
        
        # 3. Launch the actual video player via subprocess
        # Using VLC here. '--play-and-exit' ensures it closes when done.
        # '--fullscreen' is ideal for the Winnow Vision camera.
        cmd = ['vlc', '--fullscreen', '--play-and-exit', filename]
        
        try:
            player_process = subprocess.Popen(cmd)
        except FileNotFoundError:
            # Catch the error if VLC isn't installed or in the PATH
            return jsonify({"error": "VLC executable not found on the system."}), 500

        # 4. Update State
        current_state = "PLAYING"
        current_video = filename

    # Start a background thread to monitor when the video ends
    monitor_thread = threading.Thread(target=monitor_playback, args=(player_process, filename))
    monitor_thread.daemon = True
    monitor_thread.start()

    return jsonify({
        "message": f"Playback started for {filename}",
        "state": current_state
    }), 202

@app.route('/stop', methods=['POST'])
def stop_video():
    """Halts the current video playback and resets the system."""
    global current_state, current_video, player_process

    with state_lock:
        if current_state == "IDLE":
            return jsonify({"message": "System is already IDLE."}), 200
        
        # Kill the actual video player process
        if player_process:
            player_process.terminate()
            player_process = None
        
        current_state = "IDLE"
        current_video = None

    return jsonify({"message": "Playback stopped and system reset to IDLE."}), 200


if __name__ == '__main__':
    print("Starting Winnow Vision - Video Playback Control Service (Prototype)")
    # Run the Flask app
    app.run(host='127.0.0.1', port=5000, debug=False)
