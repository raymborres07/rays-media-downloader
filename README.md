# 🎵 Ray's Media Downloader

A universal media downloader and archiver built with Python and Streamlit. It supports direct links from YouTube and intelligent "search-and-match" for Spotify tracks, all without requiring API keys.

## 🚀 Features

* **Universal Input:**
    * **YouTube:** Supports direct video links (MP4/MP3).
    * **Spotify:** Automatically extracts "Artist - Song" from Spotify links and finds the best high-quality match on YouTube.
    * **Smart Search:** Type any song name (e.g., "King Gnu AIZO") to automatically find and download the best version.
* **Quality Control:**
    * **Audio:** Adjustable bitrates from 64kbps up to 320kbps (MP3).
    * **Video:** Resolution capping from 360p up to 4K (2160p).
* **Metadata & Art:** Automatically embeds the video thumbnail as the MP3 album art.
* **Portable:** Uses a local FFmpeg instance, making it easy to package as a standalone `.exe`.

## 🛠️ Prerequisites

This application relies on **FFmpeg** for media conversion.

1.  Download **FFmpeg** from [gyan.dev](https://www.gyan.dev/ffmpeg/builds/) (release-essentials).
2.  Extract the zip file.
3.  **Crucial Step:** Copy `ffmpeg.exe` and `ffprobe.exe` from the `bin` folder and paste them into the **root directory** of this project.

## 📦 Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/pymediahub.git](https://github.com/YOUR_USERNAME/pymediahub.git)
    cd pymediahub
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
    *(Ensure `requirements.txt` includes: `streamlit`, `yt-dlp`, `requests`, `beautifulsoup4`)*

## ▶️ Usage

1.  **Run the application:**
    ```bash
    python -m streamlit run media_app.py
    ```

2.  **How to Download:**
    * **Paste a Link:** Copy a URL from YouTube or Spotify and paste it into the input box.
    * **Search:** Just type a song name (e.g., "Blinding Lights") and hit Enter.
    * **Select Quality:** Choose your preferred format (Audio vs. Video) and quality settings.
    * **Download:** Click "Start Download" and wait for the "Save" button to appear.

## ⚠️ Disclaimer
This project is for **educational purposes only**. Please respect copyright laws and the Terms of Service of the respective platforms. Do not use this tool to infringe on copyrighted content.

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.