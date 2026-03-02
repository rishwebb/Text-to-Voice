import asyncio
import sys
import edge_tts # pyright: ignore[reportMissingImports]

# Define the voices
MALE_VOICE = "en-IN-PrabhatNeural"
FEMALE_VOICE = "en-IN-NeerjaNeural"
OUTPUT_FILE = "ad_voiceover.mp3"

async def main():
    # 1. Ask for male or female voice
    choice = input("Choose voice (male/female): ").strip().lower()
    
    if choice == "male":
        voice = MALE_VOICE
    elif choice == "female":
        voice = FEMALE_VOICE
    else:
        print("Invalid choice. Defaulting to male.")
        voice = MALE_VOICE

    # 2. Ask for the text
    print("\nPaste your text below.")
    print("When you are finished, press Ctrl+D (on an empty line) to generate the audio:\n")
    
    # sys.stdin.read() captures everything until Ctrl+D is pressed
    text = sys.stdin.read().strip()
    
    if not text:
        print("\nNo text provided. Exiting.")
        return

    # 3. Generate the audio
    print(f"\nGenerating voiceover...")
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(OUTPUT_FILE)
    print(f"Done! Saved as {OUTPUT_FILE}")

if __name__ == "__main__":
    asyncio.run(main())