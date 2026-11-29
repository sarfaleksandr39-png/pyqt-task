import sys
import io
import sqlite3
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QWidget, QTableWidgetItem


ui = '''<?xml version="1.0" encoding="UTF-8"?>
<ui version="4.0">
 <class>Form</class>
 <widget class="QWidget" name="Form">
  <property name="geometry">
   <rect>
    <x>0</x>
    <y>0</y>
    <width>545</width>
    <height>311</height>
   </rect>
  </property>
  <property name="windowTitle">
   <string>Form</string>
  </property>
  <widget class="QComboBox" name="parameterSelection">
   <property name="geometry">
    <rect>
     <x>30</x>
     <y>40</y>
     <width>131</width>
     <height>22</height>
    </rect>
   </property>
  </widget>
  <widget class="QPushButton" name="queryButton">
   <property name="geometry">
    <rect>
     <x>70</x>
     <y>80</y>
     <width>93</width>
     <height>28</height>
    </rect>
   </property>
   <property name="text">
    <string>Пуск</string>
   </property>
  </widget>
  <widget class="QTableWidget" name="tableWidget">
   <property name="geometry">
    <rect>
     <x>190</x>
     <y>40</y>
     <width>331</width>
     <height>241</height>
    </rect>
   </property>
  </widget>
 </widget>
 <resources/>
 <connections/>
</ui>'''


con = sqlite3.connect('films_db.sqlite')
cur = con.cursor()


class MyWidget(QWidget):
    def __init__(self):
        super().__init__()
        f = io.StringIO(ui)
        uic.loadUi(f, self)

        self.queryButton.clicked.connect(self.new_sort)

        result = cur.execute('''SELECT title FROM genres''').fetchall()

        self.parameterSelection.addItems([i[0] for i in result])

        headers = ['Название', 'Жанр', 'Год']
        self.tableWidget.setColumnCount(len(headers))
        self.tableWidget.setHorizontalHeaderLabels(headers)

    def new_sort(self):
        self.tableWidget.setRowCount(0)
        
        results = cur.execute('''SELECT films.title, genres.title, films.year FROM films 
        JOIN genres ON films.genre = genres.id
        WHERE genres.title = ?''', (self.parameterSelection.currentText(),)).fetchall()

        for row_idx, row_data in enumerate(results):
            self.tableWidget.insertRow(row_idx)
            for col_idx, value in enumerate(row_data):
                item = QTableWidgetItem(str(value))
                self.tableWidget.setItem(row_idx, col_idx, item)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = MyWidget()
    ex.show()
    sys.exit(app.exec())
