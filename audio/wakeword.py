import json
import os
import pyaudio
from vosk import Model, KaldiRecognizer


# ==========================================
# VOSK CONFIGURATION
# ==========================================

MODEL_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "models"
)

SAMPLE_RATE = 16000
CHUNK_SIZE = 4000

WAKE_WORD = "jarvis"


# ==========================================
# LOAD VOSK MODEL
# ==========================================

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"Vosk model not found!\n"
        f"Expected location:\n{MODEL_PATH}\n\n"
        f"Download vosk-model-small-en-us-0.15 "
        f"and place it inside the models folder."
    )

print("Loading Vosk wake-word model...")

model = Model(MODEL_PATH)

recognizer = KaldiRecognizer(
    model,
    SAMPLE_RATE
)


# ==========================================
# MICROPHONE
# ==========================================

pa = pyaudio.PyAudio()

stream = pa.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=SAMPLE_RATE,
    input=True,
    frames_per_buffer=CHUNK_SIZE
)

stream.start_stream()

print("Vosk wake-word listener ready.")
print("Say 'Jarvis'...")


# ==========================================
# WAKE WORD DETECTION
# ==========================================

def detect_wake():

    try:

        data = stream.read(
            CHUNK_SIZE,
            exception_on_overflow=False
        )

        if recognizer.AcceptWaveform(data):

            result = json.loads(
                recognizer.Result()
            )

            text = result.get("text", "").lower().strip()

            if text:
                print("Wake Listener:", text)

            if WAKE_WORD in text:
                print(">>> WAKE WORD DETECTED <<<")

                return True

        return False

    except Exception as e:

        print("Wake Detection Error:", e)

        return False