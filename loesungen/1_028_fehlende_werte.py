# Musterlösung, automatisch erzeugt aus lehrkraft/muster/1_028_fehlende_werte.py - nicht von Hand ändern.
# Erst ansehen, wenn Ihre eigene Lösung besteht: python pruefe.py 1_028_fehlende_werte

"""Aufgabe 1_028 – Fehlende Werte                                Stufe 1 ★☆☆☆☆

Eine Firma will die Telefonnummern ihrer Lieferanten in ein neues
System übernehmen. Vorher prüft sie die Datenqualität: Wie viele
Datensätze haben überhaupt eine Telefonnummer? Die Spalte telefon wurde
aus der Datenbank exportiert, die Werte stehen durch Kommas getrennt
hintereinander. Wo ein Wert fehlt, steht wie in Datenbanken üblich das
Wort NULL. Der vorgegebene Code macht daraus eine Liste, legt den Zähler
fehlend an und gibt am Ende das Ergebnis aus. Ergänzen Sie dazwischen
eine for-Schleife über die Liste nummern, die mit fehlend zählt, wie
viele Werte NULL sind. Bei der Eingabe
0211 4711,NULL,030 1234,NULL,NULL,089 555:

    3 von 6 Telefonnummern fehlen.
    Vollständigkeit: 50.0 %

Grenzen: Die Spalte hat 1 bis 50 Werte. Jeder Wert ist NULL oder eine
Telefonnummer aus Ziffern und Leerzeichen.

Hintergrund: Eine for-Schleife kann nicht nur über range laufen,
sondern über jede Liste (Aufgabe 1_027): for wert in werte: nimmt bei
jedem Durchlauf das nächste Element der Liste und speichert es unter
dem Namen wert, vom ersten bis zum letzten. Bei werte = ["a", "b"]
läuft die Schleife zweimal, erst mit wert = "a", dann mit wert = "b".
Einen Index braucht man dafür nicht. Gezählt wird wie in Aufgabe 1_026
mit einem if und fehlend = fehlend + 1 darunter.
"""

eingabe = input("Spalte telefon, durch Kommas getrennt: ")
nummern = eingabe.split(",")
fehlend = 0

for wert in nummern:
    if wert == "NULL":
        fehlend = fehlend + 1

vollstaendig = (len(nummern) - fehlend) / len(nummern) * 100
print(f"{fehlend} von {len(nummern)} Telefonnummern fehlen.")
print(f"Vollständigkeit: {vollstaendig:.1f} %")


# Idee: for wert in nummern: geht jedes Element der Liste genau einmal durch. Ist es "NULL", wächst der
# Zähler fehlend um 1. Nach der Schleife rechnet der vorgegebene Code daraus die Vollständigkeit aus.
# Anderer Weg: über die Indizes laufen, for index in range(len(nummern)): mit nummern[index] statt wert.
# Das geht auch, ist aber umständlicher. Ganz ohne Schleife zählt nummern.count("NULL") dasselbe; in dieser
# Aufgabe ist aber die for-Schleife verlangt.
# Typische Fehler: wert == NULL ohne Anführungszeichen (NameError), "null" klein geschrieben (dann wird
# nichts gezählt), fehlend = fehlend + 1 ohne if direkt in die Schleife schreiben (dann zählt jeder Wert) oder
# fehlend = 0 in die Schleife schreiben (dann fängt der Zähler bei jedem Wert neu an).
