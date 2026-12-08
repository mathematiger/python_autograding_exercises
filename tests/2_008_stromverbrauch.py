# Automatisch erzeugt aus lehrkraft/muster/2_008_stromverbrauch.py - nicht von Hand ändern.
# vorlage-hash: 128e8d7ea4fbba82
# text-hash: 56e9b39f73764d16
# thema: kontrollfluss
# inhalt: Schleife mit continue

# Das Beispiel aus der Aufgabe: der defekte Monat zählt nicht mit
ergebnis = mittlerer_verbrauch([400, -1, 500, 600])
if ergebnis == 375:
    hinweis = "\nTipp: Teilen Sie durch die Anzahl der gemessenen Monate (3), nicht durch die Länge der Liste (4)."
elif ergebnis in (1499 / 4, 1499 / 3):
    hinweis = "\nTipp: Der Wert -1 darf weder in die Summe noch in die Anzahl eingehen. Überspringen Sie ihn mit continue."
elif ergebnis is None:
    hinweis = "\nTipp: Geben Sie den Durchschnitt mit return zurück, statt ihn auszugeben."
else:
    hinweis = ""
assert ergebnis == 500, (
    f"mittlerer_verbrauch([400, -1, 500, 600]) ergibt {ergebnis!r}, erwartet war 500.0.{hinweis}"
)

# Weitere Messreihen (nicht fest 500 hinschreiben!)
for verbraeuche, erwartet in [
    ([100, 200, 300], 200.0),
    ([-1, 250], 250.0),
    ([120, -1, -1, 80, -1, 100], 100.0),
    ([45], 45.0),
]:
    ergebnis = mittlerer_verbrauch(verbraeuche)
    assert ergebnis == erwartet, f"mittlerer_verbrauch({verbraeuche}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Defekte Monate zählen auch bei der Anzahl nicht mit
ergebnis = mittlerer_verbrauch([600, -1, -1, 600])
assert ergebnis == 600, (
    f"mittlerer_verbrauch([600, -1, -1, 600]) ergibt {ergebnis!r}, erwartet war 600.0.\n"
    "Tipp: Teilen Sie durch die Anzahl der gemessenen Monate (2), nicht durch die Länge der Liste (4)."
)

# Ein Verbrauch von 0 kWh ist ein echter Messwert
ergebnis = mittlerer_verbrauch([300, 0, -1])
assert ergebnis == 150, (
    f"mittlerer_verbrauch([300, 0, -1]) ergibt {ergebnis!r}, erwartet war 150.0.\n"
    "Tipp: Überspringen Sie nur den Wert -1, nicht die 0."
)

# Der Durchschnitt kann eine Kommazahl sein
ergebnis = mittlerer_verbrauch([1, -1, 2])
if type(ergebnis) is int and ergebnis == 3 // 2:
    hinweis = "\nTipp: Teilen Sie mit /, nicht mit //; // schneidet die Nachkommastellen ab."
else:
    hinweis = ""
assert ergebnis == 1.5, f"mittlerer_verbrauch([1, -1, 2]) ergibt {ergebnis!r}, erwartet war 1.5.{hinweis}"

# Ohne gemessenen Monat ist das Ergebnis 0
for verbraeuche in [[-1, -1], []]:
    try:
        ergebnis = mittlerer_verbrauch(verbraeuche)
        fehler = None
    except ZeroDivisionError as ausnahme:
        ergebnis = None
        fehler = ausnahme
    if fehler is not None:
        meldung = f"mittlerer_verbrauch({verbraeuche}) bricht mit {fehler!r} ab, erwartet war 0."
    else:
        meldung = f"mittlerer_verbrauch({verbraeuche}) ergibt {ergebnis!r}, erwartet war 0."
    assert fehler is None and ergebnis == 0, (
        meldung + "\nTipp: Ist die Anzahl nach der Schleife 0, geben Sie 0 zurück, statt durch 0 zu teilen."
    )

# Eine for-Schleife wird benutzt
assert verwendet("for"), "Gehen Sie die Monate mit einer for-Schleife durch."

# Defekte Monate werden mit continue übersprungen
assert verwendet("for") and verwendet("continue"), (
    "Gehen Sie die Monate mit einer for-Schleife durch und überspringen Sie defekte mit continue."
)

# Die Ausgabe des Programms stimmt
assert vergleichbar(AUSGABE) == vergleichbar("500.0"), f'Erwartete Ausgabe: "500.0" – Ihr Programm: "{AUSGABE}"'

# Viele zufällige Messreihen
zufall = Zufall(2007)
for _ in range(500):
    verbraeuche = []
    for _ in range(zufall.randint(0, 10)):
        # Defekte Monate (-1) und Monate mit 0 kWh sollen oft vorkommen
        verbraeuche.append(zufall.choice([-1, 0, zufall.randint(1, 1000)]))
    # Vergleichsrechnung: erst alle gemessenen Werte heraussuchen, dann mit sum und len teilen
    gemessen = [verbrauch for verbrauch in verbraeuche if verbrauch != -1]
    erwartet = sum(gemessen) / len(gemessen) if gemessen else 0
    ergebnis = mittlerer_verbrauch(verbraeuche)
    assert ergebnis is not None and abs(ergebnis - erwartet) < 0.000001, (
        f"mittlerer_verbrauch({verbraeuche}) ergibt {ergebnis!r}, erwartet war {erwartet}."
    )

# An der oberen Grenze: 1000 Monate
for verbraeuche, erwartet in [
    ([100_000] * 1000, 100_000.0),
    ([-1] * 999 + [100_000], 100_000.0),
    ([-1] * 1000, 0),
    ([0, 100_000] * 500, 50_000.0),
]:
    ergebnis = mittlerer_verbrauch(verbraeuche)
    assert ergebnis == erwartet, (
        f"Bei 1000 Monaten, beginnend mit {verbraeuche[:3]}, ergibt mittlerer_verbrauch {ergebnis!r}, "
        f"erwartet war {erwartet}."
    )
