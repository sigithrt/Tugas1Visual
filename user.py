import sys
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox
from ui_formUser import Ui_Dialog
from database import Database

class UserForm(QDialog, Ui_Dialog):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = Database()
        self.pushButton_FindDriver.clicked.connect(self.find_driver)
        self.populate_services()

    def populate_services(self):
        query = "SELECT service_name FROM services"
        result = self.db.fetch_query(query)
        if result:
            for service in result:
                self.comboBox_Service.addItem(service[0])

    def find_driver(self):
        pickup = self.lineEdit_Pickup.text()
        destination = self.lineEdit_Destination.text()
        service = self.comboBox_Service.currentText()
        if not pickup or not destination or not service:
            QMessageBox.warning(self, "Input Error", "Please fill in all fields.")
        else:
            query = "INSERT INTO requests (pickup_location, destination, service_type) VALUES (%s, %s, %s)"
            self.db.execute_query(query, (pickup, destination, service))
            QMessageBox.information(self, "Driver Found", f"Driver found for {service} from {pickup} to {destination}.")

    def closeEvent(self, event):
        self.db.close()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UserForm()
    window.show()
    sys.exit(app.exec())
