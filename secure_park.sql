-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Hôte : 127.0.0.1:3306
-- Généré le : jeu. 27 fév. 2025 à 22:02
-- Version du serveur : 8.2.0
-- Version de PHP : 8.3.0

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de données : `secure_park`
--

-- --------------------------------------------------------

--
-- Structure de la table `notifications`
--

DROP TABLE IF EXISTS `notifications`;
CREATE TABLE IF NOT EXISTS `notifications` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `message` text COLLATE utf8mb4_general_ci NOT NULL,
  `type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `is_read` tinyint(1) NOT NULL DEFAULT '0',
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `parkings`
--

DROP TABLE IF EXISTS `parkings`;
CREATE TABLE IF NOT EXISTS `parkings` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `address` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `total_spaces` int NOT NULL,
  `available_spaces` int NOT NULL,
  `price_per_hour` decimal(10,2) NOT NULL,
  `latitude` decimal(10,8) DEFAULT NULL,
  `longitude` decimal(11,8) DEFAULT NULL,
  `manager_id` int DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `manager_id` (`manager_id`)
) ENGINE=MyISAM AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `parkings`
--

INSERT INTO `parkings` (`id`, `name`, `address`, `total_spaces`, `available_spaces`, `price_per_hour`, `latitude`, `longitude`, `manager_id`) VALUES
(1, 'Parking Central', 'Avenue de la Liberté, Yaoundé', 50, 50, 500.00, 3.86670000, 11.51670000, 1),
(2, 'Parking du Marché', 'Rue du Commerce, Douala', 30, 29, 300.00, 4.05110000, 9.76790000, 1),
(3, 'Parking de l\'Université', 'Campus Universitaire, Yaoundé', 100, 100, 200.00, 3.85600000, 11.50130000, 1);

-- --------------------------------------------------------

--
-- Structure de la table `parking_spaces`
--

DROP TABLE IF EXISTS `parking_spaces`;
CREATE TABLE IF NOT EXISTS `parking_spaces` (
  `id` int NOT NULL AUTO_INCREMENT,
  `parking_id` int NOT NULL,
  `space_number` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `is_occupied` tinyint(1) NOT NULL DEFAULT '0',
  `vehicle_type` varchar(30) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `parking_id` (`parking_id`)
) ENGINE=MyISAM AUTO_INCREMENT=181 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `parking_spaces`
--

INSERT INTO `parking_spaces` (`id`, `parking_id`, `space_number`, `is_occupied`, `vehicle_type`) VALUES
(1, 1, 'P1-001', 0, 'Standard'),
(2, 1, 'P1-002', 0, 'Standard'),
(3, 1, 'P1-003', 0, 'Standard'),
(4, 1, 'P1-004', 0, 'Standard'),
(5, 1, 'P1-005', 0, 'Camion'),
(6, 1, 'P1-006', 0, 'Standard'),
(7, 1, 'P1-007', 0, 'Standard'),
(8, 1, 'P1-008', 0, 'Standard'),
(9, 1, 'P1-009', 0, 'Standard'),
(10, 1, 'P1-010', 0, 'Handicapé'),
(11, 1, 'P1-011', 0, 'Standard'),
(12, 1, 'P1-012', 0, 'Standard'),
(13, 1, 'P1-013', 0, 'Standard'),
(14, 1, 'P1-014', 0, 'Standard'),
(15, 1, 'P1-015', 0, 'Camion'),
(16, 1, 'P1-016', 0, 'Standard'),
(17, 1, 'P1-017', 0, 'Standard'),
(18, 1, 'P1-018', 0, 'Standard'),
(19, 1, 'P1-019', 0, 'Standard'),
(20, 1, 'P1-020', 0, 'Handicapé'),
(21, 1, 'P1-021', 0, 'Standard'),
(22, 1, 'P1-022', 0, 'Standard'),
(23, 1, 'P1-023', 0, 'Standard'),
(24, 1, 'P1-024', 0, 'Standard'),
(25, 1, 'P1-025', 0, 'Camion'),
(26, 1, 'P1-026', 0, 'Standard'),
(27, 1, 'P1-027', 0, 'Standard'),
(28, 1, 'P1-028', 0, 'Standard'),
(29, 1, 'P1-029', 0, 'Standard'),
(30, 1, 'P1-030', 0, 'Handicapé'),
(31, 1, 'P1-031', 0, 'Standard'),
(32, 1, 'P1-032', 0, 'Standard'),
(33, 1, 'P1-033', 0, 'Standard'),
(34, 1, 'P1-034', 0, 'Standard'),
(35, 1, 'P1-035', 0, 'Camion'),
(36, 1, 'P1-036', 0, 'Standard'),
(37, 1, 'P1-037', 0, 'Standard'),
(38, 1, 'P1-038', 0, 'Standard'),
(39, 1, 'P1-039', 0, 'Standard'),
(40, 1, 'P1-040', 0, 'Handicapé'),
(41, 1, 'P1-041', 0, 'Standard'),
(42, 1, 'P1-042', 0, 'Standard'),
(43, 1, 'P1-043', 0, 'Standard'),
(44, 1, 'P1-044', 0, 'Standard'),
(45, 1, 'P1-045', 0, 'Camion'),
(46, 1, 'P1-046', 0, 'Standard'),
(47, 1, 'P1-047', 0, 'Standard'),
(48, 1, 'P1-048', 0, 'Standard'),
(49, 1, 'P1-049', 0, 'Standard'),
(50, 1, 'P1-050', 0, 'Handicapé'),
(51, 2, 'P2-001', 0, 'Standard'),
(52, 2, 'P2-002', 0, 'Standard'),
(53, 2, 'P2-003', 0, 'Standard'),
(54, 2, 'P2-004', 0, 'Standard'),
(55, 2, 'P2-005', 0, 'Camion'),
(56, 2, 'P2-006', 0, 'Standard'),
(57, 2, 'P2-007', 0, 'Standard'),
(58, 2, 'P2-008', 0, 'Standard'),
(59, 2, 'P2-009', 0, 'Standard'),
(60, 2, 'P2-010', 0, 'Handicapé'),
(61, 2, 'P2-011', 0, 'Standard'),
(62, 2, 'P2-012', 0, 'Standard'),
(63, 2, 'P2-013', 0, 'Standard'),
(64, 2, 'P2-014', 0, 'Standard'),
(65, 2, 'P2-015', 0, 'Camion'),
(66, 2, 'P2-016', 0, 'Standard'),
(67, 2, 'P2-017', 0, 'Standard'),
(68, 2, 'P2-018', 0, 'Standard'),
(69, 2, 'P2-019', 0, 'Standard'),
(70, 2, 'P2-020', 0, 'Handicapé'),
(71, 2, 'P2-021', 0, 'Standard'),
(72, 2, 'P2-022', 0, 'Standard'),
(73, 2, 'P2-023', 0, 'Standard'),
(74, 2, 'P2-024', 0, 'Standard'),
(75, 2, 'P2-025', 0, 'Camion'),
(76, 2, 'P2-026', 0, 'Standard'),
(77, 2, 'P2-027', 0, 'Standard'),
(78, 2, 'P2-028', 0, 'Standard'),
(79, 2, 'P2-029', 0, 'Standard'),
(80, 2, 'P2-030', 0, 'Handicapé'),
(81, 3, 'P3-001', 0, 'Standard'),
(82, 3, 'P3-002', 0, 'Standard'),
(83, 3, 'P3-003', 0, 'Standard'),
(84, 3, 'P3-004', 0, 'Standard'),
(85, 3, 'P3-005', 0, 'Camion'),
(86, 3, 'P3-006', 0, 'Standard'),
(87, 3, 'P3-007', 0, 'Standard'),
(88, 3, 'P3-008', 0, 'Standard'),
(89, 3, 'P3-009', 0, 'Standard'),
(90, 3, 'P3-010', 0, 'Handicapé'),
(91, 3, 'P3-011', 0, 'Standard'),
(92, 3, 'P3-012', 0, 'Standard'),
(93, 3, 'P3-013', 0, 'Standard'),
(94, 3, 'P3-014', 0, 'Standard'),
(95, 3, 'P3-015', 0, 'Camion'),
(96, 3, 'P3-016', 0, 'Standard'),
(97, 3, 'P3-017', 0, 'Standard'),
(98, 3, 'P3-018', 0, 'Standard'),
(99, 3, 'P3-019', 0, 'Standard'),
(100, 3, 'P3-020', 0, 'Handicapé'),
(101, 3, 'P3-021', 0, 'Standard'),
(102, 3, 'P3-022', 0, 'Standard'),
(103, 3, 'P3-023', 0, 'Standard'),
(104, 3, 'P3-024', 0, 'Standard'),
(105, 3, 'P3-025', 0, 'Camion'),
(106, 3, 'P3-026', 0, 'Standard'),
(107, 3, 'P3-027', 0, 'Standard'),
(108, 3, 'P3-028', 0, 'Standard'),
(109, 3, 'P3-029', 0, 'Standard'),
(110, 3, 'P3-030', 0, 'Handicapé'),
(111, 3, 'P3-031', 0, 'Standard'),
(112, 3, 'P3-032', 0, 'Standard'),
(113, 3, 'P3-033', 0, 'Standard'),
(114, 3, 'P3-034', 0, 'Standard'),
(115, 3, 'P3-035', 0, 'Camion'),
(116, 3, 'P3-036', 0, 'Standard'),
(117, 3, 'P3-037', 0, 'Standard'),
(118, 3, 'P3-038', 0, 'Standard'),
(119, 3, 'P3-039', 0, 'Standard'),
(120, 3, 'P3-040', 0, 'Handicapé'),
(121, 3, 'P3-041', 0, 'Standard'),
(122, 3, 'P3-042', 0, 'Standard'),
(123, 3, 'P3-043', 0, 'Standard'),
(124, 3, 'P3-044', 0, 'Standard'),
(125, 3, 'P3-045', 0, 'Camion'),
(126, 3, 'P3-046', 0, 'Standard'),
(127, 3, 'P3-047', 0, 'Standard'),
(128, 3, 'P3-048', 0, 'Standard'),
(129, 3, 'P3-049', 0, 'Standard'),
(130, 3, 'P3-050', 0, 'Handicapé'),
(131, 3, 'P3-051', 0, 'Standard'),
(132, 3, 'P3-052', 0, 'Standard'),
(133, 3, 'P3-053', 0, 'Standard'),
(134, 3, 'P3-054', 0, 'Standard'),
(135, 3, 'P3-055', 0, 'Camion'),
(136, 3, 'P3-056', 0, 'Standard'),
(137, 3, 'P3-057', 0, 'Standard'),
(138, 3, 'P3-058', 0, 'Standard'),
(139, 3, 'P3-059', 0, 'Standard'),
(140, 3, 'P3-060', 0, 'Handicapé'),
(141, 3, 'P3-061', 0, 'Standard'),
(142, 3, 'P3-062', 0, 'Standard'),
(143, 3, 'P3-063', 0, 'Standard'),
(144, 3, 'P3-064', 0, 'Standard'),
(145, 3, 'P3-065', 0, 'Camion'),
(146, 3, 'P3-066', 0, 'Standard'),
(147, 3, 'P3-067', 0, 'Standard'),
(148, 3, 'P3-068', 0, 'Standard'),
(149, 3, 'P3-069', 0, 'Standard'),
(150, 3, 'P3-070', 0, 'Handicapé'),
(151, 3, 'P3-071', 0, 'Standard'),
(152, 3, 'P3-072', 0, 'Standard'),
(153, 3, 'P3-073', 0, 'Standard'),
(154, 3, 'P3-074', 0, 'Standard'),
(155, 3, 'P3-075', 0, 'Camion'),
(156, 3, 'P3-076', 0, 'Standard'),
(157, 3, 'P3-077', 0, 'Standard'),
(158, 3, 'P3-078', 0, 'Standard'),
(159, 3, 'P3-079', 0, 'Standard'),
(160, 3, 'P3-080', 0, 'Handicapé'),
(161, 3, 'P3-081', 0, 'Standard'),
(162, 3, 'P3-082', 0, 'Standard'),
(163, 3, 'P3-083', 0, 'Standard'),
(164, 3, 'P3-084', 0, 'Standard'),
(165, 3, 'P3-085', 0, 'Camion'),
(166, 3, 'P3-086', 0, 'Standard'),
(167, 3, 'P3-087', 0, 'Standard'),
(168, 3, 'P3-088', 0, 'Standard'),
(169, 3, 'P3-089', 0, 'Standard'),
(170, 3, 'P3-090', 0, 'Handicapé'),
(171, 3, 'P3-091', 0, 'Standard'),
(172, 3, 'P3-092', 0, 'Standard'),
(173, 3, 'P3-093', 0, 'Standard'),
(174, 3, 'P3-094', 0, 'Standard'),
(175, 3, 'P3-095', 0, 'Camion'),
(176, 3, 'P3-096', 0, 'Standard'),
(177, 3, 'P3-097', 0, 'Standard'),
(178, 3, 'P3-098', 0, 'Standard'),
(179, 3, 'P3-099', 0, 'Standard'),
(180, 3, 'P3-100', 0, 'Handicapé');

-- --------------------------------------------------------

--
-- Structure de la table `payments`
--

DROP TABLE IF EXISTS `payments`;
CREATE TABLE IF NOT EXISTS `payments` (
  `id` int NOT NULL AUTO_INCREMENT,
  `reservation_id` int NOT NULL,
  `amount` decimal(10,2) NOT NULL,
  `payment_method` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `payment_date` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `status` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `reservation_id` (`reservation_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Structure de la table `reservations`
--

DROP TABLE IF EXISTS `reservations`;
CREATE TABLE IF NOT EXISTS `reservations` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `parking_id` int NOT NULL,
  `space_id` int NOT NULL,
  `vehicle_id` int NOT NULL,
  `start_time` timestamp NOT NULL,
  `end_time` timestamp NULL DEFAULT NULL,
  `status` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `payment_status` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  `duration_hours` int DEFAULT NULL,
  `total_cost` decimal(10,2) DEFAULT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`),
  KEY `parking_id` (`parking_id`),
  KEY `space_id` (`space_id`),
  KEY `vehicle_id` (`vehicle_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `reservations`
--

INSERT INTO `reservations` (`id`, `user_id`, `parking_id`, `space_id`, `vehicle_id`, `start_time`, `end_time`, `status`, `payment_status`, `created_at`, `duration_hours`, `total_cost`) VALUES
(1, 1, 1, 0, 0, '0000-00-00 00:00:00', NULL, 'active', '', '2025-02-27 19:59:02', 2, 10.00),
(2, 1, 1, 0, 0, '0000-00-00 00:00:00', NULL, 'active', '', '2025-02-27 21:45:47', 1, 500.00),
(3, 1, 2, 0, 0, '0000-00-00 00:00:00', NULL, 'active', '', '2025-02-27 21:58:12', 1, 300.00);

-- --------------------------------------------------------

--
-- Structure de la table `users`
--

DROP TABLE IF EXISTS `users`;
CREATE TABLE IF NOT EXISTS `users` (
  `id` int NOT NULL AUTO_INCREMENT,
  `username` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `email` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `password` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `user_type` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `phone` varchar(20) COLLATE utf8mb4_general_ci DEFAULT NULL,
  `created_at` timestamp NULL DEFAULT CURRENT_TIMESTAMP,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`),
  UNIQUE KEY `email` (`email`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `users`
--

INSERT INTO `users` (`id`, `username`, `email`, `password`, `user_type`, `phone`, `created_at`) VALUES
(1, 'admin', 'admin@securepark.com', '240be518fabd2724ddb6f04eeb1da5967448d7e831c08c8fa822809f74c720a9', 'admin', '+237698930951', '2025-02-27 14:13:15'),
(3, 'test man', 'testman@gmail.com', 'ecd71870d1963316a97e3ac3408c9835ad8cf0f3c1bc703527c30265534f75ae', 'client', '123456789', '2025-02-27 18:52:19');

-- --------------------------------------------------------

--
-- Structure de la table `vehicles`
--

DROP TABLE IF EXISTS `vehicles`;
CREATE TABLE IF NOT EXISTS `vehicles` (
  `id` int NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `plate_number` varchar(20) COLLATE utf8mb4_general_ci NOT NULL,
  `brand` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `model` varchar(50) COLLATE utf8mb4_general_ci NOT NULL,
  `color` varchar(30) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  KEY `user_id` (`user_id`)
) ENGINE=MyISAM AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Déchargement des données de la table `vehicles`
--

INSERT INTO `vehicles` (`id`, `user_id`, `plate_number`, `brand`, `model`, `color`) VALUES
(1, 1, 'CE098IO', 'TOYOTA', 'COROLLA', 'BLEU'),
(2, 1, 'CE082PK', 'MERCEDES', 'BENZ', 'GRIS');
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
