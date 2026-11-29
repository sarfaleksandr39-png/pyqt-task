# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'the_main_window_design — копия.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QHeaderView, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QRadioButton, QSizePolicy, QStatusBar, QTabWidget,
    QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(821, 596)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 10, 801, 571))
        font = QFont()
        font.setBold(True)
        self.widget.setFont(font)
        self.main_window_tab = QTabWidget(self.widget)
        self.main_window_tab.setObjectName(u"main_window_tab")
        self.main_window_tab.setGeometry(QRect(10, 90, 781, 471))
        self.main_window_tab.setMinimumSize(QSize(781, 471))
        self.main_window_tab.setMaximumSize(QSize(781, 471))
        self.main_window_tab.setStyleSheet(u"font: 8pt \"Times New Roman\";")
        self.main_window_tab.setTabPosition(QTabWidget.North)
        self.main_window_tab.setTabShape(QTabWidget.Rounded)
        self.main_window_tab.setIconSize(QSize(20, 20))
        self.main_window_tab.setDocumentMode(False)
        self.main_window_tab.setTabsClosable(False)
        self.main_window_tab.setMovable(False)
        self.main_window_tab.setTabBarAutoHide(False)
        self.tab_revision = QWidget()
        self.tab_revision.setObjectName(u"tab_revision")
        self.verticalLayoutWidget = QWidget(self.tab_revision)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(6, 321, 761, 111))
        self.revision_control_lay = QVBoxLayout(self.verticalLayoutWidget)
        self.revision_control_lay.setObjectName(u"revision_control_lay")
        self.revision_control_lay.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.show_btn = QPushButton(self.verticalLayoutWidget)
        self.show_btn.setObjectName(u"show_btn")
        self.show_btn.setMinimumSize(QSize(0, 35))

        self.horizontalLayout_2.addWidget(self.show_btn)

        self.audio_btn = QPushButton(self.verticalLayoutWidget)
        self.audio_btn.setObjectName(u"audio_btn")
        self.audio_btn.setMinimumSize(QSize(0, 35))

        self.horizontalLayout_2.addWidget(self.audio_btn)


        self.revision_control_lay.addLayout(self.horizontalLayout_2)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.again_btn = QPushButton(self.verticalLayoutWidget)
        self.again_btn.setObjectName(u"again_btn")
        self.again_btn.setMinimumSize(QSize(0, 35))

        self.horizontalLayout.addWidget(self.again_btn)

        self.complexity_H_btn = QPushButton(self.verticalLayoutWidget)
        self.complexity_H_btn.setObjectName(u"complexity_H_btn")
        self.complexity_H_btn.setMinimumSize(QSize(0, 35))

        self.horizontalLayout.addWidget(self.complexity_H_btn)

        self.complexity_G_btn = QPushButton(self.verticalLayoutWidget)
        self.complexity_G_btn.setObjectName(u"complexity_G_btn")
        self.complexity_G_btn.setMinimumSize(QSize(0, 35))

        self.horizontalLayout.addWidget(self.complexity_G_btn)

        self.complexity_E_btn = QPushButton(self.verticalLayoutWidget)
        self.complexity_E_btn.setObjectName(u"complexity_E_btn")
        self.complexity_E_btn.setMinimumSize(QSize(0, 35))

        self.horizontalLayout.addWidget(self.complexity_E_btn)


        self.revision_control_lay.addLayout(self.horizontalLayout)

        self.due_lbl = QLabel(self.tab_revision)
        self.due_lbl.setObjectName(u"due_lbl")
        self.due_lbl.setGeometry(QRect(332, 20, 116, 20))
        self.due_lbl.setStyleSheet(u"font: 10pt \"Times New Roman\";")
        self.due_lbl.setAlignment(Qt.AlignCenter)
        self.back_and_front = QLabel(self.tab_revision)
        self.back_and_front.setObjectName(u"back_and_front")
        self.back_and_front.setGeometry(QRect(15, 125, 751, 61))
        font1 = QFont()
        font1.setFamilies([u"Times New Roman"])
        font1.setPointSize(30)
        font1.setBold(False)
        font1.setItalic(False)
        self.back_and_front.setFont(font1)
        self.back_and_front.setStyleSheet(u"font: 75 30pt \"Times New Roman\";")
        self.back_and_front.setAlignment(Qt.AlignCenter)
        self.back_with_image = QLabel(self.tab_revision)
        self.back_with_image.setObjectName(u"back_with_image")
        self.back_with_image.setGeometry(QRect(15, 40, 751, 61))
        self.back_with_image.setFont(font1)
        self.back_with_image.setStyleSheet(u"font: 75 30pt \"Times New Roman\";")
        self.back_with_image.setAlignment(Qt.AlignCenter)
        self.image_lbl = QLabel(self.tab_revision)
        self.image_lbl.setObjectName(u"image_lbl")
        self.image_lbl.setGeometry(QRect(290, 100, 200, 200))
        self.image_lbl.setScaledContents(True)
        self.main_window_tab.addTab(self.tab_revision, "")
        self.tab_cards = QWidget()
        self.tab_cards.setObjectName(u"tab_cards")
        self.verticalLayoutWidget_2 = QWidget(self.tab_cards)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(10, 10, 751, 112))
        self.table_control_lay = QVBoxLayout(self.verticalLayoutWidget_2)
        self.table_control_lay.setObjectName(u"table_control_lay")
        self.table_control_lay.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.word_line_edit = QLineEdit(self.verticalLayoutWidget_2)
        self.word_line_edit.setObjectName(u"word_line_edit")
        self.word_line_edit.setMinimumSize(QSize(0, 30))

        self.horizontalLayout_3.addWidget(self.word_line_edit)

        self.translation_line_edit = QLineEdit(self.verticalLayoutWidget_2)
        self.translation_line_edit.setObjectName(u"translation_line_edit")
        self.translation_line_edit.setMinimumSize(QSize(0, 30))

        self.horizontalLayout_3.addWidget(self.translation_line_edit)

        self.add_btn = QPushButton(self.verticalLayoutWidget_2)
        self.add_btn.setObjectName(u"add_btn")
        self.add_btn.setMinimumSize(QSize(0, 30))

        self.horizontalLayout_3.addWidget(self.add_btn)


        self.table_control_lay.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.import_list_btn = QPushButton(self.verticalLayoutWidget_2)
        self.import_list_btn.setObjectName(u"import_list_btn")
        self.import_list_btn.setMinimumSize(QSize(0, 30))
        font2 = QFont()
        font2.setFamilies([u"Times New Roman"])
        font2.setPointSize(8)
        font2.setBold(False)
        font2.setItalic(False)
        self.import_list_btn.setFont(font2)

        self.horizontalLayout_4.addWidget(self.import_list_btn)

        self.import_file_btn = QPushButton(self.verticalLayoutWidget_2)
        self.import_file_btn.setObjectName(u"import_file_btn")
        self.import_file_btn.setMinimumSize(QSize(0, 30))

        self.horizontalLayout_4.addWidget(self.import_file_btn)

        self.export_file_btn = QPushButton(self.verticalLayoutWidget_2)
        self.export_file_btn.setObjectName(u"export_file_btn")
        self.export_file_btn.setMinimumSize(QSize(0, 30))

        self.horizontalLayout_4.addWidget(self.export_file_btn)


        self.table_control_lay.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.delete_btn = QPushButton(self.verticalLayoutWidget_2)
        self.delete_btn.setObjectName(u"delete_btn")
        self.delete_btn.setMinimumSize(QSize(0, 30))

        self.horizontalLayout_5.addWidget(self.delete_btn)

        self.edit_line_btn = QPushButton(self.verticalLayoutWidget_2)
        self.edit_line_btn.setObjectName(u"edit_line_btn")
        self.edit_line_btn.setMinimumSize(QSize(0, 30))

        self.horizontalLayout_5.addWidget(self.edit_line_btn)

        self.attach_image_btn = QPushButton(self.verticalLayoutWidget_2)
        self.attach_image_btn.setObjectName(u"attach_image_btn")
        self.attach_image_btn.setMinimumSize(QSize(0, 30))

        self.horizontalLayout_5.addWidget(self.attach_image_btn)


        self.table_control_lay.addLayout(self.horizontalLayout_5)

        self.main_table = QTableWidget(self.tab_cards)
        self.main_table.setObjectName(u"main_table")
        self.main_table.setGeometry(QRect(10, 130, 751, 301))
        self.main_window_tab.addTab(self.tab_cards, "")
        self.tab_games = QWidget()
        self.tab_games.setObjectName(u"tab_games")
        self.word_match_btn = QPushButton(self.tab_games)
        self.word_match_btn.setObjectName(u"word_match_btn")
        self.word_match_btn.setGeometry(QRect(140, 150, 500, 50))
        self.word_match_btn.setStyleSheet(u"font: 75 14pt \"Times New Roman\";")
        self.word_match_btn.setIconSize(QSize(20, 20))
        self.word_scramble_btn = QPushButton(self.tab_games)
        self.word_scramble_btn.setObjectName(u"word_scramble_btn")
        self.word_scramble_btn.setGeometry(QRect(140, 270, 500, 50))
        self.word_scramble_btn.setStyleSheet(u"font: 75 14pt \"Times New Roman\";")
        self.memory_write_btn = QPushButton(self.tab_games)
        self.memory_write_btn.setObjectName(u"memory_write_btn")
        self.memory_write_btn.setGeometry(QRect(140, 210, 500, 50))
        self.memory_write_btn.setStyleSheet(u"font: 75 14pt \"Times New Roman\";")
        self.main_window_tab.addTab(self.tab_games, "")
        self.streak_lbl = QLabel(self.widget)
        self.streak_lbl.setObjectName(u"streak_lbl")
        self.streak_lbl.setGeometry(QRect(30, 0, 251, 41))
        self.streak_lbl.setStyleSheet(u"font: 75 12pt \"MS Shell Dlg 2\";\n"
"font: 75 18pt \"Times New Roman\";")
        self.horizontalLayoutWidget_2 = QWidget(self.widget)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(680, 10, 111, 31))
        self.language_lay = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.language_lay.setObjectName(u"language_lay")
        self.language_lay.setContentsMargins(0, 0, 0, 0)
        self.EN_radio = QRadioButton(self.horizontalLayoutWidget_2)
        self.EN_radio.setObjectName(u"EN_radio")
        self.EN_radio.setStyleSheet(u"font: 8pt \"Times New Roman\";")
        self.EN_radio.setChecked(True)

        self.language_lay.addWidget(self.EN_radio)

        self.RU_radio = QRadioButton(self.horizontalLayoutWidget_2)
        self.RU_radio.setObjectName(u"RU_radio")
        self.RU_radio.setStyleSheet(u"font: 8pt \"Times New Roman\";")

        self.language_lay.addWidget(self.RU_radio)

        self.level_lbl = QLabel(self.widget)
        self.level_lbl.setObjectName(u"level_lbl")
        self.level_lbl.setGeometry(QRect(30, 50, 141, 31))
        font3 = QFont()
        font3.setFamilies([u"Times New Roman"])
        font3.setPointSize(14)
        font3.setBold(False)
        font3.setItalic(False)
        self.level_lbl.setFont(font3)
        self.level_lbl.setStyleSheet(u"font: 75 italic 14pt \"Times New Roman\";\n"
"font: 75 14pt \"Times New Roman\";\n"
"")
        self.progress_lbl = QLabel(self.widget)
        self.progress_lbl.setObjectName(u"progress_lbl")
        self.progress_lbl.setGeometry(QRect(630, 60, 171, 16))
        self.progress_lbl.setStyleSheet(u"font: 75 italic 12pt \"Times New Roman\";")
        self.progress_lbl.setAlignment(Qt.AlignCenter)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 821, 26))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.main_window_tab.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.show_btn.setText(QCoreApplication.translate("MainWindow", u"Show Answer", None))
        self.audio_btn.setText(QCoreApplication.translate("MainWindow", u"\U0001f50aAudio", None))
        self.again_btn.setText(QCoreApplication.translate("MainWindow", u"Again", None))
        self.complexity_H_btn.setText(QCoreApplication.translate("MainWindow", u"Hard", None))
        self.complexity_G_btn.setText(QCoreApplication.translate("MainWindow", u"Good", None))
        self.complexity_E_btn.setText(QCoreApplication.translate("MainWindow", u"Easy", None))
        self.due_lbl.setText(QCoreApplication.translate("MainWindow", u"Cards Due: 0", None))
        self.back_and_front.setText("")
        self.back_with_image.setText("")
        self.image_lbl.setText("")
        self.main_window_tab.setTabText(self.main_window_tab.indexOf(self.tab_revision), QCoreApplication.translate("MainWindow", u"Revision", None))
        self.word_line_edit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Word", None))
        self.translation_line_edit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"Translation", None))
        self.add_btn.setText(QCoreApplication.translate("MainWindow", u"Add Card", None))
        self.import_list_btn.setText(QCoreApplication.translate("MainWindow", u"Import List", None))
        self.import_file_btn.setText(QCoreApplication.translate("MainWindow", u"Import File", None))
        self.export_file_btn.setText(QCoreApplication.translate("MainWindow", u"Export File", None))
        self.delete_btn.setText(QCoreApplication.translate("MainWindow", u"Delete Selected", None))
        self.edit_line_btn.setText(QCoreApplication.translate("MainWindow", u"Edit Selected", None))
        self.attach_image_btn.setText(QCoreApplication.translate("MainWindow", u"Attach Image", None))
        self.main_window_tab.setTabText(self.main_window_tab.indexOf(self.tab_cards), QCoreApplication.translate("MainWindow", u"Cards", None))
        self.word_match_btn.setText(QCoreApplication.translate("MainWindow", u"\U0001f9e9Word Match", None))
        self.word_scramble_btn.setText(QCoreApplication.translate("MainWindow", u"\u270d\ufe0fWord Scramble", None))
        self.memory_write_btn.setText(QCoreApplication.translate("MainWindow", u"\U0001f9e0Memory Write", None))
        self.main_window_tab.setTabText(self.main_window_tab.indexOf(self.tab_games), QCoreApplication.translate("MainWindow", u"Games", None))
        self.streak_lbl.setText(QCoreApplication.translate("MainWindow", u"\U0001f525Streak: 0 days", None))
        self.EN_radio.setText(QCoreApplication.translate("MainWindow", u"EN", None))
        self.RU_radio.setText(QCoreApplication.translate("MainWindow", u"RU", None))
        self.level_lbl.setText(QCoreApplication.translate("MainWindow", u"\U0001f3c6Level 1", None))
        self.progress_lbl.setText(QCoreApplication.translate("MainWindow", u"Next Level: 0 / 10", None))
    # retranslateUi

