import sys
import random
from PyQt6.QtWidgets import QApplication, QMainWindow, QTextBrowser, QPushButton, QVBoxLayout, QWidget, QFileDialog


class TextBrowserSample(QMainWindow):
    def __init__(self):
        super(TextBrowserSample, self).__init__()
        self.setWindowTitle("Генератор цветного текста")
        self.setGeometry(100, 100, 700, 500)  # Удобный размер окна

        # Создаём центральный виджет и главный слой (без .ui файла)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # 1. Поле для ввода исходного текста
        self.inputText = QTextBrowser()
        self.inputText.setReadOnly(False)  # Разрешаем редактировать/вводить текст руками
        self.inputText.setPlaceholderText("Введите текст здесь или откройте файл...")
        layout.addWidget(self.inputText)

        # 2. Поле для вывода цветного HTML-результата
        self.outputText = QTextBrowser()
        self.outputText.setOpenExternalLinks(True)  # Чтобы ссылки кликались, если будут
        layout.addWidget(self.outputText)

        # 3. Кнопки на форме
        self.loadButton = QPushButton("Открыть файл")
        self.processButton = QPushButton("Обработать данные")
        layout.addWidget(self.loadButton)
        layout.addWidget(self.processButton)

        # Получаем меню-бар
        menu_bar = self.menuBar()

        # Меню «Файл»
        file_menu = menu_bar.addMenu("Файл")

        # Действия верхнего меню «Файл»
        open_action = file_menu.addAction("Открыть файл")
        save_action = file_menu.addAction("Сохранить результат")
        exit_action = file_menu.addAction("Выход")

        # Меню «Правка» и вложенное подменю
        edit_menu = menu_bar.addMenu("Правка")
        sub_menu = edit_menu.addMenu("Подменю")  # Меню внутри меню!
        cool_action = sub_menu.addAction("Что-то крутое")

        # Подключаем действия меню «Файл»
        open_action.triggered.connect(self.load_file)
        save_action.triggered.connect(self.save_file)
        exit_action.triggered.connect(self.close)

        # Подключаем действие из подменю
        cool_action.triggered.connect(self.cool_feature)

        # Подключаем кнопки на самой форме
        self.loadButton.clicked.connect(self.load_file)
        self.processButton.clicked.connect(self.process_data)

        # Стильная тёмная тема (QSS / Стили)
        stylesheet = """
                /* Стиль для всего главного окна */
                QMainWindow {
                    background-color: #2b2b2b; /* Тёмно-серый фон */
                }

                /* Стиль для наших текстовых полей */
                QTextBrowser {
                    background-color: #3c3f41; /* Фон чуть светлее */
                    color: #a9b7c6; /* Светло-серый текст */
                    border: 2px solid #555; /* Рамка в 2 пикселя, сплошная, серая */
                    font-size: 14px; /* Размер шрифта */
                    font-family: "Courier New", monospace; /* Хакерский моноширинный шрифт */
                }
                
                /* Стиль для всего меню-бара */
                QMenuBar {
                    background-color: #3c3f41;
                    color: #a9b7c6;
                }
                
                /* Стиль для отдельного пункта меню (Файл, Правка...) */
                QMenuBar::item {
                    background-color: transparent; /* Прозрачный фон */
                }
                
                /* Стиль для пункта меню при его выборе */
                QMenuBar::item:selected {
                    background-color: #555;
                }
                
                /* Стиль для выпадающего меню */
                QMenu {
                    background-color: #3c3f41;
                    color: #a9b7c6;
                    border: 1px solid #555;
                }
                
                /* Стиль для пунктов в выпадающем меню при наведении */
                QMenu::item:selected {
                    background-color: #555;
                }

                /* Стиль для кнопок */
                QPushButton {
                    background-color: #3c3f41;
                    color: #a9b7c6;
                    border: 1px solid #555;
                    border-radius: 5px;
                    padding: 5px 10px;
                }

                /* Стиль для кнопок при наведении мышки */
                QPushButton:hover {
                    border: 2px solid #3498db; /* Синяя рамка */
                    border-radius: 10px;
                }

                /* Стиль для кнопок при клике мышки */
                QPushButton:pressed {
                    border: 2px solid #2980b9; /* Тёмно-синяя рамка */
                    border-radius: 10px;
                }
            """
        # Применяем все эти стили ко всему приложению
        self.setStyleSheet(stylesheet)

    def load_file(self):
        # Диалог открытия файла
        file_name, _ = QFileDialog.getOpenFileName(self, "Открыть текст", "", "Text Files (*.txt);;All Files (*)")
        if file_name:
            with open(file_name, 'r', encoding='utf-8') as file:
                text = file.read()
                self.inputText.setPlainText(text)

    def process_data(self):
        # Кнопка «Обработать» на форме запускает раскрашивание
        self.color_text()

    def color_text(self):
        # Берём текст из inputText, красим каждый символ в случайный цвет и размер
        data = self.inputText.toPlainText()
        HTML = ""
        for i in data:
            color = f"#{random.randrange(0, 0xFFFFFF):06x}"
            HTML += f"<font color='{color}' size={random.randrange(1, 8)}>{i}</font>"
        self.outputText.setHtml(HTML)

    def save_file(self):
        # Диалог сохранения результата
        file_name, _ = QFileDialog.getSaveFileName(self, "Сохранить результат", "", "HTML Files (*.html);;Text Files (*.txt);;All Files (*)")
        if file_name:
            html_content = self.outputText.toHtml()
            with open(file_name, 'w', encoding='utf-8') as file:
                file.write(html_content)

    def cool_feature(self):
        # Метод-заглушка для пункта «Что-то крутое»
        print("Вы активировали что-то крутое!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TextBrowserSample()
    window.show()
    sys.exit(app.exec())
