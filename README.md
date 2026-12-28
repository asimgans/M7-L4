# M7-L4: Speech Recognition and Translation Exercises

This repository contains a series of Python exercises that use a microphone,
speech recognition, and online translation services.

The projects demonstrate how to record audio, save it as a WAV file, recognize
spoken words, and build a voice-based language learning game.

## Files

| File | Description |
| --- | --- |
| `main.py` | Records 15 seconds of audio and recognizes Indonesian speech using Google Speech Recognition. |
| `main2.py` | Records English speech, recognizes it, and translates the result into Indonesian. |
| `main3.py` | Runs a Spanish pronunciation game with different difficulty levels. It recognizes Spanish speech and compares it with Indonesian-to-Spanish translations. |
| `main4.py` | Improved version of the pronunciation game. It normalizes punctuation and Spanish articles before comparing answers and removes the temporary WAV file automatically. |

## How It Works

1. The program uses `sounddevice` to record audio from the default microphone.
2. The recording is saved to `output.wav`.
3. `speech_recognition` sends the recording to Google Speech Recognition.
4. Translation features use `googletrans` or `deep-translator`.
5. The pronunciation game compares the recognized speech with the expected
   Spanish translation.

## Requirements

- Python 3
- A working microphone
- An internet connection
- The following Python packages:

```text
sounddevice
scipy
SpeechRecognition
googletrans
deep-translator
```

## Installation

```bash
git clone https://github.com/asimgans/M7-L4.git
cd M7-L4
pip install sounddevice scipy SpeechRecognition googletrans deep-translator
```

## Usage

Run one of the exercise files:

```bash
python main.py
```

For the most complete example, run:

```bash
python main4.py
```

The main scripts will:

- ask you to speak;
- record audio for 4 or 15 seconds, depending on the file;
- recognize or translate the speech;
- print the result in the terminal.

For `main3.py` and `main4.py`, choose a difficulty level (`mudah`, `sedang`, or
`sulit`) and say the Spanish translation of each Indonesian word shown. The
game awards one point for a correct answer and ends after three incorrect
answers or after all words have been attempted.
