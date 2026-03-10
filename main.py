import os

from utils.text_parser import parse_text
from utils.tts_generator import generate_audio
from utils.slide_generator import create_slides
from utils.video_builder import build_video


INPUT_FILE = "input/input.txt"
AUDIO_DIR = "audio"
SLIDES_DIR = "slides"
OUTPUT_VIDEO = "output/explainer_video.mp4"


def main():

    print("Reading input text...")
    scenes = parse_text(INPUT_FILE)

    print("Generating audio...")
    audio_files = generate_audio(scenes, AUDIO_DIR)

    print("Creating slides...")
    slide_files = create_slides(scenes, SLIDES_DIR)

    print("Building video...")
    build_video(slide_files, audio_files, OUTPUT_VIDEO)

    print("Video generation complete!")


if __name__ == "__main__":
    main()