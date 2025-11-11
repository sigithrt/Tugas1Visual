import sys
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox
from ui_formadmin import Ui_FormAdmin
from database import Database
from datetime import datetime

class AdminForm(QDialog, Ui_FormAdmin):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = Database()
        self.pushButton_Refresh.clicked.connect(self.refresh_data)
        self.pushButton_Print.clicked.connect(self.open_print_form)
        self.refresh_data()

    def refresh_data(self):
        # Total orders today
        today = datetime.now().date()
        query_total = "SELECT COUNT(*) FROM requests WHERE DATE(created_at) = %s"
        total_orders = self.db.fetch_query(query_total, (today,))
        self.label_TotalOrders.setText(str(total_orders[0][0]) if total_orders else "0")

        # Pending orders (assuming no driver assigned yet, but since no assignment table, count all)
        # For now, count all requests as pending
        query_pending = "SELECT COUNT(*) FROM requests"
        pending_orders = self.db.fetch_query(query_pending)
        self.label_PendingOrders.setText(str(pending_orders[0][0]) if pending_orders else "0")

        # Active drivers
        query_active = "SELECT COUNT(*) FROM drivers WHERE status = 1"
        active_drivers = self.db.fetch_query(query_active)
        self.label_ActiveDrivers.setText(str(active_drivers[0][0]) if active_drivers else "0")

    def open_print_form(self):
        from print import PrintForm
        self.print_window = PrintForm()
        self.print_window.show()

    def closeEvent(self, event):
        self.db.close()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AdminForm()
    window.show()
    sys.exit(app.exec())
