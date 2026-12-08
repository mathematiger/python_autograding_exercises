# Musterlösung, automatisch erzeugt aus lehrkraft/muster/2_009_verfuegbarkeit.py - nicht von Hand ändern.
# Erst ansehen, wenn Ihre eigene Lösung besteht: python pruefe.py 2_009_verfuegbarkeit

"""Aufgabe 2_009 – Verfügbarkeit                                 Stufe 2 ★★☆☆☆

Ein Rechenzentrum garantiert seinen Kunden im Vertrag eine Verfügbarkeit,
zum Beispiel 99.9 Prozent: In höchstens 0.1 Prozent der Zeit darf ein Dienst
ausfallen. Das Monitoring zählt jeden Monat, wie viele Minuten ein Dienst
nicht erreichbar war. Die Verfügbarkeit in Prozent ist der Anteil der Zeit,
in der er lief:

    Verfügbarkeit = (Gesamtminuten - Ausfallminuten) / Gesamtminuten * 100

Vervollständigen Sie zwei Funktionen:

- `verfuegbarkeit(ausfall, gesamt)` gibt die Verfügbarkeit in Prozent zurück.
- `ziel_erreicht(ausfall, gesamt, ziel)` gibt True zurück, wenn die
  Verfügbarkeit mindestens ziel Prozent beträgt, sonst False. Rechnen Sie
  die Verfügbarkeit hier nicht noch einmal aus, sondern rufen Sie
  verfuegbarkeit(...) auf.

Ein Monat mit 30 Tagen hat 43200 Minuten:

    verfuegbarkeit(30, 43200)          →  99.93055555555556
    verfuegbarkeit(0, 43200)           →  100.0
    ziel_erreicht(30, 43200, 99.9)     →  True
    ziel_erreicht(60, 43200, 99.9)     →  False
    ziel_erreicht(5, 1000, 99.5)       →  True   (genau erreicht zählt)

Grenzen: gesamt und ausfall sind ganze Zahlen mit 1 ≤ gesamt ≤ 10**6 und
0 ≤ ausfall ≤ gesamt. ziel ist eine Zahl mit 0 ≤ ziel ≤ 100.

Hintergrund: Eine Funktion darf andere Funktionen aufrufen, auch selbst
geschriebene; das kam schon in Aufgabe 1_040 vor. Die aufgerufene heißt
dann Hilfsfunktion. Ihr Ergebnis kann man direkt weiterverwenden:

    def quadrat(x):
        return x * x

    def flaeche_zwei_quadrate(a, b):
        return quadrat(a) + quadrat(b)

So steht jede Formel nur an einer Stelle. Findet man darin einen Fehler oder
ändert sich die Formel, korrigiert man sie einmal, und alle Funktionen, die
sie benutzen, rechnen danach richtig.

Tipp: Ein Vergleich wie a >= b ergibt schon True oder False; den können Sie
direkt mit return zurückgeben (Aufgaben 1_016 und 1_040).
"""


def verfuegbarkeit(ausfall, gesamt):
    """Gibt den Anteil der Minuten ohne Ausfall in Prozent zurück."""
    return (gesamt - ausfall) / gesamt * 100


def ziel_erreicht(ausfall, gesamt, ziel):
    """Gibt zurück, ob die Verfügbarkeit mindestens ziel Prozent beträgt."""
    return verfuegbarkeit(ausfall, gesamt) >= ziel


print(verfuegbarkeit(30, 43200))
print(ziel_erreicht(30, 43200, 99.9))


# Idee: verfuegbarkeit setzt die Formel aus dem Aufgabentext direkt in ein return.
# ziel_erreicht ruft verfuegbarkeit auf und vergleicht das Ergebnis mit ziel; der
# Vergleich mit >= ist schon True oder False und kann direkt zurückgegeben werden.
#
# Anderer Weg: Die Verfügbarkeit lässt sich auch als 100 - ausfall / gesamt * 100
# schreiben. In ziel_erreicht ginge if ... >= ziel: return True, sonst
# return False; das ist länger, macht aber dasselbe.
#
# Kommazahlen sind nicht exakt: Je nach Rechenweg wird „genau erreicht“ knapp
# verfehlt, etwa ergibt (500 - 13) / 500 * 100 den Wert 97.39999999999999,
# sodass ziel_erreicht(13, 500, 97.4) False liefert. Die Tests prüfen nur
# Grenzfälle, die bei jedem üblichen Rechenweg exakt herauskommen (wie 5 von
# 1000 Minuten).
#
# Typische Fehler: die Formel in ziel_erreicht noch einmal abschreiben statt die
# Hilfsfunktion aufzurufen, > statt >= (genau erreicht zählt), die Klammer um
# gesamt - ausfall vergessen oder ausfall und gesamt vertauschen.
