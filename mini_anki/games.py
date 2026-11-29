from random import choice, sample, shuffle

from PyQt6 import uic
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtWidgets import QWidget, QMessageBox, QPushButton

from database import database_match_game, database_games
from utils import resource_path


class Write_game(QWidget):
    """Игра Memory Write: показан перевод — нужно написать слово"""

    def __init__(self, id, radio):
        """Загружает .ui и запускает игру"""

        super().__init__()
        uic.loadUi(resource_path('write_game.ui'), self)

        self.setWindowTitle("Memory Write")
        self.setWindowModality(Qt.WindowModality.ApplicationModal)
        self.setFixedSize(400, 300)

        self.id = id
        self.radio = radio
        self.continue_btn.clicked.connect(self.updated)
        self.check_btn.clicked.connect(self.check)
        self.lineEdit.returnPressed.connect(self.check)

        self.back = []

        self.language()
        self.updated()

    def language(self):
        """Меняет текст кнопок в зависимости от языка (EN/RU)"""

        if self.radio:
            self.continue_btn.setText("Продолжить")
            self.check_btn.setText("Проверить")
        else:
            self.continue_btn.setText("Continue")
            self.check_btn.setText("Check")

    def updated(self):
        """Берёт случайную карточку и показывает её перевод"""

        cards = database_games(self.id)

        card = choice(cards)

        self.main_lbl.clear()
        self.correct_lbl.clear()
        self.lineEdit.clear()

        self.main_lbl.setText(card[1])
        self.main_lbl.setStyleSheet("font: bold 20pt 'Times New Roman';")
        self.back = card

    def check(self):
        """Сравнивает введённое слово с правильным и показывает результат"""

        if not self.back:
            return
        
        if self.radio:
            if self.lineEdit.text().strip().lower() == self.back[0].strip().lower():
                self.correct_lbl.setText("✅Правильно!")
            else:
                self.correct_lbl.setText(f"❌Правильный ответ: {self.back[0]}")
        else:
            if self.lineEdit.text().strip().lower() == self.back[0].strip().lower():
                self.correct_lbl.setText("✅Correct!")
            else:
                self.correct_lbl.setText(f"❌Correct answer: {self.back[0]}")
        self.correct_lbl.setStyleSheet("font: bold 14pt 'Times New Roman';")


class Match_game(QWidget):
    """Игра Word Match: сопоставить 4 слова с 4 переводами"""

    def __init__(self, id, radio):
        """Загружает .ui и запускает игру"""

        super().__init__()
        uic.loadUi(resource_path('match_game.ui'), self)

        self.setWindowTitle("Word Match")
        self.setWindowModality(Qt.WindowModality.ApplicationModal)
        self.setFixedSize(380, 280)

        self.id = id
        self.radio = radio
        self.selected = None
        self.mistakes = 0
        self.matched = 0

        self.left = [self.front1, self.front2, self.front3, self.front4]
        self.right = [self.back1, self.back2, self.back3, self.back4]

        self.green = []

        for btn in self.left + self.right:
            btn.clicked.connect(self.click)

        self.start_game()

    def start_game(self):
        """Берёт 4 случайные карточки, перемешивает и заполняет кнопки"""

        cards = database_match_game(self.id)

        self.selected = None
        self.mistakes = 0
        self.matched = 0
        self.green = []
        
        self.cards = sample(cards, 4)
        fronts = [c[0] for c in self.cards]
        backs = [c[1] for c in self.cards]
        shuffle(fronts)
        shuffle(backs)

        for btn, word in zip(self.left, fronts):
            btn.setText(word)
            btn.setStyleSheet("font-weight: bold;")
            self.set_btn_font(btn, word)
        for btn, word in zip(self.right, backs):
            btn.setText(word)
            btn.setStyleSheet("font-weight: bold;")
            self.set_btn_font(btn, word)

    def click(self):
        """Обрабатывает клик: выделение, проверка пары, цвета"""

        sender = self.sender()

        if sender in self.green:
            return

        if self.selected is None:
            self.selected = sender
            sender.setStyleSheet("background-color: #ffe066;")
            return

        if self.selected == sender:
            self.selected = None
            sender.setStyleSheet("")
            return

        if (self.selected is not None and self.selected in self.left and sender in self.left) or (self.selected is not None and self.selected in self.right and sender in self.right):
            self.selected.setStyleSheet("")
            self.selected = sender
            sender.setStyleSheet("background-color: #ffe066;")
            return

        if self.selected in self.left:
            self.green_or_red(0, 1, sender)
            return
        else:
            self.green_or_red(1, 0, sender)
            return

    def timer(self, first, second):
        """Сбрасывает цвет кнопок через 500 мс после ошибки"""

        first.setStyleSheet("")
        second.setStyleSheet("")
        return

    def green_or_red(self, x, y, sender):
        """Проверяет пару и красит в зелёный/красный"""

        first = self.selected

        for pairs in self.cards:
            flag = True
            if pairs[x] == self.selected.text() and pairs[y] == sender.text():
                self.selected.setStyleSheet("background-color: #8ce99a;")
                sender.setStyleSheet("background-color: #8ce99a;")
                self.green.append(self.selected)
                self.green.append(sender)
                flag = False
                self.matched += 1
                break
        if flag:
            self.mistakes += 1
            self.selected.setStyleSheet("background-color: #ff8787;")
            sender.setStyleSheet("background-color: #ff8787;")
            QTimer.singleShot(500, lambda: self.timer(first, sender))

        self.selected = None

        if self.matched == 4:
            if self.radio:
                QMessageBox.information(self, "Готово!", f"Игра завершена.\nОшибок: {self.mistakes}")
            else:
                QMessageBox.information(self, "Done!", f"Game completed.\nMistakes: {self.mistakes}")
            self.start_game()

    def set_btn_font(self, btn, word):
        """Уменьшает шрифт кнопки для длинных слов"""

        base = 12
        size = max(7, base - len(word) // 4)
        btn.setFont(QFont("Arial", size, QFont.Weight.Bold))


class Scramble_game(QWidget):
    """Игра Word Scramble: составить слово из перемешанных букв"""

    def __init__(self, id, radio):
        """Загружает .ui, создаёт 20 кнопок для букв и ответа"""

        super().__init__()
        uic.loadUi(resource_path("scramble_game.ui"), self)
        self.setWindowModality(Qt.WindowModality.ApplicationModal)

        self.id = id
        self.radio = radio

        self.answer = []
        self.letters = []

        for _ in range(20):
            a = QPushButton("")
            a.setFixedSize(40, 40)
            a.setStyleSheet("font: bold 14pt 'Times New Roman';")
            a.clicked.connect(self.click_answer)
            a.hide()
            self.answer_layout.addWidget(a)
            self.answer.append(a)

            l = QPushButton("")
            l.setFixedSize(40, 40)
            l.setStyleSheet("font: bold 14pt 'Times New Roman';")
            l.clicked.connect(self.click_letter)
            l.hide()
            self.letters_layout.addWidget(l)
            self.letters.append(l)

        self.start_game()

    def start_game(self):
        """Берёт случайную карточку, перемешивает буквы, показывает перевод"""

        cards = database_match_game(self.id)

        self.card = choice(cards)
        self.word = self.card[0]
        self.translation = self.card[1]

        self.word_lbl.setText(self.translation)
        letters = list(self.word)
        shuffle(letters)

        for i in range(20):
            if i < len(self.word):
                self.answer[i].setText("")
                self.answer[i].setStyleSheet("font: bold 14pt 'Times New Roman';")
                self.answer[i].show()

                self.letters[i].setText(letters[i])
                self.letters[i].setStyleSheet("font: bold 14pt 'Times New Roman';")
                self.letters[i].show()
            else:
                self.answer[i].setText("")
                self.answer[i].hide()

                self.letters[i].setText("")
                self.letters[i].hide()

    def click_letter(self):
        """Клик по букве: переносит её в первую пустую ячейку ответа"""

        btn = self.sender()
        if btn.text() == "":
            return

        active_answers = self.answer[:len(self.word)]

        for i in active_answers:
            if i.text() == "":
                i.setText(btn.text())
                btn.setText("")
                break

        flag = True
        for ans_btn in active_answers:
            if ans_btn.text() == "":
                flag = False
                break
        if flag:
            self.check()

    def click_answer(self):
        """Клик по букве в ответе: возвращает её обратно в буквы"""

        btn = self.sender()
        lt = btn.text()
        if lt == "":
            return

        active_letters = self.letters[:len(self.word)]

        for i in active_letters:
            if i.text() == "":
                i.setText(lt)
                break
        btn.setText("")

    def check(self):
        """Проверяет собранное слово: зелёный/красный, следующий/сброс"""

        active_answers = self.answer[:len(self.word)]
        check = "".join(b.text() for b in active_answers)

        if check == self.word:
            for i in active_answers:
                i.setStyleSheet("font: bold 14pt 'Times New Roman'; background-color: #8ce99a;")
                QTimer.singleShot(1000, self.start_game)
        else:
            for i in active_answers:
                i.setStyleSheet("font: bold 14pt 'Times New Roman'; background-color: #ff8787;")
            QTimer.singleShot(1000, self.reset_word)

    def reset_word(self):
        """Возвращает все буквы из ответа обратно в буквы"""
        
        active_answers = self.answer[:len(self.word)]
        active_letters = self.letters[:len(self.word)]

        for i in active_answers:
            lt = i.text()
            if lt != "":
                for j in active_letters:
                    if j.text() == "":
                        j.setText(lt)
                        break
            i.setText("")
            i.setStyleSheet("font: bold 14pt 'Times New Roman';")