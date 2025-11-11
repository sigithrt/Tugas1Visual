# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formUser.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QDialog, QFormLayout,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(400, 300)
        self.verticalLayout = QVBoxLayout(Dialog)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer_Top = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_Top)

        self.label_Title = QLabel(Dialog)
        self.label_Title.setObjectName(u"label_Title")
        self.label_Title.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.label_Title)

        self.formLayout1 = QFormLayout()
        self.formLayout1.setObjectName(u"formLayout1")
        self.label_Pickup = QLabel(Dialog)
        self.label_Pickup.setObjectName(u"label_Pickup")

        self.formLayout1.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_Pickup)

        self.lineEdit_Pickup = QLineEdit(Dialog)
        self.lineEdit_Pickup.setObjectName(u"lineEdit_Pickup")

        self.formLayout1.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit_Pickup)


        self.verticalLayout.addLayout(self.formLayout1)

        self.formLayout2 = QFormLayout()
        self.formLayout2.setObjectName(u"formLayout2")
        self.label_Destination = QLabel(Dialog)
        self.label_Destination.setObjectName(u"label_Destination")

        self.formLayout2.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_Destination)

        self.lineEdit_Destination = QLineEdit(Dialog)
        self.lineEdit_Destination.setObjectName(u"lineEdit_Destination")

        self.formLayout2.setWidget(0, QFormLayout.ItemRole.FieldRole, self.lineEdit_Destination)


        self.verticalLayout.addLayout(self.formLayout2)

        self.formLayout3 = QFormLayout()
        self.formLayout3.setObjectName(u"formLayout3")
        self.label_Service = QLabel(Dialog)
        self.label_Service.setObjectName(u"label_Service")

        self.formLayout3.setWidget(0, QFormLayout.ItemRole.LabelRole, self.label_Service)

        self.comboBox_Service = QComboBox(Dialog)
        self.comboBox_Service.setObjectName(u"comboBox_Service")

        self.formLayout3.setWidget(0, QFormLayout.ItemRole.FieldRole, self.comboBox_Service)


        self.verticalLayout.addLayout(self.formLayout3)

        self.verticalSpacer_Middle = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_Middle)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSpacer_Left = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_Left)

        self.pushButton_FindDriver = QPushButton(Dialog)
        self.pushButton_FindDriver.setObjectName(u"pushButton_FindDriver")

        self.horizontalLayout.addWidget(self.pushButton_FindDriver)

        self.horizontalSpacer_Right = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_Right)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.verticalSpacer_Bottom = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_Bottom)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"CARI DRIVER", None))
        self.label_Title.setText(QCoreApplication.translate("Dialog", u"CARI DRIVER", None))
        self.label_Pickup.setText(QCoreApplication.translate("Dialog", u"Lokasi Penjemputan", None))
        self.label_Destination.setText(QCoreApplication.translate("Dialog", u"Lokasi Tujuan", None))
        self.label_Service.setText(QCoreApplication.translate("Dialog", u"Jenis Layanan", None))
        self.pushButton_FindDriver.setText(QCoreApplication.translate("Dialog", u"CARI DRIVER", None))
    # retranslateUi

