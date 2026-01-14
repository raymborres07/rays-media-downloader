import streamlit as st
import yt_dlp
import os
import requests
from bs4 import BeautifulSoup

# ==============================================================================
# CONFIGURATION
# ==============================================================================
DOWNLOAD_FOLDER = "downloads"
if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

st.set_page_config(page_title="Ray's Media Downloader", page_icon="🎵")

st.title("🎵 Ray's Media Downloader")
st.markdown("Universal Downloader: YouTube, Spotify, SoundCloud, or Search.")

# ==============================================================================
# 1. HELPER: ROBUST SPOTIFY CLEANER
# ==============================================================================
def get_spotify_metadata(url):
    """
    Scrapes Spotify and forces 'Artist - Song' format.
    Removes 'Single', 'EP', 'Album' noise.
    """
    try:
        response = requests.get(url)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            raw_title = soup.title.string 
            
            # Example: "AIZO - Single by King Gnu | Spotify"
            
            # 1. Basic Spotify Cleanup
            clean = raw_title.replace("| Spotify", "").strip()
            
            # 2. Remove Specific "Noise" Phrases
            # (Order matters: remove longer phrases first)
            noise_phrases = [
                " - Single by", " - EP by", " - Album by", 
                " - Single", " - EP", " - Album",
                " song and lyrics by ", " song by "
            ]
            
            for phrase in noise_phrases:
                clean = clean.replace(phrase, " - ") # Replace with separator
                
            # 3. Artist Re-ordering (Crucial for new songs)
            # If we have "Song - Artist", flip it to "Artist - Song"
            if " - " in clean:
                parts = clean.split(" - ")
                if len(parts) >= 2:
                    song = parts[0].strip()
                    artist = parts[-1].strip() # Assume last part is artist
                    return f"{artist} - {song}"
            
            return clean.strip()
            
    except Exception as e:
        print(f"Spotify scrape error: {e}")
    return None

# ==============================================================================
# 2. USER INTERFACE
# ==============================================================================
query = st.text_input("Paste Link (YouTube/Spotify) OR Type Song Name:", placeholder="e.g. King Gnu AIZO")

col1, col2 = st.columns([1, 2])

# Link Detection
is_spotify = "spotify.com" in query
is_youtube = "youtube.com" in query or "youtu.be" in query
is_url = "http" in query

# UI Logic
if is_spotify:
    st.info("🟢 Spotify Link Detected: Cleaning title for YouTube search...")
    format_mode = "Audio (MP3)"
elif is_youtube:
    st.success("🔴 YouTube Link Detected")
    format_mode = st.radio("Format", ["Audio (MP3)", "Video (MP4)"])
elif query and not is_url:
    st.info("🔍 Search Mode")
    format_mode = "Audio (MP3)"
else:
    format_mode = st.radio("Format", ["Audio (MP3)", "Video (MP4)"])

with col2:
    st.write("### ⚙️ Quality Settings")
    if format_mode == "Audio (MP3)":
        audio_quality = st.select_slider("Audio Bitrate", options=["64", "128", "192", "256", "320"], value="192")
        video_res = None
    else:
        video_res = st.selectbox("Max Resolution", options=["2160", "1440", "1080", "720", "480"], index=2)
        audio_quality = None

start_btn = st.button("🚀 Start Download", use_container_width=True)

# ==============================================================================
# 3. CORE LOGIC
# ==============================================================================
def progress_hook(d):
    if d['status'] == 'downloading':
        try:
            p = d.get('_percent_str', '0%').replace('%','')
            st.session_state['progress_bar'].progress(float(p)/100)
            st.session_state['status_text'].text(f"Downloading: {d.get('_percent_str')} | Speed: {d.get('_speed_str')}")
        except:
            pass
    if d['status'] == 'finished':
        st.session_state['status_text'].text("Converting format...")

def run_downloader(input_text, mode, a_qual, v_res):
    ydl_opts = {
        'outtmpl': f'{DOWNLOAD_FOLDER}/%(title)s.%(ext)s',
        'progress_hooks': [progress_hook],
        'restrictfilenames': True,
        'noplaylist': True,
        'ffmpeg_location': os.getcwd(),
        'writethumbnail': True,
        'postprocessors': [], 
    }

    # 1. SPOTIFY PROCESSING
    if "spotify" in input_text:
        meta = get_spotify_metadata(input_text)
        if meta:
            # Result: "King Gnu - AIZO" (Much better for YouTube)
            st.warning(f"🔎 Searching YouTube for: **'{meta}'**") 
            input_text = f"ytsearch1:{meta}" 
        else:
            st.error("Could not parse Spotify link. Try typing 'Artist - Song' manually.")
            return None

    # 2. MANUAL SEARCH
    elif not "http" in input_text:
        input_text = f"ytsearch1:{input_text}"

    # 3. FORMAT SETUP
    if mode == "Audio (MP3)":
        ydl_opts.update({'format': 'bestaudio/best'})
        ydl_opts['postprocessors'].append({
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': a_qual,
        })
        ydl_opts['postprocessors'].append({'key': 'EmbedThumbnail'})
        ydl_opts['postprocessors'].append({'key': 'FFmpegMetadata'})
    else:
        format_str = f"bestvideo[height<={v_res}][ext=mp4]+bestaudio[ext=m4a]/best[height<={v_res}][ext=mp4]/best"
        ydl_opts.update({'format': format_str})
        ydl_opts['postprocessors'].append({'key': 'EmbedThumbnail'})
        ydl_opts['postprocessors'].append({'key': 'FFmpegMetadata'})

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(input_text, download=True)
            if 'entries' in info:
                video_title = info['entries'][0]['title']
            else:
                video_title = info['title']
            return video_title
    except Exception as e:
        st.error(f"Error: {e}")
        return None

# ==============================================================================
# 4. EXECUTION
# ==============================================================================
if start_btn and query:
    st.session_state['progress_bar'] = st.progress(0)
    st.session_state['status_text'] = st.empty()
    
    with st.spinner("Processing..."):
        downloaded_title = run_downloader(query, format_mode, audio_quality, video_res)
    
    if downloaded_title:
        st.success(f"✅ Success! Saved: {downloaded_title}")
        st.balloons()
        
        files = os.listdir(DOWNLOAD_FOLDER)
        if files:
            latest_file = max([os.path.join(DOWNLOAD_FOLDER, f) for f in files], key=os.path.getmtime)
            filename = os.path.basename(latest_file)
            with open(latest_file, "rb") as f:
                mime = "audio/mpeg" if "MP3" in format_mode else "video/mp4"
                st.download_button(label=f"💾 Save '{filename}'", data=f, file_name=filename, mime=mime)

# Cleanup
with st.expander("Storage Management"):
    if st.button("Delete All Downloads"):
        for f in os.listdir(DOWNLOAD_FOLDER):
            os.remove(os.path.join(DOWNLOAD_FOLDER, f))
        st.rerun()