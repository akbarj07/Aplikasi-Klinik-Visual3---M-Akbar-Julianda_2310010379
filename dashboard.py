import mysql.connector
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QFrame, QLabel, QGraphicsDropShadowEffect, QMessageBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QColor

class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(30, 30, 30, 30)
        
        header = QLabel("Dashboard Utama")
        header.setStyleSheet("font-size: 26px; font-weight: bold; color: #1E293B; margin-bottom: 20px;")
        self.layout.addWidget(header)

        self.card_layout = QHBoxLayout()
        self.layout.addLayout(self.card_layout)
        self.layout.addStretch()

    def create_card(self, title, value, color):
        card = QFrame()
        card.setFixedSize(220, 130)
        card.setStyleSheet(f"background: white; border-radius: 12px; border-left: 8px solid {color};")
        shadow = QGraphicsDropShadowEffect(blurRadius=15, xOffset=0, yOffset=4, color=QColor(0,0,0,40))
        card.setGraphicsEffect(shadow)
        
        l = QVBoxLayout(card)
        t = QLabel(title)
        t.setStyleSheet("color: #64748B; font-weight: bold;")
        v = QLabel(str(value))
        v.setStyleSheet(f"font-size: 32px; font-weight: 800; color: {color};")
        l.addWidget(t)
        l.addWidget(v)
        return card

    def load_data(self):
        try:
            for i in reversed(range(self.card_layout.count())): 
                widget = self.card_layout.itemAt(i).widget()
                if widget:
                    widget.setParent(None)
                    
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            
            cur.execute("SELECT COUNT(*) FROM pasien")
            p_count = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM dokter")
            d_count = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM pendaftaran WHERE status='menunggu'")
            a_count = cur.fetchone()[0]
            
            self.card_layout.addWidget(self.create_card("Total Pasien", p_count, "#3B82F6"))
            self.card_layout.addWidget(self.create_card("Total Dokter", d_count, "#10B981"))
            self.card_layout.addWidget(self.create_card("Antrian Menunggu", a_count, "#F59E0B"))
            conn.close()
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Database Error", f"Gagal memuat data dashboard:\n{str(e)}")
            print(f"Database Error: {e}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{str(e)}")
            print(f"Error: {e}")