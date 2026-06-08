import os

# 1. NEW MOVIEPY v2.x METHOD: Set the environment variable before importing moviepy
# This forces the library to look at the ffmpeg.exe right inside your project folder!
os.environ["FFMPEG_BINARY"] = os.path.abspath("ffmpeg.exe")

# 2. In MoviePy v2.x, we import AudioFileClip directly instead of 'editor'
from moviepy import VideoFileClip

def extract_audio_from_video(video_path, output_audio_path="output_audio.mp3"):
    print(f"🎬 Loading video file from: {video_path}")
    
    if not os.path.exists(video_path):
        print("❌ Error: The specified video file does not exist in this folder!")
        return None

    try:
        # Load the video clip
        video_clip = VideoFileClip(video_path)
        
        print("🎵 Extracting audio track using local FFmpeg configuration...")
        # Extract and write the audio file
        video_clip.audio.write_audiofile(output_audio_path, logger=None)
        
        # Close to clean up system resources
        video_clip.close()
        
        print(f"✅ Success! Audio saved to: {output_audio_path}")
        return output_audio_path

    except Exception as e:
        print(f"❌ An error occurred during extraction: {e}")
        return None

if __name__ == "__main__":
    # Make sure your sample video file is dropped inside the video-search-ai folder!
    video_file = "sample.mp4" 
    extract_audio_from_video(video_file)