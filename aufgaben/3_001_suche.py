"""Aufgabe 3_001 – Lineare Suche                                 Stufe 3 ★★★☆☆

In einer Bibliothek stehen die Buchnummern der Regalreihe in einer Liste, in der
Reihenfolge, wie die Bücher im Regal stehen. Vervollständigen Sie die Funktion
`finde`, die die Position (den Index) einer gesuchten Buchnummer liefert. Steht
das Buch nicht im Regal, soll -1 zurückkommen. Kommt die Nummer mehrmals vor,
zählt das erste Vorkommen.

    finde([41, 7, 23, 7], 23)  →  2
    finde([41, 7, 23, 7], 7)   →  1
    finde([41, 7, 23, 7], 99)  →  -1
    finde([], 5)               →  -1

Benutzen Sie dafür eine Schleife und nicht die fertige Methode liste.index(...).

Grenzen: 0 ≤ len(liste) ≤ 10 000. Die Buchnummern und gesucht sind ganze
Zahlen von 0 bis 999 999 (die Funktion soll aber auch mit Texten
funktionieren). Die Liste ist nicht sortiert, und dieselbe Nummer darf
mehrmals vorkommen. Ihre Lösung soll jedes Element höchstens einmal
ansehen, also O(n) Schritte brauchen, und beim ersten Treffer aufhören.

Hintergrund: Ein Algorithmus ist eine eindeutige Schritt-für-Schritt-
Anleitung, die eine Aufgabe in endlich vielen Schritten löst. Das hier ist
die lineare Suche, der einfachste Suchalgorithmus: Man geht die Liste von
vorn nach hinten durch und vergleicht jedes Element mit dem gesuchten Wert.
Sobald es passt, ist man fertig und gibt den Index zurück. Ist man am Ende
angekommen, ohne etwas zu finden, gibt es den Wert nicht. So haben Sie
schon erste_ab in Aufgabe 2_056 geschrieben; neu ist hier der Blick auf die
Zahl der Schritte. Im schlechtesten Fall schaut man sich alle n Elemente
an; man sagt, die Suche hat die Laufzeit O(n), sie wächst linear mit der
Länge der Liste. Bei sortierten Listen geht es schneller, das kommt in
einer späteren Aufgabe.

Tipp: for index in range(len(liste)) liefert nacheinander alle Indizes. Ein
return innerhalb der Schleife beendet die Funktion sofort.
"""


def finde(liste, gesucht):
    """Gibt den Index des ersten Vorkommens von gesucht zurück, sonst -1."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


print(finde([41, 7, 23, 7], 23))
