# Musterlösung, automatisch erzeugt aus lehrkraft/muster/2_020a_ressourcenplan.py - nicht von Hand ändern.
# Erst ansehen, wenn Ihre eigene Lösung besteht: python pruefe.py 2_020a_ressourcenplan

"""Aufgabe 2_020a – Ressourcenplan                               Stufe 2 ★★☆☆☆

Eine Projektleiterin plant, wie viele Stunden die Personen ihres Teams
an jedem Tag des nächsten Sprints (ein fester Zeitraum von meist zwei
Wochen) für das Projekt arbeiten. Der Plan ist eine Tabelle als Liste von
Listen (Aufgabe 2_020): Zeile p gehört zu Person Nummer p, Spalte t zu
Tag Nummer t, beide gezählt ab 0, und jeder Eintrag ist die Zahl der
gebuchten Stunden. Schreiben Sie drei Funktionen:

- `leerer_plan(personen, tage)` gibt einen neuen Plan mit personen
  Zeilen zurück, jede mit tage Nullen. Jede Zeile muss eine eigene
  Liste sein (siehe Hintergrund).
- `buchen(plan, buchungen)` trägt alle Buchungen in plan ein. buchungen
  ist eine Liste von Tupeln (person, tag, stunden); die Stunden kommen zu
  dem hinzu, was an dieser Stelle schon steht. buchen verändert plan
  selbst und gibt nichts zurück.
- `kopie(plan)` gibt eine Kopie des Plans zurück, in der die
  Projektleiterin Änderungen ausprobieren kann, ohne dass sich plan
  ändert, und umgekehrt.

    plan = leerer_plan(3, 4)
    plan   →  [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    buchen(plan, [(0, 1, 6), (2, 1, 4), (0, 1, 2)])
    plan   →  [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]]
    probe = kopie(plan)
    buchen(probe, [(1, 3, 8)])
    probe  →  [[0, 8, 0, 0], [0, 0, 0, 8], [0, 4, 0, 0]]
    plan   →  [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]]

Ob jemand an einem Tag mehr als acht Stunden hat, prüft hier niemand;
das erledigt ein anderes Programm.

Grenzen: personen ist eine ganze Zahl von 1 bis 200, tage eine von 1 bis
60. Ein Plan hat 1 bis 200 Zeilen, alle gleich lang mit 1 bis 60 ganzen
Zahlen von 0 bis 10**6. buchungen hat 0 bis 10 000 Einträge; für jeden
gilt 0 ≤ person < Anzahl der Zeilen, 0 ≤ tag < Länge einer Zeile und
1 ≤ stunden ≤ 24. Dieselbe Stelle kann mehrmals gebucht werden.

Hintergrund: Der Operator * wiederholt eine Liste: [0] * 4 ergibt
[0, 0, 0, 0]. Ein Kollege hat leerer_plan darum so geschrieben:

    return [[0] * tage] * personen

Das sieht richtig aus, ist es aber nicht. Das äußere * wiederholt nicht
die Zeile, sondern den Verweis auf dieselbe Zeile (Aliasing, Aufgabe
2_018): plan[0] is plan[1] ist True. Bucht man dann Person 0 am Tag 1,
stehen die Stunden bei allen Personen:

    plan = [[0] * 4] * 3
    plan[0][1] = 6
    plan   →  [[0, 6, 0, 0], [0, 6, 0, 0], [0, 6, 0, 0]]

Beim inneren [0] * tage passiert das nicht, weil eine Zahl sich nicht
verändern lässt; plan[0][1] = 6 legt einen neuen Wert an diese Stelle
(Aufgabe 2_019). Eigene Zeilen bekommt man, wenn [0] * tage in einer
Schleife für jede Person neu ausgewertet und mit append (Aufgabe 1_029)
angehängt wird; jeder Durchlauf erzeugt dann eine neue Liste.

Dasselbe Problem hat die Kopie: plan[:] (Aufgabe 2_018) legt nur eine
neue äußere Liste an, die auf dieselben Zeilen verweist. Eine Buchung in
der Kopie stünde dann auch im Original. Darum muss kopie jede Zeile
einzeln mit zeile[:] kopieren. plan[p][t] += stunden ist die Kurzform von
plan[p][t] = plan[p][t] + stunden.
"""


def leerer_plan(personen, tage):
    """Gibt einen Plan mit personen Zeilen aus je tage Nullen zurück, jede Zeile eine eigene Liste."""
    plan = []
    for person in range(personen):
        plan.append([0] * tage)
    return plan


def buchen(plan, buchungen):
    """Addiert die Stunden jeder Buchung (person, tag, stunden) zu plan[person][tag]."""
    for person, tag, stunden in buchungen:
        plan[person][tag] += stunden


def kopie(plan):
    """Gibt eine Kopie von plan zurück, die keine Zeile mit plan teilt."""
    neu = []
    for zeile in plan:
        neu.append(zeile[:])
    return neu


plan = leerer_plan(3, 4)
print(plan)
buchen(plan, [(0, 1, 6), (2, 1, 4), (0, 1, 2)])
print(plan)
probe = kopie(plan)
buchen(probe, [(1, 3, 8)])
print(probe)
print(plan)


# Idee: leerer_plan hängt in einer Schleife für jede Person ein neues [0] * tage an eine anfangs leere Liste an.
# Weil der Ausdruck in jedem Durchlauf neu ausgewertet wird, ist jede Zeile eine eigene Liste. buchen packt jedes
# Tupel in person, tag und stunden aus und erhöht plan[person][tag]; so landen die Stunden im Plan des Aufrufers.
# kopie legt eine neue äußere Liste an und hängt für jede Zeile deren Kopie zeile[:] an.
#
# Anderer Weg: Mit einer List Comprehension (Aufgabe 3_017) geht leerer_plan als
# [[0] * tage for person in range(personen)] und kopie als [zeile[:] for zeile in plan]; zeile.copy() oder
# list(zeile) kopieren eine Zeile ebenso. copy.deepcopy(plan) (Aufgabe 4_079) kopiert alles bis in jede Tiefe.
# buchen geht auch mit Indizes: for buchung in buchungen: plan[buchung[0]][buchung[1]] += buchung[2].
#
# Typische Fehler: [[0] * tage] * personen (alle Zeilen sind dieselbe Liste), die Zeile einmal vor der Schleife
# anlegen und immer wieder anhängen (derselbe Fehler), plan[:] oder list(plan) als Kopie (die Zeilen werden
# geteilt), plan[tag][person] statt plan[person][tag] oder = statt += (eine zweite Buchung überschreibt die
# erste).
