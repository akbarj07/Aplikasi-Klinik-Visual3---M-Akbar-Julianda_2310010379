import sys
import traceback
import mysql.connector
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel, QPushButton, QStackedWidget, QMessageBox
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

# Import halaman dengan try-except
try:
    from dashboard import DashboardPage
    from pendaftaran import PendaftaranPage
    from pasien import PasienPage
    from dokter import DokterPage
    from obat import ObatPage
    from bayar import BayarPage
    from rekam_medis import RekamMedisPage
    from resep import ResepPage  # <--- Tambahan modul resep
except Exception as e:
    print(f"Error mengimpor modul: {e}")
    traceback.print_exc()
    QMessageBox.critical(None, "Import Error", f"Gagal mengimpor modul:\n{e}")
    sys.exit(1)

class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()
        
        # Setup UI
        self.setWindowTitle("Tugas Aplikasi klinik - visual 3 - Muhammad Akbar Julianda - 2310010379")
        self.resize(1200, 800)
        
        # Widget utama
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        layout = QHBoxLayout(main_widget)
        
        # Sidebar
        sidebar = QFrame()
        sidebar.setFixedWidth(260)
        sidebar.setStyleSheet("background-color: #1E293B;")
        sidebar_layout = QVBoxLayout(sidebar)
        
        title = QLabel("🏥 KLINIK AKBAR")
        title.setStyleSheet("color: white; font-size: 18px; font-weight: bold; padding: 20px;")
        sidebar_layout.addWidget(title)
        
        # Tombol navigasi
        self.btn_dashboard = QPushButton("📊 Dashboard")
        self.btn_pasien = QPushButton("👥 Pasien")
        self.btn_dokter = QPushButton("👨‍⚕️ Dokter")
        self.btn_obat = QPushButton("💊 Obat")
        self.btn_pendaftaran = QPushButton("📝 Pendaftaran")
        self.btn_rekam_medis = QPushButton("📋 Rekam Medis")
        self.btn_resep = QPushButton("💊 Resep Obat") # <--- Tombol baru
        self.btn_bayar = QPushButton("💳 Bayar")
        
        # Daftar tombol navigasi untuk styling dan penempatan di sidebar
        navigation_buttons = [
            self.btn_dashboard, self.btn_pasien, self.btn_dokter, 
            self.btn_obat, self.btn_pendaftaran, self.btn_rekam_medis, 
            self.btn_resep, self.btn_bayar # <--- Pastikan resep masuk di sini
        ]
        
        for btn in navigation_buttons:
            btn.setStyleSheet("""
                QPushButton { 
                    color: #CBD5E1; 
                    text-align: left; 
                    padding: 15px; 
                    border: none; 
                    font-size: 14px; 
                    font-weight: 500; 
                    background: transparent;
                }
                QPushButton:hover { 
                    background-color: #334155; 
                    color: white; 
                }
            """)
            sidebar_layout.addWidget(btn)
        
        sidebar_layout.addStretch()
        layout.addWidget(sidebar)
        
        # Area konten
        content_area = QVBoxLayout()
        
        # Stack untuk halaman
        self.stack = QStackedWidget()
        content_area.addWidget(self.stack)
        
        layout.addLayout(content_area, 1)
        
        # Buat halaman-halaman (Registrasi)
        self.pages = {}
        self.create_page("Dashboard", DashboardPage)
        self.create_page("Pasien", PasienPage)
        self.create_page("Dokter", DokterPage)
        self.create_page("Obat", ObatPage)
        self.create_page("Pendaftaran", PendaftaranPage)
        self.create_page("Rekam Medis", RekamMedisPage)
        self.create_page("Resep", ResepPage) # <--- Registrasi halaman resep
        self.create_page("Bayar", BayarPage)
        
        # Koneksi tombol ke fungsi pindah halaman
        self.btn_dashboard.clicked.connect(lambda: self.show_page("Dashboard"))
        self.btn_pasien.clicked.connect(lambda: self.show_page("Pasien"))
        self.btn_dokter.clicked.connect(lambda: self.show_page("Dokter"))
        self.btn_obat.clicked.connect(lambda: self.show_page("Obat"))
        self.btn_pendaftaran.clicked.connect(lambda: self.show_page("Pendaftaran"))
        self.btn_rekam_medis.clicked.connect(lambda: self.show_page("Rekam Medis"))
        self.btn_resep.clicked.connect(lambda: self.show_page("Resep")) # <--- Koneksi tombol resep
        self.btn_bayar.clicked.connect(lambda: self.show_page("Bayar"))
        
        # Tampilkan halaman pertama
        self.show_page("Dashboard")
        
    def create_page(self, name, page_class):
        try:
            page = page_class()
            self.pages[name] = page
            self.stack.addWidget(page)
        except Exception as e:
            # Fallback widget jika halaman gagal dimuat
            widget = QLabel(f"Halaman {name} tidak tersedia\nError: {str(e)}")
            widget.setAlignment(Qt.AlignCenter)
            widget.setStyleSheet("font-size: 20px; color: red;")
            self.pages[name] = widget
            self.stack.addWidget(widget)
    
    def show_page(self, name):
        try:
            if name in self.pages:
                self.stack.setCurrentWidget(self.pages[name])
                
                # Coba load data jika ada fungsi load_data di halaman tersebut
                page = self.pages[name]
                if hasattr(page, 'load_data'):
                    try:
                        page.load_data()
                    except Exception as e:
                        QMessageBox.warning(self, "Load Data Error", 
                                          f"Gagal memuat data {name}:\n{str(e)}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Terjadi kesalahan:\n{str(e)}")

if __name__ == "__main__":
    def exception_hook(exctype, value, traceback_obj):
        error_msg = ''.join(traceback.format_exception(exctype, value, traceback_obj))
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Critical)
        msg.setText("Application Crashed!")
        msg.setInformativeText(str(value))
        msg.setWindowTitle("Fatal Error")
        msg.setDetailedText(error_msg)
        msg.exec_()
        sys.exit(1)
    
    sys.excepthook = exception_hook
    
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    
    window = MainApp()
    window.show()
    
    sys.exit(app.exec_())