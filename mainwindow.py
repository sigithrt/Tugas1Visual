# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QDialog

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form import Ui_MainWindow
from login import LoginWindow
from user import UserForm

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    # Show login window first
    login_window = LoginWindow()
    if login_window.exec() == QDialog.Accepted:
        if hasattr(login_window, 'user_role') and login_window.user_role == 'driver':
            from driver import DriverForm
            driver_form = DriverForm()
            driver_form.show()
        elif hasattr(login_window, 'user_role') and login_window.user_role == 'admin':
            from admin import AdminForm
            admin_form = AdminForm()
            admin_form.show()
        else:
            user_form = UserForm()
            user_form.show()
        sys.exit(app.exec())
