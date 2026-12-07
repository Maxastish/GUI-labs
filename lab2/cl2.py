from PyQt5.QtCore import pyqtSignal, pyqtSlot
from PyQt5.QtWidgets import QDoubleSpinBox, QHBoxLayout, QLabel, QWidget


class Field(QWidget):
    valueEdited = pyqtSignal(float)

    def __init__(self, title):
        super().__init__()
        self.box = QDoubleSpinBox()
        self.box.setRange(0, 1e9)
        layout = QHBoxLayout(self)
        layout.addWidget(QLabel(title))
        layout.addWidget(self.box)
        self.box.valueChanged.connect(self.valueEdited)

    @pyqtSlot(float)
    def showValue(self, value):
        self.box.blockSignals(True)
        self.box.setValue(value)
        self.box.blockSignals(False)
