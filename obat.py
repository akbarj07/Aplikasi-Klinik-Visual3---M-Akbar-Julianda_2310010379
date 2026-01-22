import mysql.connector
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView, QPushButton, QHBoxLayout, QInputDialog, QMessageBox

class ObatPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        # Layout Tombol
        btn_layout = QHBoxLayout()
        
        # Tombol Tambah Baru (Warna Biru)
        self.btn_new = QPushButton("+ Tambah Obat Baru")
        self.btn_new.setStyleSheet("background: #3B82F6; color: white; padding: 10px; border-radius: 5px;")
        btn_layout.addWidget(self.btn_new)
        
        # Tombol Update Stok (Desain Asli Anda Tetap)
        self.btn_add = QPushButton("🔄 Update Stok")
        self.btn_add.setStyleSheet("background: #F59E0B; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_add)

        # Tombol Hapus (Warna Merah)
        self.btn_delete = QPushButton("🗑 Hapus Obat")
        self.btn_delete.setStyleSheet("background: #EF4444; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_delete)
        
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        # Tabel
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Nama Obat", "Stok", "Harga"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows) # Agar mudah memilih untuk hapus
        layout.addWidget(self.table)
        
        # Koneksi Tombol
        self.btn_new.clicked.connect(self.add_obat_baru)
        self.btn_add.clicked.connect(self.update_stok)
        self.btn_delete.clicked.connect(self.delete_obat)
        
    def load_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            cur.execute("SELECT id, nama_obat, stok, harga_jual FROM obat")
            rows = cur.fetchall()
            self.table.setRowCount(0)
            for r_idx, r_data in enumerate(rows):
                self.table.insertRow(r_idx)
                for c_idx, val in enumerate(r_data):
                    self.table.setItem(r_idx, c_idx, QTableWidgetItem(str(val)))
            conn.close()
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Database Error", f"Gagal memuat data obat:\n{str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{str(e)}")

    def add_obat_baru(self):
        """Fungsi untuk menambah data obat baru ke database"""
        nama, ok1 = QInputDialog.getText(self, "Input Obat", "Nama Obat Baru:")
        if ok1 and nama:
            stok, ok2 = QInputDialog.getInt(self, "Input Stok", "Jumlah Stok Awal:", 0, 0, 10000, 1)
            if ok2:
                harga, ok3 = QInputDialog.getDouble(self, "Input Harga", "Harga Jual (Rp):", 0, 0, 10000000, 0)
                if ok3:
                    try:
                        conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                        cur = conn.cursor()
                        cur.execute("INSERT INTO obat (nama_obat, stok, harga_jual) VALUES (%s, %s, %s)", (nama, stok, harga))
                        conn.commit()
                        conn.close()
                        self.load_data()
                        QMessageBox.information(self, "Sukses", f"Obat {nama} berhasil ditambahkan!")
                    except mysql.connector.Error as e:
                        QMessageBox.critical(self, "Database Error", f"Gagal menambah obat:\n{str(e)}")

    def update_stok(self):
        """Fungsi asli update stok berdasarkan ID"""
        try:
            id_val, ok = QInputDialog.getText(self, "Update Stok", "Masukkan ID Obat:")
            if ok and id_val:
                stok_baru, ok2 = QInputDialog.getInt(self, "Update Stok", "Masukkan stok baru:", 0, 0, 1000, 1)
                if ok2:
                    conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                    cur = conn.cursor()
                    cur.execute("UPDATE obat SET stok = %s WHERE id = %s", (stok_baru, id_val))
                    conn.commit()
                    conn.close()
                    self.load_data()
                    QMessageBox.information(self, "Sukses", "Stok obat berhasil diperbarui!")
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Database Error", f"Gagal update stok:\n{str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{str(e)}")

    def delete_obat(self):
        """Fungsi untuk menghapus obat yang dipilih di tabel"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Peringatan", "Silakan klik baris obat di tabel yang ingin dihapus!")
            return
        
        obat_id = self.table.item(selected_row, 0).text()
        nama_obat = self.table.item(selected_row, 1).text()
        
        tanya = QMessageBox.question(self, "Konfirmasi Hapus", f"Apakah Anda yakin ingin menghapus obat: {nama_obat}?",
                                    QMessageBox.Yes | QMessageBox.No)
        
        if tanya == QMessageBox.Yes:
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("DELETE FROM obat WHERE id = %s", (obat_id,))
                conn.commit()
                conn.close()
                self.load_data()
                QMessageBox.information(self, "Sukses", "Obat berhasil dihapus!")
            except mysql.connector.Error as e:
                QMessageBox.critical(self, "Database Error", f"Gagal menghapus data:\n{str(e)}")