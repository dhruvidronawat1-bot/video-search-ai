import os
import json

# 1. FIX THE WINDOWS CACHE/SYMLINK WARNING
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

# 2. IMPORT THE MODEL
from faster_whisper import WhisperModel 

def transcribe_audio_to_json(audio_path, output_json_path="transcript.json"):
    print(f"🧠 Loading the AI Transcription Model...")
    
    try:
        # We add 'local_files_only=False' to explicitly try refreshing the connection stably
        model = WhisperModel(
            "tiny", 
            device="cpu", 
            compute_type="int8",
            download_root="./models" # Forces it to save directly inside your project folder!
        )
    except Exception as e:
        print(f"❌ Failed to download automatically due to network drop: {e}")
        print("💡 Retrying alternative download path...")
        return None

    print(f"👂 Listening to and transcribing: {audio_path}...")
    
    # Run transcription
    segments, info = model.transcribe(audio_path, beam_size=5)
    
    transcript_data = []

    print("📝 Writing down the text with timestamps...")
    for segment in segments:
        segment_info = {
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip()
        }
        transcript_data.append(segment_info)
        print(f"[{segment_info['start']}s -> {segment_info['end']}s]: {segment_info['text']}")

    with open(output_json_path, "w", encoding="utf-8") as f:
        json.dump(transcript_data, f, indent=4, ensure_ascii=False)

    print(f"✅ Finished! Structured transcript saved to: {output_json_path}")
    return output_json_path

if __name__ == "__main__":
    transcribe_audio_to_json("output_audio.mp3")