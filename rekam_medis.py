import mysql.connector
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView, QPushButton, QHBoxLayout, QInputDialog, QMessageBox, QLabel
from datetime import date

class RekamMedisPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        header = QLabel("📋 Data Rekam Medis Pasien")
        header.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(header)

        # --- Layout Tombol ---
        btn_layout = QHBoxLayout()
        
        self.btn_add = QPushButton("+ Input Rekam Medis")
        self.btn_add.setStyleSheet("background: #3B82F6; color: white; padding: 10px; border-radius: 5px;")
        btn_layout.addWidget(self.btn_add)
        
        self.btn_delete = QPushButton("🗑 Hapus")
        self.btn_delete.setStyleSheet("background: #EF4444; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_delete)
        
        self.btn_refresh = QPushButton("🔄 Refresh")
        self.btn_refresh.setStyleSheet("background: #10B981; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_refresh)
        
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        # --- Tabel ---
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID RM", "Nama Pasien", "Diagnosa", "Tindakan", "Tanggal"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        layout.addWidget(self.table)
        
        # --- Koneksi ---
        self.btn_add.clicked.connect(self.add_rekam_medis)
        self.btn_delete.clicked.connect(self.delete_data)
        self.btn_refresh.clicked.connect(self.load_data)

    def load_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            query = """
                SELECT rm.id, pa.nama, rm.diagnosa, rm.catatan_medis, pd.tgl_pendaftaran
                FROM rekam_medis rm
                JOIN pendaftaran pd ON rm.pendaftaran_id = pd.id
                JOIN pasien pa ON pd.pasien_id = pa.id
                ORDER BY rm.id DESC
            """
            cur.execute(query)
            rows = cur.fetchall()
            self.table.setRowCount(0)
            for r_idx, r_data in enumerate(rows):
                self.table.insertRow(r_idx)
                for c_idx, val in enumerate(r_data):
                    self.table.setItem(r_idx, c_idx, QTableWidgetItem(str(val)))
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal memuat data: {str(e)}")

    def add_rekam_medis(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            
            # Ambil data pendaftaran yang belum punya rekam medis
            cur.execute("""
                SELECT p.id, pa.nama 
                FROM pendaftaran p
                JOIN pasien pa ON p.pasien_id = pa.id
                WHERE p.id NOT IN (SELECT pendaftaran_id FROM rekam_medis)
            """)
            list_pendaftaran = cur.fetchall()
            
            if not list_pendaftaran:
                QMessageBox.warning(self, "Info", "Semua pasien yang daftar sudah diperiksa/diinput rekam medisnya.")
                return

            options = [f"{row[0]} - {row[1]}" for row in list_pendaftaran]
            choice, ok1 = QInputDialog.getItem(self, "Pilih Pasien", "Pendaftaran Hari Ini:", options, 0, False)
            
            if ok1 and choice:
                id_daftar = choice.split(" - ")[0]
                diagnosa, ok2 = QInputDialog.getText(self, "Input", "Diagnosa Dokter:")
                if ok2 and diagnosa:
                    tindakan, ok3 = QInputDialog.getText(self, "Input", "Tindakan/Saran:")
                    if ok3:
                        cur.execute("INSERT INTO rekam_medis (pendaftaran_id, diagnosa, catatan_medis) VALUES (%s, %s, %s)", 
                                    (id_daftar, diagnosa, tindakan))
                        conn.commit()
                        self.load_data()
                        QMessageBox.information(self, "Sukses", "Data Rekam Medis berhasil disimpan!")
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def delete_data(self):
        selected = self.table.currentRow()
        if selected < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih data yang akan dihapus!")
            return
        
        id_rm = self.table.item(selected, 0).text()
        if QMessageBox.question(self, "Konfirmasi", "Hapus data ini?", QMessageBox.Yes|QMessageBox.No) == QMessageBox.Yes:
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("DELETE FROM rekam_medis WHERE id = %s", (id_rm,))
                conn.commit()
                conn.close()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))