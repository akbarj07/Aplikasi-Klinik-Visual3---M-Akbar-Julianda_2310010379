import mysql.connector
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QTableWidget, QTableWidgetItem, QPushButton, QHeaderView, QInputDialog, QMessageBox

class PasienPage(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        
        btn_layout = QHBoxLayout()
        self.btn_add = QPushButton("+ Tambah Pasien")
        self.btn_delete = QPushButton("🗑️ Hapus Pasien")
        self.btn_add.setStyleSheet("background: #3B82F6; color: white; padding: 10px; font-weight: bold; border-radius: 5px;")
        self.btn_delete.setStyleSheet("background: #EF4444; color: white; padding: 10px; font-weight: bold; border-radius: 5px;")
        
        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_delete)
        btn_layout.addStretch()
        layout.addLayout(btn_layout)

        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "Nama", "Alamat", "Telepon"])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        layout.addWidget(self.table)

        self.btn_add.clicked.connect(self.add_data)
        self.btn_delete.clicked.connect(self.delete_data)

    def load_data(self):
        try:
            conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
            cur = conn.cursor()
            cur.execute("SELECT id, nama, alamat, telp FROM pasien")
            rows = cur.fetchall()
            self.table.setRowCount(0)
            for r_idx, r_data in enumerate(rows):
                self.table.insertRow(r_idx)
                for c_idx, val in enumerate(r_data):
                    self.table.setItem(r_idx, c_idx, QTableWidgetItem(str(val)))
            conn.close()
        except mysql.connector.Error as e:
            QMessageBox.critical(self, "Database Error", f"Gagal memuat data pasien:\n{str(e)}")
            print(f"Database Error: {e}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{str(e)}")
            print(f"Error: {e}")

    def add_data(self):
        nama, ok1 = QInputDialog.getText(self, "Input", "Nama Pasien:")
        alamat, ok2 = QInputDialog.getText(self, "Input", "Alamat:")
        telp, ok3 = QInputDialog.getText(self, "Input", "No. Telp:")
        
        if ok1 and ok2 and ok3:
            if not nama.strip():
                QMessageBox.warning(self, "Peringatan", "Nama pasien tidak boleh kosong!")
                return
                
            try:
                conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                cur = conn.cursor()
                cur.execute("INSERT INTO pasien (nama, alamat, telp) VALUES (%s, %s, %s)", (nama, alamat, telp))
                conn.commit()
                conn.close()
                self.load_data()
                QMessageBox.information(self, "Sukses", "Data pasien berhasil ditambahkan!")
            except mysql.connector.Error as e:
                QMessageBox.critical(self, "Database Error", f"Gagal menambah data pasien:\n{str(e)}")
                print(f"Database Error: {e}")
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{str(e)}")
                print(f"Error: {e}")

    def delete_data(self):
        curr = self.table.currentRow()
        if curr >= 0:
            id_val = self.table.item(curr, 0).text()
            
            reply = QMessageBox.question(self, 'Konfirmasi', 
                                        f'Apakah Anda yakin ingin menghapus pasien ini?',
                                        QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            
            if reply == QMessageBox.Yes:
                try:
                    conn = mysql.connector.connect(host="localhost", user="root", password="", database="klinik")
                    cur = conn.cursor()
                    cur.execute("DELETE FROM pasien WHERE id = %s", (id_val,))
                    conn.commit()
                    conn.close()
                    self.load_data()
                    QMessageBox.information(self, "Sukses", "Data pasien berhasil dihapus!")
                except mysql.connector.Error as e:
                    QMessageBox.critical(self, "Database Error", f"Gagal menghapus data pasien:\n{str(e)}")
                    print(f"Database Error: {e}")
                except Exception as e:
                    QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{str(e)}")
                    print(f"Error: {e}")
        else:
            QMessageBox.warning(self, "Peringatan", "Pilih pasien yang akan dihapus!")