# Automatisch erzeugt aus lehrkraft/muster/5_021a_pingpuffer.py - nicht von Hand ändern.
# vorlage-hash: df3f68dee96f3dce
# text-hash: f977e9825f750b7f
# thema: datenanalyse
# inhalt: numpy: Puffer mit fester Kapazität

def versuche(funktion):
    """Ruft funktion() auf; liefert (Ergebnis, None) oder (None, Ausnahme)."""
    try:
        return funktion(), None
    except Exception as fehler:
        return None, fehler


def anders(ergebnis, fehler):
    """Beschreibt, was statt des erwarteten Fehlers geschah."""
    if fehler is None:
        return f"liefert aber {ergebnis!r} ohne Fehler"
    return f"löst aber {type(fehler).__name__}: {fehler} aus"


def gefuellt(kapazitaet, werte):
    """Legt einen Puffer an und schreibt die Werte mit append hinein."""
    p = PingPuffer(kapazitaet)
    for wert in werte:
        p.append(wert)
    return p


def gefuellt_weiter(p, werte):
    """Schreibt weitere Werte in einen vorhandenen Puffer und gibt ihn zurück."""
    for wert in werte:
        p.append(wert)
    return p


def geschriebene(p):
    """Liest die geschriebenen Werte direkt aus dem Array, ohne die Methoden des Puffers."""
    return p._daten[: p._anzahl].tolist()


# append und len: drei Werte geschrieben
puffer, fehler = versuche(lambda: gefuellt(4, [23, 41, 18]))
ergebnis = (len(puffer), geschriebene(puffer)) if fehler is None else fehler
assert ergebnis == (3, [23, 41, 18]), (
    f"Nach drei append-Aufrufen mit 23, 41, 18 ergeben len(puffer) und die geschriebenen Werte {ergebnis!r}, "
    "erwartet war (3, [23, 41, 18]).\nTipp: Schreiben Sie wert nach self._daten[self._anzahl] und erhöhen Sie dann "
    "self._anzahl um 1."
)

# Die Kapazität
puffer = gefuellt(4, [23, 41, 18])
ergebnis, fehler = versuche(lambda: puffer.kapazitaet)
assert ergebnis == 4, f"PingPuffer(4).kapazitaet ergibt {ergebnis!r} {fehler or ''}, erwartet war 4."

# Ein Index liefert den geschriebenen Wert
puffer = gefuellt(4, [23, 41, 18])
ergebnis, fehler = versuche(lambda: [puffer[0], puffer[2]])
assert ergebnis == [23, 18], f"puffer[0], puffer[2] ergeben {ergebnis!r} {fehler or ''}, erwartet war [23, 18]."

# Ein negativer Index zählt vom Füllstand aus, nicht vom Ende des Arrays
puffer = gefuellt(4, [23, 41, 18])
ergebnis, fehler = versuche(lambda: [puffer[-1], puffer[-3]])
assert ergebnis == [18, 23], (
    f"puffer[-1], puffer[-3] bei 3 geschriebenen Werten (Kapazität 4) ergeben {ergebnis!r} {fehler or ''}, "
    "erwartet war [18, 23].\n"
    "Tipp: puffer[-1] ist der zuletzt geschriebene Wert, nicht die letzte Stelle des Arrays; "
    "nehmen Sie self._daten[:self._anzahl][index]."
)

# Hinter dem Füllstand: IndexError, auch wenn im Array dort eine 0 steht
puffer = gefuellt(4, [23, 41, 18])
for index in [3, 4, 10**7]:
    ergebnis, fehler = versuche(lambda: puffer[index])
    assert isinstance(fehler, IndexError), (
        f"puffer[{index}] bei 3 geschriebenen Werten (Kapazität 4) soll einen IndexError auslösen, "
        f"{anders(ergebnis, fehler)}.\nTipp: Hinter dem Füllstand steht noch keine Messung; prüfen Sie "
        "-len(self) <= index < len(self)."
    )

# Vor dem Anfang: IndexError
puffer = gefuellt(4, [23, 41, 18])
for index in [-4, -(10**7)]:
    ergebnis, fehler = versuche(lambda: puffer[index])
    assert isinstance(fehler, IndexError), (
        f"puffer[{index}] bei 3 geschriebenen Werten soll einen IndexError auslösen, {anders(ergebnis, fehler)}.\n"
        "Tipp: Ein negativer Index zählt vom Füllstand aus; gültig ist -len(self) <= index < len(self)."
    )

# Ein Slice liefert ein numpy-Array der geschriebenen Werte
puffer = gefuellt(4, [23, 41, 18])
ergebnis, fehler = versuche(lambda: puffer[1:])
assert isinstance(ergebnis, np.ndarray) and ergebnis.tolist() == [41, 18], (
    f"puffer[1:] ergibt {ergebnis!r} {fehler or ''}, erwartet war array([41, 18]).\n"
    "Tipp: Ein Slice darf nur die geschriebenen Werte sehen: self._daten[:self._anzahl][index]."
)

# Slices mit Schrittweite, negativen und zu großen Grenzen wie bei Listen
puffer = gefuellt(10, [5, 6, 7, 8, 9, 10])
liste = [5, 6, 7, 8, 9, 10]
for ausschnitt in [slice(None, None, -1), slice(-2, None), slice(1, 100, 2), slice(-100, 3), slice(4, 1)]:
    ergebnis, fehler = versuche(lambda: puffer[ausschnitt])
    assert isinstance(ergebnis, np.ndarray) and ergebnis.tolist() == liste[ausschnitt], (
        f"puffer[{ausschnitt.start}:{ausschnitt.stop}:{ausschnitt.step}] bei den Werten {liste} (Kapazität 10) ergibt "
        f"{ergebnis!r} {fehler or ''}, erwartet war ein Array mit {liste[ausschnitt]}."
    )

# numpy-Ganzzahlen als Index, etwa ein Ergebnis von np.argmax
puffer = gefuellt(4, [23, 41, 18])
ergebnis, fehler = versuche(lambda: [puffer[np.int64(1)], puffer[np.argmax(np.array([5, 9, 2]))]])
assert ergebnis == [41, 41], (
    f"puffer[np.int64(1)] und puffer[np.argmax(...)] "
    f"{anders(ergebnis, fehler) if fehler else 'ergeben ' + repr(ergebnis)}, erwartet war [41, 41].\n"
    "Tipp: Wie bei append gelten auch numpy-Ganzzahlen (np.integer) als ganze Zahl."
)

# Andere Typen als Index: TypeError
puffer = gefuellt(4, [23, 41, 18])
for index in ["1", 1.0, None, [0, 1]]:
    ergebnis, fehler = versuche(lambda: puffer[index])
    assert isinstance(fehler, TypeError), (
        f"puffer[{index!r}] soll einen TypeError auslösen, {anders(ergebnis, fehler)}.\n"
        "Tipp: Prüfen Sie in __getitem__ zuerst, ob index ein Slice oder eine ganze Zahl ist, und lösen Sie sonst "
        "selbst einen TypeError aus."
    )

# True und False als Index: TypeError
for index in [True, False]:
    ergebnis, fehler = versuche(lambda: puffer[index])
    assert isinstance(fehler, TypeError), (
        f"puffer[{index!r}] soll einen TypeError auslösen, {anders(ergebnis, fehler)}.\n"
        "Tipp: bool ist eine Unterklasse von int; schließen Sie es mit isinstance(index, bool) eigens aus."
    )

# Iteration nur über die geschriebenen Werte
puffer = gefuellt(6, [23, 41, 18])
ergebnis, fehler = versuche(lambda: [int(wert) for wert in puffer])
assert ergebnis == [23, 41, 18], (
    f"list(puffer) bei 3 geschriebenen Werten (Kapazität 6) ergibt {ergebnis!r} {fehler or ''}, erwartet war [23, 41, 18].\n"
    "Tipp: iter(self._daten[:self._anzahl]) läuft nur über die geschriebenen Werte."
)

# Ein Iterator ist bei jedem Durchlauf neu
ergebnis, fehler = versuche(lambda: ([int(w) for w in puffer], [int(w) for w in puffer]))
assert ergebnis == ([23, 41, 18], [23, 41, 18]), (
    f"Zwei Durchläufe for wert in puffer ergeben {ergebnis!r} {fehler or ''}, erwartet war zweimal [23, 41, 18].\n"
    "Tipp: __iter__ soll bei jedem Aufruf einen neuen Iterator liefern."
)

# append nimmt numpy-Ganzzahlen an
puffer = PingPuffer(3)
ergebnis, fehler = versuche(lambda: (puffer.append(np.int64(41)), puffer.append(np.int32(7)), geschriebene(puffer))[-1])
assert ergebnis == [41, 7], (
    f"Nach append(np.int64(41)) und append(np.int32(7)) sind die geschriebenen Werte {ergebnis!r} {fehler or ''}, "
    "erwartet war [41, 7].\nTipp: numpy-Ganzzahlen sind keine int, aber np.integer."
)

# append: falsche Typen lösen einen TypeError aus
for wert in [12.0, "12", None, [1, 2], np.array([1, 2]), np.float64(3.0)]:
    puffer = gefuellt(4, [23])
    ergebnis, fehler = versuche(lambda: puffer.append(wert))
    assert isinstance(fehler, TypeError), (
        f"puffer.append({wert!r}) soll einen TypeError auslösen, {anders(ergebnis, fehler)}."
    )

# append: True und False lösen einen TypeError aus
for wert in [True, False, np.bool_(True)]:
    puffer = gefuellt(4, [23])
    ergebnis, fehler = versuche(lambda: puffer.append(wert))
    assert isinstance(fehler, TypeError), (
        f"puffer.append({wert!r}) soll einen TypeError auslösen, {anders(ergebnis, fehler)}.\n"
        "Tipp: isinstance(True, int) ist True; schließen Sie bool mit isinstance(wert, bool) eigens aus."
    )

# Nach einem TypeError ist der Puffer unverändert
puffer = gefuellt(4, [23])
versuche(lambda: puffer.append("12"))
ergebnis = (puffer._anzahl, geschriebene(puffer))
assert ergebnis == (1, [23]), (
    f"Nach append(\"12\") auf einen Puffer mit [23] sind Füllstand und Werte {ergebnis!r}, erwartet war (1, [23]).\n"
    "Tipp: Prüfen Sie den Typ, bevor Sie etwas schreiben oder self._anzahl erhöhen."
)

# Voller Puffer: IndexError
puffer = gefuellt(2, [5, 6])
ergebnis, fehler = versuche(lambda: puffer.append(7))
assert isinstance(fehler, IndexError), (
    f"append(7) auf einen vollen Puffer (Kapazität 2) soll einen IndexError auslösen, {anders(ergebnis, fehler)}.\n"
    "Tipp: Ist self._anzahl schon gleich der Kapazität, lösen Sie einen IndexError aus, bevor Sie schreiben."
)

# Nach dem IndexError ist der Puffer unverändert
assert (puffer._anzahl, geschriebene(puffer)) == (2, [5, 6]), (
    f"Nach append(7) auf einen vollen Puffer mit [5, 6] sind Füllstand und Werte "
    f"{(puffer._anzahl, geschriebene(puffer))!r}, erwartet war (2, [5, 6])."
)

# Voller Puffer und falscher Typ: Der Typ wird zuerst geprüft
puffer = gefuellt(1, [5])
ergebnis, fehler = versuche(lambda: puffer.append("x"))
assert isinstance(fehler, TypeError), (
    f'append("x") auf einen vollen Puffer soll einen TypeError auslösen (der Typ wird zuerst geprüft), '
    f"{anders(ergebnis, fehler)}."
)

# Das reservierte Array wird nie ersetzt oder vergrößert
puffer = PingPuffer(5)
array_vorher = puffer._daten
for wert in [1, 2, 3, 4, 5]:
    puffer.append(wert)
versuche(lambda: puffer.append(6))
assert puffer._daten is array_vorher and len(puffer._daten) == 5, (
    "Nach dem Füllen hat der Puffer ein anderes oder größeres Array als beim Anlegen.\n"
    "Tipp: np.append baut jedes Mal ein neues Array; schreiben Sie stattdessen in self._daten[self._anzahl]."
)

# to_numpy liefert die geschriebenen Werte
puffer = gefuellt(6, [23, 41, 18, 55])
ergebnis, fehler = versuche(lambda: puffer.to_numpy())
assert isinstance(ergebnis, np.ndarray) and ergebnis.tolist() == [23, 41, 18, 55], (
    f"to_numpy() bei den Werten [23, 41, 18, 55] (Kapazität 6) ergibt {ergebnis!r} {fehler or ''}, "
    "erwartet war array([23, 41, 18, 55])."
)

# to_numpy liefert eine Kopie: Änderungen daran ändern den Puffer nicht
puffer = gefuellt(6, [23, 41, 18, 55])
kopie, fehler = versuche(lambda: puffer.to_numpy())
if isinstance(kopie, np.ndarray) and len(kopie) > 0:
    kopie[0] = 999
assert geschriebene(puffer) == [23, 41, 18, 55] and not np.shares_memory(kopie, puffer._daten), (
    f"Nach kopie = puffer.to_numpy(); kopie[0] = 999 sind die Werte im Puffer {geschriebene(puffer)}, erwartet war "
    "unverändert [23, 41, 18, 55], ohne gemeinsamen Speicher.\n"
    "Tipp: self._daten[:self._anzahl] ist ein View; .copy() macht eine Kopie."
)

# reset leert den Puffer
puffer = gefuellt(3, [23, 41, 18])
versuche(lambda: puffer.reset())
ergebnis, fehler = versuche(lambda: (len(puffer), [int(w) for w in puffer], puffer.to_numpy().tolist()))
assert ergebnis == (0, [], []), (
    f"Nach reset() ergeben len, list und to_numpy {ergebnis!r} {fehler or ''}, erwartet war (0, [], [])."
)

# Nach reset sind die alten Werte nicht mehr erreichbar
puffer = gefuellt(3, [23, 41, 18])
versuche(lambda: puffer.reset())
for index in [0, -1]:
    ergebnis, fehler = versuche(lambda: puffer[index])
    assert isinstance(fehler, IndexError), (
        f"Nach reset() soll puffer[{index}] einen IndexError auslösen, {anders(ergebnis, fehler)}.\n"
        "Tipp: Nach reset ist der Füllstand 0; die alten Werte im Array zählen nicht mehr."
    )

# Nach reset lässt sich der Puffer wieder bis zur Kapazität füllen
puffer = gefuellt(3, [23, 41, 18])
array_vorher = puffer._daten
versuche(lambda: puffer.reset())
ergebnis, fehler = versuche(lambda: geschriebene(gefuellt_weiter(puffer, [7, 8, 9])))
assert ergebnis == [7, 8, 9] and puffer._daten is array_vorher, (
    f"Nach reset() und append(7), append(8), append(9) bei Kapazität 3 sind die Werte {ergebnis!r} {fehler or ''}, "
    "erwartet war [7, 8, 9] im selben Array wie vorher."
)

# Leerer Puffer: len 0, jeder Index ein IndexError
puffer = PingPuffer(5)
ergebnis, fehler = versuche(lambda: (len(puffer), [int(w) for w in puffer], puffer[:].tolist()))
wert_index, fehler_index = versuche(lambda: puffer[0])
beschreibung_index = repr(fehler_index) if fehler_index else f"den Wert {wert_index!r} statt eines Fehlers"
assert ergebnis == (0, [], []) and isinstance(fehler_index, IndexError), (
    f"Für einen leeren Puffer ergeben len, list und puffer[:] {ergebnis!r} {fehler or ''}, und puffer[0] liefert "
    f"{beschreibung_index}; erwartet war (0, [], []) und ein IndexError."
)

# Kapazität 1
puffer = PingPuffer(1)
ergebnis, fehler = versuche(lambda: (puffer.append(0), puffer[0], puffer[-1], len(puffer))[1:])
voll = versuche(lambda: puffer.append(1))[1]
assert ergebnis == (0, 0, 1) and isinstance(voll, IndexError), (
    f"Bei Kapazität 1 ergeben append(0), puffer[0], puffer[-1], len {ergebnis!r} {fehler or ''}, danach append(1) "
    f"{voll!r}; erwartet war (0, 0, 1) und ein IndexError."
)

# kapazitaet ist eine property ohne Setter
puffer = PingPuffer(4)
ergebnis, fehler = versuche(lambda: setattr(puffer, "kapazitaet", 10))
assert isinstance(fehler, AttributeError) and isinstance(vars(PingPuffer).get("kapazitaet"), property), (
    "puffer.kapazitaet = 10 soll einen AttributeError auslösen, "
    f"{anders(ergebnis, fehler) if not isinstance(fehler, AttributeError) else 'kapazitaet ist aber keine property'}.\n"
    "Tipp: Eine property ohne Setter lässt sich nur lesen."
)

# __slots__: kein __dict__, ein Tippfehler löst einen AttributeError aus
puffer = PingPuffer(4)
ergebnis, fehler = versuche(lambda: setattr(puffer, "_anzhal", 0))
assert not hasattr(puffer, "__dict__") and isinstance(fehler, AttributeError), (
    f"puffer._anzhal = 0 soll einen AttributeError auslösen (ergibt {fehler!r}), und der Puffer soll kein __dict__ haben "
    f"(hat {'eins' if hasattr(puffer, '__dict__') else 'keins'}).\n"
    'Tipp: __slots__ = ("_daten", "_anzahl") in der Klasse.'
)


class Liste:
    """Vergleichsmodell: ein Puffer als gewöhnliche Python-Liste mit Kapazität."""

    def __init__(self, kapazitaet):
        """Legt ein leeres Modell mit dieser Kapazität an."""
        self.kapazitaet = kapazitaet
        self.werte = []


def schritt(zufall, p, modell, protokoll):
    """Führt eine zufällige Operation auf Puffer und Modell aus und meldet eine Abweichung als Text, sonst None."""
    art = zufall.choice(["append", "append", "append", "falsch", "index", "slice", "reset", "len"])
    if art in ("append", "falsch"):
        wert = zufall.randint(0, 5000) if art == "append" else zufall.choice([1.5, "7", None, True])
        protokoll.append(f"append({wert!r})")
        _, fehler = versuche(lambda: p.append(wert))
        if art == "falsch":
            erwartet = TypeError
        elif len(modell.werte) == modell.kapazitaet:
            erwartet = IndexError
        else:
            erwartet = None
            modell.werte.append(wert)
        if (erwartet is None and fehler is not None) or (erwartet is not None and not isinstance(fehler, erwartet)):
            return f"erwartet war {erwartet.__name__ if erwartet else 'kein Fehler'}, es kam {fehler!r}"
    elif art == "index":
        index = zufall.randint(-modell.kapazitaet - 2, modell.kapazitaet + 1)
        protokoll.append(f"puffer[{index}]")
        ergebnis, fehler = versuche(lambda: p[index])
        if -len(modell.werte) <= index < len(modell.werte):
            if fehler is not None or ergebnis != modell.werte[index]:
                return f"erwartet war {modell.werte[index]}, es kam {ergebnis!r} {fehler or ''}"
        elif not isinstance(fehler, IndexError):
            return f"erwartet war IndexError, es kam {ergebnis!r} {fehler!r}"
    elif art == "slice":
        grenzen = [None] + list(range(-modell.kapazitaet - 2, modell.kapazitaet + 2))
        ausschnitt = slice(zufall.choice(grenzen), zufall.choice(grenzen), zufall.choice([None, 1, 2, -1, -2]))
        protokoll.append(f"puffer[{ausschnitt.start}:{ausschnitt.stop}:{ausschnitt.step}]")
        ergebnis, fehler = versuche(lambda: p[ausschnitt])
        if not isinstance(ergebnis, np.ndarray) or ergebnis.tolist() != modell.werte[ausschnitt]:
            return f"erwartet war ein Array mit {modell.werte[ausschnitt]}, es kam {ergebnis!r} {fehler or ''}"
    elif art == "reset":
        protokoll.append("reset()")
        versuche(lambda: p.reset())
        modell.werte = []
    else:
        protokoll.append("len(puffer)")
        ergebnis, fehler = versuche(lambda: len(p))
        if ergebnis != len(modell.werte):
            return f"erwartet war {len(modell.werte)}, es kam {ergebnis!r} {fehler or ''}"
    return None


# 300 zufällige Abläufe aus append, Index, Slice, reset und len, verglichen mit einer Liste
zufall = Zufall(50211)
abweichung = None
for _ in range(300):
    kapazitaet = zufall.randint(1, 6)
    p, modell, protokoll = PingPuffer(kapazitaet), Liste(kapazitaet), []
    for _ in range(zufall.randint(1, 15)):
        abweichung = schritt(zufall, p, modell, protokoll)
        if abweichung:
            break
    if abweichung:
        break
assert abweichung is None, (
    f"Nach puffer = PingPuffer({kapazitaet}); {'; '.join(protokoll)}: {abweichung}."
)

# Obere Grenze: Kapazität 10**6, 100 000 Werte, Zugriffe und append in O(1)
puffer = PingPuffer(10**6)
for zeit in range(100_000):
    puffer.append(zeit % 60_001)
ergebnis, schritte = zaehle_schritte(lambda: (puffer[-1], puffer[0], puffer[50_000], len(puffer), puffer.append(7)))
assert ergebnis[:4] == (99_999 % 60_001, 0, 50_000, 100_000) and schritte <= 60, (
    f"Bei 100 000 Werten (Kapazität 10**6) ergeben puffer[-1], puffer[0], puffer[50000], len(puffer) {ergebnis[:4]!r} "
    f"und brauchen zusammen mit einem append {schritte} Schritte; erwartet waren (39998, 0, 50000, 100000) und "
    "höchstens 60 Schritte, also O(1).\nTipp: Gehen Sie nicht durch die Werte, sondern greifen Sie direkt auf self._daten zu."
)

# Obere Grenze: to_numpy und ein Slice über 100 001 Werte
ergebnis, fehler = versuche(lambda: (puffer.to_numpy().sum(), len(puffer[::1000]), puffer.kapazitaet))
erwartet = (sum(zeit % 60_001 for zeit in range(100_000)) + 7, 101, 10**6)
assert ergebnis == erwartet, (
    f"Bei 100 001 Werten ergeben to_numpy().sum(), len(puffer[::1000]) und kapazitaet {ergebnis!r} {fehler or ''}, "
    f"erwartet war {erwartet}."
)

# Die Ausgabe des Programms stimmt
ERWARTET = "3 4 18 [41, 18] [23, 41, 18]\nPingPuffer([23, 41, 18], kapazitaet=4)"
assert vergleichbar(AUSGABE) == vergleichbar(ERWARTET), f"Erwartete Ausgabe:\n{ERWARTET}\nIhr Programm:\n{AUSGABE}"
