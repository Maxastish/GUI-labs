"""ЛР2. Сигналы и слоты.

Выполнил студент группы 6231-010402D Демченко М.В.

Задание:
Вторая лабораторная - это сигналы-слоты
В диске есть папка l2discuss это макет представление, по которому  нужно нарастить функционал:
например, сделать окно с полями ввода курс доллар - рубль - евро
один меняется - должны меняться все остальные.
Можно так же сделать другие примеры, погода - влажность - осадки и прочие варианты.
"""
import sys

from PyQt5.QtWidgets import QApplication, QMainWindow, QVBoxLayout, QWidget

import cl1
import cl2


class Some(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('ЛР2: возраст кошки')
        self.age = cl1.Age()
        self.years = cl2.Field('Возраст кошки, лет')
        self.months = cl2.Field('Возраст кошки, месяцев')
        self.human = cl2.Field('Возраст по-человечески, лет')

        self.years.valueEdited.connect(self.age.setYears)
        self.months.valueEdited.connect(self.age.setMonths)
        self.human.valueEdited.connect(self.age.setHuman)
        self.age.yearsChanged.connect(self.years.showValue)
        self.age.monthsChanged.connect(self.months.showValue)
        self.age.humanChanged.connect(self.human.showValue)

        central = QWidget()
        layout = QVBoxLayout(central)
        for field in (self.years, self.months, self.human):
            layout.addWidget(field)
        self.setCentralWidget(central)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = Some()
    window.show()
    sys.exit(app.exec())
