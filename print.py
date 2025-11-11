import sys
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox
from ui_formprint import Ui_Form
from database import Database
from datetime import datetime

class PrintForm(QDialog, Ui_Form):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.db = Database()
        self.pushButton.clicked.connect(self.print_report)
        self.load_reports()

    def load_reports(self):
        # User Report: List all users
        query_users = "SELECT username, role FROM users"
        users = self.db.fetch_query(query_users)
        user_report = "Laporan Pengguna:\n"
        if users:
            for user in users:
                user_report += f"- {user[0]} ({user[1]})\n"
        else:
            user_report += "Tidak ada data pengguna.\n"
        self.textEdit_UserReport.setPlainText(user_report)

        # Driver Report: List all drivers with status
        query_drivers = "SELECT name, status FROM drivers"
        drivers = self.db.fetch_query(query_drivers)
        driver_report = "Laporan Driver:\n"
        if drivers:
            for driver in drivers:
                status = "Aktif" if driver[1] == 1 else "Tidak Aktif"
                driver_report += f"- {driver[0]} ({status})\n"
        else:
            driver_report += "Tidak ada data driver.\n"
        self.textEdit_DriverReport.setPlainText(driver_report)

        # Admin Report: Summary stats
        today = datetime.now().date()
        query_total = "SELECT COUNT(*) FROM requests WHERE DATE(created_at) = %s"
        total_orders = self.db.fetch_query(query_total, (today,))
        total = total_orders[0][0] if total_orders else 0

        query_pending = "SELECT COUNT(*) FROM requests"
        pending_orders = self.db.fetch_query(query_pending)
        pending = pending_orders[0][0] if pending_orders else 0

        query_active = "SELECT COUNT(*) FROM drivers WHERE status = 1"
        active_drivers = self.db.fetch_query(query_active)
        active = active_drivers[0][0] if active_drivers else 0

        admin_report = f"Laporan Admin:\n- Total Pesanan Hari Ini: {total}\n- Pesanan Pending: {pending}\n- Driver Aktif: {active}\n"
        self.textEdit_AdminReport.setPlainText(admin_report)

    def print_report(self):
        # For simplicity, show a message box indicating print action
        QMessageBox.information(self, "Cetak Laporan", "Laporan telah dicetak (simulasi).")

    def closeEvent(self, event):
        self.db.close()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PrintForm()
    window.show()
    sys.exit(app.exec())
