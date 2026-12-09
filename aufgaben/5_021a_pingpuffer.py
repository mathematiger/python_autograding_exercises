"""Aufgabe 5_021a – Ping-Puffer                                  Stufe 5 ★★★★★

Ein kleiner Messrechner (etwa ein Raspberry Pi) am Internetanschluss
einer Außenstelle prüft die Verbindung, indem er jede Sekunde einen Ping
an einen Server schickt und die Antwortzeit in ganzen Millisekunden
protokolliert; Timeouts zählt er getrennt. Er hat nur wenig
Arbeitsspeicher, und der darf im Betrieb nicht wachsen: Beim Start
reserviert er einmal ein numpy-Array mit fester Kapazität und schreibt
die Messungen der Reihe nach hinein. Das Monitoring holt die Werte
regelmäßig ab (to_numpy), bevor der Puffer voll ist, und leert ihn dann
(reset). Ist er trotzdem einmal voll, meldet append einen Fehler, statt
wie ein Ringpuffer still die ältesten Messungen zu überschreiben.

Vervollständigen Sie die Klasse `PingPuffer`. __init__ ist vorgegeben:
self._daten ist das reservierte Array, self._anzahl der Füllstand.

- `__slots__` für genau die beiden Attribute _daten und _anzahl, damit
  der Puffer kein __dict__ hat und ein Tippfehler wie puffer._anzhal = 0
  einen AttributeError auslöst.
- `kapazitaet` ist eine property ohne Setter, die liefert, wie viele
  Werte der Puffer höchstens fasst; puffer.kapazitaet = 5 löst einen
  AttributeError aus.
- `append(self, wert)` schreibt wert an die nächste freie Stelle. Erlaubt
  sind ganze Zahlen vom Typ int oder numpy-Ganzzahlen (np.integer), aber
  nicht True und False; für alles andere (auch 12.0, "12", None, Listen)
  ein TypeError. Ist der Puffer voll, ein IndexError. Der Typ wird zuerst
  geprüft. Nach einem Fehler ist der Puffer unverändert.
- `__len__(self)` liefert den Füllstand.
- `__getitem__(self, index)`: Bei einer ganzen Zahl (int oder
  np.integer wie bei append, aber nicht bool) der Wert an dieser Stelle,
  auch mit negativem Index wie bei Listen, aber nur über die bisher
  geschriebenen Werte: Für index außerhalb von -len bis len - 1 ein
  IndexError. Bei einem Slice ein numpy-Array mit den ausgewählten
  geschriebenen Werten (ob View oder Kopie, ist egal). True, False und
  alle anderen Typen: TypeError.
- `__iter__(self)` liefert einen Iterator über die geschriebenen Werte.
- `to_numpy(self)` gibt die geschriebenen Werte als neues Array zurück, das
  sich keinen Speicher mit dem Puffer teilt.
- `reset(self)` leert den Puffer; danach kann er wieder bis zur
  Kapazität gefüllt werden.

Das reservierte Array wird nie ersetzt oder vergrößert.

    puffer = PingPuffer(4)
    puffer.append(23)
    puffer.append(np.int64(41))
    puffer.append(18)
    len(puffer), puffer.kapazitaet      →  3, 4
    puffer[-1], puffer[0]               →  18, 23
    puffer[3]                           →  IndexError (nur 3 Werte geschrieben)
    puffer[1:]                          →  array([41, 18])
    [int(w) for w in puffer]            →  [23, 41, 18]
    puffer.append(True)                 →  TypeError
    puffer.append(55)
    puffer.append(60)                   →  IndexError (voll)
    puffer.to_numpy()                   →  array([23, 41, 18, 55])
    puffer.reset()
    len(puffer)                         →  0

Grenzen: 1 ≤ kapazitaet ≤ 10**6. Werte, die append annimmt, liegen
zwischen 0 und 5000. Ein ganzzahliger Index liegt zwischen -10**7 und
10**7, ein Slice hat beliebige Grenzen und eine Schrittweite ungleich 0;
für Indizes anderer Typen gilt der TypeError von oben. append, __len__
und Zugriffe mit einer ganzen Zahl brauchen O(1) Schritte, egal wie
voll der Puffer ist.

Hintergrund: Eine Python-Liste wächst mit jedem append und speichert
jeden Wert als eigenes Python-Objekt (eine ganze Zahl braucht so rund
28 Byte für das Objekt plus 8 Byte für den Verweis in der Liste). Ein
numpy-Array speichert seine Werte dicht hintereinander mit fester Größe
(int64: 8 Byte je Wert), kann aber nicht wachsen. Für ganze ms bis
65 535 würde sogar np.uint16 mit 2 Byte je Wert reichen; hier bleibt es
beim vertrauten int64. np.append
baut jedes Mal ein neues, größeres Array und kopiert alles hinüber; in
einer Schleife kostet das O(n) je Wert und O(n²) insgesamt, und Speicher
wird ständig neu belegt und freigegeben. Darum legt man ein Array fester
Größe einmal vorab an und merkt sich, wie weit es gefüllt ist:

    daten = np.zeros(5, dtype=np.int64)   # einmal reservieren: 40 Byte
    anzahl = 0
    daten[anzahl] = 23                     # „anhängen“: in die nächste Stelle schreiben
    anzahl += 1
    daten                                  →  array([23,  0,  0,  0,  0])
    daten[:anzahl]                         →  array([23])

Der Speicher bleibt so konstant, egal wie viele Werte kommen, und jeder
Schreibzugriff kostet O(1). Der Preis: Hinter dem Füllstand stehen
Werte, die nie gemessen wurden, hier Nullen, nach einem reset die alten
Messungen. Eine 0 sähe aus wie eine echte Antwortzeit von 0 ms. Darum
dürfen len, Index, Slices und die Iteration nur daten[:anzahl] sehen,
nie das ganze Array. Ein negativer Index zählt vom Füllstand aus, nicht
vom Ende des Arrays: puffer[-1] ist der zuletzt geschriebene Wert.
Am einfachsten liest man über den View daten[:anzahl]:
daten[:anzahl][index] behandelt Slices, negative Indizes und Grenzen
genau richtig, während daten[index] hinter dem Füllstand still eine 0
liefert und daten[-1] die letzte Stelle des Arrays statt der letzten
Messung. Nur den Typ des Index muss man selbst prüfen, denn numpy nimmt
auch Listen, Masken und True an und liefert dann etwas ganz anderes.
reset muss die alten Werte nicht löschen: Es genügt, den Füllstand auf 0
zu setzen, das kostet O(1).

Ein Slice daten[:anzahl] ist ein View (Aufgabe 5_003): Wer ihn ändert,
ändert den Puffer. to_numpy gibt deshalb mit .copy() eine Kopie heraus.
__slots__ kennen Sie aus Aufgabe 5_004, property aus Aufgabe 4_005,
__getitem__ mit Slices und __len__ aus Aufgabe 5_021 und __iter__ aus
Aufgabe 4_032; iter(...) eines Arrays liefert einen fertigen Iterator.
bool ist eine Unterklasse von int, darum lässt isinstance(True, int)
True durch und muss mit isinstance(wert, bool) eigens ausgeschlossen
werden; numpy-Ganzzahlen wie np.int64(41) sind dagegen keine int,
sondern np.integer.
"""

import numpy as np


class PingPuffer:
    """Antwortzeiten in ms in einem numpy-Array fester Kapazität, gefüllt von vorn."""

    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __init__(self, kapazitaet):
        """Reserviert einmal ein Array für kapazitaet Werte; der Puffer ist zunächst leer."""
        self._daten = np.zeros(kapazitaet, dtype=np.int64)
        self._anzahl = 0

    @property
    def kapazitaet(self):
        """Wie viele Werte der Puffer höchstens fasst."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def append(self, wert):
        """Schreibt wert an die nächste freie Stelle; TypeError bei falschem Typ, IndexError, wenn voll."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __len__(self):
        """Gibt den Füllstand zurück."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __getitem__(self, index):
        """Ein geschriebener Wert (int-Index, auch negativ) oder ein Array (Slice)."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __iter__(self):
        """Gibt einen Iterator über die geschriebenen Werte zurück."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def to_numpy(self):
        """Gibt die geschriebenen Werte als neues Array zurück, ohne gemeinsamen Speicher."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def reset(self):
        """Leert den Puffer, ohne das Array neu anzulegen."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __repr__(self):
        """Zeigt die geschriebenen Werte und die Kapazität."""
        return f"PingPuffer({self.to_numpy().tolist()}, kapazitaet={self.kapazitaet})"


puffer = PingPuffer(4)
for zeit in [23, 41, 18]:
    puffer.append(zeit)
print(len(puffer), puffer.kapazitaet, puffer[-1], puffer[1:].tolist(), [int(wert) for wert in puffer])
print(puffer)
