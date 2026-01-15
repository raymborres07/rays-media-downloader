# 🎧 Ray’s Media Downloader

A **universal media downloader and archiver** built with love, Python, and a bit of Streamlit magic. Ray’s Media Downloader is your one-stop app for grabbing songs, videos, and playlists — whether from YouTube or Spotify — all without messy API keys or setup headaches.

Made by **Raymond Borres™ 😊**

---

## 🚀 What It Does

Ray’s Media Downloader is designed for simplicity and power. It’s more than just a downloader — it’s your smart, portable media companion.

* **Universal Input:**
  * **YouTube:** Paste a direct video link and download in MP4 or MP3 instantly.
  * **Spotify:** Drop a Spotify link, and Ray’s Media Downloader will intelligently extract the *Artist – Song* info, then fetch the highest-quality version from YouTube.
  * **Smart Search:** Just type something like “King Gnu AIZO” — it’ll automatically find and download the best version for you.

* **Quality Control:**
  * **Audio:** Choose your bitrate — 64kbps to 320kbps.
  * **Video:** Set your resolution — from 360p to glorious 4K.
  
* **Metadata & Art:**
  Automatically adds the video thumbnail as your MP3 album artwork. No more blank icons in your music library!

* **Portable & Offline-Ready:**
  Runs with a local FFmpeg instance — no API keys, no dependencies from the cloud. Perfect for offline usage or packaging into a `.exe`.

---

## 🛠️ Before You Start

You’ll need **FFmpeg** — the engine behind all the media magic.

1. Download it from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) (release essentials only).  
2. Extract the ZIP file.  
3. Copy `ffmpeg.exe` and `ffprobe.exe` from the `bin` folder and drop them into this project’s **root directory**.

That’s it. You’re ready to roll.

---

## 📦 Installation

1. **Clone this repo:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/pymediahub.git
   cd pymediahub

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   (Make sure requirements.txt includes: streamlit, yt-dlp, requests, beautifulsoup4)

## ▶️ How to Use
1. **Run the app:**
   ```bash
   python -m streamlit run media_app.py

2. **Choose your path:**

   Paste a link: Copy a URL from YouTube or Spotify and drop it in the box.
   
   Or search: Type a song name (like Blinding Lights).
   
   Pick your quality: Audio or video — choose your bitrate or resolution.
   
   Hit Download: Let the app do its thing. When it’s ready, hit Save and enjoy!

## ⚠️ A Friendly Reminder
   This project is built for educational and personal use only. Always respect copyright laws and platform Terms of Service.
   Ray’s Media Downloader is meant to learn from — not to pirate with.

## 📄 License
   Licensed under the MIT License — see the LICENSE file for details.
