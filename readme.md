# 🎤 API-Powered Karaoke Lyrics Player

A Python-based karaoke script that fetches **real-time synced lyrics** from the **PaxSenix Lyrics API** (Apple Music endpoint) and displays them dynamically in your console — character by character, in perfect sync with the music timeline!

---

## 🚀 Features

✅ Fetches lyrics directly from the **Apple Music API** via PaxSenix
✅ Animates text display with karaoke-style timing
✅ Shows song name and artist
✅ Saves the full API response to `lyrics.json` for reference
✅ Works on both Windows and Linux/macOS terminals

---

## 🧩 Requirements

Make sure you have **Python 3.7+** installed.

Then, install dependencies using pip:

```bash
pip install requests
```

---

## 🗂️ File Overview

| File                | Description                                      |
| ------------------- | ------------------------------------------------ |
| `karaoke_player.py` | Main karaoke script                              |
| `lyrics.json`       | Stores the fetched API response (auto-generated) |

---

## 🎧 How to Use

### Step 1: Get the Apple Music Track ID

1. Open Apple Music and find your song.
2. Copy the song’s share link.
   Example:

   ```
   https://music.apple.com/in/song/khairiyat-sad/1478499922
   ```
3. Extract the **track ID** — it’s the number at the end of the URL:

   ```
   1478499922
   ```

---

### Step 2: Run the Script

Run the Python script from your terminal:

```bash
python karaoke_player.py
```

You’ll see:

```
🎶 Welcome to the API-Powered Karaoke Player! 🎶
▶️  Please enter an Apple Music Track ID:
```

Paste the **track ID** (for example, `1478499922`) and press **Enter**.

---

### Step 3: Enjoy the Show

The script will:

* Fetch the lyrics via the API
* Save them to `lyrics.json`
* Display lines **in sync with their timestamps**, karaoke-style!

🎵 Example output:

```
🎶 Now playing: 'Khairiyat (Sad)' by Arijit Singh...

Khairiyat puchho,
Kabhi to kaifiyat puchho...
```

---

## 🧠 How It Works

* The script requests data from:

  ```
  https://api.paxsenix.org/lyrics/applemusic?id=<TRACK_ID>
  ```
* The API returns structured lyric data with timestamps.
* Each lyric line is displayed using `time.sleep()` delays calculated from those timestamps.

---

## ⚙️ Functions Summary

| Function                           | Description                               |
| ---------------------------------- | ----------------------------------------- |
| `clear_console()`                  | Clears the terminal screen                |
| `animated_print(text, delay)`      | Prints text one character at a time       |
| `karaoke_print(line, duration_ms)` | Displays lyrics in sync with their timing |
| `fetch_lyrics(track_id)`           | Fetches lyrics data from the PaxSenix API |
| `process_lyrics(content)`          | Cleans and organizes lyric data           |
| `main()`                           | Orchestrates the karaoke experience       |

---

## 🧾 Example

**Command:**

```bash
python karaoke_player.py
```

**Input:**

```
1478499922
```

**Output:**

```
🎶 Now playing: 'Khairiyat (Sad)' by Arijit Singh...
Khairiyat puchho,
Kabhi to kaifiyat puchho...
✨ Done! ✨
```

---

## ⚠️ Notes

* Ensure you have an **active internet connection** — the lyrics are fetched online.
* Some tracks may not have synced lyrics available.
* Works best in a clean terminal window (avoid IDEs that buffer output).

---

## 💡 Credits

* **API:** [PaxSenix Lyrics API](https://api.paxsenix.org)
* **Karaoke Console Concept & Tweaks:** [Prakhar Doneria](https://instagram.com/prakhardoneria) 🎶