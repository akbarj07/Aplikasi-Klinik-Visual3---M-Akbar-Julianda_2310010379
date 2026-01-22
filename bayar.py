import mysql.connector
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem, QHeaderView, QLabel, QMessageBox, QHBoxLayout, QPushButton, QInputDialog
from datetime import date

class BayarPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        header = QLabel("💳 Pembayaran")
        header.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 10px;")
        layout.addWidget(header)

        # --- Desain Tombol ---
        btn_layout = QHBoxLayout()
        
        self.btn_add = QPushButton("+ Tambah Pembayaran")
        self.btn_add.setStyleSheet("background: #3B82F6; color: white; padding: 10px; border-radius: 5px;")
        btn_layout.addWidget(self.btn_add)
        
        self.btn_update = QPushButton("🔄 Update Status")
        self.btn_update.setStyleSheet("background: #F59E0B; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_update)
        
        self.btn_delete = QPushButton("🗑 Hapus")
        self.btn_delete.setStyleSheet("background: #EF4444; color: white; padding: 10px; border-radius: 5px; margin-left: 5px;")
        btn_layout.addWidget(self.btn_delete)
        
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        # --- Tabel ---
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Nama Pasien", "Total Bayar", "Status", "Tanggal"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        layout.addWidget(self.table)

        # --- Koneksi Tombol ---
        self.btn_add.clicked.connect(self.add_pembayaran)
        self.btn_update.clicked.connect(self.update_status)
        self.btn_delete.clicked.connect(self.delete_pembayaran)

    def load_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            query = """
                SELECT p.id, pa.nama, p.total_bayar, p.status_bayar, p.tgl_bayar
                FROM pembayaran p
                JOIN rekam_medis rm ON p.rekam_medis_id = rm.id
                JOIN pendaftaran pd ON rm.pendaftaran_id = pd.id
                JOIN pasien pa ON pd.pasien_id = pa.id
                ORDER BY p.id DESC
            """
            cur.execute(query)
            rows = cur.fetchall()
            self.table.setRowCount(0)
            for r_idx, r_data in enumerate(rows):
                self.table.insertRow(r_idx)
                for c_idx, val in enumerate(r_data):
                    item = QTableWidgetItem(str(val))
                    if c_idx == 2: # Format Rupiah untuk kolom Total
                         item = QTableWidgetItem(f"Rp {int(val):,}")
                    self.table.setItem(r_idx, c_idx, item)
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Gagal memuat data:\n{str(e)}")

    def add_pembayaran(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            
            # AMBIL DATA DARI RESEP (Hanya pasien yang sudah punya resep yang muncul)
            # Query ini menghitung total: (Harga Obat * Jumlah) + 50000 (Jasa Dokter)
            query_resep = """
                SELECT r.rekam_medis_id, pa.nama, (o.harga_jual * r.jumlah) + 100000 as total_otomatis
                FROM resep r
                JOIN rekam_medis rm ON r.rekam_medis_id = rm.id
                JOIN pendaftaran pd ON rm.pendaftaran_id = pd.id
                JOIN pasien pa ON pd.pasien_id = pa.id
                JOIN obat o ON r.obat_id = o.id
                WHERE r.rekam_medis_id NOT IN (SELECT rekam_medis_id FROM pembayaran)
            """
            cur.execute(query_resep)
            data_tagihan = cur.fetchall()
            
            if not data_tagihan:
                QMessageBox.warning(self, "Info", "Semua resep sudah dibayar atau belum ada resep baru.")
                return

            list_pilihan = [f"{row[0]} - {row[1]} (Total: Rp {int(row[2]):,})" for row in data_tagihan]
            choice, ok1 = QInputDialog.getItem(self, "Pilih Tagihan", "Pasien Terdaftar Resep:", list_pilihan, 0, False)
            
            if ok1 and choice:
                id_rm = choice.split(" - ")[0]
                # Cari nilai total_otomatis dari hasil query berdasarkan id_rm yang dipilih
                total_bayar = next(row[2] for row in data_tagihan if str(row[0]) == id_rm)
                
                confirm = QMessageBox.question(self, "Konfirmasi Pembayaran", 
                                             f"Pasien: {choice.split(' - ')[1]}\nTotal Tagihan: Rp {int(total_bayar):,}\n\nLanjutkan Pembayaran?", 
                                             QMessageBox.Yes | QMessageBox.No)
                
                if confirm == QMessageBox.Yes:
                    status_list = ["lunas", "belum"]
                    status, ok2 = QInputDialog.getItem(self, "Status", "Status Pembayaran:", status_list, 0, False)
                    
                    if ok2:
                        tgl_hari_ini = date.today().strftime('%Y-%m-%d')
                        cur.execute("""
                            INSERT INTO pembayaran (rekam_medis_id, total_bayar, status_bayar, tgl_bayar)
                            VALUES (%s, %s, %s, %s)
                        """, (id_rm, total_bayar, status, tgl_hari_ini))
                        
                        conn.commit()
                        self.load_data()
                        QMessageBox.information(self, "Sukses", "Pembayaran Berhasil Dicatat!")
            conn.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Gagal input pembayaran: {str(e)}")

    def update_status(self):
        selected_row = self.table.currentRow()
        if selected_row < 0:
            QMessageBox.warning(self, "Peringatan", "Pilih data di tabel lebih dulu!")
            return
            
        id_bayar = self.table.item(selected_row, 0).text()
        status_list = ["lunas", "belum lunas"]
        baru, ok = QInputDialog.getItem(self, "Update Status", "Ubah Status Menjadi:", status_list, 0, False)
        
        if ok:
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("UPDATE pembayaran SET status_bayar = %s WHERE id = %s", (baru, id_bayar))
                conn.commit()
                conn.close()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))

    def delete_pembayaran(self):
        selected_row = self.table.currentRow()
        if selected_row < 0: return
        id_bayar = self.table.item(selected_row, 0).text()
        if QMessageBox.question(self, "Hapus", "Hapus data ini?", QMessageBox.Yes|QMessageBox.No) == QMessageBox.Yes:
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("DELETE FROM pembayaran WHERE id = %s", (id_bayar,))
                conn.commit()
                conn.close()
                self.load_data()
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))