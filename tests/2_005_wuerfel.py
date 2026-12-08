# Automatisch erzeugt aus lehrkraft/muster/2_005_wuerfel.py - nicht von Hand ändern.
# vorlage-hash: 4e1e9763342b828e
# text-hash: 9199b0878c2c7190
# thema: algorithmen
# inhalt: Raten und Prüfen

# 27 Klötze ergeben einen Würfel mit Kantenlänge 3
ergebnis = kantenlaenge(27)
if ergebnis == -1 and kantenlaenge(8) == -1 and verwendet("while"):
    # Fehlerbild von while k * k * k <= anzahl: k läuft eins zu weit, und auch Würfelzahlen ergeben -1
    hinweis = (
        "\nTipp: Ihre Funktion liefert auch für Würfelzahlen -1. Läuft die Schleife einen Schritt zu weit? "
        "Mit while k * k * k < anzahl (nicht <=) bleibt k beim ersten Würfel stehen, der groß genug ist."
    )
else:
    hinweis = ""
assert ergebnis == 3, f"kantenlaenge(27) ergibt {ergebnis!r}, erwartet war 3.{hinweis}"

# Weitere Würfelzahlen (nicht fest 3 hinschreiben!)
for anzahl, erwartet in [(1, 1), (8, 2), (64, 4), (1000, 10), (1000000, 100)]:
    ergebnis = kantenlaenge(anzahl)
    assert ergebnis == erwartet, f"kantenlaenge({anzahl}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Geht es nicht auf, kommt -1 heraus
for anzahl in [2, 9, 26, 28, 30, 999]:
    ergebnis = kantenlaenge(anzahl)
    assert ergebnis == -1, (
        f"kantenlaenge({anzahl}) ergibt {ergebnis!r}, erwartet war -1, weil {anzahl} keine Würfelzahl ist.\n"
        "Tipp: Prüfen Sie nach der Schleife, ob k * k * k genau gleich anzahl ist."
    )

# Null Klötze ergeben Kantenlänge 0
ergebnis = kantenlaenge(0)
if kantenlaenge(1) == 1:
    hinweis = "Tipp: Fangen Sie beim Raten mit k = 0 an, nicht mit 1."
else:
    hinweis = "Tipp: Bei anzahl = 0 ist schon k = 0 groß genug; prüfen Sie die Bedingung Ihrer Schleife."
assert ergebnis == 0, f"kantenlaenge(0) ergibt {ergebnis!r}, erwartet war 0 (0 * 0 * 0 = 0).\n{hinweis}"

# Es wird mit einer Schleife geraten
assert verwendet("while") or verwendet("for"), "Raten Sie die Kantenlänge mit einer Schleife."

# Viele zufällige Anzahlen, Würfelzahlen und knapp daneben
zufall = Zufall(2005)
wuerfelzahlen = {k * k * k: k for k in range(101)}
for durchlauf in range(200):
    if durchlauf % 2 == 0:
        anzahl = zufall.randint(0, 10**4)
    else:
        anzahl = max(zufall.randint(0, 21) ** 3 + zufall.randint(-1, 1), 0)
    erwartet = wuerfelzahlen.get(anzahl, -1)
    ergebnis = kantenlaenge(anzahl)
    assert ergebnis == erwartet, f"kantenlaenge({anzahl}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Die obere Grenze 10**6 und knapp darunter
for anzahl, erwartet in [(10**6, 100), (10**6 - 1, -1), (99**3, 99), (99**3 + 1, -1)]:
    ergebnis = kantenlaenge(anzahl)
    assert ergebnis == erwartet, f"kantenlaenge({anzahl}) ergibt {ergebnis!r}, erwartet war {erwartet}."
