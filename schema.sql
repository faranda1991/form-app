-- schema.sql - Esquema de la base de datos para el sistema de gestión de embajadas

-- Crear base de datos (si es necesario)
-- CREATE DATABASE IF NOT EXISTS gestion_embajadas CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
-- USE gestion_embajadas;

-- Tabla de embajadas
CREATE TABLE IF NOT EXISTS embajadas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    ciudad VARCHAR(100) NOT NULL,
    pais VARCHAR(100) NOT NULL,
    status ENUM('active', 'inactive') DEFAULT 'active',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_status (status),
    INDEX idx_ciudad (ciudad)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Tabla de clientes
CREATE TABLE IF NOT EXISTS clientes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    fecha_nacimiento DATE NOT NULL,
    tipo_documento VARCHAR(50) DEFAULT 'Pasaporte',
    numero_pasaporte VARCHAR(50) NOT NULL,
    RUT VARCHAR(20) NULL,
    nacionalidad VARCHAR(100) NOT NULL,
    telefono VARCHAR(20) NOT NULL,
    correo_embajada VARCHAR(150) NOT NULL,
    password_correo_embajada VARCHAR(50) NOT NULL,
    pais_de_residencia VARCHAR(100) NOT NULL,
    codigo_referido VARCHAR(50) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    INDEX idx_numero_pasaporte (numero_pasaporte),
    INDEX idx_correo (correo_embajada),
    INDEX idx_nombre_apellido (nombre, apellido)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Tabla de asociación cliente-embajada (citas)
CREATE TABLE IF NOT EXISTS asociacion_cliente_embajada (
    id INT AUTO_INCREMENT PRIMARY KEY,
    cliente_id INT NOT NULL,
    embajada_id INT NOT NULL,
    fecha_turno DATE NOT NULL,
    status ENUM('pendiente', 'confirmada', 'cancelada', 'completada') DEFAULT 'pendiente',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id) ON DELETE CASCADE,
    FOREIGN KEY (embajada_id) REFERENCES embajadas(id) ON DELETE CASCADE,
    INDEX idx_cliente (cliente_id),
    INDEX idx_embajada (embajada_id),
    INDEX idx_fecha_turno (fecha_turno),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Datos de ejemplo para embajadas
INSERT INTO embajadas (ciudad, pais, status) VALUES
('Madrid', 'España', 'active'),
('Barcelona', 'España', 'active'),
('Buenos Aires', 'Argentina', 'active'),
('Santiago', 'Chile', 'active'),
('Lima', 'Perú', 'active'),
('Bogotá', 'Colombia', 'active'),
('Ciudad de México', 'México', 'active'),
('Caracas', 'Venezuela', 'active'),
('Montevideo', 'Uruguay', 'active'),
('Asunción', 'Paraguay', 'active'),
('La Paz', 'Bolivia', 'active'),
('Quito', 'Ecuador', 'active'),
('San José', 'Costa Rica', 'active'),
('Panamá', 'Panamá', 'active'),
('San Salvador', 'El Salvador', 'active'),
('Tegucigalpa', 'Honduras', 'active'),
('Guatemala', 'Guatemala', 'active'),
('Managua', 'Nicaragua', 'active'),
('Santo Domingo', 'República Dominicana', 'active'),
('La Habana', 'Cuba', 'active')
ON DUPLICATE KEY UPDATE ciudad=ciudad;

-- Verificar las tablas creadas
-- SHOW TABLES;
-- SELECT * FROM embajadas;
