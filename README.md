# Text to Speech Converter

Python command-line tool that turns any text into a spoken **MP3 audio file** in Portuguese, using Google's text-to-speech service through the [gTTS](https://pypi.org/project/gTTS/) library.

## How to run

You need Python 3 and an internet connection (gTTS uses Google's service).

```bash
pip install -r requirements.txt
python main.py
```

The program asks for:

1. **File name** (without extension), for example `greeting`
2. **Text** to be spoken, for example `Olá, tudo bem?`

It then creates `greeting.mp3` in the current folder.

## Technologies

- Python 3
- gTTS (Google Text-to-Speech)
