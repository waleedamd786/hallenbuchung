-- Modul schema.sql: Tabellen, Integritätsregeln und Demo-Startdaten
-- von HallenBuchung (SQLite).
--
-- Autor: waleedamd786 (Projektverantwortlicher)
-- Erstellt: 03.12.2026 (Commit 75d448c)
-- Überarbeitet: 04.12.2026 (Kalenderprüfung, neue Demo-Hashes,
-- Kommentare nach Review); 05.12.2026 (Untergrenze Jahr 0001, S-30)
-- Bezug: REQ-01 bis REQ-05; NFR-03, NFR-04, NFR-06;
-- ADR-02, ADR-03; Entwurf §5; Issues #25, #31
-- KI-Unterstützung: ChatGPT beim Schema; Claude Code (Opus) beim
-- Review, bei Datumsregel, Hash-Erzeugung und Kommentaren. Prüfung
-- durch den Projektverantwortlichen steht aus.
--
-- Das Skript ist idempotent (IF NOT EXISTS, ON CONFLICT DO NOTHING):
-- Erneutes Ausführen ergänzt nur Fehlendes und löscht keine
-- Buchungen. BEGIN/COMMIT macht die Initialisierung atomar.
BEGIN;

CREATE TABLE IF NOT EXISTS nutzer (
    id INTEGER PRIMARY KEY,
    email TEXT NOT NULL UNIQUE,
    -- Nur Werkzeug-Hashes, nie Klartextpasswörter (NFR-03).
    passwort_hash TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS halle (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    stadt TEXT NOT NULL
);

-- Uhrzeiten als Text HH:MM mit führender Null. Dieses Format macht
-- die Textsortierung zeitlich korrekt (ORDER BY beginn im
-- ZeitfensterRepository) und ist mit time.fromisoformat lesbar.
CREATE TABLE IF NOT EXISTS zeitfenster (
    nummer INTEGER PRIMARY KEY CHECK (nummer > 0),
    beginn TEXT NOT NULL
        CHECK (beginn GLOB '[0-2][0-9]:[0-5][0-9]'
               AND beginn < '24:00'),
    ende TEXT NOT NULL
        CHECK (ende GLOB '[0-2][0-9]:[0-5][0-9]' AND ende < '24:00'),
    CHECK (beginn < ende)
);

CREATE TABLE IF NOT EXISTS buchung (
    id INTEGER PRIMARY KEY,
    nutzer_id INTEGER NOT NULL REFERENCES nutzer(id),
    halle_id INTEGER NOT NULL REFERENCES halle(id),
    -- GLOB erzwingt das ISO-Format YYYY-MM-DD. date(datum) IS datum
    -- weist zusätzlich nicht existierende Kalendertage ab
    -- (z. B. 2030-02-30 oder 2030-13-01): SQLite liefert dafür NULL
    -- oder ein normalisiertes, abweichendes Datum. SQLite kennt aber
    -- das Jahr 0000, Python (datetime.date) erst das Jahr 0001;
    -- ohne Untergrenze schlüge das Auslesen mit ValueError fehl
    -- (Befund S-30).
    datum TEXT NOT NULL
        CHECK (datum GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'
               AND date(datum) IS datum
               AND datum >= '0001-01-01'),
    zeitfenster_nummer INTEGER NOT NULL
        REFERENCES zeitfenster(nummer),
    -- Zentrale Integritätsregel gegen Doppelbuchungen (ADR-02,
    -- NFR-04). Sie gilt zusätzlich zur Vorprüfung im Service, weil
    -- nur die Datenbank Prüfen und Schreiben atomar verbindet.
    UNIQUE (halle_id, datum, zeitfenster_nummer)
);

-- Demo-Startdaten (Entwurf §5.2): drei Hallen in zwei Städten.
INSERT INTO halle (id, name, stadt) VALUES
    (1, 'Demo-Halle Nord', 'Flensburg'),
    (2, 'Demo-Halle Süd', 'Flensburg'),
    (3, 'Demo-Halle West', 'Heide')
ON CONFLICT(id) DO NOTHING;

-- Fünf Zeitfenster à 60 Minuten von 17 bis 22 Uhr (MVP, ADR-03).
-- Die Anwendung liest Anzahl und Zeiten nur aus dieser Tabelle.
INSERT INTO zeitfenster (nummer, beginn, ende) VALUES
    (1, '17:00', '18:00'),
    (2, '18:00', '19:00'),
    (3, '19:00', '20:00'),
    (4, '20:00', '21:00'),
    (5, '21:00', '22:00')
ON CONFLICT(nummer) DO NOTHING;

-- Zwei fiktive Demo-Konten, keine produktiven Zugangsdaten. Die
-- Hashes wurden am 04.12.2026 mit
-- werkzeug.security.generate_password_hash(passwort,
-- method="pbkdf2:sha256") erzeugt; die fiktiven Passwörter stehen
-- im README. Begründete Ausnahme von der Zeilenlänge 79: Ein Hash
-- ist ein unteilbarer Wert und bleibt zur Prüfbarkeit in einer
-- Zeile.
INSERT INTO nutzer (id, email, passwort_hash) VALUES
    (1, 'demo1@example.test', 'pbkdf2:sha256:1000000$mKtvpr3jmQnS3IEo$23c9fe72cd4e2b875b4ca3a663df8bb61e0d9cedb27b3fde5340cbcd7ebad154'),
    (2, 'demo2@example.test', 'pbkdf2:sha256:1000000$i2CGsbpWUDtY7C9q$cbe1fac7e91391c95983abb3fa4b6c84ed17e0af09710ff255f9b9f7d02d51f3')
ON CONFLICT(id) DO NOTHING;

COMMIT;
