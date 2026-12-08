"""ЛР3. Представление таблиц и SQL.

Выполнил студент группы 6231-010402D Демченко М.В.

Задание:
Реализовать приложение на PyQt с использованием представления таблиц и работы с SQL.
В меню две вкладки: Set connection (установить соединение с БД) (QFileDialog для поиска и выбора БД), Close connection (очистить все, закрыть соединение с бд).
По умолчанию можно сделать в QTabWidget вкладки пустыми, либо создавать их по выполнению запросов при нажатии на функциональные клавиши.
Сразу после успешного коннета в Tab1 устанавливается таблица, соответствующая запросу «SELECT * FROM sqlite_master».
Кнопка bt1 делает выборочный запрос, например, «SELECT name FROM sqlite_master», результат выводится в Tab2.
При выборе колонки из выпадающего списка QComboBox результат соотвествующего запроса отправляется в Tab3.
Кнопки bt2 и bt3 выполняют запрос по выводу таблицы в Tab4 и Tab5
Иллюстрация пример
Модальным окном запрос можно сделать (бонус доп задание)
"""
import sys

from PyQt5.QtSql import QSqlDatabase, QSqlQuery, QSqlQueryModel
from PyQt5.QtWidgets import (QApplication, QComboBox, QFileDialog, QGridLayout,
                             QMainWindow, QMessageBox, QPushButton, QTableView,
                             QTabWidget, QVBoxLayout, QWidget)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('ЛР3')
        self.resize(800, 500)
        self.db = None

        menu = self.menuBar().addMenu('Menu')
        menu.addAction('Set connection', self.set_connection)
        menu.addAction('Close connection', self.close_connection)

        self.bt1 = QPushButton('SELECT Column')
        self.combo = QComboBox()
        self.bt2 = QPushButton('Query2')
        self.bt3 = QPushButton('Query3')
        self.bt1.clicked.connect(lambda: self.query(1, 'SELECT name FROM sqlite_master'))
        self.combo.activated.connect(self.on_combo)
        self.bt2.clicked.connect(lambda: self.show_table(3, 0))
        self.bt3.clicked.connect(lambda: self.show_table(4, 1))

        buttons = QGridLayout()
        buttons.addWidget(self.bt1, 0, 0)
        buttons.addWidget(self.combo, 0, 1)
        buttons.addWidget(self.bt2, 1, 0)
        buttons.addWidget(self.bt3, 1, 1)

        self.tabs = QTabWidget()
        self.models = []
        for i in range(5):
            view = QTableView()
            model = QSqlQueryModel()
            view.setModel(model)
            self.models.append(model)
            self.tabs.addTab(view, 'Tab%d' % (i + 1))

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addLayout(buttons)
        layout.addWidget(self.tabs)
        self.setCentralWidget(central)

    def set_connection(self):
        path, _ = QFileDialog.getOpenFileName(self, 'База данных', '', 'SQLite (*.db *.sqlite *.sqlite3);;All (*)')
        if not path:
            return
        self.close_connection()
        db = QSqlDatabase.addDatabase('QSQLITE', 'lab3')
        db.setDatabaseName(path)
        self.db = db
        if not db.open() or not self.query(0, 'SELECT * FROM sqlite_master'):
            self.close_connection()
            return
        record = self.models[0].record()
        self.combo.addItems([record.fieldName(i) for i in range(record.count())])
        self.combo.setCurrentIndex(-1)

    def close_connection(self):
        for model in self.models:
            model.setQuery(QSqlQuery())
        self.combo.clear()
        if self.db is not None:
            name = self.db.connectionName()
            self.db.close()
            self.db = None
            QSqlDatabase.removeDatabase(name)

    def query(self, tab, sql):
        if self.db is None:
            return False
        model = self.models[tab]
        model.setQuery(sql, self.db)
        if model.lastError().isValid():
            QMessageBox.warning(self, 'Ошибка', model.lastError().text())
            return False
        self.tabs.setCurrentIndex(tab)
        return True

    def on_combo(self, index):
        self.query(2, 'SELECT %s FROM sqlite_master' % self.combo.itemText(index))

    def show_table(self, tab, number):
        if self.db is None or not self.db.tables():
            return
        tables = self.db.tables()
        self.query(tab, 'SELECT * FROM "%s"' % tables[min(number, len(tables) - 1)])


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
