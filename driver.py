import sys
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox, QListWidgetItem
from PySide6.QtCore import Qt
from ui_formdriver import Ui_FormDriver
from database import Database

class DriverForm(QDialog, Ui_FormDriver):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = Database()
        self.pushButton_AddDriver.clicked.connect(self.add_driver)
        self.pushButton_Aktifkan.clicked.connect(self.activate_driver)
        self.pushButton_Nonaktifkan.clicked.connect(self.deactivate_driver)
        self.load_drivers()

    def load_drivers(self):
        self.listWidget_Drivers.clear()
        query = "SELECT id, name, status FROM drivers"
        drivers = self.db.fetch_query(query)
        for driver in drivers:
            item_text = f"{driver[1]} - {'Aktif' if driver[2] else 'Nonaktif'}"
            item = QListWidgetItem(item_text)
            item.setData(Qt.UserRole, driver[0])  # Store driver ID
            self.listWidget_Drivers.addItem(item)

    def add_driver(self):
        name = self.lineEdit_NewDriver.text().strip()
        if not name:
            QMessageBox.warning(self, "Input Error", "Please enter a driver name.")
            return
        query = "INSERT INTO drivers (name, status) VALUES (%s, %s)"
        self.db.execute_query(query, (name, 0))  # Default status: Nonaktif
        self.lineEdit_NewDriver.clear()
        self.load_drivers()
        QMessageBox.information(self, "Success", "Driver added successfully.")

    def activate_driver(self):
        current_item = self.listWidget_Drivers.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Selection Error", "Please select a driver to activate.")
            return
        driver_id = current_item.data(Qt.UserRole)
        query = "UPDATE drivers SET status = 1 WHERE id = %s"
        self.db.execute_query(query, (driver_id,))
        self.load_drivers()
        QMessageBox.information(self, "Success", "Driver activated successfully.")

    def deactivate_driver(self):
        current_item = self.listWidget_Drivers.currentItem()
        if not current_item:
            QMessageBox.warning(self, "Selection Error", "Please select a driver to deactivate.")
            return
        driver_id = current_item.data(Qt.UserRole)
        query = "UPDATE drivers SET status = 0 WHERE id = %s"
        self.db.execute_query(query, (driver_id,))
        self.load_drivers()
        QMessageBox.information(self, "Success", "Driver deactivated successfully.")

    def closeEvent(self, event):
        self.db.close()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DriverForm()
    window.show()
    sys.exit(app.exec())
