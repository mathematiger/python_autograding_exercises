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
- `__setitem__(self, index, wert)` überschreibt einen geschriebenen Wert,
  etwa um eine Messung zu korrigieren. Für index gilt dasselbe wie bei
  `__getitem__` mit einer ganzen Zahl (IndexError außerhalb von -len bis
  len - 1); Slices und alle anderen Typen: TypeError. Für wert gelten die
  Typen wie bei append. Die Typen werden zuerst geprüft. Nach einem Fehler
  ist der Puffer unverändert.
- `__iter__(self)` liefert einen Iterator über die geschriebenen Werte.
- `__contains__(self, wert)` für wert in puffer: True, wenn wert unter
  den geschriebenen Werten ist (wie bei einer Liste, also auch für 41.0
  oder np.int64(41)), sonst False. Werte hinter dem Füllstand zählen nicht.
- `to_numpy(self)` gibt die geschriebenen Werte als neues Array zurück, das
  sich keinen Speicher mit dem Puffer teilt.
- `reset(self)` leert den Puffer; danach kann er wieder bis zur
  Kapazität gefüllt werden.
- `__deepcopy__(self, memo)` für copy.deepcopy: ein neuer PingPuffer mit
  derselben Kapazität, demselben Füllstand und einem eigenen Array. Vorn
  darin stehen die geschriebenen Werte, dahinter Nullen wie in einem
  frisch angelegten Puffer, nicht die alten Messungen von vor einem
  reset. Das Original bleibt unverändert. memo brauchen Sie hier nicht.
- `__eq__(self, anderer)` für puffer == anderer: True, wenn anderer auch
  ein PingPuffer ist und dieselben geschriebenen Werte in derselben
  Reihenfolge hat, sonst False; die Kapazität und Werte hinter dem
  Füllstand zählen nicht. Das Ergebnis ist ein einzelner Wahrheitswert,
  kein Array. Ist anderer kein PingPuffer, geben Sie NotImplemented
  zurück; puffer == [23, 41] ergibt dann False.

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
    41 in puffer, 0 in puffer           →  True, False
    puffer[-1] = 19                     # Messung korrigieren
    puffer[3] = 7                       →  IndexError
    puffer.append(True)                 →  TypeError
    puffer.append(55)
    puffer.append(60)                   →  IndexError (voll)
    puffer.to_numpy()                   →  array([23, 41, 19, 55])
    puffer.reset()
    len(puffer)                         →  0
    puffer.append(31)
    kopie = copy.deepcopy(puffer)
    kopie.append(12)
    puffer.to_numpy(), kopie.to_numpy() →  array([31]), array([31, 12])
    kopie == puffer                     →  False
    puffer.append(12)
    kopie == puffer                     →  True
    puffer._daten                       →  array([31, 12, 19, 55])
    kopie._daten                        →  array([31, 12,  0,  0])
    19 in puffer                        →  False (steht nur hinter dem Füllstand)

Grenzen: 1 ≤ kapazitaet ≤ 10**6. Werte, die append annimmt, liegen
zwischen 0 und 5000. Ein ganzzahliger Index liegt zwischen -10**7 und
10**7, ein Slice hat beliebige Grenzen und eine Schrittweite ungleich 0;
für Indizes anderer Typen gilt der TypeError von oben. Für in ist wert
eine Zahl (int, float oder numpy-Zahl). append, __len__ sowie Lesen und
Schreiben mit einer ganzen Zahl als Index brauchen O(1) Schritte, egal
wie voll der Puffer ist.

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
genau richtig, auch beim Schreiben mit daten[:anzahl][index] = wert,
während daten[index] hinter dem Füllstand still eine 0
liefert und daten[-1] die letzte Stelle des Arrays statt der letzten
Messung. Nur den Typ des Index muss man selbst prüfen, denn numpy nimmt
auch Listen, Masken und True an und liefert dann etwas ganz anderes.
reset muss die alten Werte nicht löschen: Es genügt, den Füllstand auf 0
zu setzen, das kostet O(1). Dasselbe gilt für in und ==: wert in daten
fände auch die Nullen und alten Messungen hinter dem Füllstand.

puffer[i] = wert ruft puffer.__setitem__(i, wert) auf, wert in puffer
ruft puffer.__contains__(wert) auf (ohne diese Methode ginge Python die
Werte über __iter__ einzeln durch), a == b ruft a.__eq__(b) auf. Gibt
__eq__ NotImplemented zurück, fragt Python das andere Objekt und
vergleicht zuletzt die Identität (Aufgabe 3_039). Mit einem eigenen
__eq__ setzt Python __hash__ auf None (Aufgabe 4_003); das passt hier,
denn ein veränderlicher Puffer gehört nicht in eine Menge. Vorsicht bei
numpy: a == b vergleicht Arrays elementweise und liefert ein Array, und
bei verschiedener Länge wird ein Array mit einem Wert verbreitert
(Broadcasting): np.array([23]) == np.array([23, 23]) ergibt
array([ True,  True]), und .all() davon True. np.array_equal(a, b)
liefert dagegen einen einzigen Wahrheitswert und prüft auch die Länge.

Ein Slice daten[:anzahl] ist ein View (Aufgabe 5_003): Wer ihn ändert,
ändert den Puffer. to_numpy gibt deshalb mit .copy() eine Kopie heraus.

copy.deepcopy(x) baut eine vollständig unabhängige Kopie. Ohne eigene
Methode kopiert es bei einer Klasse mit __slots__ jedes Attribut tief,
hier also das ganze Array samt den alten Werten hinter dem Füllstand.
Hat die Klasse eine Methode __deepcopy__(self, memo), ruft
copy.deepcopy stattdessen sie auf und gibt ihr Ergebnis zurück. memo ist
ein Dictionary id(Original) → Kopie, das deepcopy durch den ganzen
Kopiervorgang reicht; gebraucht wird es erst, wenn ein Objekt andere
Objekte enthält, die man mit copy.deepcopy(..., memo) weiterkopiert, und
der Puffer enthält nur Zahlen. Eine Zuweisung an einen Slice,
neu[:n] = alt[:n], schreibt die Werte in das schon vorhandene Array neu,
statt einen View anzulegen.
__slots__ kennen Sie aus Aufgabe 5_004, property aus Aufgabe 4_005,
__getitem__ mit Slices, __len__ und __contains__ aus Aufgabe 5_021,
__setitem__ bei numpy aus Aufgabe 5_003 und __iter__ aus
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

    def __setitem__(self, index, wert):
        """Überschreibt einen geschriebenen Wert; TypeError bei falschem Typ, IndexError außerhalb des Füllstands."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __iter__(self):
        """Gibt einen Iterator über die geschriebenen Werte zurück."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __contains__(self, wert):
        """Gibt zurück, ob wert unter den geschriebenen Werten ist."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def to_numpy(self):
        """Gibt die geschriebenen Werte als neues Array zurück, ohne gemeinsamen Speicher."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def reset(self):
        """Leert den Puffer, ohne das Array neu anzulegen."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __deepcopy__(self, memo):
        """Gibt einen unabhängigen Puffer derselben Kapazität zurück, nur mit den geschriebenen Werten."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __eq__(self, anderer):
        """Gleich, wenn anderer ein PingPuffer mit denselben geschriebenen Werten ist; sonst NotImplemented."""
        pass  # ← Ersetzen Sie diese Zeile durch Ihren Code

    def __repr__(self):
        """Zeigt die geschriebenen Werte und die Kapazität."""
        return f"PingPuffer({self.to_numpy().tolist()}, kapazitaet={self.kapazitaet})"


puffer = PingPuffer(4)
for zeit in [23, 41, 18]:
    puffer.append(zeit)
print(len(puffer), puffer.kapazitaet, puffer[-1], puffer[1:].tolist(), [int(wert) for wert in puffer])
print(puffer)
