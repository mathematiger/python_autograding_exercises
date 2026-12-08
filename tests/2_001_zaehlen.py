# Automatisch erzeugt aus lehrkraft/muster/2_001_zaehlen.py - nicht von Hand ändern.
# vorlage-hash: ed45b13e0519d95e
# text-hash: abde052e61e98955
# thema: kontrollfluss
# inhalt: for-Schleife

import re

# Ausgabe sind die Zahlen 1 bis 5
if AUSGABE.startswith("0"):
    hinweis = "\nTipp: range(5) liefert 0 bis 4, range(1, 6) liefert 1 bis 5."
elif AUSGABE == "1\n2\n3\n4":
    hinweis = "\nTipp: range(1, 5) endet bei 4; die obere Grenze gehört nicht dazu."
else:
    hinweis = ""
assert vergleichbar(AUSGABE) == vergleichbar("1\n2\n3\n4\n5"), f"Erwartet:\n1\n2\n3\n4\n5\nIhr Programm gibt aus:\n{AUSGABE}{hinweis}"


def jede_zahl_in_eigener_zeile(ausgabe):
    """Prüft, ob in jeder nicht leeren Zeile der Ausgabe genau eine Zahl steht."""
    zeilen = [zeile for zeile in ausgabe.splitlines() if zeile.strip()]
    if not zeilen:
        return False
    for zeile in zeilen:
        if len(re.findall(r"\d+", zeile)) != 1:
            return False
    return True


def zeilen_tipp(ausgabe):
    """Tipp passend zum Fehlerbild: mehrere Zahlen in einer Zeile, keine Ausgabe oder zusätzlicher Text."""
    for zeile in ausgabe.splitlines():
        if len(re.findall(r"\d+", zeile)) > 1:
            return 'Tipp: Ein einfaches print(zahl) ohne end=" " beginnt nach jeder Zahl eine neue Zeile.'
    if not ausgabe.strip():
        return "Tipp: Ihr Programm gibt noch nichts aus; print(zahl) gehört eingerückt in die Schleife."
    return "Tipp: Geben Sie nur die Zahlen aus, sonst nichts."


# Jede Zahl steht in einer eigenen Zeile
assert jede_zahl_in_eigener_zeile(AUSGABE), (
    f"Erwartet war eine Zahl je Zeile, untereinander. Ihr Programm gibt aus:\n{AUSGABE}\n" + zeilen_tipp(AUSGABE)
)

# Eine for-Schleife wird benutzt
if verwendet("while"):
    hinweis = "Benutzen Sie eine for-Schleife statt while; der Aufgabentext verlangt for."
else:
    hinweis = "Benutzen Sie eine for-Schleife, statt die Zahlen einzeln hinzuschreiben."
assert verwendet("for"), hinweis

import ast


def prints_im_programm():
    """Gibt die Zahl aller print-Aufrufe zurück und ob einer davon in einer for-Schleife keinen festen Wert ausgibt."""
    with open(__file__, encoding="utf-8-sig") as datei:
        baum = ast.parse(datei.read())
    anzahl = 0
    variabel_in_for = False
    for knoten in ast.walk(baum):
        if isinstance(knoten, ast.Call) and isinstance(knoten.func, ast.Name) and knoten.func.id == "print":
            anzahl = anzahl + 1
        if isinstance(knoten, ast.For):
            for innen in ast.walk(knoten):
                if (
                    isinstance(innen, ast.Call)
                    and isinstance(innen.func, ast.Name)
                    and innen.func.id == "print"
                    and not all(isinstance(argument, ast.Constant) for argument in innen.args)
                ):
                    variabel_in_for = True
    return anzahl, variabel_in_for


def print_meldung(anzahl):
    """Meldung, wenn nicht genau ein print in der for-Schleife die Schleifenvariable ausgibt."""
    if anzahl == 1:
        anfang = "Ihr print steht nicht in einer for-Schleife oder gibt nur feste Werte aus.\n"
    else:
        anfang = (
            f"Ihr Programm enthält {anzahl}-mal print; erwartet war genau ein print in der for-Schleife, "
            "das die Schleifenvariable ausgibt.\n"
        )
    return (
        anfang + "Tipp: print(zahl) im eingerückten Block gibt bei jedem Durchlauf die aktuelle Zahl aus. "
        'Fest hingeschriebene Zahlen wie print("1\\n2\\n3\\n4\\n5") gelten nicht.'
    )


# Die Zahlen kommen aus der Schleife, nicht fest hingeschrieben
anzahl_print, variabel_in_for = prints_im_programm()
assert anzahl_print == 1 and variabel_in_for, print_meldung(anzahl_print)


def zahl_der_print_aufrufe():
    """Führt das Programm noch einmal aus und zählt, wie oft print dabei aufgerufen wird."""
    aufrufe = []

    def zaehlendes_print(*werte, **optionen):
        """Merkt sich jeden Aufruf, statt etwas auszugeben."""
        aufrufe.append(werte)

    with open(__file__, encoding="utf-8-sig") as datei:
        quelltext = datei.read()
    exec(compile(quelltext, __file__, "exec"), {"__name__": "zaehlen", "print": zaehlendes_print})
    return len(aufrufe)


# Die Schleife läuft fünfmal und gibt bei jedem Durchlauf eine Zahl aus
anzahl_aufrufe = zahl_der_print_aufrufe()
assert anzahl_aufrufe == 5, (
    f"print wird {anzahl_aufrufe}-mal aufgerufen; erwartet war ein Aufruf je Zahl, also 5.\n"
    "Tipp: Die Schleife soll fünfmal laufen (range(1, 6)), und print(zahl) gibt bei jedem Durchlauf "
    "nur die aktuelle Zahl aus."
)
