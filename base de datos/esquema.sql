CREATE EXTENSION IF NOT EXISTS postgis;

CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100),
    correo VARCHAR(120) UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    creado_en TIMESTAMP DEFAULT NOW()
);

CREATE TABLE reportes (
    id SERIAL PRIMARY KEY,
    usuario_id INT REFERENCES usuarios(id),
    descripcion TEXT,
    fecha_reporte TIMESTAMP DEFAULT NOW(),
    ubicacion GEOGRAPHY(POINT,4326),
    estado VARCHAR(20) DEFAULT 'pendiente'
);