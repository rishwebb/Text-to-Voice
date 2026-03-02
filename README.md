# Voice — Simple Edge TTS Voiceover

**Voice** is a tiny utility that generates an MP3 voiceover using Microsoft Edge TTS via the `edge-tts` Python package. It reads pasted text from stdin and saves spoken audio as `ad_voiceover.mp3`.

**Files:**
- [run.sh](run.sh): activates the virtual environment and runs the script.
- [voiceover.py](voiceover.py): the main async script that prompts for voice and reads text from stdin.
- [requirements.txt](requirements.txt): pinned dependencies for the project's venv.

**Quick Features**
- Generate an Indian male or female voice (`en-IN-PrabhatNeural`, `en-IN-NeerjaNeural`).
- Save output as `ad_voiceover.mp3`.

**Prerequisites**
- Python 3.11+ (project uses Python 3.12 in the venv but 3.11+ is recommended).
- A POSIX shell (the included `run.sh` assumes bash).
- An internet connection (Edge TTS communicates with Microsoft services).

**Setup (recommended)**
1. Create and activate a virtual environment (if you don't already have one):

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies from `requirements.txt`:

```bash
pip install -r requirements.txt
```

3. Run the script via the helper shell script:

```bash
source venv/bin/activate
bash run.sh
```

**Usage**
1. When prompted, type `male` or `female` to choose the voice.
2. Paste or type your input text. When done, press Ctrl+D on an empty line to submit (EOF).
3. The script will create `ad_voiceover.mp3` in the project folder.

Example session:

```bash
$ bash run.sh
Choose voice (male/female): male

Paste your text below.
When you are finished, press Ctrl+D (on an empty line) to generate the audio:

This is an example ad script that will be converted to speech.
[Ctrl+D]
Generating voiceover...
Done! Saved as ad_voiceover.mp3
```

**Troubleshooting**
- If you see import errors for `edge_tts`, verify you're running inside the venv used to install packages.
- On Windows, `run.sh` may not work directly — activate the venv with the appropriate command and run `python voiceover.py` from PowerShell or CMD.
- If Edge TTS fails due to network/auth, check your internet connection and any firewall or proxy settings.

**Extending**
- You can change `OUTPUT_FILE` or add CLI arguments in `voiceover.py` to accept file paths or text arguments instead of stdin.
- To add voices, consult the `edge-tts` docs for supported voice names and replace the `MALE_VOICE`/`FEMALE_VOICE` constants.

**License & Attribution**
- This project is a small utility wrapper around the open-source `edge-tts` library. Check the library's repo for its license and attribution requirements: https://github.com/rany2/edge-tts
