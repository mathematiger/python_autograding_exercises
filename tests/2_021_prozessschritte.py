# Automatisch erzeugt aus lehrkraft/muster/2_021_prozessschritte.py - nicht von Hand ändern.
# vorlage-hash: e9a5ddafe468c742
# text-hash: f5386be1b59d2cb2
# thema: kontrollfluss
# inhalt: enumerate

dauern = [5, 42, 18, 42, 7]

# zu_lange aus dem Beispiel
ergebnis = zu_lange(dauern, 15)
if ergebnis is None:
    hinweis = "\nTipp: Geben Sie die Liste der Nummern mit return zurück, statt sie auszugeben."
elif ergebnis == [1, 2, 3]:
    hinweis = "\nTipp: Die Schritte werden ab 1 gezählt; enumerate(dauern, start=1) beginnt bei 1."
else:
    hinweis = ""
assert ergebnis == [2, 3, 4], f"zu_lange([5, 42, 18, 42, 7], 15) ergibt {ergebnis!r}, erwartet war [2, 3, 4].{hinweis}"

# Genau soll Minuten sind noch in Ordnung
for soll, erwartet in [(42, []), (41, [2, 4]), (18, [2, 4]), (17, [2, 3, 4])]:
    ergebnis = zu_lange(dauern, soll)
    mit_gleichen = [nummer + 1 for nummer in range(len(dauern)) if dauern[nummer] >= soll]
    if isinstance(ergebnis, list) and [nummer + 1 for nummer in ergebnis] == erwartet:
        hinweis = "\nTipp: Die Schritte werden ab 1 gezählt; enumerate(dauern, start=1) beginnt bei 1."
    elif ergebnis == mit_gleichen:
        hinweis = "\nTipp: „länger als soll“ heißt dauer > soll; genau soll Minuten zählen nicht."
    else:
        hinweis = ""
    assert ergebnis == erwartet, f"zu_lange([5, 42, 18, 42, 7], {soll}) ergibt {ergebnis!r}, erwartet war {erwartet}.{hinweis}"

# Ränder: soll 0, alle Dauern 0, nur ein Schritt
for liste, soll, erwartet in [([0, 3, 0, 1], 0, [2, 4]), ([0, 0, 0], 0, []), ([10000], 9999, [1]), ([10000], 10000, [])]:
    ergebnis = zu_lange(liste, soll)
    assert ergebnis == erwartet, f"zu_lange({liste}, {soll}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# engpass aus dem Beispiel: bei Gleichstand zählt der erste
ergebnis = engpass(dauern)
if ergebnis == 1:
    hinweis = (
        "\nTipp: Das ist der Index ab 0. Die Schritte werden ab 1 gezählt; enumerate(dauern, start=1) beginnt bei 1."
    )
elif ergebnis == 4:
    hinweis = "\nTipp: Schritt 2 und 4 dauern beide 42 Minuten; der erste zählt, ersetzen Sie also nur bei >, nicht bei >=."
else:
    hinweis = ""
assert ergebnis == 2, f"engpass([5, 42, 18, 42, 7]) ergibt {ergebnis!r}, erwartet war 2.{hinweis}"

# Der Engpass am Anfang, am Ende
for liste, erwartet in [([9, 3, 4], 1), ([1, 2, 30], 3), ([0, 0, 1], 3)]:
    ergebnis = engpass(liste)
    if ergebnis == erwartet - 1:
        hinweis = "\nTipp: Das ist der Index ab 0. Geben Sie die Nummer des Schritts zurück, die ab 1 zählt."
    elif ergebnis == liste[erwartet - 1] and ergebnis != erwartet:
        hinweis = "\nTipp: Das ist die Dauer. Geben Sie die Nummer des Schritts zurück."
    else:
        hinweis = ""
    assert ergebnis == erwartet, f"engpass({liste}) ergibt {ergebnis!r}, erwartet war {erwartet}.{hinweis}"

# Nur ein Schritt, der 0 Minuten dauert
ergebnis = engpass([0])
if ergebnis == 0:
    hinweis = (
        "\nTipp: Beginnen Sie mit dem ersten Eintrag (dauern[0], Nummer 1) statt mit 0; sonst wird bei lauter "
        "Nullen keine Nummer gemerkt."
    )
else:
    hinweis = ""
assert ergebnis == 1, f"engpass([0]) ergibt {ergebnis!r}, erwartet war 1.{hinweis}"

# Dauern alle Schritte gleich lange, zählt der erste
ergebnis = engpass([7, 7, 7])
if ergebnis == 0:
    hinweis = "\nTipp: Das ist der Index ab 0. Geben Sie die Nummer des Schritts zurück, die ab 1 zählt."
else:
    hinweis = "\nTipp: Ersetzen Sie den bisher längsten Schritt nur bei >, nicht bei >=; sonst gewinnt der letzte."
assert ergebnis == 1, f"engpass([7, 7, 7]) ergibt {ergebnis!r}, erwartet war 1.{hinweis}"

# Die Liste bleibt unverändert
liste = [3, 1, 2]
zu_lange(liste, 1)
engpass(liste)
assert liste == [3, 1, 2], f"Nach zu_lange und engpass ist die Liste {liste!r}, sie soll unverändert [3, 1, 2] sein."

import ast
import inspect
import textwrap


def benutzt_enumerate(funktion):
    """Gibt zurück, ob im Rumpf der Funktion enumerate(...) aufgerufen wird (die Programmzeilen unten zählen nicht mit)."""
    try:
        baum = ast.parse(textwrap.dedent(inspect.getsource(funktion)))
    except (OSError, TypeError, SyntaxError):
        return False
    for knoten in ast.walk(baum):
        if isinstance(knoten, ast.Call) and isinstance(knoten.func, ast.Name) and knoten.func.id == "enumerate":
            return True
    return False


# zu_lange benutzt enumerate
assert benutzt_enumerate(zu_lange), (
    "Benutzen Sie in zu_lange enumerate, wie im Text verlangt: for nummer, dauer in enumerate(dauern, start=1)."
)

# engpass benutzt enumerate
assert benutzt_enumerate(engpass), (
    "Benutzen Sie auch in engpass enumerate, wie im Text verlangt: for nummer, dauer in enumerate(dauern, start=1)."
)

# max() und liste.index(...) werden nicht benutzt, wie im Text verlangt
assert not verwendet("max") and not verwendet("index"), (
    "Lösen Sie engpass ohne max() und liste.index(...): Merken Sie sich in der Schleife mit enumerate "
    "die Nummer und die Dauer des bisher längsten Schritts."
)


# Vergleichslösung mit while und eigenem Zähler
def zu_lange_von_hand(liste, soll):
    """Zählt die Position mit while selbst mit."""
    gefunden = []
    position = 0
    while position < len(liste):
        if liste[position] > soll:
            gefunden.append(position + 1)
        position = position + 1
    return gefunden


# 300 zufällige Messreihen für zu_lange
zufall = Zufall(2021)
for _ in range(300):
    liste = [zufall.randint(0, 30) for _ in range(zufall.randint(1, 8))]
    soll = zufall.randint(0, 30)
    erwartet = zu_lange_von_hand(liste, soll)
    ergebnis = zu_lange(liste, soll)
    assert ergebnis == erwartet, f"zu_lange({liste}, {soll}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# 300 zufällige Messreihen für engpass
zufall = Zufall(2021)
for _ in range(300):
    liste = [zufall.randint(0, 30) for _ in range(zufall.randint(1, 8))]
    soll = zufall.randint(0, 30)
    erwartet = liste.index(max(liste)) + 1
    ergebnis = engpass(liste)
    assert ergebnis == erwartet, f"engpass({liste}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# An der oberen Grenze: zu_lange bei 100 000 Schritten
gross = [(nummer * 37) % 10001 for nummer in range(100000)]
erwartet = zu_lange_von_hand(gross, 9990)
ergebnis = zu_lange(gross, 9990)
if isinstance(ergebnis, list):
    erhalten = f"{len(ergebnis)} Nummern, die ersten {ergebnis[:3]}"
else:
    erhalten = f"{ergebnis!r}"
assert ergebnis == erwartet, (
    f"Bei 100 000 Schritten liefert zu_lange(…, 9990) {erhalten}; "
    f"erwartet waren {len(erwartet)} Nummern, die ersten {erwartet[:3]}."
)

# An der oberen Grenze: engpass bei 100 000 Schritten
spitze = engpass(gross)
assert spitze == gross.index(10000) + 1, (
    f"Bei 100 000 Schritten liefert engpass {spitze!r}, erwartet war {gross.index(10000) + 1}."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "[2, 3, 4]\n2"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
