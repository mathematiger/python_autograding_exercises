# Automatisch erzeugt aus lehrkraft/muster/3_014a_timeouts.py - nicht von Hand ändern.
# vorlage-hash: 6953a9d89bcfabdb
# text-hash: 73f96b5666f60117
# thema: datenanalyse
# inhalt: numpy: nan, argmax, argsort, where

NAN = float("nan")


def runde(werte):
    """Macht aus einer Liste (None für einen Timeout) ein float64-Array mit nan."""
    return np.array([NAN if wert is None else wert for wert in werte], dtype=np.float64)


def als_liste(array):
    """Macht aus einem Array eine Liste, in der nan als None steht, damit == vergleichen kann."""
    return [None if wert != wert else wert for wert in np.asarray(array).tolist()]


def liste_von(ergebnis):
    """Macht aus einem Array eine Liste, damit == den Inhalt vergleicht; den Typ prüft ein eigener Test."""
    if isinstance(ergebnis, np.ndarray):
        return ergebnis.tolist()
    return ergebnis


def versuche(funktion, *argumente):
    """Ruft funktion(*argumente) auf; liefert bei einer Ausnahme deren Beschreibung statt eines Ergebnisses."""
    try:
        return funktion(*argumente)
    except Exception as fehler:
        return f"{type(fehler).__name__}: {fehler}"


BEISPIEL = [12.5, None, 48.0, 3.2, None, 27.9]
zeiten = runde(BEISPIEL)

# anzahl_timeouts aus dem Beispiel
ergebnis = versuche(anzahl_timeouts, zeiten)
assert ergebnis == 2, (
    f"anzahl_timeouts({als_liste(zeiten)}) ergibt {ergebnis!r}, erwartet war 2 (None steht hier für nan).\n"
    "Tipp: zeiten == np.nan ist immer False; np.isnan(zeiten) findet die Timeouts."
)

# anzahl_timeouts mit anderen Werten (nicht fest hinschreiben!)
for werte, erwartet in [([None, None, None], 3), ([1.0, 2.0], 0), ([None, 0.01, None, 999.99], 2)]:
    ergebnis = versuche(anzahl_timeouts, runde(werte))
    assert ergebnis == erwartet, f"anzahl_timeouts({werte}) ergibt {ergebnis!r}, erwartet war {erwartet} (None steht für nan)."

# langsamster_host aus dem Beispiel
ergebnis = versuche(langsamster_host, zeiten)
assert ergebnis == 2, (
    f"langsamster_host({als_liste(zeiten)}) ergibt {ergebnis!r}, erwartet war 2 (48.0 ms).\n"
    "Tipp: argmax liefert die Stelle eines nan, wenn eines im Array steht; np.nanargmax überspringt nan."
)

# langsamster_host: der langsamste Host steht vorn, dahinter ein Timeout
ergebnis = versuche(langsamster_host, runde([900.0, None, 15.0]))
assert ergebnis == 0, (
    f"langsamster_host([900.0, None, 15.0]) ergibt {ergebnis!r}, erwartet war 0 (None steht für nan).\n"
    "Tipp: argmax liefert die Stelle eines nan, wenn eines im Array steht; np.nanargmax überspringt nan."
)

# langsamster_host: andere Werte ohne Timeout
ergebnis = versuche(langsamster_host, runde([3.0, 7.5, 7.4, 0.1]))
assert ergebnis == 1, f"langsamster_host([3.0, 7.5, 7.4, 0.1]) ergibt {ergebnis!r}, erwartet war 1."

# langsamster_host: Sind alle Hosts im Timeout, ist das Ergebnis None
ergebnis = versuche(langsamster_host, runde([None, None]))
assert ergebnis is None, (
    f"langsamster_host([None, None]) (alles nan) ergibt {ergebnis!r}, erwartet war None.\n"
    "Tipp: np.nanargmax löst einen ValueError aus, wenn alles nan ist; prüfen Sie das vorher, etwa ob "
    "anzahl_timeouts(zeiten) == len(zeiten) ist."
)

# langsamste_hosts aus dem Beispiel, k = 2
ergebnis = liste_von(versuche(langsamste_hosts, zeiten, 2))
assert ergebnis == [2, 5], (
    f"langsamste_hosts({als_liste(zeiten)}, 2) ergibt {ergebnis!r}, erwartet war [2, 5].\n"
    "Tipp: np.argsort(-zeiten) liefert die Indizes von der längsten zur kürzesten Zeit; [:k] nimmt die ersten k."
)

# langsamste_hosts: das Ergebnis ist eine Python-Liste
ergebnis = versuche(langsamste_hosts, zeiten, 2)
assert type(ergebnis) is list, (
    f"langsamste_hosts(…, 2) ergibt ein Objekt vom Typ {type(ergebnis).__name__}, erwartet war eine Liste.\n"
    "Tipp: .tolist() macht aus einem Array eine Liste."
)

# langsamste_hosts aus dem Beispiel, k = 10: nur die vier Hosts, die geantwortet haben
ergebnis = liste_von(versuche(langsamste_hosts, zeiten, 10))
assert ergebnis == [2, 5, 0, 3], (
    f"langsamste_hosts({als_liste(zeiten)}, 10) ergibt {ergebnis!r}, erwartet war [2, 5, 0, 3].\n"
    "Tipp: argsort sortiert nan ans Ende; nehmen Sie höchstens so viele Indizes, wie Hosts geantwortet haben."
)

# langsamste_hosts mit anderen Werten
for werte, k, erwartet in [
    ([5.0, 1.0, 3.0, 4.0], 3, [0, 3, 2]),
    ([None, 2.5, None, 9.0, 0.1], 2, [3, 1]),
    ([1.0, 2.0, 3.0], 1, [2]),
]:
    ergebnis = liste_von(versuche(langsamste_hosts, runde(werte), k))
    assert ergebnis == erwartet, f"langsamste_hosts({werte}, {k}) ergibt {ergebnis!r}, erwartet war {erwartet} (None steht für nan)."

# langsamste_hosts: k ist genau die Zahl der Hosts, die geantwortet haben
ergebnis = liste_von(versuche(langsamste_hosts, runde([None, 4.0, 6.0, None]), 2))
assert ergebnis == [2, 1], f"langsamste_hosts([None, 4.0, 6.0, None], 2) ergibt {ergebnis!r}, erwartet war [2, 1]."

# langsamste_hosts: Sind alle Hosts im Timeout, ist das Ergebnis eine leere Liste
ergebnis = liste_von(versuche(langsamste_hosts, runde([None, None, None]), 2))
assert ergebnis == [], (
    f"langsamste_hosts([None, None, None], 2) (alles nan) ergibt {ergebnis!r}, erwartet war [].\n"
    "Tipp: Timeouts gehören nicht ins Ergebnis, auch wenn dann weniger als k Hosts übrig bleiben."
)

# mit_strafwert aus dem Beispiel
ergebnis = versuche(mit_strafwert, zeiten, 1000.0)
erwartet = [12.5, 1000.0, 48.0, 3.2, 1000.0, 27.9]
assert isinstance(ergebnis, np.ndarray) and ergebnis.tolist() == erwartet, (
    f"mit_strafwert({als_liste(zeiten)}, 1000.0) ergibt {ergebnis!r}, erwartet war ein Array mit den Werten {erwartet}.\n"
    "Tipp: np.where(np.isnan(zeiten), strafe, zeiten) nimmt an den Timeouts strafe, sonst die Zeit."
)

# mit_strafwert lässt zeiten unverändert
zeiten = runde(BEISPIEL)
versuche(mit_strafwert, zeiten, 1000.0)
assert als_liste(zeiten) == BEISPIEL, (
    f"Nach mit_strafwert ist zeiten {als_liste(zeiten)}, erwartet war unverändert {BEISPIEL} (None steht für nan).\n"
    "Tipp: zeiten[np.isnan(zeiten)] = strafe schreibt in das Array des Aufrufers; np.where baut ein neues."
)

# mit_strafwert mit anderen Werten
for werte, strafe in [([None, 2.0], 5000.0), ([1.0, 2.0], 1000.0), ([None, None], 10000.0), ([], 1000.0)]:
    ergebnis = versuche(mit_strafwert, runde(werte), strafe)
    erwartet = [strafe if wert is None else wert for wert in werte]
    assert isinstance(ergebnis, np.ndarray) and ergebnis.tolist() == erwartet, (
        f"mit_strafwert({werte}, {strafe}) ergibt {ergebnis!r}, erwartet war ein Array mit den Werten {erwartet} "
        "(None steht für nan)."
    )

# Keine Messungen: anzahl_timeouts eines leeren Arrays ist 0
leer = runde([])
ergebnis = versuche(anzahl_timeouts, leer)
assert ergebnis == 0, f"anzahl_timeouts(leeres Array) ergibt {ergebnis!r}, erwartet war 0."

# Keine Messungen: langsamster_host eines leeren Arrays ist None
ergebnis = versuche(langsamster_host, leer)
assert ergebnis is None, (
    f"langsamster_host(leeres Array) ergibt {ergebnis!r}, erwartet war None.\n"
    "Tipp: Auch beim leeren Array hat kein Host geantwortet; np.nanargmax löst dort einen ValueError aus."
)

# Keine Messungen: langsamste_hosts eines leeren Arrays ist []
ergebnis = liste_von(versuche(langsamste_hosts, leer, 3))
assert ergebnis == [], f"langsamste_hosts(leeres Array, 3) ergibt {ergebnis!r}, erwartet war []."

# Die Arrays bleiben bei allen Auswertungen unverändert
zeiten = runde(BEISPIEL)
versuche(anzahl_timeouts, zeiten)
versuche(langsamster_host, zeiten)
versuche(langsamste_hosts, zeiten, 3)
assert als_liste(zeiten) == BEISPIEL, (
    f"Nach den Auswertungen ist zeiten {als_liste(zeiten)}, erwartet war unverändert {BEISPIEL} (None steht für nan)."
)


def zufallsrunde(zufall, anzahl):
    """Eine Runde mit anzahl Hosts, verschiedenen Zeiten und etwa einem Drittel Timeouts."""
    hundertstel = zufall.sample(range(1, 100_000), anzahl)
    return [None if zufall.random() < 0.3 else h / 100 for h in hundertstel]


def langsamste_von_hand(werte, k):
    """Vergleichslösung: Paare (Zeit, Nummer) ohne Timeouts mit sorted absteigend sortieren."""
    paare = sorted([(wert, nummer) for nummer, wert in enumerate(werte) if wert is not None], reverse=True)
    return [nummer for _, nummer in paare[:k]]


zufall = Zufall(3014)
ZUFAELLIGE = []
for _ in range(300):
    werte = zufallsrunde(zufall, zufall.randint(0, 12))
    ZUFAELLIGE.append((werte, zufall.randint(1, 14), zufall.choice([1000.0, 10000.0, zufall.randint(10000, 100000) / 10])))

# 300 zufällige Runden: anzahl_timeouts
for werte, _, _ in ZUFAELLIGE:
    ergebnis = versuche(anzahl_timeouts, runde(werte))
    assert ergebnis == werte.count(None), f"anzahl_timeouts({werte}) ergibt {ergebnis!r}, erwartet war {werte.count(None)}."

# Dieselben 300 Runden: langsamster_host
for werte, _, _ in ZUFAELLIGE:
    erwartet = (langsamste_von_hand(werte, 1) or [None])[0]
    ergebnis = versuche(langsamster_host, runde(werte))
    assert ergebnis == erwartet, f"langsamster_host({werte}) ergibt {ergebnis!r}, erwartet war {erwartet!r} (None steht für nan)."

# Dieselben 300 Runden: langsamste_hosts
for werte, k, _ in ZUFAELLIGE:
    erwartet = langsamste_von_hand(werte, k)
    ergebnis = liste_von(versuche(langsamste_hosts, runde(werte), k))
    assert ergebnis == erwartet, f"langsamste_hosts({werte}, {k}) ergibt {ergebnis!r}, erwartet war {erwartet} (None steht für nan)."

# Dieselben 300 Runden: mit_strafwert
for werte, _, strafe in ZUFAELLIGE:
    erwartet = [strafe if wert is None else wert for wert in werte]
    ergebnis = versuche(mit_strafwert, runde(werte), strafe)
    gleich = isinstance(ergebnis, np.ndarray) and ergebnis.tolist() == erwartet
    assert gleich, f"mit_strafwert({werte}, {strafe}) ergibt {ergebnis!r}, erwartet waren die Werte {erwartet}."

# An der oberen Grenze: 10 000 Hosts, die Ergebnisse stimmen
zufall = Zufall(30141)
GROSS = zufallsrunde(zufall, 10_000)
gross = runde(GROSS)
erwartet_k = langsamste_von_hand(GROSS, 10_000)
ergebnisse = {}
for name, funktion, argumente in [
    ("anzahl_timeouts", anzahl_timeouts, (gross,)),
    ("langsamster_host", langsamster_host, (gross,)),
    ("langsamste_hosts", langsamste_hosts, (gross, 10_000)),
    ("mit_strafwert", mit_strafwert, (gross, 1000.0)),
]:
    ergebnisse[name] = zaehle_schritte(funktion, *argumente)
erwartet_gross = {
    "anzahl_timeouts": GROSS.count(None),
    "langsamster_host": erwartet_k[0],
    "langsamste_hosts": erwartet_k,
    "mit_strafwert": [1000.0 if wert is None else wert for wert in GROSS],
}
falsch = []
for name, (ergebnis, _) in ergebnisse.items():
    if isinstance(ergebnis, np.ndarray):
        ergebnis = ergebnis.tolist()
    if ergebnis != erwartet_gross[name]:
        falsch.append(name)
assert not falsch, f"Bei 10 000 Hosts stimmen die Ergebnisse dieser Auswertungen nicht: {', '.join(falsch)}."

# An der oberen Grenze: keine Python-Schleife, höchstens 10 ausgeführte Zeilen je Auswertung
zu_viele = {name: schritte for name, (_, schritte) in ergebnisse.items() if schritte > 10}
assert not zu_viele, (
    f"Bei 10 000 Hosts brauchen diese Auswertungen mehr als 10 ausgeführte Zeilen: {zu_viele}.\n"
    "Tipp: Lassen Sie numpy rechnen: np.isnan, np.nanargmax, np.argsort und np.where kommen ohne Schleife aus."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "2\n2\n[2, 5]\n[12.5, 1000.0, 48.0, 3.2, 1000.0, 27.9]"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), (
    f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
    + (
        "\nTipp: In der Ausgabe stehen numpy-Zahlen wie np.int64(2); .tolist() und int(...) machen gewöhnliche "
        "Python-Zahlen daraus."
        if "np." in AUSGABE
        else ""
    )
)
