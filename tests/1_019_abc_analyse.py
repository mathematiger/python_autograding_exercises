# Automatisch erzeugt aus lehrkraft/muster/1_019_abc_analyse.py - nicht von Hand ändern.
# vorlage-hash: 3d50adc4681d21cd
# text-hash: 0689b92f37da5ef8
# thema: kontrollfluss
# inhalt: if/elif/else

EINGABEN = ["25"]


def erwartete_ausgabe(prozent):
    """Baut die Ausgabe, die beim Anteil prozent erwartet wird."""
    klasse = "C"
    if prozent >= 5:
        klasse = "B"
    if prozent >= 20:
        klasse = "A"
    return f"Anteil: {prozent} Prozent\nKlasse: {klasse}\nAnalyse beendet."


def hinweis_zu(ausgabe, prozent):
    """Gibt einen Tipp zu häufigen Fehlern, sonst einen leeren Text."""
    if ausgabe.count("Klasse:") > 1:
        return "\nTipp: Es darf nur eine Klasse erscheinen. Verbinden Sie die Fälle mit elif und else statt mit mehreren if."
    if prozent >= 20 and "Klasse: B" in ausgabe:
        return "\nTipp: Die strengste Bedingung (anteil >= 20) muss zuerst kommen, sonst passt schon anteil >= 5."
    return ""


# Das Beispiel aus der Aufgabe: Klasse A
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe(25)), (
    f"Bei Eingabe 25 erwartet:\n{erwartete_ausgabe(25)}\nIhr Programm gibt aus:\n{AUSGABE}{hinweis_zu(AUSGABE, 25)}"
)

# Klasse B bei Eingabe 12 (nicht fest hinschreiben!)
ausgabe = starte("12")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(12)), (
    f"Bei Eingabe 12 erwartet:\n{erwartete_ausgabe(12)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis_zu(ausgabe, 12)}"
)

# Klasse C bei Eingabe 3
ausgabe = starte("3")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(3)), (
    f"Bei Eingabe 3 erwartet:\n{erwartete_ausgabe(3)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis_zu(ausgabe, 3)}"
)

# An der Grenze zu A: 20 ist schon A, 19 noch B
for prozent, grenze in [(20, 20), (19, 20)]:
    ausgabe = starte(str(prozent))
    hinweis = hinweis_zu(ausgabe, prozent)
    if not hinweis and ausgabe.count("Klasse:") == 1:
        hinweis = f"\nTipp: „ab {grenze} Prozent“ heißt anteil >= {grenze}, also einschließlich {grenze}."
    assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(prozent)), (
        f"Bei Eingabe {prozent} erwartet:\n{erwartete_ausgabe(prozent)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis}"
    )

# An der Grenze zu B: 5 ist schon B, 4 noch C
for prozent, grenze in [(5, 5), (4, 5)]:
    ausgabe = starte(str(prozent))
    hinweis = hinweis_zu(ausgabe, prozent)
    if not hinweis and ausgabe.count("Klasse:") == 1:
        hinweis = f"\nTipp: „ab {grenze} Prozent“ heißt anteil >= {grenze}, also einschließlich {grenze}."
    assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(prozent)), (
        f"Bei Eingabe {prozent} erwartet:\n{erwartete_ausgabe(prozent)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis}"
    )

# Ränder: 0 und 100 Prozent
for prozent in [0, 100]:
    ausgabe = starte(str(prozent))
    assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(prozent)), (
        f"Bei Eingabe {prozent} erwartet:\n{erwartete_ausgabe(prozent)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis_zu(ausgabe, prozent)}"
    )

# Ein if wird benutzt
assert verwendet("if"), "Benutzen Sie für die Entscheidung if, elif und else."

# 40 zufällige Anteile von 0 bis 100 Prozent
zufall = Zufall(1019)
for _ in range(40):
    prozent = zufall.randint(0, 100)
    ausgabe = starte(str(prozent))
    assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(prozent)), (
        f"Bei Eingabe {prozent} erwartet:\n{erwartete_ausgabe(prozent)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis_zu(ausgabe, prozent)}"
    )
