# Automatisch erzeugt aus lehrkraft/muster/3_001_suche.py - nicht von Hand ändern.
# vorlage-hash: 88befd78f9a19ebc
# text-hash: 994ead2fc6730e0e
# thema: algorithmen
# inhalt: Lineare Suche

# Element in der Mitte wird gefunden
ergebnis = finde([41, 7, 23, 7], 23)
if ergebnis == -1:
    hinweis = "\nTipp: Das return -1 gehört hinter die Schleife, nicht als else in sie hinein."
else:
    hinweis = ""
assert ergebnis == 2, f"finde([41, 7, 23, 7], 23) ergibt {ergebnis!r}, erwartet war 2.{hinweis}"

# Erstes Vorkommen zählt
assert finde([41, 7, 23, 7], 7) == 1, (
    f"finde([41, 7, 23, 7], 7) ergibt {finde([41, 7, 23, 7], 7)!r}, erwartet war 1 (das erste Vorkommen)."
)

# Element am Anfang und am Ende
for liste, gesucht, erwartet in [([5, 6, 7], 5, 0), ([5, 6, 7], 7, 2)]:
    ergebnis = finde(liste, gesucht)
    hinweis = ""
    if ergebnis == -1 and erwartet == 2:
        hinweis = "\nTipp: Läuft Ihre Schleife bis zum letzten Index, also über range(len(liste))?"
    assert ergebnis == erwartet, f"finde({liste}, {gesucht}) ergibt {ergebnis!r}, erwartet war {erwartet}.{hinweis}"

# Nicht vorhanden ergibt -1
assert finde([41, 7, 23, 7], 99) == -1, (
    f"finde([41, 7, 23, 7], 99) ergibt {finde([41, 7, 23, 7], 99)!r}, erwartet war -1.\n"
    "Tipp: Das return -1 gehört hinter die Schleife, nicht in sie hinein."
)

# Leere Liste ergibt -1
assert finde([], 5) == -1, (
    f"finde([], 5) ergibt {finde([], 5)!r}, erwartet war -1.\nTipp: Nach der Schleife fehlt vielleicht return -1."
)

# Funktioniert auch mit Texten
assert finde(["a", "b"], "b") == 1, f'finde(["a", "b"], "b") ergibt {finde(["a", "b"], "b")!r}, erwartet war 1.'

# Eine Schleife wird benutzt, nicht liste.index
assert verwendet("for") or verwendet("while"), "Suchen Sie mit einer Schleife, nicht mit liste.index(...)."

# Die fertige Methode liste.index wird nicht benutzt
assert not verwendet("index"), "Ihr Code benutzt liste.index(...). Suchen Sie stattdessen selbst mit einer Schleife."

# Viele zufällige Regale, auch mit doppelten Nummern (nicht fest hinschreiben!)
zufall = Zufall(3001)
for runde in range(500):
    liste = [zufall.randint(0, 9) for _ in range(runde // 25)]
    gesucht = zufall.randint(0, 11)
    erwartet = liste.index(gesucht) if gesucht in liste else -1
    ergebnis = finde(liste, gesucht)
    assert ergebnis == erwartet, f"finde({liste}, {gesucht}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Ein volles Regal mit 10 000 Büchern (Nummern 19998, 19996, …, 0)
regal = list(range(19998, -1, -2))
for gesucht, erwartet in [(19998, 0), (10000, 4999), (0, 9999), (7, -1), (999999, -1)]:
    ergebnis = finde(regal, gesucht)
    assert ergebnis == erwartet, (
        f"In list(range(19998, -1, -2)) ergibt finde(..., {gesucht}) {ergebnis!r}, erwartet war {erwartet}."
    )

# Beim ersten Treffer ist Schluss
messliste = Zaehlliste(range(10000))
try:
    ergebnis = finde(messliste, 20)
    meldung = (
        f"Die Suche nach 20 in einer Liste mit den Zahlen 0 bis 9999 ergibt {ergebnis!r} und hat "
        f"{messliste.lesezugriffe} Elemente angesehen; erwartet waren 20 und nur wenige angesehene Elemente "
        "(21 genügen).\nTipp: Geben Sie den Index mit return zurück, sobald Sie ihn gefunden haben, statt weiterzusuchen."
    )
except AttributeError as fehler:
    # Die Messliste kennt nur Zugriffe über den Index, keine Listenmethoden wie index oder count
    ergebnis = None
    meldung = (
        f"Mit einer Messliste (sie zählt die angesehenen Elemente) bricht finde ab: {fehler}.\n"
        "Tipp: Gehen Sie die Liste mit einer Schleife und liste[index] durch statt mit Listenmethoden wie liste.index(...)."
    )
assert ergebnis == 20 and messliste.lesezugriffe <= 50, meldung
