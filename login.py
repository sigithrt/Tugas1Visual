import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox, QDialog
from ui_login import Ui_Dialog
from database import Database

class LoginWindow(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = Database()
        if not self.db.connection or not self.db.connection.is_connected():
            QMessageBox.warning(self, "Database Error", "Cannot connect to database. Please check MySQL service.")
        self.pushButton_Login.clicked.connect(self.login)

    def login(self):
        username = self.lineEdit_Username.text()
        password = self.lineEdit_Password.text()
        print(f"Attempting login with username: {username}, password: {password}")
        query = "SELECT role FROM users WHERE username = %s AND password = %s"
        result = self.db.fetch_query(query, (username, password))
        print(f"Query result: {result}")
        if result:
            role = result[0][0]
            QMessageBox.information(self, "Login", f"Login successful as {role}")
            self.user_role = role
            self.accept()
        else:
            QMessageBox.warning(self, "Login", "Login failed")

    def closeEvent(self, event):
        self.db.close()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginWindow()
    window.show()
    sys.exit(app.exec())
