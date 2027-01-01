from PyQt6.QtGui import QColor, QPen
from PyQt6.QtCore import QRectF
import math
import time

class ArcReactor:
    def __init__(self, state):
        self.state = state
        self.phase = 0

    def draw(self, painter):
        center_x = painter.device().width() // 2
        center_y = painter.device().height() // 2

        radius = 120

        if self.state.speaking:
            self.phase += 0.1
            pulse = 20 * math.sin(self.phase)
        else:
            pulse = 0

        glow_radius = radius + pulse

        pen = QPen(QColor(0, 255, 255, 180))
        pen.setWidth(4)
        painter.setPen(pen)

        painter.drawEllipse(
            QRectF(
                center_x - glow_radius,
                center_y - glow_radius,
                glow_radius * 2,
                glow_radius * 2
            )
        )