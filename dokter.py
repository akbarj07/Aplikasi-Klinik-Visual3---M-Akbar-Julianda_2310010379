import mysql.connector
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView, QPushButton, QHBoxLayout, QInputDialog, QMessageBox

class DokterPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        btn_layout = QHBoxLayout()
        
        # Tombol Tambah
        self.btn_add = QPushButton("+ Tambah Dokter")
        self.btn_add.setStyleSheet("background: #3B82F6; color: white; padding: 10px; border-radius: 5px;")
        btn_layout.addWidget(self.btn_add)
        
        # Tombol Hapus (Tambahan Baru)
        self.btn_delete = QPushButton("🗑 Hapus Dokter")
        self.btn_delete.setStyleSheet("background: #EF4444; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_delete)
        
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Nama Dokter", "Spesialisasi", "Jadwal"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows) # Memudahkan memilih baris
        layout.addWidget(self.table)
        
        # Koneksi Tombol
        self.btn_add.clicked.connect(self.add_dokter)
        self.btn_delete.clicked.connect(self.delete_dokter) # Hubungkan ke fungsi hapus

    def load_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            cur.execute("SELECT id, nama, spesialisasi, jadwal FROM dokter")
            rows = cur.fetchall()
            self.table.setRowCount(0)
            for r_idx, r_data in enumerate(rows):
                self.table.insertRow(r_idx)
                for c_idx, val in enumerate(r_data):
                    self.table.setItem(r_idx, c_idx, QTableWidgetItem(str(val)))
            conn.close()
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Database Error", f"Gagal memuat data dokter:\n{str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{str(e)}")

    def add_dokter(self):
        n, ok1 = QInputDialog.getText(self, "Input", "Nama Dokter:")
        s, ok2 = QInputDialog.getText(self, "Input", "Spesialisasi:")
        j, ok3 = QInputDialog.getText(self, "Input", "Jadwal (Contoh: Senin 08:00):")
        
        if ok1 and ok2 and ok3:
            if not n.strip():
                QMessageBox.warning(self, "Peringatan", "Nama dokter tidak boleh kosong!")
                return
                
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("INSERT INTO dokter (nama, spesialisasi, jadwal) VALUES (%s, %s, %s)", (n, s, j))
                conn.commit()
                conn.close()
                self.load_data()
                QMessageBox.information(self, "Sukses", "Data dokter berhasil ditambahkan!")
            except mysql.connector.Error as e:
                QMessageBox.critical(self, "Database Error", f"Gagal menambah data dokter:\n{str(e)}")

    def delete_dokter(self):
        # Ambil baris yang dipilih
        selected_row = self.table.currentRow()
        
        if selected_row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih dokter yang ingin dihapus terlebih dahulu!")
            return
            
        # Ambil ID dokter dari kolom pertama (index 0)
        dokter_id = self.table.item(selected_row, 0).text()
        dokter_nama = self.table.item(selected_row, 1).text()
        
        confirm = QMessageBox.question(self, "Konfirmasi Hapus", 
                                     f"Apakah Anda yakin ingin menghapus dokter '{dokter_nama}'?",
                                     QMessageBox.Yes | QMessageBox.No)
        
        if confirm == QMessageBox.Yes:
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("DELETE FROM dokter WHERE id = %s", (dokter_id,))
                conn.commit()
                conn.close()
                
                self.load_data()
                QMessageBox.information(self, "Sukses", f"Dokter '{dokter_nama}' berhasil dihapus!")
            except mysql.connector.Error as e:
                QMessageBox.critical(self, "Database Error", f"Gagal menghapus data dokter:\n{str(e)}")