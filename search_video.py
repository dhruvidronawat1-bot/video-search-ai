import json
import os
import webbrowser

def search_transcript(query, transcript_path="transcript.json", video_file="sample.mp4"):
    print(f"🔍 Searching for phrase: '{query}'...")
    
    try:
        with open(transcript_path, "r", encoding="utf-8") as f:
            transcript_data = json.load(f)
    except FileNotFoundError:
        print("❌ Error: transcript.json not found!")
        return

    results = []
    for segment in transcript_data:
        if query.lower() in segment["text"].lower():
            results.append(segment)

    if results:
        print(f"\n🎉 Found {len(results)} match(es):")
        for index, match in enumerate(results):
            print(f" [{index + 1}] 📍 [{match['start']}s -> {match['end']}s]: \"{match['text']}\"")
        
        # Ask the user if they want to play the clip!
        choice = input("\n🎬 Enter the number of the clip you want to play (or press Enter to skip): ")
        if choice.isdigit() and 1 <= int(choice) <= len(results):
            selected_match = results[int(choice) - 1]
            start_time = selected_match["start"]
            
            # Get the absolute path to your local video file
            abs_video_path = os.path.abspath(video_file)
            
            # Create a URL format that tells the browser to jump right to the exact timestamp!
            video_url = f"file:///{abs_video_path}#t={start_time}"
            
            print(f"🚀 Opening video at {start_time} seconds...")
            webbrowser.open(video_url)
            
    else:
        print(f"\n❌ No matches found for '{query}'.")

if __name__ == "__main__":
    user_query = input("💬 Enter a word or phrase to find in the video: ")
    search_transcript(user_query)