import mysql.connector
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView, QHBoxLayout, QPushButton, QInputDialog, QMessageBox
from datetime import date

class PendaftaranPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        # --- Desain Tombol ---
        btn_layout = QHBoxLayout()
        
        self.btn_add = QPushButton("+ Tambah Pendaftaran")
        self.btn_add.setStyleSheet("background: #3B82F6; color: white; padding: 10px; border-radius: 5px;")
        btn_layout.addWidget(self.btn_add)
        
        self.btn_delete = QPushButton("🗑 Hapus")
        self.btn_delete.setStyleSheet("background: #EF4444; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_delete)
        
        # Mengubah Refresh menjadi Update Status
        self.btn_update = QPushButton("🔄 Update Status")
        self.btn_update.setStyleSheet("background: #10B981; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_update)
        
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        # --- Tabel Pendaftaran ---
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Nama Pasien", "Dokter", "Keluhan", "Status"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        layout.addWidget(self.table)
        
        # --- Koneksi Tombol ---
        self.btn_update.clicked.connect(self.update_status) # Koneksi ke fungsi update
        self.btn_add.clicked.connect(self.add_pendaftaran)
        self.btn_delete.clicked.connect(self.delete_pendaftaran)

    def load_data(self):
        """Memuat data dengan JOIN agar muncul Nama (bukan ID)"""
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            query = """
                SELECT p.id, pa.nama, d.nama, p.keluhan, p.status 
                FROM pendaftaran p
                JOIN pasien pa ON p.pasien_id = pa.id
                JOIN dokter d ON p.dokter_id = d.id
                ORDER BY p.id DESC
            """
            cur.execute(query)
            rows = cur.fetchall()
            self.table.setRowCount(0)
            for r_idx, r_data in enumerate(rows):
                self.table.insertRow(r_idx)
                for c_idx, val in enumerate(r_data):
                    self.table.setItem(r_idx, c_idx, QTableWidgetItem(str(val)))
            conn.close()
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Database Error", f"Gagal memuat data:\n{str(e)}")

    def update_status(self):
        """Hanya mengubah status pendaftaran (menunggu/selesai)"""
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih data pasien pada tabel yang ingin diupdate statusnya!")
            return
            
        p_id = self.table.item(selected_row, 0).text()
        status_lama = self.table.item(selected_row, 4).text()
        
        status_list = ["menunggu", "selesai"]
        # Mencari index status saat ini agar otomatis terpilih di dialog
        try:
            default_idx = status_list.index(status_lama.lower())
        except:
            default_idx = 0
            
        baru, ok = QInputDialog.getItem(self, "Update Status", "Ubah Status Menjadi:", status_list, default_idx, False)
        
        if ok and baru:
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("UPDATE pendaftaran SET status = %s WHERE id = %s", (baru, p_id))
                conn.commit()
                conn.close()
                self.load_data() # Refresh tabel setelah update
                QMessageBox.information(self, "Sukses", f"Status Pasien ID {p_id} berhasil diubah menjadi {baru}!")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Gagal update status: {str(e)}")

    def get_list_data(self, table_name):
        """Helper untuk mengambil list Nama dan ID dari database"""
        items = []
        mapping = {}
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            cur.execute(f"SELECT id, nama FROM {table_name}")
            for row in cur.fetchall():
                display_text = f"{row[0]} - {row[1]}"
                items.append(display_text)
                mapping[display_text] = row[0] 
            conn.close()
        except Exception as e:
            print(f"Error fetch {table_name}: {e}")
        return items, mapping

    def add_pendaftaran(self):
        """Proses input pendaftaran dengan pilihan dari database"""
        pasien_list, pasien_map = self.get_list_data("pasien")
        if not pasien_list:
            QMessageBox.warning(self, "Data Kosong", "Isi data Pasien terlebih dahulu!")
            return
            
        p_choice, ok1 = QInputDialog.getItem(self, "Pilih Pasien", "Daftar Pasien:", pasien_list, 0, False)
        
        if ok1 and p_choice:
            dokter_list, dokter_map = self.get_list_data("dokter")
            if not dokter_list:
                QMessageBox.warning(self, "Data Kosong", "Isi data Dokter terlebih dahulu!")
                return
            
            d_choice, ok2 = QInputDialog.getItem(self, "Pilih Dokter", "Daftar Dokter:", dokter_list, 0, False)
            
            if ok2 and d_choice:
                keluhan, ok3 = QInputDialog.getMultiLineText(self, "Keluhan", "Masukkan Keluhan Pasien:")
                
                if ok3 and keluhan:
                    status_list = ["menunggu", "selesai"]
                    status, ok4 = QInputDialog.getItem(self, "Status", "Status Awal:", status_list, 0, False)
                    
                    if ok4:
                        try:
                            id_pasien = pasien_map[p_choice]
                            id_dokter = dokter_map[d_choice]
                            tgl_hari_ini = date.today().strftime('%Y-%m-%d')
                            
                            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                            cur = conn.cursor()
                            query = """
                                INSERT INTO pendaftaran (pasien_id, dokter_id, tgl_pendaftaran, keluhan, status) 
                                VALUES (%s, %s, %s, %s, %s)
                            """
                            cur.execute(query, (id_pasien, id_dokter, tgl_hari_ini, keluhan, status))
                            conn.commit()
                            conn.close()
                            
                            self.load_data()
                            QMessageBox.information(self, "Sukses", "Pendaftaran berhasil ditambahkan!")
                        except mysql.connector.Error as e:
                            QMessageBox.critical(self, "Database Error", str(e))

    def delete_pendaftaran(self):
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih data pendaftaran yang ingin dihapus!")
            return
            
        p_id = self.table.item(selected_row, 0).text()
        
        confirm = QMessageBox.question(self, "Konfirmasi", "Hapus data pendaftaran ini?", QMessageBox.Yes | QMessageBox.No)
        if confirm == QMessageBox.Yes:
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("DELETE FROM pendaftaran WHERE id = %s", (p_id,))
                conn.commit()
                conn.close()
                self.load_data()
            except mysql.connector.Error as e:
                QMessageBox.critical(self, "Error", str(e))