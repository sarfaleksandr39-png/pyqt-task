import sys 
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QRadioButton


class TicTacToe(QWidget):
    def __init__(self):
        super().__init__()
        self.data()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Крестики-нолики')
        self.setGeometry(300, 300, 320, 460)

        self.x_radio = QRadioButton('X', self)
        self.x_radio.move(125, 20)
        self.x_radio.resize(40, 20)
        self.x_radio.setChecked(True)
        self.x_radio.toggled.connect(self.reset)

        self.o_radio = QRadioButton('O', self)
        self.o_radio.move(165, 20)
        self.o_radio.resize(40, 20)
        self.o_radio.toggled.connect(self.reset)

        self.new_game_button = QPushButton('Новая игра', self)
        self.new_game_button.move(110, 420)
        self.new_game_button.resize(100, 35)
        self.new_game_button.clicked.connect(self.reset)

        self.button_grid = []

        for i in range(3):
            c = []
            for j in range(3):
                btn = QPushButton('', self)
                btn.resize(90, 90)
                btn.setStyleSheet('font-size: 28px; font-weight: bold;')

                xpos = 20 + j * 95
                ypos = 60 + i * 95
                btn.move(xpos, ypos)

                btn.clicked.connect(self.click)

                c.append(btn)
            self.button_grid.append(c)

        self.result = QLabel('', self)
        self.result.move(130, 380)
        self.result.resize(100, 35)

    def data(self):
        self.twolist = ['2', '2', '2', '2', '2', '2', '2', '2', '2']
        self.turn = True
        self.game_over = False
        self.win_positions = [
            (0, 1, 2), (3, 4, 5), (6, 7, 8),
            (0, 3, 6), (1, 4, 7), (2, 5, 8),
            (0, 4, 8), (2, 4, 6)
        ]

    def reset(self):
        self.game_over = False
        self.twolist = ['2', '2', '2', '2', '2', '2', '2', '2', '2']

        for il in self.button_grid:
            for jl in il:
                jl.setText('')
                jl.setEnabled(True)

        self.result.setText('')

        if self.x_radio.isChecked():
            self.turn = True
        else:
            self.turn = False

    def click(self):
        sender = self.sender()
        
        self.ind = 0
        for m, i in enumerate(self.button_grid):
            for n, j in enumerate(i):
                if j == sender:
                    self.ind = m * 3 + n

        if self.turn and self.twolist[self.ind] == '2':
            sender.setText('X')
            self.turn = False
            self.twolist[self.ind] = '1'
        if not self.turn and self.twolist[self.ind] == '2':
            sender.setText('O')
            self.turn = True
            self.twolist[self.ind] = '0'

        for win in self.win_positions:
            if self.twolist[win[0]] == self.twolist[win[1]] == self.twolist[win[2]] == '1':
                self.result.setText('Выиграл X!')
                self.blocked()
                return
            if self.twolist[win[0]] == self.twolist[win[1]] == self.twolist[win[2]] == '0':
                self.result.setText('Выиграл O!')
                self.blocked()
                return
        
        if '2' not in self.twolist:
            self.result.setText('Ничья!')
            self.blocked()
            return

    def blocked(self):
        for i in self.button_grid:
            for j in i:
                j.setEnabled(False)

        
if __name__ == '__main__':
    app = QApplication(sys.argv)
    wd = TicTacToe()
    wd.show()
    sys.exit(app.exec())