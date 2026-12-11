# Automatisch erzeugt aus lehrkraft/muster/3_002_binaere_suche.py - nicht von Hand ändern.
# vorlage-hash: a4a099307444832a
# text-hash: 722d5f78f208eb96
# thema: algorithmen
# inhalt: Binäre Suche

# Das Beispiel aus der Aufgabe: 23 steht an Index 3
ergebnis = binaere_suche([3, 8, 15, 23, 42], 23)
assert ergebnis == 3, f"binaere_suche([3, 8, 15, 23, 42], 23) ergibt {ergebnis!r}, erwartet war 3."

# Element in der Mitte und daneben wird gefunden
for gesucht, erwartet in [(15, 2), (8, 1)]:
    ergebnis = binaere_suche([3, 8, 15, 23, 42], gesucht)
    hinweis = ""
    if ergebnis == -1:
        hinweis = "\nTipp: Die Schleife muss laufen, solange links <= rechts; bei links == rechts bleibt ein Element übrig."
    assert ergebnis == erwartet, (
        f"binaere_suche([3, 8, 15, 23, 42], {gesucht}) ergibt {ergebnis!r}, erwartet war {erwartet}.{hinweis}"
    )


def suche_mit_tipp(liste, gesucht, erwartet):
    """Ruft binaere_suche auf und gibt die Meldung für den Fehlerfall zurück (bei IndexError mit Tipp)."""
    try:
        ergebnis = binaere_suche(liste, gesucht)
    except IndexError:
        return (
            f"binaere_suche({liste}, {gesucht}) bricht mit IndexError ab (Zugriff hinter das Listenende), "
            f"erwartet war {erwartet}.\nTipp: Der letzte gültige Index ist len(liste) - 1; beginnen Sie mit "
            "rechts = len(liste) - 1."
        )
    if ergebnis == erwartet:
        return ""
    return f"binaere_suche({liste}, {gesucht}) ergibt {ergebnis!r}, erwartet war {erwartet}."


TIPP_RAND = "Tipp: Der Bereich reicht von 0 bis len(liste) - 1, und die Schleife läuft, solange links <= rechts."

# Das erste Element wird gefunden
ergebnis = binaere_suche([3, 8, 15, 23, 42], 3)
assert ergebnis == 0, f"binaere_suche([3, 8, 15, 23, 42], 3) ergibt {ergebnis!r}, erwartet war 0.\n" + TIPP_RAND

# Das letzte Element wird gefunden
meldung = suche_mit_tipp([3, 8, 15, 23, 42], 42, 4)
assert not meldung, meldung + ("" if "IndexError" in meldung else "\n" + TIPP_RAND)

# Nicht vorhandene Werte ergeben -1, auch kleiner oder größer als alle
for gesucht in [10, 1, 50, 24]:
    meldung = suche_mit_tipp([3, 8, 15, 23, 42], gesucht, -1)
    assert not meldung, meldung

# Eine leere Liste ergibt -1
meldung = suche_mit_tipp([], 5, -1)
assert not meldung, meldung

# Liste mit einem Element
for liste, gesucht, erwartet in [([7], 7, 0), ([7], 3, -1), ([7], 9, -1)]:
    meldung = suche_mit_tipp(liste, gesucht, erwartet)
    assert not meldung, meldung

# Jede Nummer in einer längeren Liste wird gefunden
regal = list(range(0, 300, 3))
for index in range(len(regal)):
    ergebnis = binaere_suche(regal, regal[index])
    assert ergebnis == index, f"In list(range(0, 300, 3)) ergibt die Suche nach {regal[index]} {ergebnis!r}, erwartet war {index}."

# Bei 1000 Einträgen reichen wenige Zugriffe (binäre statt linearer Suche)
messliste = Zaehlliste(list(range(1000)))
for gesucht in [0, 499, 998, 999, 1000, 10**9]:
    binaere_suche(messliste, gesucht)
assert messliste.lesezugriffe <= 6 * 40, (
    f"Für sechs Suchen in einer Liste mit 1000 Einträgen hat Ihre Funktion {messliste.lesezugriffe}-mal ein Element "
    "gelesen, erlaubt sind höchstens 240 (etwa 10 Halbierungen pro Suche, je bis zu viermal liste[mitte]).\n"
    "Tipp: Halbieren Sie den Suchbereich in jedem Schritt, statt alle Elemente durchzugehen. Slicing wie "
    "liste[mitte:] kopiert und liest dabei alle Elemente; verschieben Sie stattdessen die Indizes links und rechts."
)

# Viele zufällige sortierte Listen (nicht fest hinschreiben!)
zufall = Zufall(3002)
for runde in range(600):
    liste = sorted(zufall.sample(range(0, 120), runde // 30))
    gesucht = zufall.randint(0, 125)
    erwartet = liste.index(gesucht) if gesucht in liste else -1
    meldung = suche_mit_tipp(liste, gesucht, erwartet)
    assert not meldung, meldung

# Eine Million Nummern: Jede Suche kommt mit wenigen Zugriffen aus
messliste = Zaehlliste(range(0, 10**9, 1000))
for gesucht, erwartet in [
    (0, 0),
    (10**9 - 1000, 999999),
    (1000 * 123456, 123456),
    (1, -1),
    (10**9, -1),
]:
    vorher = messliste.lesezugriffe
    ergebnis = binaere_suche(messliste, gesucht)
    zugriffe = messliste.lesezugriffe - vorher
    assert ergebnis == erwartet and zugriffe <= 100, (
        f"In list(range(0, 10**9, 1000)) mit einer Million Nummern ergibt die Suche nach {gesucht} "
        f"{ergebnis!r} nach {zugriffe} angesehenen Elementen; erwartet war {erwartet} nach höchstens 100.\n"
        "Tipp: Bei O(log n) reichen für eine Million Einträge etwa 20 Halbierungen des Suchbereichs."
    )
