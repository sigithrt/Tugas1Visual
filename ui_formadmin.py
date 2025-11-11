# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'formadmin.ui'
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QSpacerItem, QVBoxLayout,
    QWidget)

class Ui_FormAdmin(object):
    def setupUi(self, FormAdmin):
        if not FormAdmin.objectName():
            FormAdmin.setObjectName(u"FormAdmin")
        FormAdmin.resize(400, 300)
        self.verticalLayout = QVBoxLayout(FormAdmin)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.label = QLabel(FormAdmin)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignCenter)

        self.verticalLayout.addWidget(self.label)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_2)

        self.groupBox = QGroupBox(FormAdmin)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout_2 = QVBoxLayout(self.groupBox)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_2 = QLabel(self.groupBox)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout.addWidget(self.label_2)

        self.label_TotalOrders = QLabel(self.groupBox)
        self.label_TotalOrders.setObjectName(u"label_TotalOrders")

        self.horizontalLayout.addWidget(self.label_TotalOrders)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_2.addWidget(self.label_3)

        self.label_PendingOrders = QLabel(self.groupBox)
        self.label_PendingOrders.setObjectName(u"label_PendingOrders")

        self.horizontalLayout_2.addWidget(self.label_PendingOrders)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)


        self.verticalLayout.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(FormAdmin)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout_3 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_4 = QLabel(self.groupBox_2)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_3.addWidget(self.label_4)

        self.label_ActiveDrivers = QLabel(self.groupBox_2)
        self.label_ActiveDrivers.setObjectName(u"label_ActiveDrivers")

        self.horizontalLayout_3.addWidget(self.label_ActiveDrivers)


        self.verticalLayout_3.addLayout(self.horizontalLayout_3)


        self.verticalLayout.addWidget(self.groupBox_2)

        self.verticalSpacer_3 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_3)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer)

        self.pushButton_Refresh = QPushButton(FormAdmin)
        self.pushButton_Refresh.setObjectName(u"pushButton_Refresh")

        self.horizontalLayout_4.addWidget(self.pushButton_Refresh)

        self.pushButton_Print = QPushButton(FormAdmin)
        self.pushButton_Print.setObjectName(u"pushButton_Print")

        self.horizontalLayout_4.addWidget(self.pushButton_Print)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_2)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.verticalSpacer_4 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer_4)


        self.retranslateUi(FormAdmin)

        QMetaObject.connectSlotsByName(FormAdmin)
    # setupUi

    def retranslateUi(self, FormAdmin):
        FormAdmin.setWindowTitle(QCoreApplication.translate("FormAdmin", u"FormAdmin", None))
        self.label.setText(QCoreApplication.translate("FormAdmin", u"DASHBOARD ADMIN", None))
        self.groupBox.setTitle(QCoreApplication.translate("FormAdmin", u"Statistik Order", None))
        self.label_2.setText(QCoreApplication.translate("FormAdmin", u"Total Order Hari Ini:", None))
        self.label_TotalOrders.setText(QCoreApplication.translate("FormAdmin", u"0", None))
        self.label_3.setText(QCoreApplication.translate("FormAdmin", u"Order Menunggu Driver:", None))
        self.label_PendingOrders.setText(QCoreApplication.translate("FormAdmin", u"0", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("FormAdmin", u"Statistik Driver", None))
        self.label_4.setText(QCoreApplication.translate("FormAdmin", u"Driver Aktif Saat Ini:", None))
        self.label_ActiveDrivers.setText(QCoreApplication.translate("FormAdmin", u"0", None))
        self.pushButton_Refresh.setText(QCoreApplication.translate("FormAdmin", u"REFRESH DATA", None))
        self.pushButton_Print.setText(QCoreApplication.translate("FormAdmin", u"PRINT LAPORAN", None))
    # retranslateUi

