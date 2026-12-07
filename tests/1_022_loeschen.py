# Automatisch erzeugt aus lehrkraft/muster/1_022_loeschen.py - nicht von Hand ändern.
# vorlage-hash: 3a3a0773b3d1a963
# text-hash: 060cb03599e3b877
# thema: kontrollfluss
# inhalt: for über range(n)

EINGABEN = ["3"]


def erwartete_ausgabe(anzahl):
    """Baut die erwartete Ausgabe bei anzahl Durchgängen, Zeile für Zeile mit while statt for."""
    zeilen = []
    zaehler = 1
    while zaehler <= anzahl:
        zeilen.append(f"Durchgang {zaehler} von {anzahl}: überschrieben")
        zaehler = zaehler + 1
    zeilen.append("Löschen abgeschlossen.")
    return "\n".join(zeilen)


def hinweis_zu(ausgabe, anzahl):
    """Gibt einen Tipp zu häufigen Fehlern, sonst einen leeren Text."""
    if f"Durchgang 0 von {anzahl}" in ausgabe:
        return "\nTipp: range fängt bei 0 an; geben Sie nummer + 1 aus, damit ab 1 gezählt wird."
    if ausgabe.count("Löschen abgeschlossen.") > 1:
        return "\nTipp: Die letzte Zeile gehört nicht in die Schleife."
    if ausgabe.count("überschrieben") != anzahl:
        return f"\nTipp: Es müssen genau so viele Zeilen „Durchgang …“ sein, wie eingegeben wurde ({anzahl}); range(durchgaenge) liefert so viele Zahlen."
    return ""


# Bei Eingabe 3 erscheint für jeden Durchgang eine Zeile „… überschrieben“
anzahl_zeilen = vergleichbar(AUSGABE).count(vergleichbar("überschrieben"))
assert anzahl_zeilen == 3, (
    f"Bei Eingabe 3 erwartet: 3 Zeilen „Durchgang … von 3: überschrieben“ – Ihr Programm gibt {anzahl_zeilen} aus:\n{AUSGABE}\n"
    + (
        "Tipp: Das sind zu viele Zeilen; range(durchgaenge) liefert schon genau so viele Zahlen, wie eingegeben "
        "wurden. Für die Zählung ab 1 schreiben Sie nummer + 1 in die Zeile, nicht in range."
        if anzahl_zeilen > 3
        else "Tipp: Die Zeile mit print gehört eingerückt in die Schleife; range(durchgaenge) liefert so viele Zahlen, "
        "wie eingegeben wurden."
    )
)

# Bei Eingabe 3 lautet die erste Zeile „Durchgang 1 von 3: überschrieben“
assert vergleichbar(AUSGABE).startswith(vergleichbar("Durchgang 1 von 3: überschrieben")), (
    f"Bei Eingabe 3 erwartet als erste Zeile: „Durchgang 1 von 3: überschrieben“ – Ihr Programm gibt aus:\n{AUSGABE}"
    f"{hinweis_zu(AUSGABE, 3)}"
)

# Das Beispiel aus der Aufgabe: 3 Durchgänge
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe(3)), (
    f"Bei Eingabe 3 erwartet:\n{erwartete_ausgabe(3)}\nIhr Programm gibt aus:\n{AUSGABE}{hinweis_zu(AUSGABE, 3)}"
)

# 7 Durchgänge (nicht fest hinschreiben!)
ausgabe = starte("7")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(7)), (
    f"Bei Eingabe 7 erwartet:\n{erwartete_ausgabe(7)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis_zu(ausgabe, 7)}"
)

# Untere Grenze: ein einziger Durchgang
ausgabe = starte("1")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(1)), (
    f"Bei Eingabe 1 erwartet:\n{erwartete_ausgabe(1)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis_zu(ausgabe, 1)}"
)

# Eine for-Schleife wird benutzt
assert verwendet("for"), "Benutzen Sie für diese Aufgabe eine for-Schleife mit range."

# Alle Anzahlen von 2 bis 34 der Reihe nach, damit die Meldung die kleinste falsche nennt
for anzahl in range(2, 35):
    ausgabe = starte(str(anzahl))
    assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(anzahl)), (
        f"Bei Eingabe {anzahl} erwartet:\n{erwartete_ausgabe(anzahl)}\nIhr Programm gibt aus:\n{ausgabe}{hinweis_zu(ausgabe, anzahl)}"
    )

# Obere Grenze: 35 Durchgänge
ausgabe = starte("35")
zeilen = ausgabe.split("\n")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(35)), (
    f"Bei Eingabe 35 erwartet: 36 Zeilen, von „Durchgang 1 von 35: überschrieben“ bis „Durchgang 35 von 35: überschrieben“ "
    f"und dann „Löschen abgeschlossen.“. Ihr Programm gibt {len(zeilen)} Zeilen aus, die ersten: {zeilen[:2]}, "
    f"die letzten: {zeilen[-2:]}{hinweis_zu(ausgabe, 35)}"
)
