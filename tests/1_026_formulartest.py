# Automatisch erzeugt aus lehrkraft/muster/1_026_formulartest.py - nicht von Hand ändern.
# vorlage-hash: d2b74754e91924ae
# text-hash: 2c16bf435d974d5d
# thema: kontrollfluss
# inhalt: Übung: Schleifen

EINGABEN = ["4", "75", "120", "90", "61"]


def erwartete_ausgabe(zeiten):
    """Baut die erwartete Ausgabe mit einer while-Schleife und ohne Zählvariable."""
    zeilen = []
    nummer = 1
    while nummer <= len(zeiten):
        sekunden = zeiten[nummer - 1]
        urteil = "in der Zeit" if sekunden <= 90 else "zu langsam"
        zeilen.append(f"Person {nummer}: {sekunden} Sekunden, {urteil}")
        nummer = nummer + 1
    schnelle = len([sekunden for sekunden in zeiten if sekunden <= 90])
    zeilen.append(f"{schnelle} von {len(zeiten)} Personen waren in der Zeit.")
    zeilen.append(f"Durchschnitt: {sum(zeiten) / len(zeiten):.1f} Sekunden")
    return "\n".join(zeilen)


def hinweis_zu(ausgabe, zeiten):
    """Gibt einen Tipp zu häufigen Fehlern, sonst einen leeren Text."""
    anzahl = len(zeiten)
    zeilen = ausgabe.split("\n")
    schnelle = [sekunden for sekunden in zeiten if sekunden <= 90]
    if "Person 0:" in ausgabe or f"Person {anzahl + 1}:" in ausgabe:
        return "\nTipp: Die Personen werden ab 1 gezählt, bis einschließlich anzahl: range(1, anzahl + 1)."
    if anzahl > 0 and "Person 1:" not in ausgabe:
        return "\nTipp: Es erscheint keine Zeile „Person 1: …“; geben Sie in der Schleife für jede Person eine Zeile aus."
    if 90 in zeiten and ": 90 Sekunden, zu langsam" in ausgabe:
        return "\nTipp: Genau 90 Sekunden sind noch in der Zeit; vergleichen Sie mit <= statt mit <."
    if f"0 von {anzahl} Personen waren in der Zeit." in zeilen and schnelle:
        return "\nTipp: in_der_zeit = in_der_zeit + 1 gehört eingerückt unter das if."
    if f"{anzahl} von {anzahl} Personen waren in der Zeit." in zeilen and len(schnelle) < anzahl:
        return "\nTipp: in_der_zeit = in_der_zeit + 1 gehört eingerückt unter das if, sonst zählt jede Person."
    if "Durchschnitt: 0.0 Sekunden" in zeilen:
        return "\nTipp: Addieren Sie in der Schleife jede Zeit zu gesamt: gesamt = gesamt + sekunden."
    if len(schnelle) < anzahl and f"Durchschnitt: {sum(schnelle) / anzahl:.1f} Sekunden" in zeilen:
        return "\nTipp: gesamt = gesamt + sekunden gehört vor das if, damit auch die langsamen Zeiten zählen."
    return ""


def meldung(zeiten, ausgabe):
    """Baut die Fehlermeldung mit Eingaben, erwarteter und tatsächlicher Ausgabe."""
    eingaben = ", ".join([str(len(zeiten))] + [str(sekunden) for sekunden in zeiten])
    return (
        f"Bei den Eingaben {eingaben} erwartet:\n{erwartete_ausgabe(zeiten)}\nIhr Programm gibt aus:\n{ausgabe}"
        f"{hinweis_zu(ausgabe, zeiten)}"
    )


def fehlende_zeilen(ausgabe, zeilen):
    """Gibt die Zeilen zurück, die (locker verglichen) nicht in der Ausgabe stehen."""
    return [zeile for zeile in zeilen if vergleichbar(zeile) not in vergleichbar(ausgabe)]


def meldung_teil(zeilen, ausgabe):
    """Baut die Fehlermeldung für einen Teil der Ausgabe im Beispiel."""
    return (
        f"Bei den Eingaben 4, 75, 120, 90 und 61 fehlt in der Ausgabe: {fehlende_zeilen(ausgabe, zeilen)}\n"
        f"Ihr Programm gibt aus:\n{ausgabe}{hinweis_zu(ausgabe, [75, 120, 90, 61])}"
    )


# Im Beispiel: für jede Person eine Zeile mit ihrem Urteil
PERSONEN = [
    "Person 1: 75 Sekunden, in der Zeit",
    "Person 2: 120 Sekunden, zu langsam",
    "Person 3: 90 Sekunden, in der Zeit",
    "Person 4: 61 Sekunden, in der Zeit",
]
assert not fehlende_zeilen(AUSGABE, PERSONEN), meldung_teil(PERSONEN, AUSGABE)

# Im Beispiel: in_der_zeit zählt die drei Personen mit höchstens 90 Sekunden
assert not fehlende_zeilen(AUSGABE, ["3 von 4 Personen waren in der Zeit."]), meldung_teil(
    ["3 von 4 Personen waren in der Zeit."], AUSGABE
)

# Im Beispiel: gesamt addiert alle Zeiten, der Durchschnitt ist 86.5 Sekunden
assert not fehlende_zeilen(AUSGABE, ["Durchschnitt: 86.5 Sekunden"]), meldung_teil(["Durchschnitt: 86.5 Sekunden"], AUSGABE)

# Das Beispiel aus der Aufgabe: vier Personen
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe([75, 120, 90, 61])), meldung([75, 120, 90, 61], AUSGABE)

# Andere Zeiten (nicht fest hinschreiben!)
ausgabe = starte("3", "200", "45", "91")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe([200, 45, 91])), meldung([200, 45, 91], ausgabe)

def fragen_beim_lauf(eingaben):
    """Führt das Programm mit den Eingaben noch einmal aus und gibt die Texte zurück, mit denen input fragt."""
    with open(__file__, encoding="utf-8-sig") as datei:
        quelltext = datei.read()
    fragen = []
    rest = list(eingaben)

    def merkendes_input(frage=""):
        """Merkt sich die Frage und liefert die nächste Eingabe."""
        fragen.append(str(frage))
        return rest.pop(0)

    def stilles_print(*werte, **optionen):
        """Gibt nichts aus; hier zählen nur die Fragen."""

    try:
        exec(compile(quelltext, __file__, "exec"), {"__name__": "__main__", "input": merkendes_input, "print": stilles_print})
    except Exception:
        pass  # Fehler im Ablauf melden die anderen Tests; hier zählen nur die Fragen bis dahin
    return fragen


# Die Fragen lauten „Sekunden von Person 1: “, „Sekunden von Person 2: “ und so weiter
fragen = fragen_beim_lauf(["3", "200", "45", "91"])[1:]
fragen_erwartet = ["Sekunden von Person 1: ", "Sekunden von Person 2: ", "Sekunden von Person 3: "]
assert [vergleichbar(frage) for frage in fragen] == [vergleichbar(frage) for frage in fragen_erwartet], (
    f"Bei den Eingaben 3, 200, 45 und 91 erwartet nach der Anzahl die Fragen:\n{fragen_erwartet}\n"
    f"Ihr Programm fragt:\n{fragen}\n"
    'Tipp: Setzen Sie die Frage mit einem f-String zusammen: input(f"Sekunden von Person {nummer}: ").'
)

# Genau 90 Sekunden sind noch in der Zeit, 91 nicht mehr
ausgabe = starte("2", "91", "90")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe([91, 90])), meldung([91, 90], ausgabe)

# Eine einzige Person, die zu langsam ist
ausgabe = starte("1", "600")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe([600])), meldung([600], ausgabe)

# Eine einzige Person, die ganz schnell ist
ausgabe = starte("1", "1")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe([1])), meldung([1], ausgabe)

# Eine for-Schleife und ein if werden benutzt
assert verwendet("for") and verwendet("if"), "Benutzen Sie für diese Aufgabe eine for-Schleife und darin ein if."

# 40 zufällige Usability-Tests
zufall = Zufall(1026)
for _ in range(40):
    zeiten = [zufall.choice([zufall.randint(1, 600), zufall.randint(80, 100)]) for _ in range(zufall.randint(1, 10))]
    ausgabe = starte(str(len(zeiten)), *[str(sekunden) for sekunden in zeiten])
    assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(zeiten)), meldung(zeiten, ausgabe)

# Obere Grenze: 30 Personen mit 1 bis 600 Sekunden
zeiten = [(nummer * 97) % 600 + 1 for nummer in range(30)]
ausgabe = starte("30", *[str(sekunden) for sekunden in zeiten])
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(zeiten)), meldung(zeiten, ausgabe)
