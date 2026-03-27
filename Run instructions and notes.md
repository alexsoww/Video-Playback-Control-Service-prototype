# Run instructions and notes

## How to run the prototype
Run instructions can be found in the README.md file

## Dependencies required
* **`Python 3.x`**
* **`Flask (specified in requirements.txt)`**
* **`VLC Media Player`**: Must be installed on the host Windows machine and accessible via the system PATH, as the prototype calls the vlc executable directly via subprocess.

## Assumptions and limitations in the implementation
* **`VLC dependency`**:The prototype relies on an external installation of VLC. If VLC is not installed or not in the system PATH, the /play endpoint will fail.

## What I would improve with more time

### Given the 2-hour limit, I made several simplifications. With more time, I would improve the following:

* **`Tighter video player integration`**: Instead of using a raw subprocess to launch an external VLC window, I would integrate a dedicated library like python-vlc or mpv. This would allow for finer programmatic control (like pausing or seeking).

* **`Configuration management`**: I would move hardcoded values (like the host port, host IP, and default video directory) into a .env configuration file so tests can be run flexibly without modifying the core code.