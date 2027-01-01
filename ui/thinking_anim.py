from PyQt6.QtGui import QColor, QPen
from PyQt6.QtCore import QRectF
import math
import time

class ThinkingAnimation:
    def __init__(self, state):
        self.state = state
        self.angle = 0

    def draw(self, painter):
        if not self.state.thinking:
            return

        center_x = painter.device().width() // 2
        center_y = painter.device().height() // 2
        radius = 150

        self.angle += 0.05

        painter.setPen(QPen(QColor(0, 255, 255)))

        for i in range(6):
            offset = self.angle + i * (math.pi / 3)
            x = center_x + radius * math.cos(offset)
            y = center_y + radius * math.sin(offset)
            painter.drawEllipse(QRectF(x-5, y-5, 10, 10))