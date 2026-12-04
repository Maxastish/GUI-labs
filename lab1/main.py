"""ЛР1. Окно, кнопка и надпись.

Выполнил студент группы 6231-010402D Демченко М.В.

Задание:
Первая лабораторная - сделайте окно, кнопку и надпись при нажатии кнопки надпись меняется на изображение
Кнопка 1 - по результату нажатия должна изменится надпись
Кнопка2 - окно поменяет форму путем загрузки полупрозрачного PNG
"""
import sys
from pathlib import Path

from PyQt5.QtCore import Qt
from PyQt5.QtGui import QBrush, QPalette, QPixmap
from PyQt5.QtWidgets import (QApplication, QGridLayout, QLabel, QPushButton,
                             QWidget)

BASE = Path(__file__).parent


class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('ЛР1')
        self.shape = QPixmap(str(BASE / 'hexagon_transparent.png'))
        self.picture = QPixmap(str(BASE / 'cat.jpg')).scaled(220, 220, Qt.KeepAspectRatio)

        self.label = QLabel('Надпись')
        self.label.setAlignment(Qt.AlignCenter)
        self.button1 = QPushButton('Кнопка 1')
        self.button1.clicked.connect(self.change_label)
        self.button2 = QPushButton('Кнопка 2')
        self.button2.clicked.connect(self.change_shape)

        layout = QGridLayout(self)
        layout.setContentsMargins(130, 80, 130, 80)
        layout.addWidget(self.label, 0, 0, 1, 2)
        layout.addWidget(self.button1, 1, 0)
        layout.addWidget(self.button2, 1, 1)
        self.setFixedSize(self.shape.size())

    def change_label(self):
        self.label.setPixmap(self.picture)

    def change_shape(self):
        palette = QPalette()
        palette.setBrush(QPalette.Window, QBrush(self.shape))
        self.setPalette(palette)
        self.setMask(self.shape.mask())
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.show()

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_Escape:
            self.close()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec())
