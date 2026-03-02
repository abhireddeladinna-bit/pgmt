-- PGMT MySQL Setup
-- Run this file with: mysql -u root -p < setup_mysql.sql

-- Create database
CREATE DATABASE IF NOT EXISTS pgmt_db;
USE pgmt_db;

-- Create tables
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255),
    phone VARCHAR(10) UNIQUE NOT NULL,
    aadhar VARCHAR(12) UNIQUE NOT NULL,
    is_admin BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_phone (phone),
    INDEX idx_aadhar (aadhar)
);

CREATE TABLE IF NOT EXISTS meals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    meal_type VARCHAR(50),
    date DATE,
    is_eating BOOLEAN,
    veg_non_veg VARCHAR(50),
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_date (user_id, date)
);

CREATE TABLE IF NOT EXISTS service_requests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    issue VARCHAR(500),
    status VARCHAR(50) DEFAULT 'Pending',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    resolved_at DATETIME,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id),
    INDEX idx_status (status)
);

-- Create MySQL user
CREATE USER IF NOT EXISTS 'pgmt_user'@'localhost' IDENTIFIED BY 'pgmt_password_123';
GRANT ALL PRIVILEGES ON pgmt_db.* TO 'pgmt_user'@'localhost';
FLUSH PRIVILEGES;

-- Verify setup
SHOW TABLES;
SELECT 'MySQL setup complete!' as status;
