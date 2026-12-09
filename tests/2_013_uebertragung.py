# Automatisch erzeugt aus lehrkraft/muster/2_013_uebertragung.py - nicht von Hand ändern.
# vorlage-hash: 089bd8142e1a0efa
# text-hash: 5878b75b182e7902
# thema: funktionen
# inhalt: Lokale und globale Variablen

# Das Beispiel aus der Aufgabe: 250 MB bei 100 Mbit/s
ergebnis = dauer(250, 100)
assert ergebnis == 20.0, f"dauer(250, 100) ergibt {ergebnis!r}, erwartet war 20.0."

# Andere Bandbreiten werden berücksichtigt
for megabyte, mbit, erwartet in [(250, 50, 40.0), (1000, 1000, 8.0), (100, 16, 50.0), (10, 3, 26.7), (0, 100, 0.0)]:
    ergebnis = dauer(megabyte, mbit)
    if ergebnis == round(megabyte * 8 / 100, 1) and mbit != 100:
        hinweis = "\nTipp: Ihre Funktion rechnet immer mit 100 Mbit/s. Benutzen Sie den Parameter mbit_pro_sekunde."
    else:
        hinweis = ""
    assert ergebnis == erwartet, f"dauer({megabyte}, {mbit}) ergibt {ergebnis!r}, erwartet war {erwartet}.{hinweis}"

# Die globale Variable bandbreite spielt keine Rolle
bandbreite = 1
ergebnis = dauer(250, 100)
bandbreite = 100
if ergebnis is None:
    hinweis = "\nTipp: Ihre Funktion gibt nichts zurück. Fehlt das return, oder steht dort print?"
else:
    hinweis = "\nTipp: Die Funktion soll nur mit ihren Parametern rechnen, nicht mit globalen Variablen."
assert ergebnis == 20.0, (
    f"Wenn die globale Variable bandbreite 1 ist, ergibt dauer(250, 100) {ergebnis!r}, erwartet war 20.0.{hinweis}"
)

# Das Beispiel aus der Aufgabe: drei Dateien bei 100 Mbit/s
ergebnis = gesamtdauer([250, 125, 50], 100)
if gesamt != 0:
    hinweis = (
        "\nTipp: Ihre Funktion verändert die globale Variable gesamt, die Summe wächst bei jedem Aufruf weiter. "
        "Legen Sie die Summe als lokale Variable in der Funktion an, vor der Schleife."
    )
else:
    hinweis = ""
assert ergebnis == 34.0, f"gesamtdauer([250, 125, 50], 100) ergibt {ergebnis!r}, erwartet war 34.0.{hinweis}"

# Weitere Backups (nicht fest hinschreiben!)
for dateien, mbit, erwartet in [([500, 500], 1000, 8.0), ([10, 20, 30, 40], 16, 50.0), ([1, 2, 3], 4, 12.0), ([250], 50, 40.0), ([10], 3, 26.7)]:
    ergebnis = gesamtdauer(dateien, mbit)
    nah_dran = isinstance(ergebnis, (int, float)) and abs(ergebnis - erwartet) <= 0.050001
    if nah_dran and ergebnis != round(ergebnis, 1):
        hinweis = "\nTipp: Runden Sie die Gesamtdauer am Ende mit round(..., 1)."
    else:
        hinweis = ""
    assert ergebnis == erwartet, f"gesamtdauer({dateien}, {mbit}) ergibt {ergebnis!r}, erwartet war {erwartet}.{hinweis}"

# Gerundet wird erst die Gesamtdauer, nicht jede Datei einzeln
ergebnis = gesamtdauer([1, 1, 1], 3)
if ergebnis is None:
    hinweis = "\nTipp: Ihre Funktion gibt nichts zurück. Fehlt das return, oder steht dort print?"
else:
    hinweis = (
        "\nTipp: Runden Sie erst die Summe. Wer jede Datei einzeln rundet (2.7 + 2.7 + 2.7), zählt die Rundungsfehler mit."
    )
assert ergebnis == 8.0, (
    f"gesamtdauer([1, 1, 1], 3) ergibt {ergebnis!r}, erwartet war 8.0 (3 MB sind 24 Mbit, 24 / 3 = 8 Sekunden).{hinweis}"
)

# Eine leere Liste dauert 0 Sekunden
ergebnis = gesamtdauer([], 100)
assert ergebnis == 0, f"gesamtdauer([], 100) ergibt {ergebnis!r}, erwartet war 0."

# Mehrere Aufrufe hintereinander liefern jedes Mal dasselbe
ergebnisse = [gesamtdauer([250, 125, 50], 100) for _ in range(3)]
if None in ergebnisse:
    hinweis = "\nTipp: Ihre Funktion gibt nichts zurück. Fehlt das return, oder steht dort print?"
else:
    hinweis = (
        "\nTipp: Eine globale Summe wächst bei jedem Aufruf weiter. Legen Sie die Summe als lokale Variable "
        "in der Funktion an, vor der Schleife."
    )
assert ergebnisse == [34.0, 34.0, 34.0], (
    f"Dreimal gesamtdauer([250, 125, 50], 100) hintereinander ergibt {ergebnisse!r}, erwartet war jedes Mal 34.0.{hinweis}"
)

# Die globale Variable gesamt bleibt unberührt
gesamt = 0
ergebnis = gesamtdauer([250], 100)
geaendert = gesamt
gesamt = 0
if ergebnis is None:
    meldung = "gesamtdauer([250], 100) gibt nichts zurück (None). Fehlt das return?"
else:
    meldung = (
        f"Nach gesamtdauer([250], 100) hat die globale Variable gesamt den Wert {geaendert!r}, erwartet war, "
        "dass sie 0 bleibt.\n"
        "Tipp: Die Funktion soll nur mit ihren Parametern arbeiten. Benutzen Sie statt global gesamt eine lokale Summe."
    )
assert ergebnis is not None and geaendert == 0, meldung

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "250 MB bei 100 Mbit/s: 20.0 Sekunden\n250 MB bei 50 Mbit/s: 40.0 Sekunden\nBackup bei 100 Mbit/s: 34.0 Sekunden"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"

# Viele zufällige Backups, verglichen mit einer Rechnung über die Summe aller Megabyte
zufall = Zufall(2013)
for _ in range(500):
    dateien = [zufall.randint(0, 2000) for _ in range(zufall.randint(0, 10))]
    mbit = zufall.randint(1, 1000)
    genau = sum(dateien) * 8 / mbit
    ergebnis = gesamtdauer(dateien, mbit)
    # Je nach Rechenweg kann die letzte Stelle bei genau x.x5 anders gerundet sein
    nah_dran = isinstance(ergebnis, (int, float)) and abs(ergebnis - genau) <= 0.050001
    if nah_dran and ergebnis != round(ergebnis, 1):
        hinweis = "\nTipp: Runden Sie die Gesamtdauer am Ende mit round(..., 1)."
    else:
        hinweis = ""
    assert nah_dran and ergebnis == round(ergebnis, 1), (
        f"gesamtdauer({dateien}, {mbit}) ergibt {ergebnis!r}, erwartet war {round(genau, 1)}.{hinweis}"
    )

# An den Grenzen: die größte Datei, die schnellste und die langsamste Leitung
for aufruf, ergebnis, erwartet in [
    ("dauer(10**6, 100000)", dauer(10**6, 100_000), 80.0),
    ("dauer(10**6, 1)", dauer(10**6, 1), 8_000_000.0),
    ("dauer(1, 100000)", dauer(1, 100_000), 0.0),
]:
    assert ergebnis == erwartet, f"{aufruf} ergibt {ergebnis!r}, erwartet war {erwartet}."

# An den Grenzen: 1000 Dateien
for aufruf, ergebnis, erwartet in [
    ("gesamtdauer([10**6] * 1000, 100000)", gesamtdauer([10**6] * 1000, 100_000), 80_000.0),
    ("gesamtdauer([1] * 1000, 1)", gesamtdauer([1] * 1000, 1), 8000.0),
]:
    assert ergebnis == erwartet, f"{aufruf} ergibt {ergebnis!r}, erwartet war {erwartet}."
