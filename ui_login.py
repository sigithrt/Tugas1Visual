# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QDialog, QFormLayout, QHBoxLayout,
    QLabel, QLineEdit, QMenuBar, QPushButton,
    QSizePolicy, QSpacerItem, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(652, 417)
        self.menubar = QMenuBar(Dialog)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 400, 21))
        self.statusbar = QStatusBar(Dialog)
        self.statusbar.setObjectName(u"statusbar")
        self.statusbar.setGeometry(QRect(0, 0, 16, 18))
        self.verticalLayout = QVBoxLayout(Dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer_Top = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_Top)

        self.label_Title = QLabel(Dialog)
        self.label_Title.setObjectName(u"label_Title")
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label_Title.setFont(font)
        self.label_Title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_Title)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setLabelAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.label_Username = QLabel(Dialog)
        self.label_Username.setObjectName(u"label_Username")
        font1 = QFont()
        font1.setPointSize(10)
        self.label_Username.setFont(font1)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_Username)

        self.lineEdit_Username = QLineEdit(Dialog)
        self.lineEdit_Username.setObjectName(u"lineEdit_Username")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit_Username)

        self.label_Password = QLabel(Dialog)
        self.label_Password.setObjectName(u"label_Password")
        self.label_Password.setFont(font1)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.label_Password)

        self.lineEdit_Password = QLineEdit(Dialog)
        self.lineEdit_Password.setObjectName(u"lineEdit_Password")
        self.lineEdit_Password.setEchoMode(QLineEdit.EchoMode.Password)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.lineEdit_Password)


        self.verticalLayout.addLayout(self.formLayout)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer_Left = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_Left)

        self.pushButton_Login = QPushButton(Dialog)
        self.pushButton_Login.setObjectName(u"pushButton_Login")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pushButton_Login.sizePolicy().hasHeightForWidth())
        self.pushButton_Login.setSizePolicy(sizePolicy)
        self.pushButton_Login.setMinimumSize(QSize(120, 30))
        font2 = QFont()
        font2.setPointSize(10)
        font2.setBold(True)
        self.pushButton_Login.setFont(font2)

        self.horizontalLayout.addWidget(self.pushButton_Login)

        self.horizontalSpacer_Right = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_Right)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.verticalSpacer_Bottom = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_Bottom)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"LOGIN PENGGUNA", None))
        self.label_Title.setText(QCoreApplication.translate("Dialog", u"LOGIN PENGGUNA", None))
        self.label_Username.setText(QCoreApplication.translate("Dialog", u"Username", None))
        self.label_Password.setText(QCoreApplication.translate("Dialog", u"Password", None))
        self.pushButton_Login.setText(QCoreApplication.translate("Dialog", u"LOGIN", None))
    # retranslateUi

