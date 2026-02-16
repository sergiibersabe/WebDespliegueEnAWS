-- Creación de la Base de Datos (Si no existe)
CREATE DATABASE IF NOT EXISTS futbol;
USE futbol;

-- Tabla de Partidos
CREATE TABLE IF NOT EXISTS partidos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    equipo_local VARCHAR(255) NOT NULL,
    equipo_visitante VARCHAR(255) NOT NULL,
    goles_local INT DEFAULT 0,
    goles_visitante INT DEFAULT 0,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


INSERT INTO partidos (equipo_local, equipo_visitante, goles_local, goles_visitante) 
VALUES ('Valencia CF', 'Real Betis', 2, 1);