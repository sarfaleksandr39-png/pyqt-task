# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'write_game2.ui'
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
from PySide6.QtWidgets import (QApplication, QGridLayout, QPushButton, QSizePolicy,
    QWidget)

class Ui_Match_game(object):
    def setupUi(self, Match_game):
        if not Match_game.objectName():
            Match_game.setObjectName(u"Match_game")
        Match_game.resize(380, 280)
        Match_game.setStyleSheet(u"background-color: #f8f9fa;")
        self.gridLayoutWidget = QWidget(Match_game)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(15, 15, 350, 250))
        self.gridLayout = QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setSpacing(10)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.front1 = QPushButton(self.gridLayoutWidget)
        self.front1.setObjectName(u"front1")
        self.front1.setMinimumSize(QSize(160, 50))

        self.gridLayout.addWidget(self.front1, 0, 0, 1, 1)

        self.front2 = QPushButton(self.gridLayoutWidget)
        self.front2.setObjectName(u"front2")
        self.front2.setMinimumSize(QSize(160, 50))

        self.gridLayout.addWidget(self.front2, 1, 0, 1, 1)

        self.front3 = QPushButton(self.gridLayoutWidget)
        self.front3.setObjectName(u"front3")
        self.front3.setMinimumSize(QSize(160, 50))

        self.gridLayout.addWidget(self.front3, 2, 0, 1, 1)

        self.front4 = QPushButton(self.gridLayoutWidget)
        self.front4.setObjectName(u"front4")
        self.front4.setMinimumSize(QSize(160, 50))

        self.gridLayout.addWidget(self.front4, 3, 0, 1, 1)

        self.back1 = QPushButton(self.gridLayoutWidget)
        self.back1.setObjectName(u"back1")
        self.back1.setMinimumSize(QSize(160, 50))

        self.gridLayout.addWidget(self.back1, 0, 1, 1, 1)

        self.back2 = QPushButton(self.gridLayoutWidget)
        self.back2.setObjectName(u"back2")
        self.back2.setMinimumSize(QSize(160, 50))

        self.gridLayout.addWidget(self.back2, 1, 1, 1, 1)

        self.back3 = QPushButton(self.gridLayoutWidget)
        self.back3.setObjectName(u"back3")
        self.back3.setMinimumSize(QSize(160, 50))

        self.gridLayout.addWidget(self.back3, 2, 1, 1, 1)

        self.back4 = QPushButton(self.gridLayoutWidget)
        self.back4.setObjectName(u"back4")
        self.back4.setMinimumSize(QSize(160, 50))

        self.gridLayout.addWidget(self.back4, 3, 1, 1, 1)


        self.retranslateUi(Match_game)

        QMetaObject.connectSlotsByName(Match_game)
    # setupUi

    def retranslateUi(self, Match_game):
        Match_game.setWindowTitle(QCoreApplication.translate("Match_game", u"Form", None))
    # retranslateUi

