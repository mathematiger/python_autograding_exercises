# Automatisch erzeugt aus lehrkraft/muster/4_013_leitungsauslastung.py - nicht von Hand ändern.
# vorlage-hash: 94b382d275726fda
# text-hash: 75625a5c76e44656
# thema: datenanalyse
# inhalt: numpy: Achsen und Broadcasting

def beispiel():
    """Liefert frische Kopien von verkehr und bandbreite aus der Aufgabe."""
    return np.array([[200, 850, 400], [90, 100, 95]], dtype=np.int64), np.array([1000, 100], dtype=np.int64)


def gleich(ergebnis, erwartet):
    """True, wenn ergebnis ein numpy-Array ist, das bis auf Rundungsfehler die verschachtelte Liste erwartet hat."""
    if not isinstance(ergebnis, np.ndarray):
        return False
    soll = np.array(erwartet, dtype=float)
    return ergebnis.shape == soll.shape and bool(np.allclose(ergebnis, soll, rtol=0, atol=1e-9))


def als_liste(ergebnis):
    """Zeigt ein Ergebnis für die Fehlermeldung als Liste, falls es ein Array ist."""
    if isinstance(ergebnis, np.ndarray):
        return f"array({ergebnis.tolist()})"
    return repr(ergebnis)


def als_python_liste(ergebnis):
    """Macht aus einem Array eine Liste, damit der Inhalt auch bei falschem Typ verglichen werden kann."""
    if isinstance(ergebnis, np.ndarray):
        return ergebnis.tolist()
    return ergebnis


def schritte_oder_fehler(funktion, *argumente):
    """Wie zaehle_schritte; ein ValueError (Formen passen nicht) wird zum Ergebnis, mit 0 Schritten."""
    try:
        return zaehle_schritte(funktion, *argumente)
    except ValueError as fehler:
        return fehler, 0


def versuche(funktion, *argumente):
    """Ruft funktion auf; ein ValueError (Formen passen beim Broadcasting nicht) wird zum Ergebnis."""
    try:
        return funktion(*argumente)
    except ValueError as fehler:
        return fehler


verkehr, bandbreite = beispiel()

# spitzen: eine Zahl pro Leitung
ergebnis = spitzen(verkehr)
assert gleich(ergebnis, [850, 100]), (
    f"spitzen(verkehr) ergibt {als_liste(ergebnis)}, erwartet war array([850, 100]), der höchste Wert jeder Zeile.\n"
    "Tipp: Mit axis=0 bekommen Sie eine Zahl pro Spalte, mit axis=1 eine Zahl pro Zeile."
)

# stundenmittel: eine Zahl pro Stunde
ergebnis = stundenmittel(verkehr)
assert gleich(ergebnis, [145.0, 475.0, 247.5]), (
    f"stundenmittel(verkehr) ergibt {als_liste(ergebnis)}, erwartet war array([145., 475., 247.5]), der "
    "Mittelwert jeder Spalte.\nTipp: Achse 0 läuft die Zeilen hinunter; mean(axis=0) fasst sie zusammen."
)

# auslastung: Bandbreite je Zeile, nicht je Spalte
try:
    ergebnis = auslastung(verkehr, bandbreite)
except ValueError as fehler:
    ergebnis = fehler
assert gleich(ergebnis, [[20.0, 85.0, 40.0], [90.0, 100.0, 95.0]]), (
    f"auslastung(verkehr, bandbreite) ergibt {als_liste(ergebnis)}, erwartet war "
    "array([[20., 85., 40.], [90., 100., 95.]]).\n"
    "Tipp: bandbreite hat die Form (2,) und passt so nur zu den Spalten. Als Spalte der Form (2, 1), "
    "bandbreite[:, np.newaxis], wird sie je Zeile verrechnet."
)

# auslastung bei einem quadratischen Array: hier passen auch die falschen Formen, rechnen aber falsch
verkehr_quadrat = np.array([[10, 20, 30], [10, 20, 30], [10, 20, 30]], dtype=np.int64)
bandbreite_quadrat = np.array([10, 100, 1000], dtype=np.int64)
ergebnis = auslastung(verkehr_quadrat, bandbreite_quadrat)
erwartet = [[100.0, 200.0, 300.0], [10.0, 20.0, 30.0], [1.0, 2.0, 3.0]]
assert gleich(ergebnis, erwartet), (
    f"Bei drei Leitungen und drei Stunden ergibt auslastung({verkehr_quadrat.tolist()}, "
    f"{bandbreite_quadrat.tolist()}) {als_liste(ergebnis)}, erwartet war array({erwartet}).\n"
    "Tipp: Ohne np.newaxis teilt numpy jede Spalte durch eine andere Bandbreite, nicht jede Zeile."
)

# ueberlastet aus dem Beispiel (schwelle 90 und 80)
for schwelle, erwartet in [(90, [1]), (80, [0, 1])]:
    ergebnis = als_python_liste(versuche(ueberlastet, verkehr, bandbreite, schwelle))
    assert ergebnis == erwartet, (
        f"ueberlastet(verkehr, bandbreite, {schwelle}) ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: Eine Leitung zählt, wenn ihre Auslastung in mindestens einer Stunde größer als die Schwelle ist."
    )

# ueberlastet knapp unter der höchsten Auslastung: schwelle 99
for schwelle, erwartet in [(99, [1])]:
    ergebnis = als_python_liste(versuche(ueberlastet, verkehr, bandbreite, schwelle))
    assert ergebnis == erwartet, (
        f"ueberlastet(verkehr, bandbreite, {schwelle}) ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: Leitung 1 hat in Stunde 1 genau 100 Prozent, das liegt über 99."
    )

# ueberlastet genau auf der höchsten Auslastung: 100 Prozent liegen nicht über 100
for schwelle, erwartet in [(100, [])]:
    ergebnis = als_python_liste(versuche(ueberlastet, verkehr, bandbreite, schwelle))
    assert ergebnis == erwartet, (
        f"ueberlastet(verkehr, bandbreite, {schwelle}) ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: „über schwelle“ heißt echt größer, also > und nicht >=."
    )

# ueberlastet mit schwelle 0 und 1000
for schwelle, erwartet in [(0, [0, 1]), (1000, [])]:
    ergebnis = als_python_liste(versuche(ueberlastet, verkehr, bandbreite, schwelle))
    assert ergebnis == erwartet, (
        f"ueberlastet(verkehr, bandbreite, {schwelle}) ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: Bei schwelle 0 zählt jede Leitung mit etwas Verkehr, bei 1000 keine aus dem Beispiel."
    )

# ueberlastet gibt eine Python-Liste von ganzen Zahlen zurück
ergebnis = versuche(ueberlastet, verkehr, bandbreite, 80)
assert type(ergebnis) is list, (
    f"ueberlastet(verkehr, bandbreite, 80) ergibt {ergebnis!r} vom Typ {type(ergebnis).__name__}, "
    "erwartet war die Python-Liste [0, 1].\nTipp: .tolist() macht aus einem Array eine Liste."
)

# Die Nummern in der Liste von ueberlastet sind Python-Zahlen (int), keine numpy-Zahlen
ergebnis = versuche(ueberlastet, verkehr, bandbreite, 80)
typen = [type(nummer).__name__ for nummer in ergebnis] if isinstance(ergebnis, list) else []
assert isinstance(ergebnis, list) and all(typ == "int" for typ in typen), (
    f"ueberlastet(verkehr, bandbreite, 80) ergibt eine Liste mit Einträgen vom Typ {typen}, erwartet waren "
    "Python-Zahlen vom Typ int.\n"
    "Tipp: list(array) lässt jede Zahl ein numpy-Wert (np.int64); .tolist() macht daraus echte Python-Zahlen."
)

# ueberlastet vergleicht ganzzahlig: 7 Mbit/s auf 100 Mbit/s sind genau 7 Prozent, nicht über 7
ergebnis = als_python_liste(versuche(ueberlastet, np.array([[7]], dtype=np.int64), np.array([100], dtype=np.int64), 7))
assert ergebnis == [], (
    f"Bei verkehr = [[7]], bandbreite = [100] und schwelle 7 ergibt ueberlastet {ergebnis!r}, erwartet war [], "
    "weil genau 7 Prozent nicht über 7 Prozent liegen.\n"
    + (
        "Tipp: 7 / 100 * 100 ergibt 7.000000000000001. Vergleichen Sie ganzzahlig, verkehr * 100 mit "
        "schwelle * bandbreite je Zeile."
        if ergebnis == [0]
        else ""
    )
)

# Eine Leitung, eine Stunde: spitzen
verkehr_klein = np.array([[0]], dtype=np.int64)
bandbreite_klein = np.array([1], dtype=np.int64)
ergebnis = spitzen(verkehr_klein)
assert gleich(ergebnis, [0]), f"Bei verkehr = [[0]] ergibt spitzen {als_liste(ergebnis)}, erwartet war array([0])."

# Eine Leitung, eine Stunde: stundenmittel
ergebnis = stundenmittel(verkehr_klein)
assert gleich(ergebnis, [0]), f"Bei verkehr = [[0]] ergibt stundenmittel {als_liste(ergebnis)}, erwartet war array([0.])."

# Eine Leitung, eine Stunde: auslastung
ergebnis = versuche(auslastung, verkehr_klein, bandbreite_klein)
assert gleich(ergebnis, [[0]]), (
    f"Bei verkehr = [[0]] und bandbreite = [1] ergibt auslastung {als_liste(ergebnis)}, erwartet war array([[0.]])."
)

# Eine Leitung, eine Stunde: ueberlastet
ergebnis = als_python_liste(ueberlastet(verkehr_klein, bandbreite_klein, 0))
assert ergebnis == [], (
    f"Bei verkehr = [[0]], bandbreite = [1] und schwelle 0 ergibt ueberlastet {ergebnis!r}, erwartet war [] "
    "(0 Prozent liegen nicht über 0 Prozent)."
)

# Verkehr über der Bandbreite: auslastung
verkehr_stau = np.array([[100000]], dtype=np.int64)
ergebnis = auslastung(verkehr_stau, np.array([1], dtype=np.int64))
assert gleich(ergebnis, [[10**7]]), (
    f"Bei 100 000 Mbit/s auf einer Leitung mit 1 Mbit/s ergibt auslastung {als_liste(ergebnis)}, "
    "erwartet war array([[10000000.]])."
)

# Verkehr über der Bandbreite: ueberlastet
ergebnis = als_python_liste(ueberlastet(verkehr_stau, np.array([1]), 1000))
assert ergebnis == [0], (
    f"Bei 100 000 Mbit/s auf einer Leitung mit 1 Mbit/s und schwelle 1000 ergibt ueberlastet {ergebnis!r}, "
    "erwartet war [0]: Die Leitung ist überlastet."
)

# Die Eingaben bleiben unverändert
verkehr, bandbreite = beispiel()
versuche(spitzen, verkehr)
versuche(stundenmittel, verkehr)
versuche(auslastung, verkehr, bandbreite)
versuche(ueberlastet, verkehr, bandbreite, 50)
assert verkehr.tolist() == beispiel()[0].tolist() and bandbreite.tolist() == beispiel()[1].tolist(), (
    f"Nach den Auswertungen sind verkehr und bandbreite {verkehr.tolist()} und {bandbreite.tolist()}, "
    "erwartet war, dass sie unverändert bleiben."
)

# 300 zufällige Netze, verglichen mit einer Rechnung über verschachtelte Listen
zufall = Zufall(4013)
fehler_bei = {}  # Name der Funktion → Meldung zum ersten Netz, bei dem sie falsch rechnet
for _ in range(300):
    leitungen = zufall.randint(1, 6)
    stunden = zufall.choice([leitungen, zufall.randint(1, 6)])
    werte = [[zufall.choice([0, zufall.randint(0, 200), zufall.randint(0, 10**5)]) for _ in range(stunden)] for _ in range(leitungen)]
    breiten = [zufall.choice([1, 100, zufall.randint(1, 10**5)]) for _ in range(leitungen)]
    schwelle = zufall.choice([0, 50, 100, zufall.randint(0, 1000)])
    while any(wert * 100 == schwelle * breiten[i] for i, zeile in enumerate(werte) for wert in zeile):
        # Genau auf der Schwelle hängt das Ergebnis vom Rundungsfehler der Kommazahl ab: 7 / 100 * 100
        # ist 7.000000000000001. Dann wird eine andere Schwelle gewählt.
        schwelle = zufall.randint(0, 1000)
    erwartet_spitzen = [max(zeile) for zeile in werte]
    erwartet_mittel = [sum(zeile[s] for zeile in werte) / leitungen for s in range(stunden)]
    erwartet_last = [[wert * 100 / breiten[i] for wert in zeile] for i, zeile in enumerate(werte)]
    # Ganzzahlig verglichen, damit Rundungsfehler bei Auslastung genau an der Schwelle nichts verfälschen
    erwartet_ueber = [i for i, zeile in enumerate(werte) if any(wert * 100 > schwelle * breiten[i] for wert in zeile)]
    verkehr_test = np.array(werte, dtype=np.int64)
    bandbreite_test = np.array(breiten, dtype=np.int64)
    netz = f"verkehr = {werte}, bandbreite = {breiten} und schwelle = {schwelle}"
    pruefungen = [
        ("spitzen", versuche(spitzen, verkehr_test), erwartet_spitzen),
        ("stundenmittel", versuche(stundenmittel, verkehr_test), erwartet_mittel),
        ("auslastung", versuche(auslastung, verkehr_test, bandbreite_test), erwartet_last),
    ]
    for name, ergebnis, erwartet in pruefungen:
        if name not in fehler_bei and not gleich(ergebnis, erwartet):
            fehler_bei[name] = f"Bei {netz} ergibt {name} {als_liste(ergebnis)}, erwartet {erwartet}."
    ergebnis = versuche(ueberlastet, verkehr_test, bandbreite_test, schwelle)
    if "ueberlastet" not in fehler_bei and (not isinstance(ergebnis, list) or ergebnis != erwartet_ueber):
        fehler_bei["ueberlastet"] = f"Bei {netz} ergibt ueberlastet {als_liste(ergebnis)}, erwartet {erwartet_ueber}."

# 300 zufällige Netze: spitzen
assert "spitzen" not in fehler_bei, fehler_bei.get("spitzen")

# 300 zufällige Netze: stundenmittel
assert "stundenmittel" not in fehler_bei, fehler_bei.get("stundenmittel")

# 300 zufällige Netze: auslastung
assert "auslastung" not in fehler_bei, fehler_bei.get("auslastung")

# 300 zufällige Netze: ueberlastet
assert "ueberlastet" not in fehler_bei, fehler_bei.get("ueberlastet")

# An der oberen Grenze ohne Python-Schleife: 1000 Leitungen, 168 Stunden
verkehr_gross = (np.arange(1000 * 168, dtype=np.int64).reshape(1000, 168) * 7) % 100001
bandbreite_gross = np.arange(1, 1001, dtype=np.int64) * 100
messungen = [
    schritte_oder_fehler(spitzen, verkehr_gross),
    schritte_oder_fehler(stundenmittel, verkehr_gross),
    schritte_oder_fehler(auslastung, verkehr_gross, bandbreite_gross),
    schritte_oder_fehler(ueberlastet, verkehr_gross, bandbreite_gross, 1000),
]
erwartet_ueber = np.flatnonzero((verkehr_gross * 100 > 1000 * bandbreite_gross[:, None]).any(axis=1)).tolist()
richtig = (
    gleich(messungen[0][0], verkehr_gross.max(axis=1)),
    gleich(messungen[1][0], verkehr_gross.mean(axis=0)),
    gleich(messungen[2][0], verkehr_gross / bandbreite_gross[:, None] * 100),
    als_python_liste(messungen[3][0]) == erwartet_ueber,
)
assert all(richtig), (
    "Bei 1000 Leitungen und 168 Stunden stimmen nicht alle Ergebnisse; richtig sind "
    f"(spitzen, stundenmittel, auslastung, ueberlastet): {richtig}."
)
# An der oberen Grenze höchstens 12 ausgeführte Zeilen je Funktion
schritte = tuple(schritte for _, schritte in messungen)
assert max(schritte) <= 12, (
    f"Bei 1000 Leitungen und 168 Stunden brauchen spitzen, stundenmittel, auslastung und ueberlastet {schritte} "
    "ausgeführte Zeilen, erwartet waren je höchstens 12.\n"
    "Tipp: Mit axis und Broadcasting rechnet numpy alles auf einmal, ohne Schleife über Leitungen oder Stunden."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "[850, 100]\n[145.0, 475.0, 247.5]\n[[20.0, 85.0, 40.0], [90.0, 100.0, 95.0]]\n[1]"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
