import os
import hashlib
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QMessageBox, QVBoxLayout

from database import database_sign_in, database_sign_up, init_db
from cards_window import MainWindow

class Authorization(QWidget):
    """Окно входа и регистрации: логин, пароль, кнопки sign in, sign up"""
    def __init__(self):
        """Инициализация окна и создание интерфейса"""
        super().__init__()
        self.init_UI()

    def init_UI(self):
        """Создание всех виджетов"""
        self.setWindowTitle('Anki - Login')
        self.setFixedSize(300, 200)

        self.lbl = QLabel("Welcome")
        self.lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl.setStyleSheet("font-size: 24px; font-weight: bold;")

        self.login_line = QLineEdit()
        self.login_line.setPlaceholderText("Username")
        self.password_line = QLineEdit()
        self.password_line.setPlaceholderText("Password")
        self.password_line.setEchoMode(QLineEdit.EchoMode.Password)
        self.password_line.returnPressed.connect(self.do_login)
        
        login_btn = QPushButton("Sign In")
        login_btn.clicked.connect(self.do_login)
        auth_btn = QPushButton("Sign Up")
        auth_btn.clicked.connect(self.do_registration)
        
        layout = QVBoxLayout(self)
        layout.addWidget(self.lbl)
        layout.addWidget(self.login_line)
        layout.addWidget(self.password_line)
        layout.addWidget(login_btn)
        layout.addWidget(auth_btn)
        self.setMinimumWidth(300)

    def len_check(self, username, password):
        """Проверка на длину логина и пароля: логин >= 4, пароль >= 5"""

        if len(username) <= 3 or len(password) <= 4:
            QMessageBox.warning(
                self, 
                "Validation Error", 
                "Username must be at least 4 charactars long.\nPassword must be at least 5 charactars long."
                )
            return False
        return True

    def open_main_window(self, login):
        """Открывает главное окно с карточками и закрывает окно авторизации"""

        self.main_window = MainWindow(login)
        self.main_window.show()
        self.close()    

    def do_login(self):
        """Проверяет логин/пароль и при успехе открывает главное окно"""

        text_login = self.login_line.text()
        text_password = self.password_line.text()

        if not self.len_check(text_login, text_password):
            return

        if database_sign_in(text_login, text_password):
            self.open_main_window(text_login)
        else:
            QMessageBox.warning(
                self, 
                "Login Error", 
                "Invalid username or password."
                )

    def do_registration(self):
        """Хеширует пароль и регистрирует нового пользователя"""
        
        text_login = self.login_line.text()
        text_password = self.password_line.text()

        if not self.len_check(text_login, text_password):
            return

        salt = os.urandom(16)
        hash = hashlib.pbkdf2_hmac("sha256", text_password.encode("utf-8"), salt, 1000000)
        hex_salt = salt.hex()
        hex_hash = hash.hex()

        if database_sign_up(text_login, hex_hash, hex_salt):
            self.open_main_window(text_login)
        else:
            QMessageBox.warning(
                self, 
                "Registration Error", 
                "This username is already taken. Please choose another one."
                )
            return False


if __name__ == '__main__':
    init_db()
    app = QApplication(sys.argv)
    wd = Authorization()
    wd.show()
    sys.exit(app.exec())

    