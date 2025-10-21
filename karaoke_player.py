import requests
import time
import sys
import json
import os

def clear_console():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def animated_print(text: str, delay: float = 0.03):
    """Prints a string with a character-by-character animation."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def karaoke_print(line: str, duration_ms: int):
    """Prints a line character by character in sync with its duration."""
    if not line or duration_ms <= 0:
        return
    duration_s = duration_ms / 1000.0
    delay = duration_s / len(line)
    for char in line:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print() 

def fetch_lyrics(track_id: str):
    """Fetches lyrics from the API for a given track ID."""
    url = "https://api.paxsenix.org/lyrics/applemusic"
    params = {"id": track_id}
    animated_print(f"\n🔍 Fetching lyrics for track ID: {track_id}...")
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()  
        
        data = response.json()
        if data.get("ok"):
            animated_print("✅ Success! Lyrics found.")
            return data
        else:
            animated_print(f"❌ API Error: {data.get('message', 'Unknown error')}")
            return None
            
    except requests.exceptions.RequestException as e:
        animated_print(f"🔥 Network Error: Could not connect to the API. {e}")
        return None
    except json.JSONDecodeError:
        animated_print("🔥 Error: Failed to parse the response from the API.")
        return None

def process_lyrics(content: list) -> list:
    """Processes the raw API content into a clean list of lyric lines."""
    processed = []
    for item in content:
        syllables = item.get("text", [])
        line_parts = []
        for i, syl in enumerate(syllables):
            line_parts.append(syl['text'])
            if i < len(syllables) - 1 and not syl.get('part', False):
                line_parts.append(' ')
        
        full_text = "".join(line_parts)
        
        processed.append({
            "text": full_text,
            "timestamp": item["timestamp"],
            "endtime": item["endtime"]
        })
    return processed

def main():
    """Main function to run the karaoke player."""
    clear_console()
    animated_print("🎶 Welcome to the API-Powered Karaoke Player! 🎶")
    track_id = input("▶️  Please enter an Apple Music Track ID: ")

    data = fetch_lyrics(track_id)

    if not data:
        animated_print("\nCould not retrieve lyrics. Exiting program.", delay=0.05)
        return

    try:
        with open('lyrics.json', 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        animated_print("💾 Full API response saved to lyrics.json")
    except IOError as e:
        animated_print(f"🔥 Error saving file: {e}")

    time.sleep(2)
    clear_console()

    track_info = data.get("track", {})
    song_name = track_info.get("name", "Unknown Song")
    artist_name = track_info.get("artistName", "Unknown Artist")
    
    lyrics = process_lyrics(data.get("content", []))
    
    if not lyrics:
        animated_print("No lyric content found to display.")
        return

    animated_print(f"🎶 Now playing: '{song_name}' by {artist_name}...\n", delay=0.05)
    time.sleep(1)

    for i, entry in enumerate(lyrics):
        text = entry["text"]
        start = entry["timestamp"]
        end = entry["endtime"]
        duration = end - start

        if i > 0:
            previous_end_time = lyrics[i - 1]["endtime"]
            gap = (start - previous_end_time) / 1000.0
            if gap > 0:
                time.sleep(gap)

        karaoke_print(text, duration)

    animated_print("\n✨ Done! ✨", delay=0.05)

if __name__ == "__main__":
    main()