from PyQt6.QtCore import QObject, pyqtSignal


class JarvisState(QObject):
    speaking_changed = pyqtSignal(bool)
    thinking_changed = pyqtSignal(bool)
    listening_changed = pyqtSignal(bool)
    confidence_changed = pyqtSignal(float)
    @property
    def speaking(self):
        return self._speaking

    @property
    def thinking(self):
        return self._thinking

    @property
    def listening(self):
        return self._listening

    @property
    def confidence(self):
        return self._confidence

    def __init__(self):
        super().__init__()

        self._speaking = False
        self._thinking = False
        self._listening = False
        self._confidence = 0.0

    # ==========================
    # SPEAKING
    # ==========================
    def set_speaking(self, value: bool):
        if self._speaking != value:
            self._speaking = value
            self.speaking_changed.emit(value)

    def is_speaking(self):
        return self._speaking

    # ==========================
    # THINKING
    # ==========================
    def set_thinking(self, value: bool):
        if self._thinking != value:
            self._thinking = value
            self.thinking_changed.emit(value)

    def is_thinking(self):
        return self._thinking

    # ==========================
    # LISTENING  ✅ (Missing Before)
    # ==========================
    def set_listening(self, value: bool):
        if self._listening != value:
            self._listening = value
            self.listening_changed.emit(value)

    def is_listening(self):
        return self._listening

    # ==========================
    # CONFIDENCE
    # ==========================
    def set_confidence(self, value: float):
        value = max(0.0, min(1.0, value))
        if self._confidence != value:
            self._confidence = value
            self.confidence_changed.emit(value)

    def get_confidence(self):
        return self._confidence