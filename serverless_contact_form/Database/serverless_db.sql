-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1:3306
-- Generation Time: Jan 28, 2026 at 01:23 PM
-- Server version: 9.1.0
-- PHP Version: 8.3.14

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `serverless_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `auth_group`
--

DROP TABLE IF EXISTS `auth_group`;
CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_group_permissions`
--

DROP TABLE IF EXISTS `auth_group_permissions`;
CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `group_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissions_group_id_b120cbf9` (`group_id`),
  KEY `auth_group_permissions_permission_id_84c5c92e` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_permission`
--

DROP TABLE IF EXISTS `auth_permission`;
CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  KEY `auth_permission_content_type_id_2f476e4b` (`content_type_id`)
) ENGINE=MyISAM AUTO_INCREMENT=33 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `auth_permission`
--

INSERT INTO `auth_permission` (`id`, `name`, `content_type_id`, `codename`) VALUES
(1, 'Can add permission', 1, 'add_permission'),
(2, 'Can change permission', 1, 'change_permission'),
(3, 'Can delete permission', 1, 'delete_permission'),
(4, 'Can view permission', 1, 'view_permission'),
(5, 'Can add group', 2, 'add_group'),
(6, 'Can change group', 2, 'change_group'),
(7, 'Can delete group', 2, 'delete_group'),
(8, 'Can view group', 2, 'view_group'),
(9, 'Can add user', 3, 'add_user'),
(10, 'Can change user', 3, 'change_user'),
(11, 'Can delete user', 3, 'delete_user'),
(12, 'Can view user', 3, 'view_user'),
(13, 'Can add content type', 4, 'add_contenttype'),
(14, 'Can change content type', 4, 'change_contenttype'),
(15, 'Can delete content type', 4, 'delete_contenttype'),
(16, 'Can view content type', 4, 'view_contenttype'),
(17, 'Can add contact message', 5, 'add_contactmessage'),
(18, 'Can change contact message', 5, 'change_contactmessage'),
(19, 'Can delete contact message', 5, 'delete_contactmessage'),
(20, 'Can view contact message', 5, 'view_contactmessage'),
(21, 'Can add task log', 6, 'add_tasklog'),
(22, 'Can change task log', 6, 'change_tasklog'),
(23, 'Can delete task log', 6, 'delete_tasklog'),
(24, 'Can view task log', 6, 'view_tasklog'),
(25, 'Can add log entry', 7, 'add_logentry'),
(26, 'Can change log entry', 7, 'change_logentry'),
(27, 'Can delete log entry', 7, 'delete_logentry'),
(28, 'Can view log entry', 7, 'view_logentry'),
(29, 'Can add session', 8, 'add_session'),
(30, 'Can change session', 8, 'change_session'),
(31, 'Can delete session', 8, 'delete_session'),
(32, 'Can view session', 8, 'view_session');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user`
--

DROP TABLE IF EXISTS `auth_user`;
CREATE TABLE IF NOT EXISTS `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT,
  `password` varchar(128) NOT NULL,
  `last_login` datetime(6) DEFAULT NULL,
  `is_superuser` tinyint(1) NOT NULL,
  `username` varchar(150) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `email` varchar(254) NOT NULL,
  `is_staff` tinyint(1) NOT NULL,
  `is_active` tinyint(1) NOT NULL,
  `date_joined` datetime(6) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `auth_user`
--

INSERT INTO `auth_user` (`id`, `password`, `last_login`, `is_superuser`, `username`, `first_name`, `last_name`, `email`, `is_staff`, `is_active`, `date_joined`) VALUES
(1, 'pbkdf2_sha256$600000$ilW9Ed35kr1wVRloSAEHbp$GLYYJ5MlrZo/dO9H2VdSk4fDMXdMBNymFKp81qzY2hQ=', '2026-01-28 12:53:02.388610', 0, 'manu', '', '', 'manu@gmail.com', 0, 1, '2026-01-28 12:53:02.151730');

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_groups`
--

DROP TABLE IF EXISTS `auth_user_groups`;
CREATE TABLE IF NOT EXISTS `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `group_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_user_id_6a12ed8b` (`user_id`),
  KEY `auth_user_groups_group_id_97559544` (`group_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `auth_user_user_permissions`
--

DROP TABLE IF EXISTS `auth_user_user_permissions`;
CREATE TABLE IF NOT EXISTS `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `user_id` int NOT NULL,
  `permission_id` int NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permissions_user_id_a95ead1b` (`user_id`),
  KEY `auth_user_user_permissions_permission_id_1fbb5f2c` (`permission_id`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

-- --------------------------------------------------------

--
-- Table structure for table `contact_app_contactmessage`
--

DROP TABLE IF EXISTS `contact_app_contactmessage`;
CREATE TABLE IF NOT EXISTS `contact_app_contactmessage` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `name` varchar(100) NOT NULL,
  `email` varchar(254) NOT NULL,
  `subject` varchar(200) NOT NULL,
  `message` longtext NOT NULL,
  `prediction_type` varchar(50) DEFAULT NULL,
  `status` varchar(20) NOT NULL,
  `created_at` datetime(6) NOT NULL,
  `processed_at` datetime(6) DEFAULT NULL,
  `input_data` json DEFAULT NULL,
  `response_data` json DEFAULT NULL,
  `email_sent` tinyint(1) NOT NULL,
  `email_sent_at` datetime(6) DEFAULT NULL,
  `email_subject` varchar(255) DEFAULT NULL,
  `email_body` longtext,
  `user_id` int NOT NULL,
  `email_content` longtext,
  PRIMARY KEY (`id`),
  KEY `contact_app_contactmessage_user_id_b09d2b57` (`user_id`)
) ENGINE=MyISAM AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `contact_app_contactmessage`
--

INSERT INTO `contact_app_contactmessage` (`id`, `name`, `email`, `subject`, `message`, `prediction_type`, `status`, `created_at`, `processed_at`, `input_data`, `response_data`, `email_sent`, `email_sent_at`, `email_subject`, `email_body`, `user_id`, `email_content`) VALUES
(2, 'manu', 'manu@gmail.com', 'Test Sales Prediction', 'Predict sales: $100000, $120000, $115000', 'sales', 'completed', '2026-01-28 12:56:24.124068', '2026-01-28 12:56:24.148735', '{\"dates\": [], \"numbers\": [100000.0, 120000.0, 115000.0], \"keywords\": [], \"products\": [], \"locations\": [], \"text_features\": {\"sentiment\": 0.0, \"char_count\": 40, \"word_count\": 5}}', '{\"results\": {\"confidence\": 90, \"growth_rate\": 15.0, \"current_sales\": 111666.67, \"recommendation\": \"Increase marketing budget\", \"predicted_sales\": 128416.67}, \"success\": true, \"timestamp\": \"2026-01-28T12:56:24.148735+00:00\", \"lambda_function\": \"predict-sales\", \"prediction_type\": \"sales\", \"input_parameters\": {\"dates\": [], \"numbers\": [100000.0, 120000.0, 115000.0], \"keywords\": [], \"products\": [], \"locations\": [], \"text_features\": {\"sentiment\": 0.0, \"char_count\": 40, \"word_count\": 5}}, \"prediction_type_display\": \"Sales Prediction\"}', 1, '2026-01-28 13:03:55.324789', 'Prediction Results - Test Sales Prediction', 'Dear manu,\n\nYour prediction request has been processed successfully!\n\nPREDICTION DETAILS:\n- Request ID: 2\n- Type: Sales Prediction\n- Submitted: 2026-01-28 12:56\n- Processed: 2026-01-28 12:56\n\nRESULTS:\n\n- Current Sales: $111,666.67\n- Predicted Sales: $128,416.67\n- Growth Rate: 15.0%\n- Confidence: 90.0%\n- Recommendation: Increase marketing budget\n\n\nVIEW FULL RESULTS:\nYou can view detailed results at: http://localhost:8000/results/2/\n\nBest regards,\nServerless Prediction Team', 1, 'Dear manu,\n\nYour prediction request has been processed successfully!\n\nPREDICTION DETAILS:\n- Request ID: 2\n- Type: Sales Prediction\n- Submitted: 2026-01-28 12:56\n- Processed: 2026-01-28 12:56\n\nRESULTS:\n\n- Current Sales: $111,666.67\n- Predicted Sales: $128,416.67\n- Growth Rate: 15.0%\n- Confidence: 90.0%\n- Recommendation: Increase marketing budget\n\n\nVIEW FULL RESULTS:\nYou can view detailed results at: http://localhost:8000/results/2/\n\nBest regards,\nServerless Prediction Team'),
(3, 'manu', 'manu@gmail.com', 'Test Sales Prediction', 'Predict sales: $100000, $120000, $115000', 'sales', 'completed', '2026-01-28 12:56:49.686499', '2026-01-28 12:56:49.714002', '{\"dates\": [], \"numbers\": [100000.0, 120000.0, 115000.0], \"keywords\": [], \"products\": [], \"locations\": [], \"text_features\": {\"sentiment\": 0.0, \"char_count\": 40, \"word_count\": 5}}', '{\"results\": {\"confidence\": 90, \"growth_rate\": 15.0, \"current_sales\": 111666.67, \"recommendation\": \"Increase marketing budget\", \"predicted_sales\": 128416.67}, \"success\": true, \"timestamp\": \"2026-01-28T12:56:49.714002+00:00\", \"lambda_function\": \"predict-sales\", \"prediction_type\": \"sales\", \"input_parameters\": {\"dates\": [], \"numbers\": [100000.0, 120000.0, 115000.0], \"keywords\": [], \"products\": [], \"locations\": [], \"text_features\": {\"sentiment\": 0.0, \"char_count\": 40, \"word_count\": 5}}, \"prediction_type_display\": \"Sales Prediction\"}', 1, '2026-01-28 13:16:03.523118', 'Prediction Results - Test Sales Prediction', 'Dear manu,\n\nYour prediction request has been processed successfully!\n\nPREDICTION DETAILS:\n- Request ID: 3\n- Type: Sales Prediction\n- Submitted: 2026-01-28 12:56\n- Processed: 2026-01-28 12:56\n\nRESULTS:\n\n- Current Sales: $111,666.67\n- Predicted Sales: $128,416.67\n- Growth Rate: 15.0%\n- Confidence: 90.0%\n- Recommendation: Increase marketing budget\n\n\nVIEW FULL RESULTS:\nYou can view detailed results at: http://localhost:8000/results/3/\n\nBest regards,\nServerless Prediction Team', 1, 'Dear manu,\n\nYour prediction request has been processed successfully!\n\nPREDICTION DETAILS:\n- Request ID: 3\n- Type: Sales Prediction\n- Submitted: 2026-01-28 12:56\n- Processed: 2026-01-28 12:56\n\nRESULTS:\n\n- Current Sales: $111,666.67\n- Predicted Sales: $128,416.67\n- Growth Rate: 15.0%\n- Confidence: 90.0%\n- Recommendation: Increase marketing budget\n\n\nVIEW FULL RESULTS:\nYou can view detailed results at: http://localhost:8000/results/3/\n\nBest regards,\nServerless Prediction Team');

-- --------------------------------------------------------

--
-- Table structure for table `contact_app_tasklog`
--

DROP TABLE IF EXISTS `contact_app_tasklog`;
CREATE TABLE IF NOT EXISTS `contact_app_tasklog` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `execution_time` datetime(6) NOT NULL,
  `duration_ms` int NOT NULL,
  `status` varchar(20) NOT NULL,
  `prediction_type` varchar(50) DEFAULT NULL,
  `lambda_function` varchar(100) NOT NULL,
  `log_data` json NOT NULL,
  `contact_message_id` bigint NOT NULL,
  `memory_used` varchar(20) NOT NULL,
  PRIMARY KEY (`id`),
  KEY `contact_app_tasklog_contact_message_id_57874f55` (`contact_message_id`)
) ENGINE=MyISAM AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `contact_app_tasklog`
--

INSERT INTO `contact_app_tasklog` (`id`, `execution_time`, `duration_ms`, `status`, `prediction_type`, `lambda_function`, `log_data`, `contact_message_id`, `memory_used`) VALUES
(1, '2026-01-28 12:56:49.715001', 25, 'completed', 'sales', 'predict-sales', '{\"response\": {\"results\": {\"confidence\": 90, \"growth_rate\": 15.0, \"current_sales\": 111666.67, \"recommendation\": \"Increase marketing budget\", \"predicted_sales\": 128416.67}, \"success\": true, \"timestamp\": \"2026-01-28T12:56:49.714002+00:00\", \"lambda_function\": \"predict-sales\", \"prediction_type\": \"sales\", \"input_parameters\": {\"dates\": [], \"numbers\": [100000.0, 120000.0, 115000.0], \"keywords\": [], \"products\": [], \"locations\": [], \"text_features\": {\"sentiment\": 0.0, \"char_count\": 40, \"word_count\": 5}}, \"prediction_type_display\": \"Sales Prediction\"}, \"memory_used_mb\": 128, \"invocation_type\": \"RequestResponse\", \"processing_time_ms\": 25, \"lambda_execution_id\": \"lambda-exec-1769605009.715001\", \"response_size_bytes\": 533, \"api_gateway_request_id\": \"api-req-3\"}', 3, '512MB');

-- --------------------------------------------------------

--
-- Table structure for table `django_admin_log`
--

DROP TABLE IF EXISTS `django_admin_log`;
CREATE TABLE IF NOT EXISTS `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext,
  `object_repr` varchar(200) NOT NULL,
  `action_flag` smallint UNSIGNED NOT NULL,
  `change_message` longtext NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6` (`user_id`)
) ;

-- --------------------------------------------------------

--
-- Table structure for table `django_content_type`
--

DROP TABLE IF EXISTS `django_content_type`;
CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=MyISAM AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `django_content_type`
--

INSERT INTO `django_content_type` (`id`, `app_label`, `model`) VALUES
(1, 'auth', 'permission'),
(2, 'auth', 'group'),
(3, 'auth', 'user'),
(4, 'contenttypes', 'contenttype'),
(5, 'contact_app', 'contactmessage'),
(6, 'contact_app', 'tasklog'),
(7, 'admin', 'logentry'),
(8, 'sessions', 'session');

-- --------------------------------------------------------

--
-- Table structure for table `django_migrations`
--

DROP TABLE IF EXISTS `django_migrations`;
CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=MyISAM AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;

--
-- Dumping data for table `django_migrations`
--

INSERT INTO `django_migrations` (`id`, `app`, `name`, `applied`) VALUES
(1, 'contenttypes', '0001_initial', '2026-01-28 12:52:06.187161'),
(2, 'auth', '0001_initial', '2026-01-28 12:52:06.620452'),
(3, 'contact_app', '0001_initial', '2026-01-28 12:52:06.739885'),
(4, 'admin', '0001_initial', '2026-01-28 12:52:28.579110'),
(5, 'admin', '0002_logentry_remove_auto_add', '2026-01-28 12:52:28.584733'),
(6, 'admin', '0003_logentry_add_action_flag_choices', '2026-01-28 12:52:28.584733'),
(7, 'contenttypes', '0002_remove_content_type_name', '2026-01-28 12:52:28.646759'),
(8, 'auth', '0002_alter_permission_name_max_length', '2026-01-28 12:52:28.675764'),
(9, 'auth', '0003_alter_user_email_max_length', '2026-01-28 12:52:28.703535'),
(10, 'auth', '0004_alter_user_username_opts', '2026-01-28 12:52:28.711565'),
(11, 'auth', '0005_alter_user_last_login_null', '2026-01-28 12:52:28.741909'),
(12, 'auth', '0006_require_contenttypes_0002', '2026-01-28 12:52:28.741909'),
(13, 'auth', '0007_alter_validators_add_error_messages', '2026-01-28 12:52:28.751341'),
(14, 'auth', '0008_alter_user_username_max_length', '2026-01-28 12:52:28.775725'),
(15, 'auth', '0009_alter_user_last_name_max_length', '2026-01-28 12:52:28.802204'),
(16, 'auth', '0010_alter_group_name_max_length', '2026-01-28 12:52:28.830814'),
(17, 'auth', '0011_update_proxy_permissions', '2026-01-28 12:52:28.840430'),
(18, 'auth', '0012_alter_user_first_name_max_length', '2026-01-28 12:52:28.868936'),
(19, 'sessions', '0001_initial', '2026-01-28 12:52:28.903558'),
(20, 'contact_app', '0002_tasklog_memory_used', '2026-01-28 12:56:37.960066'),
(21, 'contact_app', '0003_contactmessage_email_content', '2026-01-28 13:03:29.040130');

-- --------------------------------------------------------

--
-- Table structure for table `django_session`
--

DROP TABLE IF EXISTS `django_session`;
CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=MyISAM DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
