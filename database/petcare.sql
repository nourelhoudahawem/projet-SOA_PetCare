CREATE DATABASE IF NOT EXISTS petcare CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE petcare;

CREATE TABLE IF NOT EXISTS owner (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(120) NOT NULL,
    phone VARCHAR(30) NOT NULL,
    email VARCHAR(180) NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS animal (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    species VARCHAR(80) NOT NULL,
    age INT NOT NULL CHECK (age >= 0),
    owner_id BIGINT NOT NULL,
    CONSTRAINT fk_animal_owner FOREIGN KEY (owner_id) REFERENCES owner(id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS appointment (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    animal_id BIGINT NOT NULL,
    appointment_date DATETIME NOT NULL,
    reason VARCHAR(500) NOT NULL,
    status VARCHAR(20) NOT NULL DEFAULT 'PENDING',
    CONSTRAINT chk_appointment_status CHECK (status IN ('PENDING','CONFIRMED','REJECTED','COMPLETED')),
    CONSTRAINT fk_appointment_animal FOREIGN KEY (animal_id) REFERENCES animal(id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS vaccination (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    animal_id BIGINT NOT NULL,
    vaccine_name VARCHAR(140) NOT NULL,
    vaccination_date DATE NOT NULL,
    CONSTRAINT fk_vaccination_animal FOREIGN KEY (animal_id) REFERENCES animal(id) ON DELETE RESTRICT
);

INSERT IGNORE INTO owner (id, name, phone, email) VALUES
(1, 'Amira Ben Ali', '+216 20 000 001', 'amira@example.test'),
(2, 'Youssef Trabelsi', '+216 20 000 002', 'youssef@example.test');
INSERT IGNORE INTO animal (id, name, species, age, owner_id) VALUES
(1, 'Luna', 'Chat', 3, 1),
(2, 'Max', 'Chien', 5, 2);
INSERT IGNORE INTO appointment (id, animal_id, appointment_date, reason, status) VALUES
(1, 1, '2027-01-12 10:00:00', 'Visite de contrôle', 'PENDING');
INSERT IGNORE INTO vaccination (id, animal_id, vaccine_name, vaccination_date) VALUES
(1, 1, 'Vaccin trivalent félin', '2026-01-10');
