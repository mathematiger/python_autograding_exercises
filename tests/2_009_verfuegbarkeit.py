# Automatisch erzeugt aus lehrkraft/muster/2_009_verfuegbarkeit.py - nicht von Hand ändern.
# vorlage-hash: 6609901a75fba5d0
# text-hash: e055073ba40a5473
# thema: funktionen
# inhalt: Hilfsfunktionen verwenden

# Das Beispiel aus der Aufgabe: 30 Minuten Ausfall im Monat
ergebnis = verfuegbarkeit(30, 43200)
if ergebnis is not None and abs(ergebnis - (30 - 43200) / 30 * 100) < 0.000001:
    hinweis = "Tipp: ausfall und gesamt sind vertauscht. Der erste Parameter ist die Ausfallzeit, der zweite die Gesamtzeit."
else:
    hinweis = "Tipp: Rechnen Sie (gesamt - ausfall) / gesamt * 100 und geben Sie das Ergebnis mit return zurück."
assert ergebnis is not None and abs(ergebnis - 99.93055555555556) < 0.000001, (
    f"verfuegbarkeit(30, 43200) ergibt {ergebnis!r}, erwartet war etwa 99.93055555555556.\n" + hinweis
)

# Die Reihenfolge der Parameter stimmt: erst Ausfall, dann gesamt
ergebnis = verfuegbarkeit(1, 4)
if isinstance(ergebnis, (int, float)) and abs(ergebnis - (-300.0)) < 0.000001:
    hinweis = "Tipp: Der erste Parameter ist die Ausfallzeit, der zweite die Gesamtzeit."
else:
    hinweis = "Tipp: Setzen Sie gesamt - ausfall in Klammern: (gesamt - ausfall) / gesamt * 100."
assert ergebnis == 75.0, (
    f"verfuegbarkeit(1, 4) ergibt {ergebnis!r}, erwartet war 75.0 (1 von 4 Minuten ausgefallen).\n" + hinweis
)

# Weitere Werte (nicht fest 99.93 hinschreiben!)
for ausfall, gesamt, erwartet in [
    (5, 1000, 99.5),
    (10, 200, 95.0),
    (432, 43200, 99.0),
    (100, 100, 0.0),
    (0, 43200, 100.0),
]:
    ergebnis = verfuegbarkeit(ausfall, gesamt)
    assert ergebnis is not None and abs(ergebnis - erwartet) < 0.000001, (
        f"verfuegbarkeit({ausfall}, {gesamt}) ergibt {ergebnis!r}, erwartet war {erwartet}."
    )

# Das Ziel wird erreicht oder verfehlt
for ausfall, gesamt, ziel, erwartet in [
    (30, 43200, 99.9, True),
    (60, 43200, 99.9, False),
    (0, 43200, 99.99, True),
    (432, 43200, 99.5, False),
    (432, 43200, 98.5, True),
]:
    ergebnis = ziel_erreicht(ausfall, gesamt, ziel)
    assert ergebnis is erwartet, f"ziel_erreicht({ausfall}, {gesamt}, {ziel}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Genau erreicht zählt als erreicht
ergebnis = ziel_erreicht(5, 1000, 99.5)
assert ergebnis is True, (
    f"ziel_erreicht(5, 1000, 99.5) ergibt {ergebnis!r}, erwartet war True (die Verfügbarkeit ist genau 99.5).\n"
    "Tipp: „Mindestens“ heißt >=, nicht >."
)

# ziel_erreicht benutzt die Hilfsfunktion verfuegbarkeit
original_verfuegbarkeit = verfuegbarkeit
aufrufe = []


def spion(ausfall, gesamt):
    """Merkt sich jeden Aufruf und rechnet dann wie die echte Funktion."""
    aufrufe.append((ausfall, gesamt))
    return original_verfuegbarkeit(ausfall, gesamt)


try:
    verfuegbarkeit = spion
    ziel_erreicht(30, 43200, 99.9)
finally:
    verfuegbarkeit = original_verfuegbarkeit
if aufrufe:
    hinweis = "Tipp: Geben Sie verfuegbarkeit die Werte ausfall und gesamt in dieser Reihenfolge weiter."
else:
    hinweis = "Tipp: Rechnen Sie in ziel_erreicht nicht selbst, sondern benutzen Sie das Ergebnis von verfuegbarkeit(ausfall, gesamt)."
if aufrufe:
    meldung = (
        f"ziel_erreicht(30, 43200, 99.9) hat verfuegbarkeit mit {aufrufe!r} aufgerufen, erwartet war ein Aufruf "
        "mit den Werten 30 und 43200."
    )
else:
    meldung = "ziel_erreicht(30, 43200, 99.9) ruft verfuegbarkeit nicht auf."
assert aufrufe and set(aufrufe) == {(30, 43200)}, meldung + "\n" + hinweis

# Die Ausgabe des Programms stimmt
assert vergleichbar(AUSGABE) == vergleichbar("99.93055555555556\nTrue"), f"Erwartete Ausgabe:\n99.93055555555556\nTrue\nIhr Programm:\n{AUSGABE}"

# Viele zufällige Monate: Verfügbarkeit
zufall = Zufall(2008)
for _ in range(500):
    gesamt = zufall.randint(1, 10**6)
    ausfall = zufall.randint(0, gesamt)
    # Vergleichsrechnung über den Anteil der Ausfallzeit: 100 Prozent minus Ausfall in Prozent
    erwartet = 100 - ausfall * 100 / gesamt
    ergebnis = verfuegbarkeit(ausfall, gesamt)
    assert ergebnis is not None and abs(ergebnis - erwartet) < 0.000001, (
        f"verfuegbarkeit({ausfall}, {gesamt}) ergibt {ergebnis!r}, erwartet war etwa {erwartet}."
    )

# Viele zufällige Monate: Ziel erreicht oder nicht
for _ in range(500):
    gesamt = zufall.randint(1, 10**6)
    ausfall = zufall.randint(0, gesamt // 50)
    ziel = round(zufall.uniform(98, 100), 2)
    erwartet = 100 - ausfall * 100 / gesamt >= ziel
    # Fälle, in denen die Verfügbarkeit fast genau das Ziel ist, hängen von Rundungsfehlern ab
    if abs(100 - ausfall * 100 / gesamt - ziel) < 0.000001:
        continue
    ergebnis = ziel_erreicht(ausfall, gesamt, ziel)
    assert ergebnis is erwartet, f"ziel_erreicht({ausfall}, {gesamt}, {ziel}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Eine Minute Ausfall bei 10**6 Minuten geht nicht verloren
ergebnis = verfuegbarkeit(1, 10**6)
assert ergebnis is not None and abs(ergebnis - 99.9999) < 0.000001, (
    f"verfuegbarkeit(1, 1000000) ergibt {ergebnis!r}, erwartet war 99.9999."
)

# Kleine Unterschiede zum Ziel bei 10**6 Minuten werden erkannt
for ausfall, ziel, erwartet in [(1, 99.9998, True), (2, 99.99985, False)]:
    ergebnis = ziel_erreicht(ausfall, 10**6, ziel)
    assert ergebnis is erwartet, f"ziel_erreicht({ausfall}, 1000000, {ziel}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Ziel 100 ist ohne Ausfall erreicht
ergebnis = ziel_erreicht(0, 1, 100)
assert ergebnis is True, f"ziel_erreicht(0, 1, 100) ergibt {ergebnis!r}, erwartet war True (100 Prozent verfügbar)."

# Ziel 0 ist auch bei völligem Ausfall erreicht
ergebnis = ziel_erreicht(1, 1, 0)
assert ergebnis is True, f"ziel_erreicht(1, 1, 0) ergibt {ergebnis!r}, erwartet war True (0 Prozent ist mindestens 0)."

# Bei völligem Ausfall wird jedes Ziel über 0 verfehlt
ergebnis = ziel_erreicht(1, 1, 0.5)
assert ergebnis is False, f"ziel_erreicht(1, 1, 0.5) ergibt {ergebnis!r}, erwartet war False (0 Prozent verfügbar)."
