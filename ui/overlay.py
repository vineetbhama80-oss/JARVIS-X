from PyQt6.QtWidgets import QWidget
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QPainter

from ui.arc_reactor import ArcReactor
from ui.waveform import Waveform
from ui.thinking_anim import ThinkingAnimation
from ui.confidence_meter import ConfidenceMeter


class JarvisOverlay(QWidget):
    def __init__(self, state):
        super().__init__()

        self.state = state

        # 🔥 Window settings
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        # ❌ REMOVE while debugging
        # self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)

        # UI Components
        self.reactor = ArcReactor(state)
        self.wave = Waveform(state)
        self.thinking = ThinkingAnimation(state)
        self.confidence = ConfidenceMeter(state)

        # Refresh timer (~60 FPS)
        self.timer = QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(16)

        self.resize(800, 800)     # safer than fullscreen
        self.show()

    # ==========================
    # Paint Event
    # ==========================
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        # Optional: clear background properly
        painter.fillRect(self.rect(), Qt.GlobalColor.transparent)

        self.reactor.draw(painter)
        self.wave.draw(painter)
        self.thinking.draw(painter)
        self.confidence.draw(painter)

        painter.end()