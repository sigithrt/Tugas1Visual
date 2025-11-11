-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Nov 09, 2025 at 05:12 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `dbvisual3_2310010556`
--

-- --------------------------------------------------------

--
-- Table structure for table `customer`
--

CREATE TABLE `customer` (
  `uid_customer` int(11) NOT NULL,
  `nama_lengkap` varchar(100) DEFAULT NULL,
  `telepon` varchar(20) DEFAULT NULL,
  `alamat` text DEFAULT NULL,
  `berat_badan` varchar(10) DEFAULT NULL,
  `tinggi_badan` varchar(10) DEFAULT NULL,
  `jenis_kelamin` enum('Laki-laki','Perempuan') DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `customer`
--

INSERT INTO `customer` (`uid_customer`, `nama_lengkap`, `telepon`, `alamat`, `berat_badan`, `tinggi_badan`, `jenis_kelamin`, `password`) VALUES
(1, 'Andi Wijaya', '085612345678', 'Jl. Sudirman No. 25', '60', '170', 'Laki-laki', 'pass123'),
(2, 'Dewi Lestari', '087812345678', 'Jl. Diponegoro No. 12', '55', '160', 'Perempuan', 'pass456');

-- --------------------------------------------------------

--
-- Table structure for table `driver`
--

CREATE TABLE `driver` (
  `uid_driver` int(11) NOT NULL,
  `nama_lengkap` varchar(100) DEFAULT NULL,
  `telepon` varchar(20) DEFAULT NULL,
  `alamat` text DEFAULT NULL,
  `no_kendaraan` varchar(50) DEFAULT NULL,
  `jenis_kendaraan` varchar(50) DEFAULT NULL,
  `jenis_kelamin` enum('Laki-laki','Perempuan') DEFAULT NULL,
  `password` varchar(255) DEFAULT NULL,
  `plat_kendaraan` varchar(20) DEFAULT NULL,
  `kategori_layanan` varchar(50) DEFAULT NULL,
  `status` enum('aktif','nonaktif') DEFAULT 'aktif',
  `login_status` enum('online','offline') DEFAULT 'offline'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `driver`
--

INSERT INTO `driver` (`uid_driver`, `nama_lengkap`, `telepon`, `alamat`, `no_kendaraan`, `jenis_kendaraan`, `jenis_kelamin`, `password`, `plat_kendaraan`, `kategori_layanan`, `status`, `login_status`) VALUES
(1, 'Budi Santoso', '08123456789', 'Jl. Merdeka No. 10', 'AB1234CD', 'Motor', 'Laki-laki', '12345', 'AB1234CD', 'GoRide', 'aktif', 'online'),
(2, 'Siti Aminah', '08234567890', 'Jl. Melati No. 5', 'AD5678EF', 'Mobil', 'Perempuan', '12345', 'AD5678EF', 'GoCar', 'aktif', 'offline');

-- --------------------------------------------------------

--
-- Table structure for table `driverlocation`
--

CREATE TABLE `driverlocation` (
  `uid` int(11) NOT NULL,
  `uid_driver` int(11) DEFAULT NULL,
  `latitude` double DEFAULT NULL,
  `longitude` double DEFAULT NULL,
  `status_keaktifan` enum('aktif','tidak aktif') DEFAULT 'aktif',
  `mencari_order` enum('ya','tidak') DEFAULT 'tidak'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `historyorderan`
--

CREATE TABLE `historyorderan` (
  `uid` int(11) NOT NULL,
  `uid_customer` int(11) DEFAULT NULL,
  `uid_driver` int(11) DEFAULT NULL,
  `lokasi_jemput` varchar(255) DEFAULT NULL,
  `lokasi_antar` varchar(255) DEFAULT NULL,
  `jarak` float DEFAULT NULL,
  `biaya` decimal(10,2) DEFAULT NULL,
  `status` enum('selesai','dibatalkan') DEFAULT NULL,
  `tanggal_order` datetime DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Table structure for table `processpickup`
--

CREATE TABLE `processpickup` (
  `uid` int(11) NOT NULL,
  `uid_customer` int(11) DEFAULT NULL,
  `uid_driver` int(11) DEFAULT NULL,
  `lokasi_penjemputan` varchar(255) DEFAULT NULL,
  `lokasi_tujuan` varchar(255) DEFAULT NULL,
  `jarak` float DEFAULT NULL,
  `biaya` decimal(10,2) DEFAULT NULL,
  `status` enum('menunggu','dijemput','selesai','dibatalkan') DEFAULT 'menunggu',
  `waktu_order` timestamp NOT NULL DEFAULT current_timestamp()
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Indexes for dumped tables
--

--
-- Indexes for table `customer`
--
ALTER TABLE `customer`
  ADD PRIMARY KEY (`uid_customer`);

--
-- Indexes for table `driver`
--
ALTER TABLE `driver`
  ADD PRIMARY KEY (`uid_driver`);

--
-- Indexes for table `driverlocation`
--
ALTER TABLE `driverlocation`
  ADD PRIMARY KEY (`uid`),
  ADD KEY `uid_driver` (`uid_driver`);

--
-- Indexes for table `historyorderan`
--
ALTER TABLE `historyorderan`
  ADD PRIMARY KEY (`uid`),
  ADD KEY `uid_customer` (`uid_customer`),
  ADD KEY `uid_driver` (`uid_driver`);

--
-- Indexes for table `processpickup`
--
ALTER TABLE `processpickup`
  ADD PRIMARY KEY (`uid`),
  ADD KEY `uid_customer` (`uid_customer`),
  ADD KEY `uid_driver` (`uid_driver`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `customer`
--
ALTER TABLE `customer`
  MODIFY `uid_customer` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `driver`
--
ALTER TABLE `driver`
  MODIFY `uid_driver` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT for table `driverlocation`
--
ALTER TABLE `driverlocation`
  MODIFY `uid` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `historyorderan`
--
ALTER TABLE `historyorderan`
  MODIFY `uid` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT for table `processpickup`
--
ALTER TABLE `processpickup`
  MODIFY `uid` int(11) NOT NULL AUTO_INCREMENT;

--
-- Constraints for dumped tables
--

--
-- Constraints for table `driverlocation`
--
ALTER TABLE `driverlocation`
  ADD CONSTRAINT `driverlocation_ibfk_1` FOREIGN KEY (`uid_driver`) REFERENCES `driver` (`uid_driver`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `historyorderan`
--
ALTER TABLE `historyorderan`
  ADD CONSTRAINT `historyorderan_ibfk_1` FOREIGN KEY (`uid_customer`) REFERENCES `customer` (`uid_customer`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `historyorderan_ibfk_2` FOREIGN KEY (`uid_driver`) REFERENCES `driver` (`uid_driver`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Constraints for table `processpickup`
--
ALTER TABLE `processpickup`
  ADD CONSTRAINT `processpickup_ibfk_1` FOREIGN KEY (`uid_customer`) REFERENCES `customer` (`uid_customer`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `processpickup_ibfk_2` FOREIGN KEY (`uid_driver`) REFERENCES `driver` (`uid_driver`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
