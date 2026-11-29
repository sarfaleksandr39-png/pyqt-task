# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'scramble_game.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QSizePolicy,
    QVBoxLayout, QWidget)

class Ui_ScrambleForm(object):
    def setupUi(self, ScrambleForm):
        if not ScrambleForm.objectName():
            ScrambleForm.setObjectName(u"ScrambleForm")
        ScrambleForm.resize(600, 300)
        ScrambleForm.setMinimumSize(QSize(600, 300))
        ScrambleForm.setMaximumSize(QSize(600, 300))
        self.main_layout = QVBoxLayout(ScrambleForm)
        self.main_layout.setObjectName(u"main_layout")
        self.word_lbl = QLabel(ScrambleForm)
        self.word_lbl.setObjectName(u"word_lbl")
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        font.setPointSize(20)
        font.setBold(True)
        self.word_lbl.setFont(font)
        self.word_lbl.setAlignment(Qt.AlignCenter)

        self.main_layout.addWidget(self.word_lbl)

        self.answer_layout = QHBoxLayout()
        self.answer_layout.setObjectName(u"answer_layout")

        self.main_layout.addLayout(self.answer_layout)

        self.letters_layout = QHBoxLayout()
        self.letters_layout.setObjectName(u"letters_layout")

        self.main_layout.addLayout(self.letters_layout)


        self.retranslateUi(ScrambleForm)

        QMetaObject.connectSlotsByName(ScrambleForm)
    # setupUi

    def retranslateUi(self, ScrambleForm):
        ScrambleForm.setWindowTitle(QCoreApplication.translate("ScrambleForm", u"Word Scramble", None))
        self.word_lbl.setText("")
    # retranslateUi

