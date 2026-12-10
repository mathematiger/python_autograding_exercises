# Musterlösung, automatisch erzeugt aus lehrkraft/muster/3_014b_ticketeingang.py - nicht von Hand ändern.
# Erst ansehen, wenn Ihre eigene Lösung besteht: python pruefe.py 3_014b_ticketeingang

"""Aufgabe 3_014b – Ticketeingang                                Stufe 3 ★★★☆☆

Beim Service-Desk einer Firma kommen Tickets auf zwei Wegen an: per
Telefon und per E-Mail. Die Telefonanlage und das Postfach liefern je
ein numpy-Array mit den Eingangszeiten des Tages in Minuten seit
Mitternacht, aufsteigend sortiert; 475 ist 7:55 Uhr. Die Teamleitung
will herausfinden, wann es ruhig genug für eine Schulung des Teams ist
und wie sich die Tickets über den Tag und die Kategorien verteilen.
Schreiben Sie vier Auswertungen, alle ohne Python-Schleife. Jede
Funktion gibt ihr Ergebnis zurück:

- `zusammenfuehren(telefon, mail)`: ein Array mit allen Eingangszeiten
  beider Wege, aufsteigend sortiert. Benutzen Sie np.concatenate und
  np.sort.
- `pausen(eingang, mindestens)`: alle Ruhephasen zwischen zwei
  aufeinanderfolgenden Tickets, die mindestens mindestens Minuten dauern,
  als Liste von Tupeln (von, bis) gewöhnlicher ganzer Zahlen, in der
  Reihenfolge des Tages. von ist die Zeit des Tickets vor der Pause, bis
  die des Tickets danach. Die Zeit vor dem ersten und nach dem letzten
  Ticket zählt nicht. Benutzen Sie np.diff.
- `bis_stunde(pro_stunde)` bekommt ein Array mit der Zahl der Tickets
  in jeder Stunde der Schicht und gibt ein Array zurück, das für jede
  Stunde sagt, wie viele Tickets bis zu ihrem Ende eingegangen sind.
  Benutzen Sie np.cumsum.
- `je_kategorie(kategorien)` bekommt ein Array mit der Kategorie jedes
  Tickets und gibt ein Dictionary zurück, das jeder vorkommenden
  Kategorie (als gewöhnlicher Text) zuordnet, wie oft sie vorkommt (als
  gewöhnliche ganze Zahl), mit den Kategorien in alphabetischer
  Reihenfolge. Benutzen Sie np.unique.

    telefon = np.array([482, 490, 545, 610])
    mail = np.array([475, 490, 503, 700])
    eingang = zusammenfuehren(telefon, mail)
    eingang                 →  array([475, 482, 490, 490, 503, 545, 610, 700])
    pausen(eingang, 60)     →  [(545, 610), (610, 700)]
    pausen(eingang, 40)     →  [(503, 545), (545, 610), (610, 700)]
    bis_stunde(np.array([3, 9, 6, 4, 0, 5]))
                            →  array([ 3, 12, 18, 22, 22, 27])
    je_kategorie(np.array(["netz", "hardware", "netz", "zugang", "netz", "hardware"]))
                            →  {"hardware": 2, "netz": 3, "zugang": 1}

Um 490 kamen zwei Tickets zugleich an, eines per Telefon und eines per
E-Mail; zwischen ihnen liegt eine Pause von 0 Minuten.

Grenzen: telefon und mail sind aufsteigend sortierte Arrays ganzer
Zahlen (dtype int64) mit je 0 bis 10 000 Einträgen von 0 bis 1439;
gleiche Zeiten kommen vor, auch in beiden Arrays. eingang ist ebenso ein
aufsteigend sortiertes int64-Array, mit 0 bis 20 000 Einträgen.
mindestens ist eine ganze Zahl von 1 bis 1440. pro_stunde ist ein
int64-Array mit 1 bis 24 Einträgen von 0 bis 10 000. kategorien ist ein
Array von Texten mit 0 bis 20 000 Einträgen; jede Kategorie ist ein
nicht leeres Wort aus Kleinbuchstaben. Die Zahl der ausgeführten
Python-Zeilen soll nicht mit der Länge der Arrays wachsen.

Hintergrund: Zu den Masken und Auswertungen aus Aufgabe 3_014 und
3_014a kommen vier numpy-Funktionen, die ganze Arrays umbauen:

    a = np.array([5, 9, 11, 20])
    np.concatenate((a, np.array([7, 1])))  →  array([ 5,  9, 11, 20,  7,  1])
    np.sort(np.array([5, 1, 7]))           →  array([1, 5, 7])
    np.diff(a)                             →  array([4, 2, 9])
    np.cumsum(a)                           →  array([ 5, 14, 25, 45])
    werte, anzahlen = np.unique(np.array([3, 1, 3, 3]), return_counts=True)
    werte                                  →  array([1, 3])
    anzahlen                               →  array([1, 3])

np.concatenate bekommt ein Tupel (oder eine Liste) von Arrays und hängt
sie hintereinander zu einem neuen Array; sortiert ist das Ergebnis nicht.
np.sort gibt eine sortierte Kopie zurück. np.diff(a) rechnet a[1:] - a[:-1],
also jeden Wert minus den davor; das Ergebnis ist um eins kürzer. Der
Abstand Nummer i liegt zwischen a[i] und a[i + 1]: Eine Maske über
np.diff(a) passt darum auf a[:-1] (die Werte davor) und auf a[1:] (die
Werte danach), aber nicht auf a selbst. Slices gehen bei Arrays wie bei
Listen (Aufgabe 2_018). np.cumsum bildet die laufende Summe: Eintrag i
ist die Summe aller Werte bis einschließlich i.

np.unique gibt die verschiedenen Werte sortiert zurück, mit
return_counts=True zusätzlich ein zweites Array mit ihren Anzahlen; das
Tupel der beiden packt man wie oben aus (Aufgabe 1_044). Das geht auch
mit Texten. .tolist() (Aufgabe 3_013) macht aus einem Array eine Liste
gewöhnlicher Python-Werte; zip (Aufgabe 2_022) bildet daraus Paare, die
list(zip(…)) als Liste von Tupeln und dict(zip(…)) als Dictionary
liefert:

    dict(zip(["a", "b"], [1, 2]))          →  {"a": 1, "b": 2}
"""

import numpy as np


def zusammenfuehren(telefon, mail):
    """Gibt alle Eingangszeiten beider Arrays aufsteigend sortiert als ein Array zurück."""
    return np.sort(np.concatenate((telefon, mail)))


def pausen(eingang, mindestens):
    """Gibt die Paare (von, bis) aufeinanderfolgender Zeiten zurück, die mindestens Minuten auseinander liegen."""
    lang = np.diff(eingang) >= mindestens
    return list(zip(eingang[:-1][lang].tolist(), eingang[1:][lang].tolist()))


def bis_stunde(pro_stunde):
    """Gibt für jede Stunde die Zahl der Tickets bis zu ihrem Ende zurück."""
    return np.cumsum(pro_stunde)


def je_kategorie(kategorien):
    """Gibt ein Dictionary Kategorie → Anzahl zurück, die Kategorien alphabetisch."""
    werte, anzahlen = np.unique(kategorien, return_counts=True)
    return dict(zip(werte.tolist(), anzahlen.tolist()))


telefon = np.array([482, 490, 545, 610])
mail = np.array([475, 490, 503, 700])
eingang = zusammenfuehren(telefon, mail)
print(eingang.tolist())
print(pausen(eingang, 60))
print(bis_stunde(np.array([3, 9, 6, 4, 0, 5])).tolist())
print(je_kategorie(np.array(["netz", "hardware", "netz", "zugang", "netz", "hardware"])))


# Idee: np.concatenate((telefon, mail)) hängt beide Arrays hintereinander, np.sort ordnet das Ergebnis. Für die
# Pausen ist np.diff(eingang) >= mindestens eine Maske über die Abstände; weil Abstand i zwischen eingang[i] und
# eingang[i + 1] liegt, liefert eingang[:-1][maske] die Zeiten vor und eingang[1:][maske] die Zeiten nach jeder
# langen Pause. list(zip(….tolist(), ….tolist())) macht daraus Tupel mit Python-Zahlen. np.cumsum(pro_stunde) ist
# die laufende Summe. np.unique(kategorien, return_counts=True) liefert die sortierten Kategorien und ihre
# Anzahlen; dict(zip(…)) über die beiden Listen ergibt das Dictionary in dieser Reihenfolge.
#
# Anderer Weg: Weil telefon und mail schon sortiert sind, könnte man sie wie beim Mergesort mit zwei Zeigern in
# O(n) zusammenführen (Aufgabe 2_056), aber nur mit einer Python-Schleife. Statt np.diff geht eingang[1:] -
# eingang[:-1]; statt der beiden Slices geht np.flatnonzero(maske) für die Indizes i, dann eingang[i] und
# eingang[i + 1]. collections.Counter(kategorien.tolist()) zählt ebenso, sortiert aber nicht.
#
# Typische Fehler: np.concatenate(telefon, mail) ohne Tupel (das zweite Argument gilt als Achse), concatenate
# ohne sort, die Maske auf eingang statt auf eingang[:-1] anwenden (falsche Länge, IndexError), > statt >= (eine
# Pause von genau mindestens Minuten fehlt), pro_stunde.sum() statt cumsum, oder numpy-Werte im Ergebnis lassen
# (die Ausgabe zeigt dann np.int64(…) und np.str_(…)).
#
# Laufzeit: O(n log n) für das Sortieren und für np.unique (das intern sortiert), O(n) für diff, Maske und cumsum;
# in Python laufen nur wenige Zeilen, die Arbeit erledigt numpy in C.
