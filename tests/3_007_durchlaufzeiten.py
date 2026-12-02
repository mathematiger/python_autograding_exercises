# Automatisch erzeugt aus lehrkraft/muster/3_007_durchlaufzeiten.py - nicht von Hand ändern.
# vorlage-hash: 032dcfc22557a164
# text-hash: 4ec881491e33c781
# thema: fehler
# inhalt: Fehler abfangen mit try/except

# Hilfsfunktionen für die Meldungen: Ein Absturz soll als Meldung erscheinen, nicht als Abbruch des Tests
def aufruf(funktion, argument):
    """Ruft funktion(argument) auf; gibt (Ergebnis, "") zurück, bei einer Ausnahme (None, Beschreibung)."""
    try:
        return funktion(argument), ""
    except Exception as ausnahme:
        return None, f"bricht mit {type(ausnahme).__name__} ab ({ausnahme})"


def beschreibe(ergebnis, abbruch):
    """Beschreibt für die Meldung, was der Aufruf geliefert hat."""
    return abbruch or f"ergibt {ergebnis!r}"


# Ganze Zahlen und Kommazahlen werden umgewandelt
for text, erwartet in [("42", 42.0), ("37.5", 37.5), ("0", 0.0), ("120", 120.0)]:
    ergebnis, abbruch = aufruf(als_minuten, text)
    if ergebnis is None and "." in text:
        hinweis = "\nTipp: Wandeln Sie mit float(text) um. Eine Prüfung mit isdigit() erkennt keine Zahlen mit Punkt."
    else:
        hinweis = "\nTipp: Wandeln Sie mit float(text) um."
    assert not abbruch and ergebnis == erwartet, (
        f"als_minuten({text!r}) {beschreibe(ergebnis, abbruch)}, erwartet war {erwartet!r}.{hinweis}"
    )

# Leerzeichen am Rand stören nicht
ergebnis, abbruch = aufruf(als_minuten, " 37.5 ")
assert not abbruch and ergebnis == 37.5, f'als_minuten(" 37.5 ") {beschreibe(ergebnis, abbruch)}, erwartet war 37.5.'

# Unbrauchbare Texte ergeben None statt eines Absturzes
for text in ["n/a", "", "4S", "zwölf", "--", "1.2.3", "3..5"]:
    ergebnis, abbruch = aufruf(als_minuten, text)
    if abbruch:
        hinweis = "\nTipp: Fangen Sie den ValueError von float(...) mit try und except ValueError ab."
    else:
        hinweis = ""
    assert not abbruch and ergebnis is None, (
        f"als_minuten({text!r}) {beschreibe(ergebnis, abbruch)}, erwartet war None.{hinweis}"
    )

# Das Beispiel aus der Aufgabe: der Mittelwert (der erste Wert des Tupels)
ergebnis, abbruch = aufruf(auswerten, ["40", "n/a", "50", "", "45"])
teile_ok = not abbruch and isinstance(ergebnis, tuple) and len(ergebnis) == 2
if teile_ok and ergebnis[0] == 27.0:
    hinweis = (
        "\nTipp: Der Mittelwert ist die Summe der brauchbaren Werte geteilt durch deren Anzahl, nicht durch alle Werte."
    )
else:
    hinweis = ""
assert teile_ok and ergebnis[0] == 45.0, (
    f'auswerten(["40", "n/a", "50", "", "45"]) {beschreibe(ergebnis, abbruch)}, erwartet war (45.0, 2) '
    f"mit dem Mittelwert 45.0.{hinweis}"
)

# Das Beispiel aus der Aufgabe: die Zahl der unbrauchbaren Werte (der zweite Wert des Tupels)
assert teile_ok and ergebnis[1] == 2, (
    f'auswerten(["40", "n/a", "50", "", "45"]) {beschreibe(ergebnis, abbruch)}, erwartet war (45.0, 2) '
    "mit 2 unbrauchbaren Werten."
)

# Das Beispiel aus der Aufgabe: beide Werte als Tupel
assert not abbruch and ergebnis == (45.0, 2), (
    f'auswerten(["40", "n/a", "50", "", "45"]) {beschreibe(ergebnis, abbruch)}, erwartet war (45.0, 2).'
)

# Weitere Messreihen (nicht fest hinschreiben!)
for werte, erwartet in [
    (["10", "20"], (15.0, 0)),
    (["12.5", "x", "7.5", "y", "z"], (10.0, 3)),
    (["90"], (90.0, 0)),
]:
    ergebnis = auswerten(werte)
    assert ergebnis == erwartet, f"auswerten({werte}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Die Zeit 0 ist ein brauchbarer Wert
ergebnis = auswerten(["0", "0", "30"])
if ergebnis == (30.0, 2):
    hinweis = (
        "\nTipp: 0.0 gilt in if als falsch. Prüfen Sie mit if minuten is None, ob der Wert unbrauchbar ist, "
        "nicht mit if not minuten."
    )
else:
    hinweis = ""
assert ergebnis == (10.0, 0), f'auswerten(["0", "0", "30"]) ergibt {ergebnis!r}, erwartet war (10.0, 0).{hinweis}'

# Ohne brauchbaren Wert ist der Mittelwert None
for werte, erwartet in [(["n/a"], (None, 1)), (["", "-"], (None, 2)), ([], (None, 0))]:
    ergebnis, abbruch = aufruf(auswerten, werte)
    if "ZeroDivisionError" in abbruch:
        hinweis = "\nTipp: Ohne brauchbaren Wert dürfen Sie nicht teilen. Geben Sie dann None als Mittelwert zurück."
    else:
        hinweis = ""
    assert not abbruch and ergebnis == erwartet, (
        f"auswerten({werte}) {beschreibe(ergebnis, abbruch)}, erwartet war {erwartet}.{hinweis}"
    )

# Der Fehler wird mit try und except abgefangen, nicht vorher geprüft
assert verwendet("try"), (
    "Fangen Sie den ValueError von float(...) mit try und except ab, statt den Text vorher "
    "(etwa mit isdigit oder count) zu prüfen."
)

# auswerten benutzt als_minuten
_echte_als_minuten = als_minuten
aufrufe = []


def als_minuten(text):
    """Zählt die Aufrufe und liefert dasselbe wie die echte Funktion."""
    aufrufe.append(text)
    return _echte_als_minuten(text)


ergebnis = auswerten(["40", "n/a", "50"])
als_minuten = _echte_als_minuten
assert ergebnis == (45.0, 1) and "40" in aufrufe and "n/a" in aufrufe and "50" in aufrufe, (
    f'auswerten(["40", "n/a", "50"]) ergibt {ergebnis!r} und ruft als_minuten mit {aufrufe!r} auf; erwartet waren '
    '(45.0, 1) und Aufrufe für "40", "n/a" und "50".\n'
    "Tipp: Rufen Sie in auswerten für jeden Text als_minuten(text) auf, statt die Umwandlung noch einmal zu schreiben."
)

# Viele zufällige Messreihen aus brauchbaren und kaputten Werten (nicht fest hinschreiben!)
zufall = Zufall(3007)
for runde in range(300):
    werte = []
    summe = 0
    brauchbar = 0
    for _ in range(runde // 20):
        if zufall.random() < 0.3:
            werte.append(zufall.choice(["", "n/a", "4S", "--", "zwölf", "1,5", "x"]))
        else:
            zahl = zufall.randint(0, 20000) / 2
            werte.append(" " * zufall.randint(0, 1) + str(zahl).removesuffix(".0"))
            summe = summe + zahl
            brauchbar = brauchbar + 1
    erwartet_fehler = len(werte) - brauchbar
    erwartet_mittel = summe / brauchbar if brauchbar > 0 else None
    ergebnis = auswerten(werte)
    if erwartet_mittel is None:
        richtig = ergebnis == (None, erwartet_fehler)
    else:
        richtig = ergebnis[1] == erwartet_fehler and ergebnis[0] is not None and abs(ergebnis[0] - erwartet_mittel) < 1e-6
    assert richtig, f"auswerten({werte}) ergibt {ergebnis!r}, erwartet war ({erwartet_mittel!r}, {erwartet_fehler})."

# 10 000 Werte, jeder zweite kaputt
werte = []
for nummer in range(10000):
    if nummer % 2 == 0:
        werte.append(str(nummer))
    else:
        werte.append("n/a")
ergebnis = auswerten(werte)
assert ergebnis == (4999.0, 5000), (
    f'Für die 10 000 Werte "0", "n/a", "2", "n/a", …, "9998", "n/a" ergibt auswerten {ergebnis!r}, '
    "erwartet war (4999.0, 5000)."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "Mittlere Durchlaufzeit: 45.0 Minuten\nUnbrauchbare Werte: 2"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
