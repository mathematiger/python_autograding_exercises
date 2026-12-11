# Automatisch erzeugt aus lehrkraft/muster/3_004_bubble_sort.py - nicht von Hand ändern.
# vorlage-hash: aa971dced0e1d3e3
# text-hash: af2fd250e00928cc
# thema: algorithmen
# inhalt: Bubble Sort mit Abbruch

# Das Beispiel aus der Aufgabe wird sortiert
fristen = [30, 7, 365, 90]
sortiere(fristen)
if fristen == [30, 7, 365, 90]:
    hinweis = "Tipp: Die Liste ist unverändert. Die Funktion soll die übergebene Liste selbst verändern, nicht eine neue zurückgeben."
else:
    hinweis = "Tipp: Gehen Sie das Beispiel aus dem Hintergrund Durchgang für Durchgang durch und vergleichen Sie mit Ihrer Liste."
assert fristen == [7, 30, 90, 365], (
    f"Nach sortiere([30, 7, 365, 90]) ist die Liste {fristen}, erwartet war [7, 30, 90, 365].\n{hinweis}"
)

# Gleiche Fristen führen nicht zu einer Endlosschleife
liste = [30, 30, 7, 30]
sortiere(liste)
assert liste == [7, 30, 30, 30], f"Nach sortiere([30, 30, 7, 30]) ist die Liste {liste}, erwartet war [7, 30, 30, 30]."

# Weitere Listen (nicht fest hinschreiben!)
for vorher, nachher in [([3, 1, 2], [1, 2, 3]), ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5])]:
    liste = list(vorher)
    sortiere(liste)
    assert liste == nachher, f"Nach sortiere({vorher}) ist die Liste {liste}, erwartet war {nachher}."

# Eine schon sortierte Liste bleibt sortiert
liste = [1, 2, 3, 4]
sortiere(liste)
assert liste == [1, 2, 3, 4], f"Nach sortiere([1, 2, 3, 4]) ist die Liste {liste}, erwartet war [1, 2, 3, 4]."

# Eine Liste mit zwei Elementen
liste = [2, 1]
sortiere(liste)
assert liste == [1, 2], f"Nach sortiere([2, 1]) ist die Liste {liste}, erwartet war [1, 2]."

# Gleiche Fristen bleiben beide erhalten
liste = [180, 14, 90, 3650, 14, 30]
sortiere(liste)
assert liste == [14, 14, 30, 90, 180, 3650], (
    f"Nach sortiere([180, 14, 90, 3650, 14, 30]) ist die Liste {liste}, erwartet war [14, 14, 30, 90, 180, 3650]."
)

# Das kleinste Element ganz hinten wandert bis nach vorn
liste = [4, 3, 2, 0]
sortiere(liste)
assert liste == [0, 2, 3, 4], (
    f"Nach sortiere([4, 3, 2, 0]) ist die Liste {liste}, erwartet war [0, 2, 3, 4].\n"
    "Tipp: Ein Durchgang allein reicht nicht; wiederholen Sie die Durchgänge, bis nichts mehr getauscht wird."
)

# Eine leere Liste bleibt leer
liste = []
sortiere(liste)
assert liste == [], f"Nach sortiere([]) ist die Liste {liste}, erwartet war []."

# Eine Liste mit einem Element bleibt, wie sie ist
liste = [365]
sortiere(liste)
assert liste == [365], f"Nach sortiere([365]) ist die Liste {liste}, erwartet war [365]."

# Eine längere Liste wird richtig sortiert
liste = [(7 * zahl) % 31 for zahl in range(31)]
sortiere(liste)
assert liste == list(range(31)), (
    f"Eine gemischte Liste der Zahlen 0 bis 30 ergibt nach sortiere {liste}, erwartet war [0, 1, 2, …, 30]."
)

# Viele zufällige Listen, auch mit gleichen Fristen (nicht fest hinschreiben!)
zufall = Zufall(3004)
for runde in range(400):
    vorher = [zufall.choice([0, 7, 14, 30, 90, 365, 3650]) for _ in range(runde // 20)]
    liste = list(vorher)
    sortiere(liste)
    assert liste == sorted(vorher), f"Nach sortiere({vorher}) ist die Liste {liste}, erwartet war {sorted(vorher)}."

# 1000 zufällige Fristen werden sortiert
vorher = [zufall.randint(0, 3650) for _ in range(1000)]
liste = list(vorher)
sortiere(liste)
erwartet = sorted(vorher)
falsch = [k for k in range(len(erwartet)) if k >= len(liste) or liste[k] != erwartet[k]]
assert liste == erwartet, (
    f"Eine Liste mit 1000 zufälligen Fristen von 0 bis 3650 ist nach sortiere nicht sortiert: Ihre Liste hat "
    f"{len(liste)} Einträge, erwartet waren 1000"
    + (f"; an Index {falsch[0]} steht {liste[falsch[0]] if falsch[0] < len(liste) else 'nichts'}, erwartet war {erwartet[falsch[0]]}." if falsch else ".")
)

# sorted(...) wird nicht benutzt
assert not verwendet("sorted"), "Benutzen Sie nicht sorted(...), sondern sortieren Sie selbst mit Schleifen."

# liste.sort() wird nicht benutzt, auch nicht auf einer Kopie
assert not verwendet("sort"), "Benutzen Sie nicht .sort(), sondern sortieren Sie selbst mit Schleifen."


# Diese Liste zählt Lesezugriffe
class Messliste(list):
    """Liste, die mitzählt, wie oft ein Element gelesen wird."""

    def __init__(self, werte):
        """Übernimmt die Werte und setzt den Zähler zurück."""
        super().__init__(werte)
        self.lesezugriffe = 0

    def __getitem__(self, index):
        """Liest das Element und zählt mit."""
        self.lesezugriffe += 1
        return super().__getitem__(index)


# Eine schon sortierte Liste ist nach einem Durchgang fertig
messliste = Messliste(range(1000))
sortiere(messliste)
assert messliste.lesezugriffe <= 10 * 1000, (
    f"Für eine schon sortierte Liste mit 1000 Fristen hat Ihre Funktion {messliste.lesezugriffe}-mal ein Element "
    "gelesen; ein einziger Durchgang braucht nur einige Tausend, erlaubt sind höchstens 10 000.\n"
    "Tipp: Merken Sie sich in einer Variablen wie getauscht, ob im Durchgang etwas getauscht wurde, "
    "und hören Sie auf, sobald ein Durchgang ohne Tausch bleibt."
)

# Bei einer schon sortierten Liste hört die Funktion nach einem Durchgang auf
_, schritte = zaehle_schritte(sortiere, list(range(1000)))
assert schritte <= 20000, (
    f"Für eine schon sortierte Liste mit 1000 Fristen hat Ihre Funktion {schritte} Zeilen ausgeführt; "
    "ein einziger Durchgang braucht nur einige Tausend.\n"
    "Tipp: Hören Sie auf, sobald ein Durchgang ohne Tausch bleibt, statt immer len(liste) - 1 Durchgänge zu machen."
)

# Eine fast sortierte Liste ist nach zwei Durchgängen fertig
messliste = Messliste([0, 2, 1] + list(range(3, 1000)))
sortiere(messliste)
assert list(messliste) == list(range(1000)) and messliste.lesezugriffe <= 20 * 1000, (
    f"Für eine Liste mit 1000 Fristen, in der nur zwei Nachbarn vertauscht sind, hat Ihre Funktion "
    f"{messliste.lesezugriffe}-mal ein Element gelesen; zwei Durchgänge brauchen nur einige Tausend, erlaubt sind höchstens 20 000.\n"
    "Tipp: Nach dem ersten Durchgang ist die Liste sortiert, der zweite tauscht nichts mehr, dann ist Schluss."
)

# Jeder Durchgang geht die ganze Liste durch (rückwärts sortiert: O(n²), nicht mehr)
messliste = Messliste(range(100, 0, -1))
sortiere(messliste)
if list(messliste) != list(range(1, 101)):
    meldung = f"Nach sortiere([100, 99, …, 1]) ist die Liste nicht sortiert, sie beginnt mit {list(messliste)[:5]}."
else:
    meldung = (
        f"Für die rückwärts sortierte Liste [100, 99, …, 1] hat Ihre Funktion {messliste.lesezugriffe}-mal ein "
        "Element gelesen; etwa 100 Durchgänge brauchen höchstens 60 000.\n"
        "Tipp: Beginnen Sie nach einem Tausch nicht wieder von vorn (etwa mit break), sondern gehen Sie im selben "
        "Durchgang weiter bis ans Ende der Liste."
    )
assert list(messliste) == list(range(1, 101)) and messliste.lesezugriffe <= 60000, meldung

# Eine kleine Zahl ganz hinten wird mitsortiert
messliste = Messliste(list(range(1, 200)) + [0])
sortiere(messliste)
assert list(messliste) == list(range(200)), (
    f"Nach sortiere([1, 2, …, 199, 0]) ist die Liste nicht sortiert, sie beginnt mit {list(messliste)[:5]}.\n"
    "Tipp: Wiederholen Sie die Durchgänge, bis ein Durchgang nichts mehr tauscht."
)

# Es ist wirklich Bubble Sort: Die kleine Zahl ganz hinten wandert pro Durchgang nur einen Platz nach vorn
sortiert = list(messliste) == list(range(200))
assert sortiert and messliste.lesezugriffe >= 10000, (
    "Die Liste [1, 2, …, 199, 0] ist nach sortiere nicht sortiert (siehe den Test davor)."
    if not sortiert
    else (
        f"Für die Liste [1, 2, …, 199, 0] hat Ihre Funktion nur {messliste.lesezugriffe}-mal ein Element gelesen. "
        "Bubble Sort braucht hier fast 200 Durchgänge von vorn nach hinten, weil die 0 in jedem Durchgang nur "
        "einen Platz nach vorn rückt, also Zehntausende Lesezugriffe.\n"
        "Tipp: Ihre Lösung ist ein anderes Sortierverfahren (etwa Insertion Sort oder Durchgänge auch von hinten "
        "nach vorn). Gehen Sie in jedem Durchgang die ganze Liste von vorn nach hinten durch und vergleichen Sie "
        "Nachbarn."
    )
)
