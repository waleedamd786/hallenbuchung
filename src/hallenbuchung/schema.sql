-- Modul schema.sql: Tabellen, Integritätsregeln und Startdaten von
-- HallenBuchung (SQLite).
--
-- Autor: waleedamd786 (Projektverantwortlicher)
-- Erstellt: 03.12.2026 (Commit 75d448c)
-- Überarbeitet: 04.12.2026 (Kalenderprüfung, neue Demo-Hashes,
-- Kommentare nach Review); 05.12.2026 (Untergrenze Jahr 0001, S-30);
-- 07.12.2026, Issue #71: Postleitzahl und Adresse je Halle, eindeutige
-- Kombination aus Name und Stadt, 30 reale Hallenstandorte
-- (nachträgliche, vom Projektverantwortlichen freigegebene
-- Erweiterung; Quellen in docs/requirements/hallendaten-quellen.md);
-- 09.12.2026, Issue #75: die drei fiktiven Demo-Hallen sind nicht
-- mehr Teil der Startdaten (Entscheidung des Projektverantwortlichen);
-- bestehende Datenbanken bereinigt initialisiere_datenbank.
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

-- plz und adresse kamen mit #71 hinzu. Leer sind sie nur bei den
-- früheren fiktiven Demo-Hallen, die seit #75 nicht mehr zu den
-- Startdaten gehören, aber in älteren Datenbanken noch vorkommen.
-- Für Datenbanken von vor #71 ergänzt
-- initialisiere_datenbank (datenbank.py) dieselben Spalten per
-- ALTER TABLE, bevor dieses Skript läuft; die Definitionen müssen
-- deshalb dort gleich lauten (geprüft durch einen Test).
-- Die PLZ ist Text, weil sie eine Kennung und keine Zahl ist.
CREATE TABLE IF NOT EXISTS halle (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    stadt TEXT NOT NULL,
    plz TEXT CHECK (plz IS NULL OR plz GLOB '[0-9][0-9][0-9][0-9][0-9]'),
    adresse TEXT CHECK (adresse IS NULL OR trim(adresse) <> '')
);

-- Dieselbe Halle darf nicht zweimal unter anderer ID erscheinen
-- (Issue #71). Als Index statt als Tabellenregel, damit er auch in
-- bestehenden Datenbanken nachträglich entsteht.
CREATE UNIQUE INDEX IF NOT EXISTS halle_name_stadt
    ON halle (name, stadt);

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

-- Die IDs 1 bis 3 gehörten bis #75 den fiktiven Demo-Hallen und
-- bleiben frei, damit alte Buchungen nie einer anderen Halle
-- zugeordnet werden (Entwurf §5.2).

-- 30 reale Sporthallen in Schleswig-Holstein (Issue #71), geprüft am
-- 07.12.2026; Quelle je Halle in docs/requirements/
-- hallendaten-quellen.md. Namen und Adressen stehen wie in der Quelle.
-- Die Anwendung simuliert Verfügbarkeit und Buchungen nur; mit den
-- Betreibern besteht keine Kooperation. Feste IDs und ON CONFLICT
-- machen das erneute Ausführen wirkungslos, sodass keine Duplikate
-- entstehen und bestehende Buchungen ihre Halle behalten.
INSERT INTO halle (id, name, stadt, plz, adresse) VALUES
    -- Flensburg: Hallenliste der Stadt Flensburg (Kommunale Immobilien,
    -- 2017), PLZ von der Kontaktseite der jeweiligen Schule.
    (4, 'Dreifeldhalle Altes Gymnasium', 'Flensburg',
        '24937', 'Selckstraße 1'),
    (5, 'Eineinhalbfeldhalle Auguste-Viktoria-Schule', 'Flensburg',
        '24937', 'Südergraben 34'),
    (6, 'Dreifeldhalle Hannah-Arendt-Schule', 'Flensburg',
        '24937', 'Friesische Lücke 17'),
    -- Heide: Sportstätten-Seite des MTV von 1860 e.V. Heide.
    (7, 'Helmut-Lanzke-Halle', 'Heide',
        '25746', 'Bürgermeister-Vehrs-Straße 13'),
    (8, 'Sporthalle der Kreisberufsschule', 'Heide',
        '25746', 'Rungholtstraße 3'),
    (9, 'Sporthallen des Werner-Heisenberg-Gymnasiums', 'Heide',
        '25746', 'Rosenstraße 41'),
    (10, 'Sporthallen der Klaus-Groth-Schule', 'Heide',
        '25746', 'Klaus-Groth-Straße 20'),
    (11, 'Sporthalle Sophie-Dethleffs-Str.', 'Heide',
        '25746', 'Sophie-Dethleffs-Straße 48'),
    -- Husum: Hallenname vom Husumer SV 1875, Anschrift von der
    -- Webseite der Theodor-Storm-Schule.
    (12, 'Sporthalle Theodor-Storm-Schule', 'Husum',
        '25813', 'Ludwig-Nissen-Straße 62'),
    -- Kiel: Sportstätten der Kieler Turnerschaft von 1883 e.V.
    (13, 'Sporthalle Muhliusschule', 'Kiel', '24103', 'Legienstraße 23'),
    (14, 'Sporthalle Goetheschule', 'Kiel', '24118', 'Hansastr. 25'),
    (15, 'Sporthalle Westring', 'Kiel', '24118', 'Westring 360'),
    (16, 'Sporthalle Wellsee', 'Kiel', '24145', 'Schoolkamp 14'),
    (17, 'Ernst-Barlach Gymnasium', 'Kiel', '24106', 'Charles-Roß-Ring 53'),
    (18, 'Turnhalle Ricarda-Huch-Schule', 'Kiel', '24118', 'Westring 390'),
    -- Rendsburg: Sportstättenverzeichnis der SportRegion Rendsburg.
    (19, 'Sporthalle BBZ am Nord-Ostsee-Kanal', 'Rendsburg',
        '24768', 'Herrenstraße 30 - 32'),
    (20, 'Turnhalle Schule Obereider', 'Rendsburg',
        '24768', 'Pastor-Schröder-Straße 66-68'),
    (21, 'Turnhalle Schule Neuwerk', 'Rendsburg',
        '24768', 'Moltkestraße 22-24'),
    (22, 'Sporthalle Herderschule', 'Rendsburg', '24768', 'Am Stadtsee 11-17'),
    (23, 'Sporthalle Schule Kronwerk', 'Rendsburg',
        '24768', 'Eckernförderstraße 58'),
    (24, 'Mehrzweckhalle Mastbrook', 'Rendsburg', '24768', 'Ostlandstraße 46'),
    (25, 'Alte Halle Schule Altstadt', 'Rendsburg',
        '24768', 'An der Bleiche 1'),
    -- Neumünster: Ortsseiten des SV Tungendorf.
    (26, 'Mühlenhofschule Sporthalle', 'Neumünster', '24534', 'Mühlenhof 22'),
    (27, 'Gustav-Hansen Sporthalle', 'Neumünster',
        '24539', 'Dithmarscher Str. 6'),
    (28, 'Immanuel-Kant Sporthalle', 'Neumünster', '24534', 'Mozartstraße 36'),
    (29, 'Holstenschule Sporthalle', 'Neumünster',
        '24534', 'Altonaer Str. 40'),
    (30, 'Alexander von Humboldt Sporthalle', 'Neumünster',
        '24536', 'Roschdohler Weg 11'),
    (31, 'Faldera Sporthalle', 'Neumünster', '24537', 'Ehndorfer Str. 108'),
    (32, 'Rudolf Tonner Sporthalle', 'Neumünster', '24536', 'Preußerstraße 1'),
    (33, 'Walter-Lehmkuhl Sporthalle', 'Neumünster', '24537', 'Roonstraße 90')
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
