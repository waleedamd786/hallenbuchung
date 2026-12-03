-- REQ-01 bis REQ-05; ADR-02, ADR-03. KI: ChatGPT unterstützte das Schema.
-- Nur fiktive Demo-Konten. Keine produktiven Zugangsdaten verwenden.
BEGIN;
CREATE TABLE IF NOT EXISTS nutzer (
    id INTEGER PRIMARY KEY,
    email TEXT NOT NULL UNIQUE,
    passwort_hash TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS halle (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    stadt TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS zeitfenster (
    nummer INTEGER PRIMARY KEY CHECK (nummer > 0),
    beginn TEXT NOT NULL CHECK (beginn GLOB '[0-2][0-9]:[0-5][0-9]' AND beginn < '24:00'),
    ende TEXT NOT NULL CHECK (ende GLOB '[0-2][0-9]:[0-5][0-9]' AND ende < '24:00'),
    CHECK (beginn < ende)
);
CREATE TABLE IF NOT EXISTS buchung (
    id INTEGER PRIMARY KEY,
    nutzer_id INTEGER NOT NULL REFERENCES nutzer(id),
    halle_id INTEGER NOT NULL REFERENCES halle(id),
    datum TEXT NOT NULL CHECK (datum GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
    zeitfenster_nummer INTEGER NOT NULL REFERENCES zeitfenster(nummer),
    UNIQUE (halle_id, datum, zeitfenster_nummer)
);
INSERT INTO halle (id, name, stadt) VALUES
    (1, 'Demo-Halle Nord', 'Flensburg'),
    (2, 'Demo-Halle Süd', 'Flensburg'),
    (3, 'Demo-Halle West', 'Heide')
ON CONFLICT(id) DO NOTHING;
INSERT INTO zeitfenster (nummer, beginn, ende) VALUES
    (1, '17:00', '18:00'), (2, '18:00', '19:00'), (3, '19:00', '20:00'),
    (4, '20:00', '21:00'), (5, '21:00', '22:00')
ON CONFLICT(nummer) DO NOTHING;
INSERT INTO nutzer (id, email, passwort_hash) VALUES
    (1, 'demo1@example.test', 'pbkdf2:sha256:1000000$dV3jUuK9pG5aQzX1$fa5036345197dfbcda6ddac370fcf7eb77fd231955f3faf76628846ac919fe2a'),
    (2, 'demo2@example.test', 'pbkdf2:sha256:1000000$fM4k2nY8sR6bWqZ7$cc7c93ed5246b03c964383d7659d1772b7462e570048e6da0ee734ddccac4efb')
ON CONFLICT(id) DO NOTHING;
COMMIT;
