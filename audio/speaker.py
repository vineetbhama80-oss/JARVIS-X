from elevenlabs.client import ElevenLabs
from elevenlabs.core.api_error import ApiError
import sounddevice as sd
import numpy as np
from core.config import ELEVEN_API_KEY

client = ElevenLabs(api_key=ELEVEN_API_KEY)

stop_flag = False


# 🎛 Cinematic Reverb
def add_reverb(audio, decay=0.35, delay=1800):
    audio = audio.astype(np.float32)

    if len(audio) <= delay:
        return audio.astype(np.int16)

    reverb = np.zeros_like(audio)
    reverb[delay:] = audio[:-delay] * decay

    return (audio + reverb).astype(np.int16)


def speak(text, state=None):
    global stop_flag
    stop_flag = False

    text = text[:180]
    print("Jarvis:", text)

    if state:
        state.set_thinking(False)
        state.set_speaking(True)

    try:
        audio_stream = client.text_to_speech.stream(
            voice_id="pNInz6obpgDQGcFmaJgB",
            model_id="eleven_turbo_v2",
            text=text,
            voice_settings={
                "stability": 0.35,
                "similarity_boost": 0.80,
                "style": 0.70,
                "use_speaker_boost": True
            },
            output_format="pcm_22050"
        )

        for chunk in audio_stream:
          
            if stop_flag:
                break

            if not chunk:
                continue

            audio_array = np.frombuffer(chunk, dtype=np.int16)

            if len(audio_array) == 0:
                continue

            audio_array = add_reverb(audio_array)

            if state:
                amplitude = np.abs(audio_array).mean() / 30000
                state.set_confidence(min(amplitude, 1.0))

            sd.play(audio_array, samplerate=22050)
            sd.wait()

    except ApiError as e:
        print("ElevenLabs API Error:", e)

    except Exception as e:
        print("TTS General Error:", e)

    finally:
        if state:
            state.set_speaking(False)


def stop_speaking():
    global stop_flag
    stop_flag = True
    sd.stop()