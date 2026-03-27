# Winnow Video Control Service

A small prototype tool that can control the playback of test videos on a local machine

## Setup

### 1. Clone this repository to your local machine

### 2. In the IDE open the folder named Winnow Video Control Service

#### Place a sample .mp4 video file in the same directory (at the same level) as the app.py script (a test file named "test_earth.mp4" is provided)

### 3. Create and activate a Python virtual environment:

#### Select the project file (.pyproj), open a PowerShell terminal and run the following commands

#### Create virtual environment
```bash
python -m venv env
```
#### Activate virtual environment
```bash
.\env\Scripts\Activate.ps1
```
#### Install dependencies
```bash
pip install -r .\requirements.txt
```
#### Run API server
```bash
python app.py
```
#### Select the project file (.pyproj), open a seperate Command Prompt terminal and run the following commands

#### Play a video file
```bash
curl -X POST http://127.0.0.1:5000/play -H "Content-Type: application/json" -d "{\"video_filename\": \"test_earth.mp4\"}"
```

#### Get server status
```bash
curl http://127.0.0.1:5000/status
```

#### Stop and close the video that is playing
```bash
curl -X POST http://127.0.0.1:5000/stop 
```

### 4. Stopping the program

#### To stop the server press CTRL+C in the opened PowerShell terminal

#### To deactivate the virtual environment type and enter the following command in the PowerShell terminal after stopping the server
```bash
deactivate
```


