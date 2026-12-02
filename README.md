# Video Search AI

Search inside a video by what is said in it. The tool extracts a video's audio, transcribes it into timestamped JSON, and lets you search the transcript and jump straight to the matching moment in the video.

## How it works

```
sample.mp4 --extract_audio.py--> output_audio.mp3 --transcribe_*.py--> transcript.json --search_video.py--> opens video at the match
```

1. **`extract_audio.py`**: pulls the audio track out of the video using MoviePy with a local FFmpeg binary.
2. **Transcription** (pick one):
   - **`transcribe_audio.py`**: runs locally with `faster-whisper` (`tiny` model, CPU, int8). No API key needed.
   - **`transcribe_gemini.py`**: uploads the audio to Google Gemini (`gemini-2.5-flash`) and requests structured JSON output. Needs an API key.
   Both write `transcript.json`, a list of `{"start": seconds, "end": seconds, "text": "..."}` segments.
3. **`search_video.py`**: does a case-insensitive search over the transcript, lists matching segments with their timestamps, and opens the video in your browser at the chosen timestamp (`#t=<seconds>`).

## Setup

```bash
git clone https://github.com/dhruvidronawat1-bot/video-search-ai.git
cd video-search-ai
pip install -r requirements.txt
```

- Put your video in the project folder as `sample.mp4` (or change the filename in the scripts).
- `extract_audio.py` expects an FFmpeg binary named `ffmpeg.exe` in the project folder (Windows). Download FFmpeg from [ffmpeg.org](https://ffmpeg.org/download.html).
- For the Gemini option, set your API key as an environment variable. Never commit it.

  ```powershell
  # Windows PowerShell
  $env:GEMINI_API_KEY="your-key-here"
  ```
  ```bash
  # macOS / Linux
  export GEMINI_API_KEY="your-key-here"
  ```

## Usage

```bash
python extract_audio.py        # video -> output_audio.mp3
python transcribe_audio.py     # local Whisper   (or: python transcribe_gemini.py)
python search_video.py         # type a word or phrase, pick a match, video opens at that time
```

## Limitations

- Search is an exact, case-insensitive text match. It does not handle synonyms, spelling variants or meaning.
- The timestamp jump relies on the browser opening the local video file, so it works best with browser-playable formats such as MP4.
- Setup is currently Windows-oriented (local `ffmpeg.exe`).
- Transcript quality depends on the model and audio quality; the `tiny` Whisper model trades accuracy for speed.

## Future work

- Multilingual search, including Hindi transcripts in Devanagari and Roman script.
- Fuzzy and semantic matching.
- A simple web interface with an embedded video player.

## Tech

Python, MoviePy, FFmpeg, faster-whisper, Google Gemini API
