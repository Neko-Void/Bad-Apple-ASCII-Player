# Bad-Apple-ASCII-Player

My youtube video test: https://www.youtube.com/watch?v=3p6y2Uzsea0&t=76s

Python Code to play badapple (or other vid but i recommand badapple) in real time in soat chat.


Bad Apple ASCII Streamer for Stoat
A Python script that plays the legendary "Bad Apple!!" video in ASCII art directly within a Stoat or Revolt chat channel.

🌟 Features
Real-time Conversion: Uses OpenCV to transform video frames into high-quality ASCII text.

High Performance: Uses persistent requests.Session for faster API calls and smooth playback.

Smart Sync: Includes a "catch-up" mechanism to stay synced even if the server lags.

🚀 Installation
Clone the repository (or download the script).

Install dependencies:

Bash
pip install opencv-python requests

Add your video: Place your badapple.mp4 file in the same folder.

⚙️ Configuration
Open badapple_stoat.py and fill in your details:

TOKEN: Your account session token.

CHANNEL_ID: The ID of the channel where you want to stream.

⚠️ Safety Warning
Never share your TOKEN! Always remove your token from the code before uploading or sharing your script with others.
