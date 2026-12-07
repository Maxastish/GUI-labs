from PyQt5.QtCore import QObject, pyqtSignal, pyqtSlot


def to_human(years):
    if years <= 1:
        return 15 * years
    if years <= 2:
        return 15 + 9 * (years - 1)
    return 24 + 4 * (years - 2)


def to_cat(human):
    if human <= 15:
        return human / 15
    if human <= 24:
        return 1 + (human - 15) / 9
    return 2 + (human - 24) / 4


class Age(QObject):
    yearsChanged = pyqtSignal(float)
    monthsChanged = pyqtSignal(float)
    humanChanged = pyqtSignal(float)

    def emit_all(self, years):
        self.yearsChanged.emit(years)
        self.monthsChanged.emit(years * 12)
        self.humanChanged.emit(to_human(years))

    @pyqtSlot(float)
    def setYears(self, value):
        self.emit_all(value)

    @pyqtSlot(float)
    def setMonths(self, value):
        self.emit_all(value / 12)

    @pyqtSlot(float)
    def setHuman(self, value):
        self.emit_all(to_cat(value))
