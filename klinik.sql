-- phpMyAdmin SQL Dump
-- version 5.2.3
-- https://www.phpmyadmin.net/
--
-- Host: localhost:3306
-- Generation Time: Jan 22, 2026 at 04:01 PM
-- Server version: 5.7.33
-- PHP Version: 8.2.29

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `klinik`
--

-- --------------------------------------------------------

--
-- Table structure for table `dokter`
--

CREATE TABLE `dokter` (
  `id` int(11) NOT NULL,
  `nama` varchar(100) NOT NULL,
  `spesialisasi` varchar(100) NOT NULL,
  `telp` varchar(20) DEFAULT NULL,
  `jadwal` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `dokter`
--

INSERT INTO `dokter` (`id`, `nama`, `spesialisasi`, `telp`, `jadwal`) VALUES
(1, 'Dr. Ahmad Santoso', 'Penyakit Dalam', '081234567891', 'Senin - Jumat, 08:00 - 12:00'),
(2, 'Dr. Budi Hartono', 'Kardiologi', '081234567892', 'Senin - Rabu, 13:00 - 17:00'),
(3, 'Dr. Citra Dewi', 'Dermatologi', '081234567893', 'Selasa - Kamis, 08:00 - 12:00'),
(4, 'Dr. Denny Setiawan', 'Neurologi', '081234567895', 'Rabu - Jumat, 13:00 - 17:00'),
(5, 'Dr. Eka Prasetya', 'Orthopedi', '081234567896', 'Senin - Sabtu, 08:00 - 12:00'),
(6, 'Dr. Akbar Julianda', 'Dermatologi', NULL, 'selasa - sabtu, 08:00 - 12:00');

-- --------------------------------------------------------

--
-- Table structure for table `obat`
--

CREATE TABLE `obat` (
  `id` int(11) NOT NULL,
  `nama_obat` varchar(100) NOT NULL,
  `jenis_obat` varchar(50) DEFAULT NULL,
  `harga_jual` decimal(15,2) NOT NULL,
  `stok` int(11) NOT NULL,
  `expired` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `obat`
--

INSERT INTO `obat` (`id`, `nama_obat`, `jenis_obat`, `harga_jual`, `stok`, `expired`) VALUES
(1, 'Paracetamol 500mg', 'Analgesik', 5000.00, 97, '2025-12-31'),
(2, 'Amoxicillin 500mg', 'Antibiotik', 15000.00, 49, '2024-06-30'),
(3, 'Cetirizine 10mg', 'Antihistamin', 10000.00, 80, '2024-08-31'),
(4, 'Salbutamol 2mg', 'Bronkodilator', 25000.00, 30, '2024-05-31'),
(5, 'Ibuprofen 400mg', 'Anti-inflamasi', 8000.00, 122, '2025-10-31'),
(6, 'Ambroxol 30mg', 'Mukolitik', 4500.00, 150, '2026-05-20'),
(7, 'CTM 4mg', 'Antihistamin', 2000.00, 200, '2026-12-10'),
(8, 'Asam Mefenamat 500mg', 'Analgesik', 8500.00, 100, '2027-01-15'),
(9, 'Ranitidine 150mg', 'Antasida', 6000.00, 80, '2026-08-05'),
(10, 'Antasida Doen', 'Antasida', 5000.00, 120, '2026-11-20'),
(11, 'Vitamin C 500mg', 'Suplemen', 3000.00, 300, '2027-03-10'),
(12, 'Vitamin B Complex', 'Suplemen', 4000.00, 250, '2027-04-12'),
(13, 'Amlodipine 5mg', 'Antihipertensi', 7500.00, 90, '2026-09-30'),
(14, 'Captopril 12.5mg', 'Antihipertensi', 7000.00, 85, '2026-07-25'),
(15, 'Metformin 500mg', 'Antidiabetes', 6500.00, 110, '2026-10-15'),
(16, 'Glibenclamide 5mg', 'Antidiabetes', 5500.00, 60, '2026-06-18'),
(17, 'Simvastatin 10mg', 'Antikolesterol', 12000.00, 75, '2026-12-01'),
(18, 'Omeprazole 20mg', 'Inhibitor Proton', 11000.00, 95, '2027-02-28'),
(19, 'Dexamethasone 0.5mg', 'Kortikosteroid', 3500.00, 130, '2026-05-15'),
(20, 'Oralit Sachet', 'Elektrolit', 1500.00, 400, '2028-01-01'),
(21, 'Zinc 20mg', 'Suplemen Anak', 9000.00, 70, '2026-08-17'),
(22, 'Neuralgin RX', 'Analgesik', 18000.00, 45, '2026-11-05'),
(23, 'Tremenza Tablet', 'Dekongestan', 21000.00, 50, '2026-04-20'),
(24, 'OBH Sirup 100ml', 'Obat Batuk', 16500.00, 40, '2026-03-15'),
(25, 'Betadine Salep 10g', 'Antiseptik', 22000.00, 35, '2027-05-10');

-- --------------------------------------------------------

--
-- Table structure for table `pasien`
--

CREATE TABLE `pasien` (
  `id` int(11) NOT NULL,
  `nama` varchar(100) NOT NULL,
  `alamat` text,
  `telp` varchar(20) DEFAULT NULL,
  `tgl_lahir` date DEFAULT NULL,
  `jenis_kelamin` enum('L','P') DEFAULT NULL,
  `alergi` text,
  `tgl_daftar` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `pasien`
--

INSERT INTO `pasien` (`id`, `nama`, `alamat`, `telp`, `tgl_lahir`, `jenis_kelamin`, `alergi`, `tgl_daftar`) VALUES
(1, 'Budi Wijaya', 'Jl. Merdeka No. 123, Jakarta', '081234567897', '1990-05-15', 'L', 'Tidak ada', '2024-01-10'),
(2, 'Siti Rahayu', 'Jl. Sudirman No. 45, Bandung', '081234567898', '1992-08-20', 'P', 'Debu, Bulu kucing', '2024-01-11'),
(3, 'Ahmad Fauzi', 'Jl. Thamrin No. 67, Surabaya', '081234567899', '1985-12-03', 'L', 'Kacang', '2024-01-12'),
(4, 'Maya Sari', 'Jl. Gatot Subroto No. 89, Medan', '081234567800', '1998-03-25', 'P', 'Udang, Obat tertentu', '2024-01-13'),
(5, 'Rizki Pratama', 'Jl. Asia Afrika No. 12, Bali', '081234567801', '1995-07-08', 'L', 'Tidak ada', '2024-01-14'),
(6, 'akbar julianda', 'jl.banjarmasin', '082333456528', NULL, NULL, NULL, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `pembayaran`
--

CREATE TABLE `pembayaran` (
  `id` int(11) NOT NULL,
  `rekam_medis_id` int(11) NOT NULL,
  `total_bayar` decimal(15,2) NOT NULL,
  `status_bayar` enum('belum','lunas') NOT NULL,
  `tgl_bayar` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `pembayaran`
--

INSERT INTO `pembayaran` (`id`, `rekam_medis_id`, `total_bayar`, `status_bayar`, `tgl_bayar`) VALUES
(2, 2, 175000.00, 'belum', NULL),
(3, 3, 200000.00, 'lunas', '2024-01-17'),
(4, 4, 120000.00, 'lunas', NULL),
(11, 8, 115000.00, 'lunas', '2026-01-22');

-- --------------------------------------------------------

--
-- Table structure for table `pendaftaran`
--

CREATE TABLE `pendaftaran` (
  `id` int(11) NOT NULL,
  `pasien_id` int(11) NOT NULL,
  `tgl_pendaftaran` date NOT NULL,
  `keluhan` text,
  `status` enum('menunggu','selesai') NOT NULL,
  `dokter_id` int(11) NOT NULL,
  `no_antrian` int(11) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `pendaftaran`
--

INSERT INTO `pendaftaran` (`id`, `pasien_id`, `tgl_pendaftaran`, `keluhan`, `status`, `dokter_id`, `no_antrian`) VALUES
(1, 1, '2024-01-15', 'Demam tinggi dan batuk sudah 3 hari', 'selesai', 1, 1),
(2, 2, '2024-01-15', 'Sakit kepala berdenyut dan pandangan kabur', 'menunggu', 2, 2),
(3, 3, '2024-01-16', 'Nyeri sendi lutut kanan saat berjalan', 'selesai', 5, 1),
(4, 4, '2024-01-16', 'Gatal-gatal dan ruam merah di kulit', 'menunggu', 3, 2),
(5, 5, '2024-01-17', 'Sesak napas dan nyeri dada', 'menunggu', 2, 1),
(7, 6, '2026-01-22', 'sakit perut', 'menunggu', 6, NULL);

-- --------------------------------------------------------

--
-- Table structure for table `rekam_medis`
--

CREATE TABLE `rekam_medis` (
  `id` int(11) NOT NULL,
  `pendaftaran_id` int(11) NOT NULL,
  `diagnosa` text,
  `catatan_medis` text,
  `tgl_periksa` date DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `rekam_medis`
--

INSERT INTO `rekam_medis` (`id`, `pendaftaran_id`, `diagnosa`, `catatan_medis`, `tgl_periksa`) VALUES
(1, 1, 'Influenza dengan demam tinggi', 'Pasien disarankan istirahat total, minum air putih yang banyak, dan kontrol suhu tubuh', '2024-01-15'),
(2, 3, 'Osteoarthritis lutut kanan', 'Dianjurkan fisioterapi dan menghindari aktivitas berat pada lutut', '2024-01-16'),
(3, 5, 'Asma bronkial akut', 'Pasien diberikan terapi nebulizer dan diajarkan teknik pernapasan', '2024-01-17'),
(4, 2, 'Migrain dengan aura', 'Pemeriksaan lanjutan diperlukan untuk mengevaluasi penyebab sakit kepala', '2024-01-18'),
(8, 7, 'maag', 'makan teratur', NULL);

-- --------------------------------------------------------

--
-- Table structure for table `resep`
--

CREATE TABLE `resep` (
  `id` int(11) NOT NULL,
  `rekam_medis_id` int(11) NOT NULL,
  `obat_id` int(11) NOT NULL,
  `jumlah` int(11) NOT NULL,
  `dosis` varchar(100) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `resep`
--

INSERT INTO `resep` (`id`, `rekam_medis_id`, `obat_id`, `jumlah`, `dosis`) VALUES
(3, 2, 5, 10, '3x1 sehari bila nyeri'),
(4, 3, 4, 1, 'Dipakai saat sesak napas'),
(5, 4, 3, 5, '1x1 sehari malam hari'),
(8, 8, 1, 3, '3x1 hari');

-- --------------------------------------------------------

--
-- Table structure for table `user`
--

CREATE TABLE `user` (
  `id` int(11) NOT NULL,
  `username` varchar(100) NOT NULL,
  `password` varchar(100) NOT NULL,
  `nama` varchar(150) NOT NULL,
  `role` enum('admin','dokter') NOT NULL,
  `telp` varchar(20) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Dumping data for table `user`
--

INSERT INTO `user` (`id`, `username`, `password`, `nama`, `role`, `telp`) VALUES
(1, 'admin1', 'password123', 'Admin Utama', 'admin', '081234567890'),
(2, 'dokter1', 'pass123', 'Dr. Ahmad Santoso', 'dokter', '081234567891'),
(3, 'dokter2', 'pass123', 'Dr. Budi Hartono', 'dokter', '081234567892'),
(4, 'dokter3', 'pass123', 'Dr. Citra Dewi', 'dokter', '081234567893'),
(5, 'admin2', 'password456', 'Admin Kedua', 'admin', '081234567894');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `dokter`
--
ALTER TABLE `dokter`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `obat`
--
ALTER TABLE `obat`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `pasien`
--
ALTER TABLE `pasien`
  ADD PRIMARY KEY (`id`);

--
-- Indexes for table `pembayaran`
--
ALTER TABLE `pembayaran`
  ADD PRIMARY KEY (`id`),
  ADD KEY `pembayaran_ibfk_1` (`rekam_medis_id`);

--
-- Indexes for table `pendaftaran`
--
ALTER TABLE `pendaftaran`
  ADD PRIMARY KEY (`id`),
  ADD KEY `pasien_id` (`pasien_id`),
  ADD KEY `dokter_id` (`dokter_id`);

--
-- Indexes for table `rekam_medis`
--
ALTER TABLE `rekam_medis`
  ADD PRIMARY KEY (`id`),
  ADD KEY `rekam_medis_ibfk_1` (`pendaftaran_id`);

--
-- Indexes for table `resep`
--
ALTER TABLE `resep`
  ADD PRIMARY KEY (`id`),
  ADD KEY `obat_id` (`obat_id`),
  ADD KEY `resep_ibfk_1` (`rekam_medis_id`);

--
-- Indexes for table `user`
--
ALTER TABLE `user`
  ADD PRIMARY KEY (`id`),
  ADD UNIQUE KEY `username` (`username`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `dokter`
--
ALTER TABLE `dokter`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `obat`
--
ALTER TABLE `obat`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=27;

--
-- AUTO_INCREMENT for table `pasien`
--
ALTER TABLE `pasien`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `pembayaran`
--
ALTER TABLE `pembayaran`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=12;

--
-- AUTO_INCREMENT for table `pendaftaran`
--
ALTER TABLE `pendaftaran`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=8;

--
-- AUTO_INCREMENT for table `rekam_medis`
--
ALTER TABLE `rekam_medis`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `resep`
--
ALTER TABLE `resep`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `user`
--
ALTER TABLE `user`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=6;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `pembayaran`
--
ALTER TABLE `pembayaran`
  ADD CONSTRAINT `pembayaran_ibfk_1` FOREIGN KEY (`rekam_medis_id`) REFERENCES `rekam_medis` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `pendaftaran`
--
ALTER TABLE `pendaftaran`
  ADD CONSTRAINT `pendaftaran_ibfk_1` FOREIGN KEY (`pasien_id`) REFERENCES `pasien` (`id`),
  ADD CONSTRAINT `pendaftaran_ibfk_2` FOREIGN KEY (`dokter_id`) REFERENCES `dokter` (`id`);

--
-- Constraints for table `rekam_medis`
--
ALTER TABLE `rekam_medis`
  ADD CONSTRAINT `rekam_medis_ibfk_1` FOREIGN KEY (`pendaftaran_id`) REFERENCES `pendaftaran` (`id`) ON DELETE CASCADE;

--
-- Constraints for table `resep`
--
ALTER TABLE `resep`
  ADD CONSTRAINT `resep_ibfk_1` FOREIGN KEY (`rekam_medis_id`) REFERENCES `rekam_medis` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `resep_ibfk_2` FOREIGN KEY (`obat_id`) REFERENCES `obat` (`id`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
