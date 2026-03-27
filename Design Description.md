# Design description

## Overall design
The proposed solution is a lightweight RESTful HTTP microservice built in Python using the Flask framework. 
It acts as the "Video Playback Control Service", sitting between the automated test runner and the local video player. 
By exposing standard web endpoints, it allows test scripts written in any language to programmatically trigger, monitor, and reset local video playback of simulated waste events.

## Proposed interface / API
The service exposes a simple HTTP REST API using JSON payloads:
* **`POST /play`**: Triggers a video scenario. Accepts a JSON payload: `{"video_filename": "test_earth.mp4"}`. 
Returns `202 Accepted` on success, `404 Not Found` if the file is missing, or `409 Conflict` if a video is already playing.
* **`POST /stop`**: Halts the current playback and resets the system state to `IDLE`.
* **`GET /status`**: Returns the current system state (e.g., `{"state": "PLAYING", "current_video": "test_earth.mp4"}` or `{"state": "IDLE"}`).

## Main components
The system consists of three primary components:
1. **API controller (Flask):** Handles incoming HTTP requests, parses payloads, and returns the appropriate HTTP status codes.
2. **State manager:** Uses a Python `threading.Lock()` to safely track the system state (`IDLE` vs `PLAYING`). This prevents overlapping test runs and race conditions.
3. **Video player wrapper:** Uses Python's `subprocess` module to launch an external video player (like VLC) to render the video on screen. A background thread monitors the process and automatically resets the system state when the video naturally finishes.

## Support for automated testing
This design supports automated testing by providing deterministic control over the display monitor:
* **Repeatability:** The `/stop` endpoint acts as a reliable teardown mechanism, ensuring the system is cleanly reset between automated test runs.
* **Synchronization:** Tests can poll the `/status` endpoint to determine exactly when a video finishes playing, allowing the test to wait before querying the Winnow Vision System for its identification results.
* **Conflict prevention:** The state lock prevents overlapping `/play` requests, natively handling accidental repeated requests from the test runner by returning an error without crashing the underlying player.

## Assumptions and limitations
Given the 2-hour timebox constraint, this design operates under the following assumptions:
* **Local execution:** The solution assumes this API runs directly on the local machine connected to the display monitor positioned in front of the Winnow Vision camera.
* **Single-threaded playback:** The system assumes only one video scenario will ever need to be played at a given time.
