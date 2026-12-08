"""ЛР4. Painter: backend (PyQt) и frontend (QML).

Выполнил студент группы 6231-010402D Демченко М.В.

Задание:
Взять из папки lab4_template каркас для четвертой лабораторной работы:
В нем реализована логика backend (pyqt) и fronted (qml) приложения painter.
Задача: в классе Inerface реализовать логику сохранения области рисования canvas по таймеру на носитель информации в файл
"""
import sys
from pathlib import Path

from PyQt5.QtCore import Q_ARG, QMetaObject, QObject, Qt, QUrl
from PyQt5.QtQml import QQmlApplicationEngine
from PyQt5.QtWidgets import QApplication

BASE = Path(__file__).parent
FILE = BASE / 'saved' / 'canvas.png'
INTERVAL = 5000


class Interface(QObject):
    def __init__(self, canvas=None, interval=INTERVAL, file=FILE):
        super().__init__()
        self.canvas = canvas
        self.file = Path(file)
        self.file.parent.mkdir(exist_ok=True)
        self.startTimer(interval)

    def timerEvent(self, event):
        if self.canvas is not None:
            QMetaObject.invokeMethod(self.canvas, 'save', Qt.DirectConnection,
                                     Q_ARG(str, str(self.file)))
            print('Сохранено:', self.file)


if __name__ == '__main__':
    app = QApplication(sys.argv)

    interface = Interface()
    engine = QQmlApplicationEngine()
    engine.rootContext().setContextProperty("_backend", interface)

    engine.load(QUrl.fromLocalFile(str(BASE / "mainWindow.qml")))

    if not engine.rootObjects():
        print("Ошибка: Не удалось загрузить QML файл!")
        sys.exit(-1)

    interface.canvas = engine.rootObjects()[0].findChild(QObject, "canvas")

    sys.exit(app.exec())
