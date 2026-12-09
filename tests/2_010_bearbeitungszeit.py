# Automatisch erzeugt aus lehrkraft/muster/2_010_bearbeitungszeit.py - nicht von Hand ändern.
# vorlage-hash: 7b146d5cfd66e598
# text-hash: 39f1eb8c536006fc
# thema: funktionen
# inhalt: Mehrere Rückgabewerte als Tupel

# Das Beispiel aus der Aufgabe: kürzeste und längste Zeit (ob Tupel oder Liste, zählt hier noch nicht)
ergebnis = kuerzeste_und_laengste([42, 95, 61, 38])
if ergebnis is None:
    hinweis = "\nTipp: Ihre Funktion gibt nichts zurück. Fehlt das return?"
elif isinstance(ergebnis, (tuple, list)) and list(ergebnis) == [95, 38]:
    hinweis = "\nTipp: Die Reihenfolge ist vertauscht. Die kürzeste Zeit kommt zuerst."
elif isinstance(ergebnis, (tuple, list)) and len(ergebnis) == 2 and ergebnis[0] == 0:
    hinweis = "\nTipp: Keine Zeit ist 0. Starten Sie die Suche mit zeiten[0], nicht mit 0."
else:
    hinweis = ""
assert isinstance(ergebnis, (tuple, list)) and list(ergebnis) == [38, 95], (
    f"kuerzeste_und_laengste([42, 95, 61, 38]) ergibt {ergebnis!r}, erwartet waren 38 und 95, "
    f"die kürzeste zuerst.{hinweis}"
)

# Das Beispiel aus der Aufgabe ergibt das Tupel (38, 95)
ergebnis = kuerzeste_und_laengste([42, 95, 61, 38])
if isinstance(ergebnis, list):
    hinweis = "\nTipp: Sie geben eine Liste zurück. Schreiben Sie return kuerzeste, laengste ohne eckige Klammern."
elif ergebnis == (95, 38):
    hinweis = "\nTipp: Die Reihenfolge ist vertauscht. Die kürzeste Zeit kommt zuerst."
elif ergebnis is None:
    hinweis = "\nTipp: Ihre Funktion gibt nichts zurück. Fehlt das return?"
elif isinstance(ergebnis, tuple) and len(ergebnis) == 2 and ergebnis[0] == 0:
    hinweis = "\nTipp: Keine Zeit ist 0. Starten Sie die Suche mit zeiten[0], nicht mit 0."
else:
    hinweis = ""
assert ergebnis == (38, 95) and isinstance(ergebnis, tuple), (
    f"kuerzeste_und_laengste([42, 95, 61, 38]) ergibt {ergebnis!r}, erwartet war das Tupel (38, 95).{hinweis}"
)

# Weitere Messreihen (nicht fest 38 und 95 hinschreiben; ob Tupel oder Liste, prüft der Test davor)
for zeiten, erwartet in [
    ([120, 75, 98], (75, 120)),
    ([12, 13], (12, 13)),
    ([64, 31, 31, 200, 87], (31, 200)),
    ([18.5, 22.25, 9.75], (9.75, 22.25)),
]:
    ergebnis = kuerzeste_und_laengste(zeiten)
    assert isinstance(ergebnis, (tuple, list)) and tuple(ergebnis) == erwartet, (
        f"kuerzeste_und_laengste({zeiten}) ergibt {ergebnis!r}, erwartet war {erwartet}."
    )

# Eine einzige Zeit ist zugleich die kürzeste und die längste
ergebnis = kuerzeste_und_laengste([50])
assert isinstance(ergebnis, (tuple, list)) and tuple(ergebnis) == (50, 50), f"kuerzeste_und_laengste([50]) ergibt {ergebnis!r}, erwartet war (50, 50)."

# Die Ausgabe des Programms stimmt
assert vergleichbar(AUSGABE) == vergleichbar("Kürzeste Zeit: 38 s\nLängste Zeit: 95 s"), (
    f"Erwartete Ausgabe:\nKürzeste Zeit: 38 s\nLängste Zeit: 95 s\nIhr Programm:\n{AUSGABE}"
)

# Viele zufällige Messreihen
zufall = Zufall(2009)
for _ in range(500):
    zeiten = [zufall.randint(1, 3600) for _ in range(zufall.randint(1, 8))]
    # Vergleichsrechnung: Nach dem Sortieren steht die kürzeste Zeit vorn, die längste hinten.
    sortiert = sorted(zeiten)
    erwartet = (sortiert[0], sortiert[-1])
    ergebnis = kuerzeste_und_laengste(zeiten)
    assert isinstance(ergebnis, (tuple, list)) and tuple(ergebnis) == erwartet, (
        f"kuerzeste_und_laengste({zeiten}) ergibt {ergebnis!r}, erwartet war {erwartet}."
    )

# An den Grenzen: 1000 Zeiten, die kleinste und die größte ganz vorn oder ganz hinten
for zeiten, erwartet in [
    (list(range(1000, 0, -1)), (1, 1000)),
    ([3600] + [100] * 998 + [0.5], (0.5, 3600)),
    ([0.25] + [1800] * 998 + [3600], (0.25, 3600)),
    ([3600] * 1000, (3600, 3600)),
]:
    ergebnis = kuerzeste_und_laengste(zeiten)
    assert isinstance(ergebnis, (tuple, list)) and tuple(ergebnis) == erwartet, (
        f"Bei 1000 Zeiten, die mit {zeiten[0]} beginnen und mit {zeiten[-1]} enden, ergibt kuerzeste_und_laengste {ergebnis!r}, "
        f"erwartet war {erwartet}."
    )
