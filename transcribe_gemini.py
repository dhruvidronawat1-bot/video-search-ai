import os
import json
from google import genai
from google.genai import types

def transcribe_with_gemini(audio_path, output_json_path="transcript.json"):
    print("Connecting to Google Gemini API...")
    
   # Pass your key explicitly so Python doesn't have to look for it in Windows
    client = genai.Client()

    print(f"Uploading {audio_path} to Gemini...")
    # This uploads the audio file directly to Google's temporary processing bucket
    audio_file = client.files.upload(file=audio_path)
    print(f"Upload complete. File URI: {audio_file.uri}")

    print("Gemini is analyzing the audio and generating timestamps...")
    
    # We use gemini-2.5-flash because it's built for multimodal tasks like this
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=[
            audio_file,
            "Provide a complete transcript of this audio file. Format the output strictly as a JSON array of objects, where each object has exactly three keys: 'start' (the start timestamp in seconds as a float), 'end' (the end timestamp in seconds as a float), and 'text' (the spoken text string)."
        ],
        # We force the model to return structured JSON so our frontend can read it later
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        ),
    )

    # Clean up and delete the file from Google's servers after processing
    client.files.delete(name=audio_file.name)

    print("Saving structured transcript...")
    # Parse the text response into a real Python JSON structure
    transcript_data = json.loads(response.text)

    # Print it out in the terminal so you can see it
    for segment in transcript_data:
        print(f"[{segment.get('start')}s -> {segment.get('end')}s]: {segment.get('text')}")

    # Save it locally
    with open(output_json_path, "w", encoding="utf-8") as f:
        json.dump(transcript_data, f, indent=4, ensure_ascii=False)

    print(f"All done! Transcript saved to {output_json_path}")

if __name__ == "__main__":
    transcribe_with_gemini("output_audio.mp3")