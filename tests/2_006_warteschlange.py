# Automatisch erzeugt aus lehrkraft/muster/2_006_warteschlange.py - nicht von Hand ändern.
# vorlage-hash: 26d2857dce999e39
# text-hash: 744716db0a5d3353
# thema: datenstrukturen
# inhalt: Listen und for über eine Liste

def tipp_return_in_schleife(wartezeiten, frist, ergebnis, erwartet):
    """Gibt einen Tipp, wenn das Ergebnis so aussieht, als stünde return im Schleifenblock, sonst ""."""
    if ergebnis == erwartet:
        return ""
    erstes_ueberfaellig = 1 if wartezeiten and wartezeiten[0] > frist else 0
    # return im Block von for endet nach dem ersten Ticket, return im Block von if beim ersten überfälligen
    if ergebnis == erstes_ueberfaellig or (ergebnis == 1 and erwartet > 1):
        return (
            "\nTipp: Steht return im Schleifenblock, endet die Funktion, sobald es zum ersten Mal erreicht wird, "
            "und die übrigen Tickets werden nicht mehr gezählt. "
            "Schreiben Sie return anzahl erst nach der Schleife, auf gleicher Höhe wie for."
        )
    return ""


# Das Beispiel aus der Aufgabe
ergebnis = ueberfaellig([95, 40, 61, 12], 60)
hinweis = tipp_return_in_schleife([95, 40, 61, 12], 60, ergebnis, 2)
assert ergebnis == 2, (
    f"ueberfaellig([95, 40, 61, 12], 60) ergibt {ergebnis!r}, erwartet war 2 (95 und 61 warten länger als 60)."
    f"{hinweis}"
)

# Weitere Warteschlangen (nicht fest 2 hinschreiben!)
for wartezeiten, frist, erwartet in [
    ([10, 20, 30], 5, 3),
    ([10, 20, 30], 25, 1),
    ([120], 30, 1),
    ([5, 500, 5, 500, 5], 100, 2),
]:
    ergebnis = ueberfaellig(wartezeiten, frist)
    ueber_sechzig = len([zeit for zeit in wartezeiten if zeit > 60])
    if ergebnis == ueber_sechzig:
        hinweis = "\nTipp: Vergleichen Sie mit dem Parameter frist, nicht fest mit 60."
    else:
        hinweis = tipp_return_in_schleife(wartezeiten, frist, ergebnis, erwartet)
    assert ergebnis == erwartet, (
        f"ueberfaellig({wartezeiten}, {frist}) ergibt {ergebnis!r}, erwartet war {erwartet}.{hinweis}"
    )

# Genau die Frist ist noch nicht überfällig
ergebnis = ueberfaellig([60, 59], 60)
assert ergebnis == 0, (
    f"ueberfaellig([60, 59], 60) ergibt {ergebnis!r}, erwartet war 0.\n"
    "Tipp: Überfällig ist nur ein Ticket, das länger als die Frist wartet; vergleichen Sie mit > statt mit >=."
)

# Auch das letzte Ticket der Liste zählt mit
ergebnis = ueberfaellig([1, 2, 300], 60)
hinweis = tipp_return_in_schleife([1, 2, 300], 60, ergebnis, 1)
if not hinweis or ueberfaellig([1, 300, 2], 60) != 0:  # return im Block ergibt hier 0, „letztes vergessen“ nicht
    hinweis = "\nTipp: for wartezeit in wartezeiten geht alle Elemente bis zum letzten durch."
assert ergebnis == 1, f"ueberfaellig([1, 2, 300], 60) ergibt {ergebnis!r}, erwartet war 1.{hinweis}"

# Eine leere Warteschlange hat kein überfälliges Ticket
ergebnis = ueberfaellig([], 60)
assert ergebnis == 0, f"ueberfaellig([], 60) ergibt {ergebnis!r}, erwartet war 0."

# Frist 0: jedes Ticket, das überhaupt wartet, ist überfällig
ergebnis = ueberfaellig([0, 1, 0, 7], 0)
assert ergebnis == 2, f"ueberfaellig([0, 1, 0, 7], 0) ergibt {ergebnis!r}, erwartet war 2."

# Eine for-Schleife wird benutzt
assert verwendet("for"), "Gehen Sie die Wartezeiten mit einer for-Schleife durch."

# Die Ausgabe des Programms stimmt
erwartet = "Offene Tickets: 4\nÄltestes Ticket wartet seit 95 Minuten\nÜberfällig: 2"
assert vergleichbar(AUSGABE) == vergleichbar(erwartet), f"Erwartete Ausgabe:\n{erwartet}\nIhr Programm gibt aus:\n{AUSGABE}"

# Viele zufällige Warteschlangen
zufall = Zufall(2006)
for _ in range(500):
    frist = zufall.randint(0, 100)
    # Wartezeiten nahe an der Frist, damit die Grenze oft getroffen wird
    wartezeiten = [zufall.randint(0, 2 * frist + 2) for _ in range(zufall.randint(0, 10))]
    # Vergleichsrechnung: die nicht überfälligen abziehen
    erwartet = len(wartezeiten) - len([zeit for zeit in wartezeiten if zeit <= frist])
    ergebnis = ueberfaellig(wartezeiten, frist)
    assert ergebnis == erwartet, f"ueberfaellig({wartezeiten}, {frist}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# An der oberen Grenze: 10 000 Tickets
for wartezeiten, frist, erwartet in [
    ([10**6] * 10_000, 0, 10_000),
    ([10**6] * 10_000, 10**6, 0),
    ([0, 10**6] * 5000, 999_999, 5000),
]:
    ergebnis = ueberfaellig(wartezeiten, frist)
    assert ergebnis == erwartet, (
        f"Bei 10 000 Tickets, beginnend mit {wartezeiten[:2]}, und frist {frist} ergibt ueberfaellig "
        f"{ergebnis!r}, erwartet war {erwartet}."
    )
