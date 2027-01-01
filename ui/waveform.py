from PyQt6.QtGui import QPen, QColor
import random

class Waveform:
    def __init__(self, state):
        self.state = state

    def draw(self, painter):
        if not self.state.speaking:
            return

        width = painter.device().width()
        height = painter.device().height()

        pen = QPen(QColor(0, 200, 255, 120))
        pen.setWidth(2)
        painter.setPen(pen)

        mid = height // 2

        for x in range(0, width, 10):
            amplitude = random.randint(10, 40)
            painter.drawLine(x, mid - amplitude, x, mid + amplitude)