# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'write_game copy.ui'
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
from PySide6.QtWidgets import (QApplication, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(400, 300)
        self.verticalLayoutWidget = QWidget(Form)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(9, 9, 381, 281))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.main_lbl = QLabel(self.verticalLayoutWidget)
        self.main_lbl.setObjectName(u"main_lbl")
        font = QFont()
        font.setFamilies([u"Times New Roman"])
        font.setPointSize(16)
        font.setBold(True)
        font.setItalic(False)
        self.main_lbl.setFont(font)
        self.main_lbl.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.main_lbl)

        self.correct_lbl = QLabel(self.verticalLayoutWidget)
        self.correct_lbl.setObjectName(u"correct_lbl")
        font1 = QFont()
        font1.setFamilies([u"Times New Roman"])
        font1.setPointSize(12)
        font1.setBold(True)
        self.correct_lbl.setFont(font1)
        self.correct_lbl.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.correct_lbl)

        self.lineEdit = QLineEdit(self.verticalLayoutWidget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(0, 35))
        self.lineEdit.setFont(font1)
        self.lineEdit.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.lineEdit)

        self.continue_btn = QPushButton(self.verticalLayoutWidget)
        self.continue_btn.setObjectName(u"continue_btn")
        self.continue_btn.setMinimumSize(QSize(25, 30))
        font2 = QFont()
        font2.setFamilies([u"Times New Roman"])
        font2.setPointSize(11)
        self.continue_btn.setFont(font2)

        self.verticalLayout.addWidget(self.continue_btn)

        self.check_btn = QPushButton(self.verticalLayoutWidget)
        self.check_btn.setObjectName(u"check_btn")
        self.check_btn.setMinimumSize(QSize(0, 30))
        font3 = QFont()
        font3.setFamilies([u"Times New Roman"])
        font3.setPointSize(11)
        font3.setBold(False)
        self.check_btn.setFont(font3)

        self.verticalLayout.addWidget(self.check_btn)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.main_lbl.setText(QCoreApplication.translate("Form", u"TextLabel", None))
        self.correct_lbl.setText(QCoreApplication.translate("Form", u"TextLabel", None))
        self.continue_btn.setText(QCoreApplication.translate("Form", u"Continue", None))
        self.check_btn.setText(QCoreApplication.translate("Form", u"Check", None))
    # retranslateUi

