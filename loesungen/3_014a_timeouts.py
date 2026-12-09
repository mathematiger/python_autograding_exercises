# Musterlösung, automatisch erzeugt aus lehrkraft/muster/3_014a_timeouts.py - nicht von Hand ändern.
# Erst ansehen, wenn Ihre eigene Lösung besteht: python pruefe.py 3_014a_timeouts

"""Aufgabe 3_014a – Timeouts                                     Stufe 3 ★★★☆☆

Ein Prüfskript schickt jede Minute einen Ping an alle Hosts der Firma,
auch an die in den Außenstellen, die über VPN angebunden sind, und misst,
wie viele Millisekunden (ms) die Antwort braucht. Kommt nach 1000 ms
keine Antwort, gilt das als Timeout. Die Messungen einer Runde stehen in
einem numpy-Array zeiten: Eintrag i gehört zu Host Nummer i, und für
einen Timeout steht dort np.nan („not a number“), weil es keine Zeit
gibt. Für den Netzwerkbericht schreiben Sie vier Auswertungen, alle ohne
Python-Schleife. Jede Funktion gibt ihr Ergebnis zurück:

- `anzahl_timeouts(zeiten)`: wie viele Hosts nicht geantwortet haben,
  als ganze Zahl.
- `langsamster_host(zeiten)`: die Nummer des Hosts mit der längsten
  Antwortzeit, als ganze Zahl; Timeouts zählen nicht mit. None, wenn
  kein Host geantwortet hat.
- `langsamste_hosts(zeiten, k)`: die Nummern der k Hosts mit den
  längsten Antwortzeiten, der langsamste zuerst, als Python-Liste
  gewöhnlicher ganzer Zahlen. Timeouts zählen nicht mit; haben weniger
  als k Hosts geantwortet, enthält die Liste nur diese.
- `mit_strafwert(zeiten, strafe)`: ein neues Array, in dem jeder Timeout
  durch strafe ersetzt ist, damit spätere Rechnungen (Mittelwert,
  Diagramm) mit Zahlen arbeiten. zeiten selbst bleibt unverändert. Der
  Strafwert ist mindestens die Timeout-Grenze von 1000 ms, damit ein
  Timeout nie schneller aussieht als eine echte Antwort.

    zeiten = np.array([12.5, np.nan, 48.0, 3.2, np.nan, 27.9])
    anzahl_timeouts(zeiten)          →  2
    langsamster_host(zeiten)         →  2
    langsamste_hosts(zeiten, 2)      →  [2, 5]
    langsamste_hosts(zeiten, 10)     →  [2, 5, 0, 3]
    mit_strafwert(zeiten, 1000.0)    →  array([  12.5, 1000. ,   48. ,    3.2, 1000. ,   27.9])

Grenzen: zeiten ist ein Array mit dtype float64 und 0 bis 10 000
Einträgen; jeder ist np.nan oder eine Zahl von 0.01 bis 999.99. Die
Zeiten der Hosts, die geantwortet haben, sind alle verschieden. k ist
eine ganze Zahl von 1 bis 10 000, strafe eine Zahl von 1000 bis 10 000.
Die Zahl der ausgeführten Python-Zeilen soll nicht mit der Länge des
Arrays wachsen.

Hintergrund: nan ist ein besonderer Kommazahl-Wert für „keine Zahl“.
Die Vergleiche ==, <, >, <= und >= mit nan ergeben immer False, sogar
np.nan == np.nan; nur != ergibt immer True. Darum findet
zeiten == np.nan nie etwas; die Maske der Timeouts liefert
np.isnan(zeiten), ihr Gegenteil ~np.isnan(zeiten) (Masken: Aufgabe
3_014). Rechnungen wie +, *, max und mean mit nan ergeben wieder nan:
zeiten.max() und
zeiten.mean() sind nan, sobald ein Timeout dabei ist.

Oft braucht man nicht den größten Wert, sondern seine Stelle:

    a = np.array([7.0, 2.0, 9.0, 4.0])
    a.argmax()                 →  2      (Index des größten Werts)
    np.argsort(a)              →  array([1, 3, 0, 2])
    np.argsort(-a)             →  array([2, 0, 3, 1])
    np.nanargmax(np.array([7.0, np.nan, 9.0]))   →  2
    np.where(a > 5, 0.0, a)    →  array([0., 2., 0., 4.])

argsort liefert die Indizes, die das Array aufsteigend sortieren:
a[np.argsort(a)] ist sortiert. Mit -a steht der größte Wert vorn,
und [:k] nimmt die ersten k. nan sortiert argsort immer ans Ende,
auch bei -a. argmax nimmt nan als größten Wert; np.nanargmax überspringt
nan, löst aber einen ValueError aus, wenn alles nan ist (auch bei einem
leeren Array). np.where(maske, x, y) baut ein neues Array: an den
Stellen mit True den Wert aus x, sonst den aus y; das Original bleibt
unverändert. int(...) und .tolist() (Aufgabe 3_013) machen aus
numpy-Zahlen und Arrays gewöhnliche Python-Zahlen und Listen.
"""

import numpy as np


def anzahl_timeouts(zeiten):
    """Gibt zurück, wie viele Einträge nan sind."""
    return int(np.isnan(zeiten).sum())


def langsamster_host(zeiten):
    """Gibt den Index der längsten Antwortzeit zurück, ohne Timeouts; None, wenn keiner geantwortet hat."""
    if anzahl_timeouts(zeiten) == len(zeiten):
        return None
    return int(np.nanargmax(zeiten))


def langsamste_hosts(zeiten, k):
    """Gibt die Indizes der k längsten Antwortzeiten zurück, die längste zuerst, ohne Timeouts."""
    geantwortet = len(zeiten) - anzahl_timeouts(zeiten)
    reihenfolge = np.argsort(-zeiten)
    return reihenfolge[: min(k, geantwortet)].tolist()


def mit_strafwert(zeiten, strafe):
    """Gibt ein neues Array zurück, in dem jedes nan durch strafe ersetzt ist."""
    return np.where(np.isnan(zeiten), strafe, zeiten)


zeiten = np.array([12.5, np.nan, 48.0, 3.2, np.nan, 27.9])
print(anzahl_timeouts(zeiten))
print(langsamster_host(zeiten))
print(langsamste_hosts(zeiten, 2))
print(mit_strafwert(zeiten, 1000.0).tolist())


# Idee: np.isnan(zeiten) ist die Maske der Timeouts, ihre Summe deren Anzahl. Für den langsamsten Host
# überspringt np.nanargmax die Timeouts; vorher fängt anzahl_timeouts(zeiten) == len(zeiten) den Fall ab, dass
# alles nan ist (auch das leere Array: 0 == 0). np.argsort(-zeiten) ordnet die Indizes von der
# längsten zur kürzesten Zeit, nan landet am Ende; davon nimmt man min(k, Anzahl der Antworten) und macht mit
# .tolist() eine Liste daraus. np.where(np.isnan(zeiten), strafe, zeiten) baut ein neues Array.
#
# Anderer Weg: Zuerst die Nummern der Antworten mit np.flatnonzero(~np.isnan(zeiten)) bestimmen, nur deren
# Zeiten sortieren und die Nummern damit umordnen; argmax geht ebenso auf dieser Auswahl. Statt np.where geht
# kopie = zeiten.copy(); kopie[np.isnan(kopie)] = strafe, aber nicht ohne copy(). np.argsort(zeiten)[::-1]
# geht nicht direkt, weil die nan dann vorn stehen.
#
# Typische Fehler: zeiten == np.nan (immer False), zeiten.argmax() (liefert die Stelle eines nan), [:k] ohne
# die Timeouts abzuziehen (dann stehen Timeouts im Ergebnis), nanargmax ohne Prüfung (ValueError, wenn alle
# Hosts im Timeout sind) oder zeiten[np.isnan(zeiten)] = strafe (verändert das Array des Aufrufers).
#
# Laufzeit: O(n) für Maske, Zählen, nanargmax und where, O(n log n) für argsort; in Python laufen nur wenige
# Zeilen, die Arbeit erledigt numpy in C.
