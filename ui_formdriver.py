# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formdriver.ui'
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
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QLineEdit,
    QListWidget, QListWidgetItem, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_FormDriver(object):
    def setupUi(self, FormDriver):
        if not FormDriver.objectName():
            FormDriver.setObjectName(u"FormDriver")
        FormDriver.resize(400, 300)
        self.verticalLayout = QVBoxLayout(FormDriver)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.label = QLabel(FormDriver)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.lineEdit_NewDriver = QLineEdit(FormDriver)
        self.lineEdit_NewDriver.setObjectName(u"lineEdit_NewDriver")

        self.horizontalLayout.addWidget(self.lineEdit_NewDriver)

        self.pushButton_AddDriver = QPushButton(FormDriver)
        self.pushButton_AddDriver.setObjectName(u"pushButton_AddDriver")

        self.horizontalLayout.addWidget(self.pushButton_AddDriver)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.listWidget_Drivers = QListWidget(FormDriver)
        self.listWidget_Drivers.setObjectName(u"listWidget_Drivers")

        self.verticalLayout.addWidget(self.listWidget_Drivers)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.pushButton_Aktifkan = QPushButton(FormDriver)
        self.pushButton_Aktifkan.setObjectName(u"pushButton_Aktifkan")

        self.horizontalLayout_2.addWidget(self.pushButton_Aktifkan)

        self.pushButton_Nonaktifkan = QPushButton(FormDriver)
        self.pushButton_Nonaktifkan.setObjectName(u"pushButton_Nonaktifkan")

        self.horizontalLayout_2.addWidget(self.pushButton_Nonaktifkan)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)


        self.retranslateUi(FormDriver)

        QMetaObject.connectSlotsByName(FormDriver)
    # setupUi

    def retranslateUi(self, FormDriver):
        FormDriver.setWindowTitle(QCoreApplication.translate("FormDriver", u"FormDriver", None))
        self.label.setText(QCoreApplication.translate("FormDriver", u"MANAJEMEN STATUS DRIVER", None))
        self.lineEdit_NewDriver.setPlaceholderText(QCoreApplication.translate("FormDriver", u"New Driver Name", None))
        self.pushButton_AddDriver.setText(QCoreApplication.translate("FormDriver", u"Add Driver", None))
        self.pushButton_Aktifkan.setText(QCoreApplication.translate("FormDriver", u"Aktifkan Driver", None))
        self.pushButton_Nonaktifkan.setText(QCoreApplication.translate("FormDriver", u"Nonaktifkan Driver", None))
    # retranslateUi

