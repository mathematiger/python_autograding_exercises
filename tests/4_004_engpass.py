# Automatisch erzeugt aus lehrkraft/muster/4_004_engpass.py - nicht von Hand ändern.
# vorlage-hash: 5b9011d939703ceb
# text-hash: 28b03662469c6e8c
# thema: klassen
# inhalt: `__lt__` und `total_ordering`

# Ein kürzerer Schritt ist kleiner als ein längerer
try:
    kleiner = Prozessschritt("Erfassen", 5) < Prozessschritt("Prüfen", 12)
    fehler = None
except TypeError as ausnahme:
    kleiner = None
    fehler = ausnahme
assert fehler is None and kleiner is True, (
    'Prozessschritt("Erfassen", 5) < Prozessschritt("Prüfen", 12) ergibt '
    f"{kleiner!r} bzw. löst {fehler!r} aus, erwartet war True.\n"
    "Tipp: Schreiben Sie die Methode __lt__ und vergleichen Sie darin zuerst die Dauer."
)

# Die Dauer entscheidet, nicht der Name (nicht nur Namen vergleichen!)
for links, rechts, erwartet in [
    (Prozessschritt("Zählen", 3), Prozessschritt("Archivieren", 20), True),
    (Prozessschritt("Archivieren", 20), Prozessschritt("Zählen", 3), False),
    (Prozessschritt("Prüfen", 12), Prozessschritt("Erfassen", 5), False),
    (Prozessschritt("Packen", 9), Prozessschritt("Packen", 10), True),
]:
    ergebnis = links < rechts
    assert ergebnis is erwartet, (
        f"{links!r} < {rechts!r} ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: Vergleichen Sie zuerst die Dauer und erst bei gleicher Dauer den Namen, "
        "also (self.dauer, self.name), nicht (self.name, self.dauer)."
    )

# Bei gleicher Dauer entscheidet der Name
for links, rechts, erwartet in [
    (Prozessschritt("Prüfen", 12), Prozessschritt("Verpacken", 12), True),
    (Prozessschritt("Verpacken", 12), Prozessschritt("Prüfen", 12), False),
]:
    ergebnis = links < rechts
    assert ergebnis is erwartet, (
        f"{links!r} < {rechts!r} ergibt {ergebnis!r}, erwartet war {erwartet}.\n"
        "Tipp: Vergleichen Sie Tupel: (self.dauer, self.name) < (other.dauer, other.name)."
    )

# Ein Schritt ist nicht kleiner als er selbst
schritt = Prozessschritt("Prüfen", 12)
ergebnis = schritt < Prozessschritt("Prüfen", 12)
assert ergebnis is False, (
    f'Prozessschritt("Prüfen", 12) < Prozessschritt("Prüfen", 12) ergibt {ergebnis!r}, erwartet war False.\n'
    "Tipp: Benutzen Sie in __lt__ das echte Kleiner-Zeichen <, nicht <=."
)

# Gleiche Schritte sind gleich, verschiedene nicht
gleich = Prozessschritt("Prüfen", 12) == Prozessschritt("Prüfen", 12)
verschieden = [
    Prozessschritt("Prüfen", 12) == Prozessschritt("Prüfen", 13),
    Prozessschritt("Prüfen", 12) == Prozessschritt("Packen", 12),
]
assert gleich is True and verschieden == [False, False], (
    f'Prozessschritt("Prüfen", 12) == Prozessschritt("Prüfen", 12) ergibt {gleich!r} (erwartet True); '
    f"Vergleiche mit anderer Dauer bzw. anderem Namen ergeben {verschieden} (erwartet [False, False])."
)

# total_ordering erzeugt <=, > und >=
try:
    a = Prozessschritt("Erfassen", 5)
    b = Prozessschritt("Prüfen", 12)
    ergebnisse = [a <= b, b <= a, a <= Prozessschritt("Erfassen", 5), b > a, a > b, b >= a, a >= b]
    fehler = None
except TypeError as ausnahme:
    ergebnisse = None
    fehler = ausnahme
assert ergebnisse == [True, False, True, True, False, True, False], (
    "Für a = Erfassen (5) und b = Prüfen (12) sollen a <= b, b <= a, a <= a, b > a, a > b, b >= a, a >= b "
    f"die Werte [True, False, True, True, False, True, False] ergeben; Ergebnis: {ergebnisse!r}, Ausnahme: {fehler!r}.\n"
    "Tipp: Setzen Sie @functools.total_ordering in die Zeile direkt über class Prozessschritt."
)

# <=, > und >= kommen von total_ordering, nicht von Hand geschrieben
von_hand = [
    zeichen
    for zeichen, methode in [("<=", "__le__"), (">", "__gt__"), (">=", "__ge__")]
    if getattr(getattr(Prozessschritt, methode), "__module__", None) != "functools"
]
assert von_hand == [], (
    f"Die Vergleiche {', '.join(von_hand)} stammen nicht von functools.total_ordering.\n"
    "Tipp: Schreiben Sie nur __eq__ und __lt__ und setzen Sie @functools.total_ordering in die Zeile "
    "direkt über class Prozessschritt; der Dekorator erzeugt die übrigen Vergleiche."
)

# sorted sortiert nach Dauer und bei gleicher Dauer nach Name
schritte = [
    Prozessschritt("Prüfen", 12),
    Prozessschritt("Erfassen", 5),
    Prozessschritt("Verpacken", 12),
    Prozessschritt("Versenden", 8),
    Prozessschritt("Kommissionieren", 12),
]
erwartet = [
    Prozessschritt("Erfassen", 5),
    Prozessschritt("Versenden", 8),
    Prozessschritt("Kommissionieren", 12),
    Prozessschritt("Prüfen", 12),
    Prozessschritt("Verpacken", 12),
]
ergebnis = sorted(schritte)
assert ergebnis == erwartet, f"sorted(...) ergibt\n{ergebnis}\nerwartet war\n{erwartet}"

# max findet den Engpass, min den schnellsten Schritt
schritte = [Prozessschritt("Erfassen", 4), Prozessschritt("Prüfen", 15), Prozessschritt("Versenden", 7)]
engpass = max(schritte)
schnellster = min(schritte)
assert engpass == Prozessschritt("Prüfen", 15) and schnellster == Prozessschritt("Erfassen", 4), (
    f"max(...) ergibt {engpass!r} (erwartet Prozessschritt('Prüfen', 15)), "
    f"min(...) ergibt {schnellster!r} (erwartet Prozessschritt('Erfassen', 4))."
)

# Vergleich mit einem anderen Typ: == ergibt False
gleich = Prozessschritt("Erfassen", 5) == ("Erfassen", 5)
assert gleich is False, (
    f'Prozessschritt("Erfassen", 5) == ("Erfassen", 5) ergibt {gleich!r}, erwartet war False.\n'
    "Tipp: Prüfen Sie in __eq__ mit isinstance(other, Prozessschritt) und geben Sie sonst NotImplemented zurück."
)

# Vergleich mit einem anderen Typ: < löst TypeError aus
try:
    Prozessschritt("Erfassen", 5) < 5
    ausnahme_name = None
except Exception as ausnahme:
    ausnahme_name = type(ausnahme).__name__
assert ausnahme_name == "TypeError", (
    f'Prozessschritt("Erfassen", 5) < 5 muss einen TypeError auslösen, es kam {"ein " + ausnahme_name if ausnahme_name else "keine Ausnahme"}.\n'
    + (
        "Tipp: Prüfen Sie in __lt__ zuerst mit isinstance(other, Prozessschritt), bevor Sie auf other.dauer zugreifen."
        if ausnahme_name == "AttributeError"
        else "Tipp: Geben Sie in __lt__ für fremde Typen NotImplemented zurück (nicht False); "
        "dann löst Python den TypeError selbst aus."
    )
)

# __eq__ gibt bei fremden Objekten NotImplemented zurück
ergebnis = Prozessschritt("Erfassen", 5).__eq__(5)
assert ergebnis is NotImplemented, f'Prozessschritt("Erfassen", 5).__eq__(5) ergibt {ergebnis!r}, erwartet war NotImplemented.'

# __lt__ gibt bei fremden Objekten NotImplemented zurück
try:
    ergebnis = Prozessschritt("Erfassen", 5).__lt__(5)
except AttributeError as ausnahme:
    ergebnis = ausnahme
assert ergebnis is NotImplemented, (
    f'Prozessschritt("Erfassen", 5).__lt__(5) ergibt {ergebnis!r}, erwartet war NotImplemented.'
    + (
        "\nTipp: Prüfen Sie in __lt__ zuerst mit isinstance(other, Prozessschritt), bevor Sie auf other.dauer zugreifen."
        if isinstance(ergebnis, AttributeError)
        else ""
    )
)

# Dauer an den Rändern der Grenzen und als Kommazahl
schritte = [Prozessschritt("Prüfen", 10000), Prozessschritt("Warten", 0), Prozessschritt("Packen", 7.5), Prozessschritt("Erfassen", 7)]
ergebnis = sorted(schritte)
erwartet = [Prozessschritt("Warten", 0), Prozessschritt("Erfassen", 7), Prozessschritt("Packen", 7.5), Prozessschritt("Prüfen", 10000)]
assert ergebnis == erwartet, f"sorted({schritte}) ergibt\n{ergebnis}\nerwartet war\n{erwartet}"

# Viele zufällige Paare: alle sechs Vergleiche stimmen mit dem Vergleich der Tupel (dauer, name) überein
zufall = Zufall(4004)
fehlerfall = None
for versuch in range(1000):
    a = (zufall.choice(["Erfassen", "Prüfen", "Packen"]), zufall.randint(0, 6) / 2)
    b = (zufall.choice(["Erfassen", "Prüfen", "Packen"]), zufall.randint(0, 6) / 2)
    x, y = Prozessschritt(*a), Prozessschritt(*b)
    ta, tb = (a[1], a[0]), (b[1], b[0])
    try:
        bekommen = [x == y, x != y, x < y, x <= y, x > y, x >= y]
    except TypeError as ausnahme:
        fehlerfall = (
            f"Für a = {x!r} und b = {y!r} löst einer der Vergleiche a == b, a != b, a < b, a <= b, a > b, a >= b "
            f"{ausnahme!r} aus."
        )
        if getattr(Prozessschritt.__le__, "__module__", None) != "functools":
            fehlerfall += "\nTipp: <=, > und >= erzeugt @functools.total_ordering über class Prozessschritt."
        break
    erwartet = [ta == tb, ta != tb, ta < tb, ta <= tb, ta > tb, ta >= tb]
    if bekommen != erwartet:
        fehlerfall = f"Für a = {x!r} und b = {y!r} ergeben a == b, a != b, a < b, a <= b, a > b, a >= b\n{bekommen}, erwartet war\n{erwartet}."
        break
assert fehlerfall is None, fehlerfall

# Viele zufällige Listen: sorted(schritte) ordnet wie sorted über die Tupel (dauer, name)
zufall = Zufall(40042)
fehlerfall = None
for versuch in range(200):
    daten = [(zufall.choice("ABCDE"), zufall.randint(0, 10)) for _ in range(versuch // 10)]  # erst kurze Listen, damit die Meldung klein bleibt
    ergebnis = [(s.name, s.dauer) for s in sorted(Prozessschritt(name, dauer) for name, dauer in daten)]
    erwartet = sorted(daten, key=lambda paar: (paar[1], paar[0]))
    if ergebnis != erwartet:
        fehlerfall = f"sorted() über die Schritte {daten} ergibt\n{ergebnis}\nerwartet war\n{erwartet}"
        break
assert fehlerfall is None, fehlerfall

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "[Prozessschritt('Erfassen', 5), Prozessschritt('Versenden', 8), "
    "Prozessschritt('Prüfen', 12), Prozessschritt('Verpacken', 12)]\n"
    "Engpass: Prozessschritt('Verpacken', 12)"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
