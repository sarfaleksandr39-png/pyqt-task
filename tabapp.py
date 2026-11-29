from PyQt6.QtWidgets import QTabWidget, QWidget, QLabel, QVBoxLayout, QMainWindow, QApplication, QTableView

class TabApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Вкладкомания 2.0")
        self.resize(800, 600)
        
        # Создаём виджет вкладок
        self.tabs = QTabWidget()
        
        # Вкладка 1: Таблица
        self.tab_table = QWidget()
        self.table_view = QTableView()
        # ... настройка таблицы ...
        
        # Вкладка 2: График
        self.tab_chart = QWidget()
        self.chart_label = QLabel("Здесь будет крутая визуализация!")
        
        # Вкладка 3: Настройки
        self.tab_settings = QWidget()
        self.settings_label = QLabel("Где \"Вкладкомания 1\"? Где?")
        
        # Добавляем вкладки
        self.tabs.addTab(self.tab_table, "📊 Данные")
        self.tabs.addTab(self.tab_chart, "📈 Графики")
        self.tabs.addTab(self.tab_settings, "⚙️ Настройки")
        
        # Компоновка
        tab1_layout = QVBoxLayout()
        tab1_layout.addWidget(self.table_view)

        self.tab_table.setLayout(tab1_layout)
        
        tab2_layout = QVBoxLayout()
        tab2_layout.addWidget(self.chart_label)
        self.tab_chart.setLayout(tab2_layout)
        
        self.setCentralWidget(self.tabs)

if __name__ == "__main__":
    app = QApplication([])
    w = TabApp()
    w.resize(900, 600)
    w.show()
    app.exec()



with open('24_25361.txt', 'r') as f:
    v = f.read()[:100]
    for i in '02468':
        v = v.replace(i, '0')
    b = ''
    for j in range(len(v)):
        if v[j] == '0' and v[j + 1] == '0':
            continue
        if v[j] == '0':
            b += ' 0 '
        b += v[j]
    b = b.split()[1:]
print(b)
d = []
for i in range(1, len(b), 2):
    if b[i].count('F') == 76:
        d.append(1 + len(b[i]))
    else:
        continue
print(max(d))


