"""Aufgabe 4_002a – Textpuffer                                   Stufe 4 ★★★★☆

Ein Monitoring-Werkzeug soll im Terminal eine Statusanzeige zeigen, die
sich jede Sekunde erneuert, ähnlich wie das Programm top. Statt Zeile für
Zeile mit print zu schreiben, baut es das Bild zuerst in einem
Textpuffer auf: einem Raster aus zeilen × spalten Feldern, in jedem ein
Zeichen, anfangs alles Leerzeichen. Ist das Bild fertig, wird es auf
einmal ausgegeben, damit nichts flackert. Vervollständigen Sie die
Klasse `Textpuffer`:

- `__init__(self, zeilen, spalten)` speichert die Größe in den
  Attributen `zeilen` und `spalten` und legt den leeren Puffer an.
- `_pruefe_stelle(self, zeile, spalte)` löst einen IndexError aus, wenn
  die Stelle nicht im Puffer liegt, also nicht 0 ≤ zeile < zeilen und
  0 ≤ spalte < spalten gilt; sonst tut sie nichts. Auch negative Zahlen
  sind falsch.
- `__getitem__(self, stelle)`: puffer[zeile, spalte] liefert das
  Zeichen an dieser Stelle; IndexError, wenn sie nicht im Puffer liegt.
- `__setitem__(self, stelle, zeichen)`: puffer[zeile, spalte] = zeichen
  schreibt das Zeichen an diese Stelle. IndexError wie bei __getitem__;
  ValueError, wenn zeichen nicht genau ein Zeichen lang ist.
- `schreibe(self, zeile, spalte, text)` schreibt text ab dieser Stelle
  nach rechts. Was über den rechten Rand hinausgeht, wird abgeschnitten;
  liegt schon die Startstelle nicht im Puffer, gibt es einen IndexError.
- `__str__(self)` liefert den ganzen Puffer: die Zeilen von oben nach
  unten, getrennt durch "\\n", jede genau spalten Zeichen lang, auch mit
  Leerzeichen am Ende.

Löst eine Methode eine Ausnahme aus, bleibt der Puffer unverändert. Ist
bei __setitem__ sowohl die Stelle als auch das Zeichen falsch, ist jede
der beiden Ausnahmen richtig.

    puffer = Textpuffer(3, 10)
    puffer.schreibe(0, 0, "CPU  23 %")
    puffer.schreibe(1, 0, "RAM  97 %")
    puffer[1, 9] = "!"
    puffer.schreibe(2, 6, "Netz ok")
    puffer[1, 9]          →  "!"
    str(puffer)           →  "CPU  23 % \\nRAM  97 %!\\n      Netz"
    puffer[3, 0]          →  IndexError
    puffer[0, -1]         →  IndexError
    puffer[0, 0] = "ab"   →  ValueError

Von "Netz ok" passen ab Spalte 6 nur vier Zeichen in die Zeile.

Grenzen: zeilen und spalten sind ganze Zahlen von 1 bis 200. Die Stelle
ist immer ein Tupel aus zwei ganzen Zahlen von -10**6 bis 10**6, ebenso
zeile und spalte bei schreibe. zeichen ist ein Text beliebiger Länge,
auch "", text einer mit 0 bis 1000 Zeichen ohne Zeilenumbruch. Ein
Zugriff mit puffer[…] soll nicht mit der Größe des Puffers langsamer
werden, schreibe höchstens mit der Länge von text.

Hintergrund: Die eckigen Klammern sind wie + oder len() nur eine
Schreibweise für einen Methodenaufruf (Dunder-Methoden, Aufgabe 4_001):

    puffer[stelle]            ruft  puffer.__getitem__(stelle)
    puffer[stelle] = zeichen  ruft  puffer.__setitem__(stelle, zeichen)

Stehen in den Klammern zwei Werte mit Komma, bilden sie ein Tupel
(Aufgabe 1_044), so wie a = 1, 2 das Tupel (1, 2) ergibt. Die Methode
bekommt also nur ein Argument und packt es selbst aus:

    class Schachbrett:
        def __init__(self):
            self._felder = {}

        def __getitem__(self, stelle):
            zeile, spalte = stelle        # brett[2, 5] → stelle ist (2, 5)
            return self._felder.get((zeile, spalte), ".")

        def __setitem__(self, stelle, figur):
            self._felder[stelle] = figur

    brett = Schachbrett()
    brett[0, 4] = "K"                     # ruft __setitem__(brett, (0, 4), "K")
    brett[0, 4]                           →  "K"

Innen speichert ein Textpuffer seine Zeichen am einfachsten als Liste
von Listen (Aufgabe 2_020a; Vorsicht vor [[" "] * spalten] * zeilen).
Warum dann nicht gleich puffer.felder[zeile][spalte]? Erstens müsste,
wer die Klasse benutzt, wissen, wie sie innen gebaut ist; mit puffer[z, s]
darf sich das später ändern. Zweitens kann die Klasse jeden Zugriff
prüfen. Eine Liste tut das nicht: liste[-1] ist das letzte Element,
darum stünde ein Zeichen bei Spalte -1 ohne Meldung am rechten Rand. Der
Unterstrich in _pruefe_stelle und _felder sagt, dass das nur für die
Klasse selbst gedacht ist. IndexError ist die Ausnahme, die auch Listen
bei einem Index außerhalb auslösen; so verhält sich der Puffer, wie man
es erwartet. In den eigenen Methoden ruft self[zeile, spalte] = zeichen
ebenfalls __setitem__ auf, mit allen Prüfungen.
"""


class Textpuffer:
    """Ein Raster aus zeilen × spalten Zeichen, anfangs alles Leerzeichen."""

    def __init__(self, zeilen, spalten):
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def _pruefe_stelle(self, zeile, spalte):
        """Löst einen IndexError aus, wenn (zeile, spalte) nicht im Puffer liegt."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __getitem__(self, stelle):
        """Gibt das Zeichen an der Stelle (zeile, spalte) zurück."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __setitem__(self, stelle, zeichen):
        """Schreibt genau ein Zeichen an die Stelle (zeile, spalte)."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def schreibe(self, zeile, spalte, text):
        """Schreibt text ab (zeile, spalte) nach rechts und schneidet am rechten Rand ab."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __str__(self):
        """Gibt alle Zeilen des Puffers untereinander als einen Text zurück."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


puffer = Textpuffer(3, 10)
puffer.schreibe(0, 0, "CPU  23 %")
puffer.schreibe(1, 0, "RAM  97 %")
puffer[1, 9] = "!"
puffer.schreibe(2, 6, "Netz ok")
print(puffer[1, 9])
print(puffer)
