import os

def parse_text(file_path):

    if not os.path.exists(file_path):
        raise FileNotFoundError("Input file not found")

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read().strip()

    if not text:
        raise ValueError("Input text file is empty")

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    return lines