import mysql.connector
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView, QHBoxLayout, QPushButton, QInputDialog, QMessageBox, QLabel
from datetime import date

class ResepPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        header = QLabel("💊 Manajemen Resep Obat")
        header.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(header)

        # --- Tombol ---
        btn_layout = QHBoxLayout()
        self.btn_add = QPushButton("+ Buat Resep Baru")
        self.btn_add.setStyleSheet("background: #3B82F6; color: white; padding: 10px; border-radius: 5px;")
        btn_layout.addWidget(self.btn_add)
        
        self.btn_delete = QPushButton("🗑 Hapus")
        self.btn_delete.setStyleSheet("background: #EF4444; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_delete)
        
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        # --- Tabel ---
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(["ID", "Pasien", "Obat", "Jumlah", "Dosis", "Total Harga"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        layout.addWidget(self.table)
        
        self.btn_add.clicked.connect(self.add_resep)
        self.btn_delete.clicked.connect(self.delete_resep)

    def load_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            query = """
                SELECT r.id, pa.nama, o.nama_obat, r.jumlah, r.dosis, (o.harga_jual * r.jumlah) as total
                FROM resep r
                JOIN rekam_medis rm ON r.rekam_medis_id = rm.id
                JOIN pendaftaran pd ON rm.pendaftaran_id = pd.id
                JOIN pasien pa ON pd.pasien_id = pa.id
                JOIN obat o ON r.obat_id = o.id
                ORDER BY r.id DESC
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
            QMessageBox.critical(self, "Error", f"Gagal memuat resep: {str(e)}")

    def add_resep(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            
            # 1. Pilih Rekam Medis (Pasien)
            cur.execute("""
                SELECT rm.id, pa.nama FROM rekam_medis rm
                JOIN pendaftaran pd ON rm.pendaftaran_id = pd.id
                JOIN pasien pa ON pd.pasien_id = pa.id
            """)
            data_rm = cur.fetchall()
            rm_list = [f"{row[0]} - {row[1]}" for row in data_rm]
            rm_choice, ok1 = QInputDialog.getItem(self, "Pilih Pasien", "Data Rekam Medis:", rm_list, 0, False)
            
            if ok1 and rm_choice:
                id_rm = rm_choice.split(" - ")[0]
                
                # 2. Pilih Obat
                cur.execute("SELECT id, nama_obat, stok, harga_jual FROM obat")
                data_obat = cur.fetchall()
                obat_list = [f"{row[0]} - {row[1]} (Stok: {row[2]})" for row in data_obat]
                obat_choice, ok2 = QInputDialog.getItem(self, "Pilih Obat", "Daftar Obat:", obat_list, 0, False)
                
                if ok2 and obat_choice:
                    id_obat = obat_choice.split(" - ")[0]
                    
                    # 3. Masukkan Jumlah
                    jml, ok3 = QInputDialog.getInt(self, "Jumlah", "Jumlah Obat yang diberikan:", 1, 1, 100, 1)
                    
                    # Cek Stok dulu
                    cur.execute("SELECT stok FROM obat WHERE id = %s", (id_obat,))
                    stok_sekarang = cur.fetchone()[0]
                    
                    if ok3 and jml > stok_sekarang:
                        QMessageBox.warning(self, "Stok Kurang", f"Stok tidak cukup! (Sisa: {stok_sekarang})")
                        return

                    if ok3:
                        # 4. Masukkan Dosis
                        dosis, ok4 = QInputDialog.getText(self, "Dosis", "Dosis (Contoh: 3x1 hari):")
                        
                        if ok4:
                            # SIMPAN RESEP
                            cur.execute("INSERT INTO resep (rekam_medis_id, obat_id, jumlah, dosis) VALUES (%s, %s, %s, %s)",
                                        (id_rm, id_obat, jml, dosis))
                            
                            # KURANGI STOK OBAT
                            cur.execute("UPDATE obat SET stok = stok - %s WHERE id = %s", (jml, id_obat))
                            
                            conn.commit()
                            self.load_data()
                            QMessageBox.information(self, "Sukses", "Resep berhasil disimpan dan stok obat telah dikurangi!")
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def delete_resep(self):
        # Logika hapus (Opsional: Stok dikembalikan jika resep dihapus)
        selected = self.table.currentRow()
        if selected < 0: return
        id_resep = self.table.item(selected, 0).text()
        
        if QMessageBox.question(self, "Konfirmasi", "Hapus resep ini?", QMessageBox.Yes|QMessageBox.No) == QMessageBox.Yes:
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("DELETE FROM resep WHERE id = %s", (id_resep,))
                conn.commit()
                conn.close()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))