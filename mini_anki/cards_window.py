import os
import sqlite3
import shutil

import pyttsx3
from PyQt6 import uic
from PyQt6.QtGui import QPixmap
from PyQt6.QtCore import QTranslator, QCoreApplication
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QHeaderView, QMessageBox, QFileDialog, QInputDialog, QAbstractItemView

from database import (database_create_table, database_different_users, cards_id, database_add, 
                      database_export_cards, database_delete_cards, database_edit_card, 
                      database_attach_image, database_not_attach_image, maximum, database_cards_today, 
                      database_assess_card, database_streak_changer, database_streak_changer_init, database_level, database_match_game)
from games import Write_game, Match_game, Scramble_game
from utils import resource_path


class MainWindow(QMainWindow):
    """Главное окно: вкладки Revision, Cards, Games"""

    def __init__(self, login):
        """Загружает .ui, подключает сигналы и создаёт таблицу"""

        super().__init__()
        uic.loadUi(resource_path('the_main_window_design.ui'), self)

        self.login = login
        self.id = cards_id(self.login)
        self.setWindowTitle(self.login)
        self.setFixedSize(821, 600)

        self.translation = QTranslator()
        self.EN_radio.toggled.connect(self.language_changer)
        self.RU_radio.toggled.connect(self.language_changer)

        self.audio_btn.clicked.connect(self.play_audio)
        self.show_btn.clicked.connect(self.show_answer)
        self.again_btn.clicked.connect(self.complexity_of_cards)
        self.complexity_H_btn.clicked.connect(self.complexity_of_cards)
        self.complexity_G_btn.clicked.connect(self.complexity_of_cards)
        self.complexity_E_btn.clicked.connect(self.complexity_of_cards)
        self.changer_of_complexity = False

        self.add_btn.clicked.connect(self.add_card)
        self.translation_line_edit.returnPressed.connect(self.add_card)
        self.import_list_btn.clicked.connect(self.import_list)
        self.import_file_btn.clicked.connect(self.import_file)
        self.export_file_btn.clicked.connect(self.export_file)
        self.delete_btn.clicked.connect(self.delete)
        self.edit_line_btn.clicked.connect(self.edit)
        self.attach_image_btn.clicked.connect(self.attach_image)

        self.word_match_btn.clicked.connect(self.word_match_game)
        self.memory_write_btn.clicked.connect(self.memory_write_game)
        self.word_scramble_btn.clicked.connect(self.word_scramble_game)

        headers = [self.tr("Word"), self.tr("Translation"), self.tr("Image"), self.tr("Repeat")]
        self.main_table.setColumnCount(len(headers))
        self.main_table.setHorizontalHeaderLabels(headers)
        header = self.main_table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        self.main_table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)

        self.create_table()
        self.cards_today()
        database_streak_changer_init(self.login)
        self.streak_changer()
        self.level_condition()

    def create_table(self):
        """Заполняет таблицу карточками пользователя"""
        self.main_table.setRowCount(0)

        results = database_create_table(self.login)

        results.sort(key=lambda x: x[3])
        
        for i, row in enumerate(results):
            self.main_table.insertRow(i)
            for j, value in enumerate(row):
                if j == 2 and row[2]:
                    item = QTableWidgetItem("ok")
                else:
                    item = QTableWidgetItem(str(value) if value is not None else "")
                self.main_table.setItem(i, j, item)

    def cards_today(self):
        """Показывает карточки, которые нужно повторить сегодня"""

        cards_now = database_cards_today(self.id)
        len_cards = len(cards_now)
        if not len_cards:
            self.back_and_front.setText(self.tr("No cards due today!"))
            self.due_lbl.setText(self.tr("Cards Due: 0"))
            return False
        else:
            self.due_lbl.setText(self.tr("Cards Due: {}").format(len(cards_now)))
            self.back_and_front.setText(cards_now[0][0])
            return cards_now[0]

    def retranslate_ui(self):
        """Обновляет все тексты интерфейса после смены языка"""

        _t = QCoreApplication.translate
        self.main_window_tab.setTabText(0, _t("MainWindow", "Revision"))
        self.main_window_tab.setTabText(1, _t("MainWindow", "Cards"))
        self.main_window_tab.setTabText(2, _t("MainWindow", "Games"))
        self.show_btn.setText(_t("MainWindow", "Show Answer"))
        self.audio_btn.setText(_t("MainWindow", "🔊Audio"))
        self.again_btn.setText(_t("MainWindow", "Again"))
        self.complexity_H_btn.setText(_t("MainWindow", "Hard"))
        self.complexity_G_btn.setText(_t("MainWindow", "Good"))
        self.complexity_E_btn.setText(_t("MainWindow", "Easy"))
        self.add_btn.setText(_t("MainWindow", "Add Card"))
        self.import_list_btn.setText(_t("MainWindow", "Import List"))
        self.import_file_btn.setText(_t("MainWindow", "Import File"))
        self.export_file_btn.setText(_t("MainWindow", "Export File"))
        self.delete_btn.setText(_t("MainWindow", "Delete Selected"))
        self.edit_line_btn.setText(_t("MainWindow", "Edit Selected"))
        self.attach_image_btn.setText(_t("MainWindow", "Attach Image"))
        self.word_match_btn.setText(_t("MainWindow", "🧩Word Match"))
        self.memory_write_btn.setText(_t("MainWindow", "🧠Memory Write"))
        self.word_scramble_btn.setText(_t("MainWindow", "✍️Word Scramble"))
        self.word_line_edit.setPlaceholderText(_t("MainWindow", "Word"))
        self.translation_line_edit.setPlaceholderText(_t("MainWindow", "Translation"))
        headers = [
            _t("MainWindow", "Word"),
            _t("MainWindow", "Translation"),
            _t("MainWindow", "Image"),
            _t("MainWindow", "Repeat"),
        ]
        self.main_table.setHorizontalHeaderLabels(headers)

    def language_changer(self):
        """Переключает язык интерфейса (EN/RU)"""

        app = QCoreApplication.instance()
        app.removeTranslator(self.translation)

        if self.RU_radio.isChecked():
            qm_path = resource_path("e.qm")
            
            if self.translation.load(qm_path):
                app.installTranslator(self.translation)
            else:
                return

        self.retranslate_ui()
        self.create_table()
        self.cards_today()
        self.streak_changer()
        self.level_condition()

    def streak_changer(self):
        """Обновляет счётчик streak в интерфейсе"""
        
        new_streak = database_different_users(self.login)[4]
        translated_streak = self.tr("Streak: {} days").format(new_streak)
        self.streak_lbl.setText(f"🔥{translated_streak}")

    def level_condition(self):
        """Обновляет уровень и прогресс в интерфейсе"""

        new_level = database_different_users(self.login)[5]
        progress_of_level = database_different_users(self.login)[6]
        translated_level = self.tr("Level {}").format(new_level)
        translated_progress = self.tr("Next Level: {} / {}").format(progress_of_level, new_level * 10)
        
        self.level_lbl.setText(f"🏆{translated_level}")
        self.progress_lbl.setText(translated_progress)

    def show_answer(self):
        """Показывает ответ (back) на карточке"""

        first_word = self.cards_today()

        if not first_word:
            return

        self.changer_of_complexity = True

        word = first_word[1]
        
        if not first_word[2]:
            self.set_label_font(self.back_and_front, word)
            self.back_and_front.setText(first_word[1])
            self.back_with_image.clear()
            self.image_lbl.clear()
        else:
            self.set_label_font(self.back_with_image, word)
            self.back_with_image.setText(first_word[1])
            self.back_and_front.clear()
            pixmap = QPixmap(first_word[2])
            self.image_lbl.setPixmap(pixmap)

    def set_label_font(self, label, text):
        """Устанавливает размер шрифта лейбла по длине текста"""

        size = max(14, 30 - len(text) // 3)
        label.setStyleSheet(f"font: bold {size}pt 'Times New Roman';")

    def play_audio(self):
        """Озвучивает слово (front или back) через pyttsx3"""

        if database_cards_today(self.id):
            first_word = database_cards_today(self.id)[0]
        else:
            return

        if not first_word:
            return

        try:
            engine = pyttsx3.init()
            voices = engine.getProperty("voices")

            language = "ru" if self.changer_of_complexity else "en"

            result = None
            for voice in voices:
                value_now = (voice.id + " " + voice.name).lower()
                if language == "en" and ("en-" in value_now or "en_" in value_now or "english" in value_now):
                    result = voice.id
                    break
                if language == "ru" and ("ru-" in value_now or "ru_" in value_now or "russian" in value_now):
                    result = voice.id
                    break

            if result:
                engine.setProperty("voice", result)

            if not self.changer_of_complexity:
                engine.say(first_word[0])
            else:
                engine.say(first_word[1])

            engine.runAndWait()
        except RuntimeError:
            pass

    def complexity_of_cards(self):
        """Обрабатывает Again/Hard/Good/Easy и сохраняет оценку"""

        if not self.changer_of_complexity:
            return
        
        cards = database_cards_today(self.id)
        if not cards:
            self.changer_of_complexity = False
            return
        first_word = cards[0]
    
        sender = self.sender()
        if sender == self.again_btn:
            assessment = 0
        elif sender == self.complexity_H_btn:
            assessment = 3
        elif sender == self.complexity_G_btn:
            assessment = 4
        elif sender == self.complexity_E_btn:
            assessment = 5
        else:
            return
        
        database_assess_card(self.id, first_word[0], assessment)
        self.changer_of_complexity = False

        if assessment >= 4:
            level_up = database_level(self.login)
            self.level_condition()
    
            if level_up:
                QMessageBox.information(
                    self, 
                    self.tr("Congratulations!"), 
                    self.tr("You have reached a new level!")
                )

        database_streak_changer(self.login)
        self.streak_changer()
    
        self.back_and_front.clear()
        self.back_with_image.clear()
        self.image_lbl.clear()
    
        self.cards_today()
        self.create_table()

    def add_card(self):
        """Добавляет новую карточку из полей ввода"""

        word_line = self.word_line_edit.text()
        translation_line = self.translation_line_edit.text()
        if not word_line or not translation_line:
            QMessageBox.warning(
                self, 
                self.tr("Empty Fields Error"), 
                self.tr("Please fill in both the word and the translation.")
                )
            return 
        if not database_add(self.id, word_line, translation_line):
            QMessageBox.warning(
                self, 
                self.tr("Duplicate Card Error"), 
                self.tr("This word already exists in your collection.")
                )
            return 
        self.word_line_edit.clear()
        self.translation_line_edit.clear()
        self.word_line_edit.setFocus()
        self.create_table()
        self.cards_today()

    def import_file(self):
        """Импортирует карточки из .txt файла"""

        path, _ = QFileDialog.getOpenFileName(
            self, self.tr('Select List File'), '', self.tr('Text Files (*.txt);;All Files (*)')
        )

        if not path:
            return 

        if not path.lower().endswith(".txt"):
            return 

        with open(path, "r", encoding="utf-8") as f:
            data_of_file = f.readlines()

            if data_of_file == []:
                QMessageBox.warning(
                    self,
                    self.tr("Import Error"),
                    self.tr("The selected file is empty.")
                )
                return
            
            new_data = []
            counter = 0
            for i in data_of_file:
                k = False
                for sp in [" - ", ";", "-", "\t", " "]:
                    if len(i.split(sp)) == 2:
                        new_data.append([i.split(sp)[0].strip(), i.split(sp)[1].strip()])
                        k = True
                        break

                if not k:
                    counter += 1
                    continue

        if counter != 0:
            QMessageBox.warning(
                self,
                self.tr("Import Warning"), 
                self.tr("{} lines were skipped they have an invalid format.").format(counter)
            )

        flag = True
        for fill in new_data:
            if not database_add(self.id, fill[0], fill[1]):
                flag = False

        self.create_table()
        self.cards_today()

        if not flag:
            QMessageBox.warning(
                self, 
                self.tr("Import Warning"), 
                self.tr("Some cards were not added because they already exist in your collection."))
            return    

    def import_list(self):
        """Импортирует карточки из вставленного текста"""

        text, ok = QInputDialog.getMultiLineText(
            self,
            self.tr("Import List"),
            self.tr("Paste your list below. One card per line: word - translation"),
            ""
        )

        if not ok:
            return

        if text.strip() == "":
            QMessageBox.warning(
                self, 
                self.tr("Import Error"), 
                self.tr("The list is empty.")
            )
            return

        new_data = []
        counter = 0
        for i in text.splitlines():
            k = False
            for sp in [" - ", ";", "-", "\t", " "]:
                if len(i.split(sp)) == 2:
                    new_data.append([i.split(sp)[0].strip(), i.split(sp)[1].strip()])
                    k = True
                    break
            if not k:
                counter += 1
                continue

        if counter != 0:
            QMessageBox.warning(
                self,
                self.tr("Import Warning"),
                self.tr("{} lines were skipped because they have an invalid format.").format(counter)
            )

        flag = True
        for fill in new_data:
            if not database_add(self.id, fill[0], fill[1]):
                flag = False

        self.create_table()
        self.cards_today()

        if not flag:
            QMessageBox.warning(
                self,
                self.tr("Import Warning"),
                self.tr("Some cards were not added because they already exist in your collection.")
            )
            return     

    def export_file(self):
        """Экспортирует карточки в .txt файл"""

        path, _ = QFileDialog.getSaveFileName(
            self,
            self.tr("Export Cards"),
            "cards.txt",
            self.tr("Text Files (*.txt);;All Files (*)")
        )

        if not path:
            return

        if not path.lower().endswith(".txt"):
            path += ".txt"

        with open(path, "w", encoding="utf-8") as f:
            saver = database_export_cards(self.id)
            for i in saver:
                f.write(f"{i[0]} - {i[1]}\n")

            QMessageBox.information(
            self, self.tr("Export Complete"),
            self.tr("Cards were exported successfully.")
            )

    def delete(self):
        """Удаляет выбранную карточку с подтверждением"""

        row = self.main_table.currentRow()
        if row == -1:
            QMessageBox.warning(
                self,
                self.tr("Delete Error"),
                self.tr("Please select a card to delete.")
            )
            return

        front = self.main_table.item(row, 0).text()

        confirm = QMessageBox.question(
            self, 
            self.tr("Confirm Delete"), 
            self.tr("Delete the card '{}'?").format(front),
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )

        if confirm == QMessageBox.StandardButton.Yes:
            database_delete_cards(self.id, front)
            self.create_table()
            self.cards_today()
        else:
            return

    def edit(self):
        """Редактирует выбранную карточку (слово - перевод)"""

        row = self.main_table.currentRow()

        if row == -1:
            QMessageBox.warning(
                self,
                self.tr("Edit Error"),
                self.tr("Please select a card to edit.")
            )
            return

        front = self.main_table.item(row, 0).text()
        back = self.main_table.item(row, 1).text()
        initial_text = f"{front} - {back}"
        text, ok = QInputDialog.getText(
            self,
            self.tr("Edit Card"),
            self.tr("Edit card (format: word - translation):"),
            text=initial_text
        )

        if not ok:
            return

        if not text.strip():
            return

        if " - " not in text:
            QMessageBox.warning(
                self,
                self.tr("Edit Error"),
                self.tr("Invalid format. Use: word - translation")
            )
            return

        new_front = text.strip().split(" - ")[0]
        new_back = text.strip().split(" - ")[1]

        if not new_back and not new_front:
            QMessageBox.warning(
                self,
                self.tr("Edit Error"),
                self.tr("Both fields are required")
            )
            return

        try:
            database_edit_card(self.id, front, new_front, new_back)
            self.create_table()
        except sqlite3.IntegrityError:
            QMessageBox.warning(
                self,
                self.tr("Edit Error"),
                self.tr("Could not update. The new word may already exist.")
            )

    def attach_image(self):
        """Прикрепляет или удаляет картинку у выбранной карточки"""

        row = self.main_table.currentRow()
        
        if row == -1:
            QMessageBox.warning(
                self,
                self.tr("Attachment Error"),
                self.tr("Please select a card to attach an image.")
            )
            return

        front = self.main_table.item(row, 0).text()
        check_image = self.main_table.item(row, 2).text()
        if check_image != "ok":

            path, _ = QFileDialog.getOpenFileName(
                self,
                self.tr("Select Image"),
                "",
                "Images (*.png *.jpg)"
            )

            if not path:
                return

            os.makedirs("images", exist_ok=True)
            name, other = os.path.splitext(path)
            data_of_image = "images/" + os.path.basename(path)
            name, other = os.path.splitext(data_of_image)
            data_of_image = name + f"_{maximum()}" + other
            shutil.copy(path, data_of_image)

            database_attach_image(self.id, front, data_of_image)

            self.create_table()

            QMessageBox.information(
                self, 
                self.tr("Attachment Complete"),
                self.tr("Image were attached successfully.")
                )

        else:
            confirm = QMessageBox.question(
                self, 
                self.tr("Confirm Delete"), 
                self.tr("Delete the image?"),
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
                )
            if confirm == QMessageBox.StandardButton.Yes:
                delete = database_not_attach_image(self.id, front)

                os.remove(*delete)

                self.create_table()

                QMessageBox.information(
                    self, 
                    self.tr("Delete Complete"),
                    self.tr("Image were deleted successfully.")
                    )

    def word_match_game(self):
        """Открывает игру Word Match"""

        cards = database_match_game(self.id)
        if not cards or len(cards) < 4:
            if self.RU_radio.isChecked():
                QMessageBox.warning(self, "Ошибка", "Недостаточно карточек для игры. Нужно минимум 4.")
            else:
                QMessageBox.warning(self, "Error", "Not enough cards for the game. You need at least 4.")
            return
        self.match_game_window = Match_game(self.id, self.RU_radio.isChecked())
        self.match_game_window.show()

    def memory_write_game(self):
        """Открывает игру Memory Write"""

        cards = database_match_game(self.id)
        if not cards:
            if self.RU_radio.isChecked():
                QMessageBox.warning(self, "Ошибка", "Нет карточек для игры.")
            else:
                QMessageBox.warning(self, "Error", "No cards for the game.")
            return
        self.write_game = Write_game(self.id, self.RU_radio.isChecked())
        self.write_game.show()

    def word_scramble_game(self):
        """Открывает игру Word Scramble"""
        
        cards = database_match_game(self.id)
        if not cards:
            if self.RU_radio.isChecked():
                QMessageBox.warning(self, "Ошибка", "Нет карточек для игры.")
            else:
                QMessageBox.warning(self, "Error", "No cards for the game.")
            return
        self.scramble_game = Scramble_game(self.id, self.RU_radio.isChecked())
        self.scramble_game.show()