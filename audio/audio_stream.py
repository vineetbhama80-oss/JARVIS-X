import sounddevice as sd
import numpy as np

def play_stream(generator, state):
    state.set_speaking(True)

    for chunk in generator:
        if not state.speaking:
            break
        audio_array = np.frombuffer(chunk, dtype=np.int16)
        sd.play(audio_array, 22050)
        sd.wait()

    state.set_speaking(False)