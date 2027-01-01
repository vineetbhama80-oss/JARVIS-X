from PyQt6.QtGui import QPen, QColor
from PyQt6.QtCore import QRectF, Qt

class ConfidenceMeter:
    def __init__(self, state):
        self.state = state

    def draw(self, painter):
        value = self.state.confidence  # 0.0 to 1.0

        if value <= 0:
            return

        center_x = painter.device().width() // 2
        center_y = painter.device().height() // 2
        radius = 200

        pen = QPen(QColor(0, 180, 255))
        pen.setWidth(6)
        painter.setPen(pen)

        span_angle = int(360 * value)

        painter.drawArc(
            QRectF(center_x - radius, center_y - radius, radius*2, radius*2),
            90 * 16,
            -span_angle * 16
        )