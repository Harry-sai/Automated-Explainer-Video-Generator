from gtts import gTTS
import os


def generate_audio(text_list, audio_dir):

    audio_files = []

    for i, text in enumerate(text_list):

        filename = os.path.join(audio_dir, f"scene_{i}.mp3")

        try:
            tts = gTTS(text=text)
            tts.save(filename)
        except Exception as e:
            print("TTS generation failed:", e)
            continue

        audio_files.append(filename)

    return audio_files