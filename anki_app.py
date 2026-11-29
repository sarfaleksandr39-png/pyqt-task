"""
Карточки для заучивания слов (мини-Anki) на PyQt6 + SQLite.

Установка:   pip install PyQt6 pyttsx3
Запуск:      python anki_app.py

Возможности: регистрация/вход, добавление карточек по одной, импорт списка
и файла, интервальное повторение (упрощённый SM-2), серия дней (как в Duolingo),
озвучка слов (pyttsx3), мини-игры «Сопоставление» и «Написать по памяти».
"""
import sys
import sqlite3
import hashlib
import os
import random
import threading
from datetime import date, timedelta

from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication, QWidget, QMainWindow, QDialog, QTabWidget, QVBoxLayout,
    QHBoxLayout, QGridLayout, QLabel, QLineEdit, QPushButton, QMessageBox,
    QTableWidget, QTableWidgetItem, QHeaderView, QFileDialog, QPlainTextEdit,
    QDialogButtonBox, QAbstractItemView,
)

try:
    import pyttsx3
except ImportError:  # озвучка станет недоступна, но программа будет работать
    pyttsx3 = None

DB_NAME = "cards.db"
con = sqlite3.connect(DB_NAME)


# ====================== БАЗА ДАННЫХ ======================
def init_db():
    con.executescript("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        login TEXT UNIQUE NOT NULL,
        salt BLOB NOT NULL,
        pw BLOB NOT NULL,
        streak INTEGER DEFAULT 0,
        last_day TEXT
    );
    CREATE TABLE IF NOT EXISTS cards(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        front TEXT NOT NULL,
        back TEXT NOT NULL,
        interval INTEGER DEFAULT 0,
        ease REAL DEFAULT 2.5,
        due TEXT NOT NULL,
        UNIQUE(user_id, front)
    );
    """)
    con.commit()


def hash_pw(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100_000)


def db_register(login, password):
    """Возвращает id пользователя или None, если логин занят."""
    salt = os.urandom(16)
    try:
        cur = con.execute("INSERT INTO users(login, salt, pw) VALUES(?,?,?)",
                          (login, salt, hash_pw(password, salt)))
        con.commit()
        return cur.lastrowid
    except sqlite3.IntegrityError:
        return None


def db_login(login, password):
    row = con.execute("SELECT id, salt, pw FROM users WHERE login=?", (login,)).fetchone()
    if row and hash_pw(password, row[1]) == row[2]:
        return row[0]
    return None


def db_add_card(uid, front, back):
    """True, если карточка добавлена (дубликаты по слову пропускаются)."""
    cur = con.execute(
        "INSERT OR IGNORE INTO cards(user_id, front, back, due) VALUES(?,?,?,?)",
        (uid, front, back, date.today().isoformat()))
    con.commit()
    return cur.rowcount > 0


def db_all_cards(uid):
    return con.execute(
        "SELECT id, front, back, due FROM cards WHERE user_id=? ORDER BY id DESC",
        (uid,)).fetchall()


def db_delete_card(card_id):
    con.execute("DELETE FROM cards WHERE id=?", (card_id,))
    con.commit()


def db_due_cards(uid):
    return con.execute(
        "SELECT id, front, back, interval, ease FROM cards "
        "WHERE user_id=? AND due<=? ORDER BY due",
        (uid, date.today().isoformat())).fetchall()


def db_review(card, grade):
    """Интервальное повторение. grade: 0 Снова, 1 Трудно, 2 Хорошо, 3 Легко."""
    card_id, _, _, interval, ease = card
    if grade == 0:
        new_interval = 0
        ease = max(1.3, ease - 0.2)
    else:
        if interval == 0:
            new_interval = 3 if grade == 3 else 1
        else:
            factor = {1: 1.2, 2: ease, 3: ease * 1.3}[grade]
            new_interval = max(interval + 1, round(interval * factor))
        ease = max(1.3, ease + {1: -0.15, 2: 0.0, 3: 0.15}[grade])
    due = date.today() + timedelta(days=new_interval)
    con.execute("UPDATE cards SET interval=?, ease=?, due=? WHERE id=?",
                (new_interval, ease, due.isoformat(), card_id))
    con.commit()


def db_get_streak(uid):
    streak, last = con.execute("SELECT streak, last_day FROM users WHERE id=?",
                               (uid,)).fetchone()
    today = date.today()
    if last in (today.isoformat(), (today - timedelta(days=1)).isoformat()):
        return streak
    return 0  # серия прервалась


def db_touch_streak(uid):
    """Вызывается после повторения: засчитывает сегодняшний день в серию."""
    streak, last = con.execute("SELECT streak, last_day FROM users WHERE id=?",
                               (uid,)).fetchone()
    today = date.today()
    if last == today.isoformat():
        return streak
    if last == (today - timedelta(days=1)).isoformat():
        streak += 1
    else:
        streak = 1
    con.execute("UPDATE users SET streak=?, last_day=? WHERE id=?",
                (streak, today.isoformat(), uid))
    con.commit()
    return streak


# ====================== ВСПОМОГАТЕЛЬНОЕ ======================
def parse_pairs(text):
    """Строки вида 'слово;перевод' (или Tab, ' - ', запятая) -> список пар."""
    pairs = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        for sep in ("\t", ";", " - ", ","):
            if sep in line:
                a, b = line.split(sep, 1)
                if a.strip() and b.strip():
                    pairs.append((a.strip(), b.strip()))
                break
    return pairs


def speak(text):
    """Озвучка в отдельном потоке, чтобы окно не зависало. False, если нет pyttsx3."""
    if pyttsx3 is None:
        return False

    def run():
        try:
            engine = pyttsx3.init()
            for v in engine.getProperty("voices"):  # пробуем английский голос
                ident = (v.id + " " + v.name).lower()
                if "en-" in ident or "en_" in ident or "english" in ident:
                    engine.setProperty("voice", v.id)
                    break
            engine.say(text)
            engine.runAndWait()
        except Exception:
            pass

    threading.Thread(target=run, daemon=True).start()
    return True


def speak_or_warn(parent, text):
    if not speak(text):
        QMessageBox.information(parent, "Озвучка",
                                "Для озвучки установите библиотеку:\npip install pyttsx3")


def big_label(size, bold=False):
    label = QLabel()
    label.setAlignment(Qt.AlignmentFlag.AlignCenter)
    label.setWordWrap(True)
    label.setStyleSheet(f"font-size: {size}px; font-weight: {'bold' if bold else 'normal'};")
    return label


# ====================== ВХОД / РЕГИСТРАЦИЯ ======================
class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Карточки — вход")
        self.uid = None
        self.login = ""

        self.login_edit = QLineEdit()
        self.login_edit.setPlaceholderText("Логин")
        self.pw_edit = QLineEdit()
        self.pw_edit.setPlaceholderText("Пароль")
        self.pw_edit.setEchoMode(QLineEdit.EchoMode.Password)
        self.pw_edit.returnPressed.connect(self.do_login)

        login_btn = QPushButton("Войти")
        login_btn.clicked.connect(self.do_login)
        reg_btn = QPushButton("Зарегистрироваться")
        reg_btn.clicked.connect(self.do_register)

        layout = QVBoxLayout(self)
        layout.addWidget(big_label(22, True))
        layout.itemAt(0).widget().setText("Добро пожаловать!")
        layout.addWidget(self.login_edit)
        layout.addWidget(self.pw_edit)
        layout.addWidget(login_btn)
        layout.addWidget(reg_btn)
        self.setMinimumWidth(300)

    def _read(self):
        login, pw = self.login_edit.text().strip(), self.pw_edit.text()
        if len(login) < 3 or len(pw) < 4:
            QMessageBox.warning(self, "Ошибка", "Логин — от 3 символов, пароль — от 4.")
            return None
        return login, pw

    def do_login(self):
        data = self._read()
        if not data:
            return
        uid = db_login(*data)
        if uid is None:
            QMessageBox.warning(self, "Ошибка", "Неверный логин или пароль.")
            return
        self.uid, self.login = uid, data[0]
        self.accept()

    def do_register(self):
        data = self._read()
        if not data:
            return
        uid = db_register(*data)
        if uid is None:
            QMessageBox.warning(self, "Ошибка", "Такой логин уже занят.")
            return
        self.uid, self.login = uid, data[0]
        self.accept()


# ====================== ПОВТОРЕНИЕ ======================
class StudyTab(QWidget):
    reviewed = pyqtSignal()

    def __init__(self, uid):
        super().__init__()
        self.uid = uid
        self.queue = []
        self.card = None

        self.front = big_label(32, True)
        self.back = big_label(24)
        self.info = QLabel()
        self.info.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.show_btn = QPushButton("Показать ответ")
        self.show_btn.clicked.connect(self.show_answer)
        self.speak_btn = QPushButton("🔊 Озвучить")
        self.speak_btn.clicked.connect(
            lambda: self.card and speak_or_warn(self, self.card[1]))

        grades = QHBoxLayout()
        self.grade_btns = []
        for g, name in enumerate(["Снова", "Трудно", "Хорошо", "Легко"]):
            btn = QPushButton(name)
            btn.clicked.connect(lambda _, g=g: self.grade(g))
            grades.addWidget(btn)
            self.grade_btns.append(btn)

        layout = QVBoxLayout(self)
        layout.addWidget(self.info)
        layout.addStretch()
        layout.addWidget(self.front)
        layout.addWidget(self.back)
        layout.addStretch()
        layout.addWidget(self.speak_btn)
        layout.addWidget(self.show_btn)
        layout.addLayout(grades)
        self.load()

    def load(self):
        self.queue = db_due_cards(self.uid)
        self.next_card()

    def next_card(self):
        for b in self.grade_btns:
            b.setEnabled(False)
        self.back.setText("")
        if not self.queue:
            self.card = None
            self.front.setText("На сегодня всё! 🎉")
            self.info.setText("Карточек к повторению нет")
            self.show_btn.setEnabled(False)
            self.speak_btn.setEnabled(False)
            return
        self.card = self.queue.pop(0)
        self.front.setText(self.card[1])
        self.info.setText(f"К повторению: {len(self.queue) + 1}")
        self.show_btn.setEnabled(True)
        self.speak_btn.setEnabled(True)

    def show_answer(self):
        if self.card:
            self.back.setText(self.card[2])
            for b in self.grade_btns:
                b.setEnabled(True)
            self.show_btn.setEnabled(False)

    def grade(self, g):
        if not self.card:
            return
        db_review(self.card, g)
        if g == 0:
            self.queue.append(self.card)  # покажем ещё раз в этой сессии
        db_touch_streak(self.uid)
        self.reviewed.emit()
        self.next_card()


# ====================== КАРТОЧКИ ======================
class CardsTab(QWidget):
    changed = pyqtSignal()

    def __init__(self, uid):
        super().__init__()
        self.uid = uid

        self.front_edit = QLineEdit()
        self.front_edit.setPlaceholderText("Слово (например, apple)")
        self.back_edit = QLineEdit()
        self.back_edit.setPlaceholderText("Перевод (например, яблоко)")
        self.back_edit.returnPressed.connect(self.add_one)
        add_btn = QPushButton("Добавить")
        add_btn.clicked.connect(self.add_one)

        row = QHBoxLayout()
        row.addWidget(self.front_edit)
        row.addWidget(self.back_edit)
        row.addWidget(add_btn)

        paste_btn = QPushButton("Вставить список…")
        paste_btn.clicked.connect(self.paste_list)
        file_btn = QPushButton("Загрузить из файла…")
        file_btn.clicked.connect(self.load_file)
        del_btn = QPushButton("Удалить выбранную")
        del_btn.clicked.connect(self.delete_selected)
        row2 = QHBoxLayout()
        for b in (paste_btn, file_btn, del_btn):
            row2.addWidget(b)

        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Слово", "Перевод", "Повторить"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        layout = QVBoxLayout(self)
        layout.addLayout(row)
        layout.addLayout(row2)
        layout.addWidget(self.table)
        self.refresh()

    def refresh(self):
        cards = db_all_cards(self.uid)
        self.table.setRowCount(len(cards))
        for r, (cid, front, back, due) in enumerate(cards):
            item = QTableWidgetItem(front)
            item.setData(Qt.ItemDataRole.UserRole, cid)
            self.table.setItem(r, 0, item)
            self.table.setItem(r, 1, QTableWidgetItem(back))
            self.table.setItem(r, 2, QTableWidgetItem(due))

    def add_one(self):
        front, back = self.front_edit.text().strip(), self.back_edit.text().strip()
        if not front or not back:
            QMessageBox.warning(self, "Ошибка", "Заполните оба поля.")
            return
        if not db_add_card(self.uid, front, back):
            QMessageBox.information(self, "Дубликат", "Такое слово уже есть.")
            return
        self.front_edit.clear()
        self.back_edit.clear()
        self.front_edit.setFocus()
        self.refresh()
        self.changed.emit()

    def import_text(self, text):
        pairs = parse_pairs(text)
        added = sum(db_add_card(self.uid, a, b) for a, b in pairs)
        QMessageBox.information(
            self, "Импорт",
            f"Добавлено: {added}\nПропущено (дубликаты/ошибки): {len(pairs) - added}")
        self.refresh()
        self.changed.emit()

    def paste_list(self):
        dlg = QDialog(self)
        dlg.setWindowTitle("Вставить список")
        lay = QVBoxLayout(dlg)
        lay.addWidget(QLabel("Каждая строка: слово;перевод\n"
                             "(разделитель — ';', Tab, ' - ' или запятая)"))
        edit = QPlainTextEdit()
        lay.addWidget(edit)
        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok |
                                   QDialogButtonBox.StandardButton.Cancel)
        buttons.accepted.connect(dlg.accept)
        buttons.rejected.connect(dlg.reject)
        lay.addWidget(buttons)
        if dlg.exec():
            self.import_text(edit.toPlainText())

    def load_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Выберите файл со словами", "", "Текст (*.txt *.csv);;Все файлы (*)")
        if not path:
            return
        try:
            with open(path, encoding="utf-8-sig") as f:
                self.import_text(f.read())
        except (OSError, UnicodeDecodeError) as e:
            QMessageBox.warning(self, "Ошибка", f"Не удалось прочитать файл:\n{e}")

    def delete_selected(self):
        row = self.table.currentRow()
        if row < 0:
            return
        db_delete_card(self.table.item(row, 0).data(Qt.ItemDataRole.UserRole))
        self.refresh()
        self.changed.emit()


# ====================== МИНИ-ИГРЫ ======================
class MatchGame(QDialog):
    """Сопоставь слова с переводами."""
    BASE = "padding: 10px; font-size: 16px;"

    def __init__(self, cards):
        super().__init__()
        self.setWindowTitle("Сопоставление")
        self.cards = random.sample(cards, min(6, len(cards)))
        self.selected = None
        self.left_done = 0
        self.mistakes = 0

        fronts = [(c[0], c[1], "L") for c in self.cards]
        backs = [(c[0], c[2], "R") for c in self.cards]
        random.shuffle(backs)

        grid = QGridLayout(self)
        for i, (cid, text, side) in enumerate(fronts):
            grid.addWidget(self.make_btn(cid, text, side), i, 0)
        for i, (cid, text, side) in enumerate(backs):
            grid.addWidget(self.make_btn(cid, text, side), i, 1)
        self.setMinimumWidth(420)

    def make_btn(self, cid, text, side):
        btn = QPushButton(text)
        btn.cid, btn.side = cid, side
        btn.setStyleSheet(self.BASE)
        btn.clicked.connect(lambda _, b=btn: self.on_click(b))
        return btn

    def on_click(self, btn):
        if self.selected is None:
            self.selected = btn
            btn.setStyleSheet(self.BASE + "background: #ffe066;")
            return
        first = self.selected
        if btn is first:  # снять выделение
            btn.setStyleSheet(self.BASE)
            self.selected = None
            return
        if btn.side == first.side:  # выбрали с той же стороны — переключаем
            first.setStyleSheet(self.BASE)
            btn.setStyleSheet(self.BASE + "background: #ffe066;")
            self.selected = btn
            return
        self.selected = None
        if btn.cid == first.cid:
            for b in (btn, first):
                b.setEnabled(False)
                b.setStyleSheet(self.BASE + "background: #8ce99a;")
            self.left_done += 1
            if self.left_done == len(self.cards):
                QMessageBox.information(self, "Готово!", f"Ошибок: {self.mistakes}")
                self.accept()
        else:
            self.mistakes += 1
            for b in (btn, first):
                b.setStyleSheet(self.BASE + "background: #ff8787;")
            QTimer.singleShot(500, lambda: [b.setStyleSheet(self.BASE) for b in (btn, first)])


class TypeGame(QDialog):
    """Показываем перевод — нужно написать слово по памяти."""

    def __init__(self, cards):
        super().__init__()
        self.setWindowTitle("Написать по памяти")
        self.queue = random.sample(cards, min(10, len(cards)))
        self.total = len(self.queue)
        self.score = 0
        self.current = None
        self.waiting_next = False

        self.task = big_label(28, True)
        self.result = big_label(18)
        self.edit = QLineEdit()
        self.edit.setStyleSheet("font-size: 20px; padding: 6px;")
        self.edit.returnPressed.connect(self.check)
        self.btn = QPushButton("Проверить")
        self.btn.clicked.connect(self.check)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Напишите слово по переводу:"))
        layout.addWidget(self.task)
        layout.addWidget(self.edit)
        layout.addWidget(self.result)
        layout.addWidget(self.btn)
        self.setMinimumWidth(400)
        self.next_card()

    def next_card(self):
        if not self.queue:
            QMessageBox.information(self, "Готово!", f"Правильно: {self.score} из {self.total}")
            self.accept()
            return
        self.current = self.queue.pop(0)
        self.task.setText(self.current[2])
        self.edit.clear()
        self.result.setText("")
        self.btn.setText("Проверить")
        self.waiting_next = False
        self.edit.setFocus()

    def check(self):
        if self.waiting_next:
            self.next_card()
            return
        answer = self.edit.text().strip().lower()
        right = self.current[1]
        if answer == right.lower():
            self.score += 1
            self.result.setText("✅ Верно!")
        else:
            self.result.setText(f"❌ Правильно: {right}")
        speak(right)
        self.btn.setText("Дальше")
        self.waiting_next = True


class GamesTab(QWidget):
    def __init__(self, uid):
        super().__init__()
        self.uid = uid
        match_btn = QPushButton("🧩 Сопоставление")
        type_btn = QPushButton("⌨ Написать по памяти")
        for b in (match_btn, type_btn):
            b.setStyleSheet("font-size: 18px; padding: 18px;")
        match_btn.clicked.connect(lambda: self.start(MatchGame, 2))
        type_btn.clicked.connect(lambda: self.start(TypeGame, 1))

        layout = QVBoxLayout(self)
        layout.addStretch()
        layout.addWidget(match_btn)
        layout.addWidget(type_btn)
        layout.addStretch()

    def start(self, game_class, minimum):
        cards = [(c[0], c[1], c[2]) for c in db_all_cards(self.uid)]
        if len(cards) < minimum:
            QMessageBox.information(self, "Мало карточек",
                                    f"Для игры нужно хотя бы {minimum} карточ(ки).")
            return
        game_class(cards).exec()


# ====================== ГЛАВНОЕ ОКНО ======================
class MainWindow(QMainWindow):
    def __init__(self, uid, login):
        super().__init__()
        self.uid = uid
        self.setWindowTitle(f"Карточки — {login}")
        self.resize(640, 520)

        self.streak_label = QLabel()
        self.streak_label.setStyleSheet("font-size: 18px; font-weight: bold; padding: 6px;")

        self.study = StudyTab(uid)
        self.cards = CardsTab(uid)
        self.games = GamesTab(uid)
        self.study.reviewed.connect(self.update_streak)
        self.cards.changed.connect(self.study.load)

        tabs = QTabWidget()
        tabs.addTab(self.study, "Повторение")
        tabs.addTab(self.cards, "Карточки")
        tabs.addTab(self.games, "Игры")

        central = QWidget()
        layout = QVBoxLayout(central)
        layout.addWidget(self.streak_label)
        layout.addWidget(tabs)
        self.setCentralWidget(central)
        self.update_streak()

    def update_streak(self):
        n = db_get_streak(self.uid)
        self.streak_label.setText(f"🔥 Серия: {n} дн.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    init_db()
    dialog = LoginDialog()
    if dialog.exec() != QDialog.DialogCode.Accepted:
        sys.exit()
    window = MainWindow(dialog.uid, dialog.login)
    window.show()
    sys.exit(app.exec())
