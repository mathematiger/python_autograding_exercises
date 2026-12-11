# Automatisch erzeugt aus lehrkraft/muster/3_014b_ticketeingang.py - nicht von Hand ändern.
# vorlage-hash: 36bc1a3892bfdf61
# text-hash: f8350866cea3dcc6
# thema: datenanalyse
# inhalt: numpy: concatenate, sort, diff, cumsum, unique

def zeiten(werte):
    """Macht aus einer Liste ein int64-Array wie in den Grenzen."""
    return np.array(werte, dtype=np.int64)


def texte(werte):
    """Macht aus einer Liste von Texten ein numpy-Array von Texten."""
    return np.array(werte, dtype=str)


def liste_von(ergebnis):
    """Macht aus einem Array eine Liste, damit == den Inhalt vergleicht; den Typ prüft ein eigener Test."""
    if isinstance(ergebnis, (np.ndarray, np.generic)):
        return ergebnis.tolist()
    return ergebnis


def paare_von(ergebnis):
    """Macht aus dem Ergebnis von pausen eine Liste von Tupeln, damit == den Inhalt vergleicht; die Form prüft ein eigener Test."""
    ergebnis = liste_von(ergebnis)
    if not isinstance(ergebnis, list):
        return ergebnis
    paare = []
    for paar in ergebnis:
        if isinstance(paar, (list, tuple, np.ndarray)):
            paar = tuple(liste_von(paar))
        paare.append(paar)
    return paare


def versuche(funktion, *argumente):
    """Ruft funktion(*argumente) auf; liefert bei einer Ausnahme deren Beschreibung statt eines Ergebnisses."""
    try:
        return funktion(*argumente)
    except Exception as fehler:
        return f"{type(fehler).__name__}: {fehler}"


def nur_python_werte(wert):
    """Prüft, ob wert nur aus gewöhnlichen Python-Werten besteht (keine numpy-Zahlen oder -Texte)."""
    if isinstance(wert, (list, tuple)):
        return all(nur_python_werte(teil) for teil in wert)
    if isinstance(wert, dict):
        return all(nur_python_werte(schluessel) and nur_python_werte(w) for schluessel, w in wert.items())
    return type(wert) in (int, str)


TELEFON = [482, 490, 545, 610]
MAIL = [475, 490, 503, 700]
EINGANG = [475, 482, 490, 490, 503, 545, 610, 700]
KATEGORIEN = ["netz", "hardware", "netz", "zugang", "netz", "hardware"]

TIPP_DIFF = (
    "Tipp: np.diff(eingang) ist um eins kürzer als eingang; Abstand i liegt zwischen eingang[i] und "
    "eingang[i + 1]. Eine Maske darüber passt auf eingang[:-1] (von) und eingang[1:] (bis)."
)

# zusammenfuehren: alle Zeiten des Beispiels kommen vor
ergebnis = liste_von(versuche(zusammenfuehren, zeiten(TELEFON), zeiten(MAIL)))
assert isinstance(ergebnis, list) and sorted(ergebnis) == EINGANG, (
    f"zusammenfuehren({TELEFON}, {MAIL}) ergibt {ergebnis!r}, erwartet waren die Zeiten {EINGANG} (in beliebiger "
    "Reihenfolge geprüft).\nTipp: np.concatenate((telefon, mail)) hängt die beiden Arrays hintereinander."
)

# zusammenfuehren aus dem Beispiel: aufsteigend sortiert
ergebnis = liste_von(versuche(zusammenfuehren, zeiten(TELEFON), zeiten(MAIL)))
assert ergebnis == EINGANG, (
    f"zusammenfuehren({TELEFON}, {MAIL}) ergibt {ergebnis!r}, erwartet war {EINGANG}.\n"
    "Tipp: np.concatenate sortiert nicht; np.sort(…) gibt eine sortierte Kopie zurück."
)

# zusammenfuehren: das Ergebnis ist ein numpy-Array
ergebnis = versuche(zusammenfuehren, zeiten(TELEFON), zeiten(MAIL))
assert isinstance(ergebnis, np.ndarray), (
    f"zusammenfuehren(…) ergibt ein Objekt vom Typ {type(ergebnis).__name__}, erwartet war ein numpy-Array.\n"
    "Tipp: sorted(…) liefert eine Liste; np.sort(…) ein Array."
)

# zusammenfuehren mit anderen Werten (nicht fest hinschreiben!)
for telefon, mail in [([1, 2, 3], [0, 5]), ([100], [100]), ([7, 1000, 1439], [8, 9, 10, 11])]:
    erwartet = sorted(telefon + mail)
    ergebnis = liste_von(versuche(zusammenfuehren, zeiten(telefon), zeiten(mail)))
    assert ergebnis == erwartet, f"zusammenfuehren({telefon}, {mail}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# zusammenfuehren: ein Weg ohne Tickets
ergebnis = liste_von(versuche(zusammenfuehren, zeiten([]), zeiten([3, 4])))
assert ergebnis == [3, 4], f"zusammenfuehren([], [3, 4]) ergibt {ergebnis!r}, erwartet war [3, 4]."

# zusammenfuehren: beide Wege ohne Tickets
ergebnis = liste_von(versuche(zusammenfuehren, zeiten([]), zeiten([])))
assert ergebnis == [], f"zusammenfuehren([], []) ergibt {ergebnis!r}, erwartet war []."

# zusammenfuehren lässt telefon und mail unverändert
telefon, mail = zeiten(TELEFON), zeiten(MAIL)
versuche(zusammenfuehren, telefon, mail)
assert telefon.tolist() == TELEFON and mail.tolist() == MAIL, (
    f"Nach zusammenfuehren sind telefon {telefon.tolist()} und mail {mail.tolist()}, erwartet war beides unverändert."
)

# pausen aus dem Beispiel, mindestens 60
ergebnis = paare_von(versuche(pausen, zeiten(EINGANG), 60))
assert ergebnis == [(545, 610), (610, 700)], (
    f"pausen({EINGANG}, 60) ergibt {ergebnis!r}, erwartet war [(545, 610), (610, 700)].\n" + TIPP_DIFF
)

# pausen aus dem Beispiel, mindestens 40
ergebnis = paare_von(versuche(pausen, zeiten(EINGANG), 40))
assert ergebnis == [(503, 545), (545, 610), (610, 700)], (
    f"pausen({EINGANG}, 40) ergibt {ergebnis!r}, erwartet war [(503, 545), (545, 610), (610, 700)].\n" + TIPP_DIFF
)

# pausen: eine Pause von genau mindestens Minuten zählt mit
ergebnis = paare_von(versuche(pausen, zeiten([100, 130, 140]), 30))
assert ergebnis == [(100, 130)], (
    f"pausen([100, 130, 140], 30) ergibt {ergebnis!r}, erwartet war [(100, 130)].\n"
    "Tipp: Gesucht sind Pausen von mindestens 30 Minuten, also Abstand >= mindestens."
)

# pausen: das Ergebnis ist eine Liste von Tupeln gewöhnlicher ganzer Zahlen
ergebnis = versuche(pausen, zeiten(EINGANG), 60)
tupel = isinstance(ergebnis, list) and all(type(paar) is tuple for paar in ergebnis)
assert tupel and nur_python_werte(ergebnis), (
    f"pausen({EINGANG}, 60) ergibt {ergebnis!r}, erwartet war eine Liste von Tupeln gewöhnlicher ganzer Zahlen.\n"
    "Tipp: list(zip(a.tolist(), b.tolist())) baut aus zwei Arrays eine Liste von Tupeln mit Python-Zahlen."
)

# pausen mit anderen Werten
for eingang, mindestens, erwartet in [
    ([0, 10, 20, 35], 15, [(20, 35)]),
    ([0, 1439], 1, [(0, 1439)]),
    ([5, 5, 5], 1, []),
    ([60, 200, 201, 400, 401, 402], 100, [(60, 200), (201, 400)]),
]:
    ergebnis = paare_von(versuche(pausen, zeiten(eingang), mindestens))
    assert ergebnis == erwartet, f"pausen({eingang}, {mindestens}) ergibt {ergebnis!r}, erwartet war {erwartet}.\n" + TIPP_DIFF

# pausen: keine Pause ist lang genug
ergebnis = paare_von(versuche(pausen, zeiten(EINGANG), 1440))
assert ergebnis == [], f"pausen({EINGANG}, 1440) ergibt {ergebnis!r}, erwartet war []."

# pausen: ein einziges Ticket hat keine Pause
ergebnis = paare_von(versuche(pausen, zeiten([480]), 1))
assert ergebnis == [], (
    f"pausen([480], 1) ergibt {ergebnis!r}, erwartet war [].\n"
    "Tipp: Die Zeit vor dem ersten und nach dem letzten Ticket zählt nicht."
)

# pausen: ein Tag ohne Tickets hat keine Pause
ergebnis = paare_von(versuche(pausen, zeiten([]), 1))
assert ergebnis == [], f"pausen([], 1) ergibt {ergebnis!r}, erwartet war []."

# pausen lässt eingang unverändert
eingang = zeiten(EINGANG)
versuche(pausen, eingang, 40)
assert eingang.tolist() == EINGANG, f"Nach pausen ist eingang {eingang.tolist()}, erwartet war unverändert {EINGANG}."

# bis_stunde aus dem Beispiel
ergebnis = liste_von(versuche(bis_stunde, zeiten([3, 9, 6, 4, 0, 5])))
assert ergebnis == [3, 12, 18, 22, 22, 27], (
    f"bis_stunde([3, 9, 6, 4, 0, 5]) ergibt {ergebnis!r}, erwartet war [3, 12, 18, 22, 22, 27].\n"
    "Tipp: np.cumsum(pro_stunde) bildet die laufende Summe; pro_stunde.sum() ist nur die letzte Zahl davon."
)

# bis_stunde: das Ergebnis ist ein numpy-Array
ergebnis = versuche(bis_stunde, zeiten([3, 9, 6, 4, 0, 5]))
assert isinstance(ergebnis, np.ndarray), (
    f"bis_stunde(…) ergibt ein Objekt vom Typ {type(ergebnis).__name__}, erwartet war ein numpy-Array."
)

# bis_stunde mit anderen Werten
for pro_stunde, erwartet in [([0, 0, 1], [0, 0, 1]), ([10_000] * 24, [10_000 * (i + 1) for i in range(24)]), ([7], [7])]:
    ergebnis = liste_von(versuche(bis_stunde, zeiten(pro_stunde)))
    assert ergebnis == erwartet, f"bis_stunde({pro_stunde}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# bis_stunde lässt pro_stunde unverändert
pro_stunde = zeiten([3, 9, 6])
versuche(bis_stunde, pro_stunde)
assert pro_stunde.tolist() == [3, 9, 6], f"Nach bis_stunde ist pro_stunde {pro_stunde.tolist()}, erwartet war unverändert [3, 9, 6]."

# je_kategorie aus dem Beispiel
ergebnis = versuche(je_kategorie, texte(KATEGORIEN))
assert ergebnis == {"hardware": 2, "netz": 3, "zugang": 1}, (
    f"je_kategorie({KATEGORIEN}) ergibt {ergebnis!r}, erwartet war {{'hardware': 2, 'netz': 3, 'zugang': 1}}.\n"
    "Tipp: werte, anzahlen = np.unique(kategorien, return_counts=True) liefert beide Arrays; dict(zip(…)) macht "
    "daraus ein Dictionary."
)

# je_kategorie: die Kategorien stehen alphabetisch
ergebnis = versuche(je_kategorie, texte(["zugang", "netz", "zugang", "hardware"]))
reihenfolge = list(ergebnis) if isinstance(ergebnis, dict) else ergebnis
assert reihenfolge == ["hardware", "netz", "zugang"], (
    f"je_kategorie(['zugang', 'netz', 'zugang', 'hardware']) hat die Schlüssel {reihenfolge!r}, erwartet war die "
    "Reihenfolge ['hardware', 'netz', 'zugang'].\nTipp: np.unique gibt die Werte schon sortiert zurück."
)

# je_kategorie: Schlüssel und Anzahlen sind gewöhnliche Python-Werte
ergebnis = versuche(je_kategorie, texte(KATEGORIEN))
assert isinstance(ergebnis, dict) and nur_python_werte(ergebnis), (
    f"je_kategorie(…) ergibt {ergebnis!r}, erwartet war ein Dictionary mit gewöhnlichen Texten und ganzen Zahlen.\n"
    "Tipp: werte.tolist() und anzahlen.tolist() machen aus den Arrays Listen mit Python-Werten."
)

# je_kategorie mit anderen Werten
for kategorien, erwartet in [(["drucker"], {"drucker": 1}), (["a", "b", "a", "a", "c", "b"], {"a": 3, "b": 2, "c": 1})]:
    ergebnis = versuche(je_kategorie, texte(kategorien))
    assert ergebnis == erwartet, f"je_kategorie({kategorien}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# je_kategorie: keine Tickets ergeben ein leeres Dictionary
ergebnis = versuche(je_kategorie, texte([]))
assert ergebnis == {}, f"je_kategorie(leeres Array) ergibt {ergebnis!r}, erwartet war {{}}."


def pausen_von_hand(eingang, mindestens):
    """Vergleichslösung: geht die Nachbarn mit einer Schleife durch."""
    gefunden = []
    for i in range(len(eingang) - 1):
        if eingang[i + 1] - eingang[i] >= mindestens:
            gefunden.append((eingang[i], eingang[i + 1]))
    return gefunden


def je_kategorie_von_hand(kategorien):
    """Vergleichslösung: zählt mit einem Dictionary und sortiert die Schlüssel."""
    anzahl = {}
    for kategorie in kategorien:
        anzahl[kategorie] = anzahl.get(kategorie, 0) + 1
    return {kategorie: anzahl[kategorie] for kategorie in sorted(anzahl)}


def zufallszeiten(zufall, anzahl):
    """Erzeugt anzahl aufsteigend sortierte Zeiten von 0 bis 1439, Doppelte möglich."""
    return sorted(zufall.randint(0, 1439) for _ in range(anzahl))


WOERTER = ["netz", "hardware", "zugang", "drucker", "software", "telefon", "mail"]
zufall = Zufall(30142)
ZUFAELLIGE = []
for _ in range(300):
    telefon, mail = zufallszeiten(zufall, zufall.randint(0, 10)), zufallszeiten(zufall, zufall.randint(0, 10))
    pro_stunde = [zufall.randint(0, 50) for _ in range(zufall.randint(1, 24))]
    kategorien = [zufall.choice(WOERTER) for _ in range(zufall.randint(0, 15))]
    ZUFAELLIGE.append((telefon, mail, zufall.randint(1, 300), pro_stunde, kategorien))

# 300 zufällige Tage: zusammenfuehren
for telefon, mail, _, _, _ in ZUFAELLIGE:
    erwartet = sorted(telefon + mail)
    ergebnis = liste_von(versuche(zusammenfuehren, zeiten(telefon), zeiten(mail)))
    assert ergebnis == erwartet, f"zusammenfuehren({telefon}, {mail}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Dieselben 300 Tage: pausen
for telefon, mail, mindestens, _, _ in ZUFAELLIGE:
    eingang = sorted(telefon + mail)
    erwartet = pausen_von_hand(eingang, mindestens)
    ergebnis = paare_von(versuche(pausen, zeiten(eingang), mindestens))
    assert ergebnis == erwartet, f"pausen({eingang}, {mindestens}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Dieselben 300 Tage: bis_stunde
for _, _, _, pro_stunde, _ in ZUFAELLIGE:
    erwartet = [sum(pro_stunde[: i + 1]) for i in range(len(pro_stunde))]
    ergebnis = liste_von(versuche(bis_stunde, zeiten(pro_stunde)))
    assert ergebnis == erwartet, f"bis_stunde({pro_stunde}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Dieselben 300 Tage: je_kategorie
for _, _, _, _, kategorien in ZUFAELLIGE:
    erwartet = je_kategorie_von_hand(kategorien)
    ergebnis = versuche(je_kategorie, texte(kategorien))
    gleich = isinstance(ergebnis, dict) and list(ergebnis.items()) == list(erwartet.items())
    assert gleich, f"je_kategorie({kategorien}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# An der oberen Grenze: je 10 000 Tickets, die Ergebnisse stimmen
zufall = Zufall(301421)
TELEFON_GROSS, MAIL_GROSS = zufallszeiten(zufall, 10_000), zufallszeiten(zufall, 10_000)
EINGANG_GROSS = sorted(TELEFON_GROSS + MAIL_GROSS)
PRO_STUNDE_GROSS = [zufall.randint(0, 10_000) for _ in range(24)]
KATEGORIEN_GROSS = [zufall.choice(WOERTER) for _ in range(20_000)]
ergebnisse = {}
for name, funktion, argumente in [
    ("zusammenfuehren", zusammenfuehren, (zeiten(TELEFON_GROSS), zeiten(MAIL_GROSS))),
    ("pausen", pausen, (zeiten(EINGANG_GROSS), 1)),
    ("bis_stunde", bis_stunde, (zeiten(PRO_STUNDE_GROSS),)),
    ("je_kategorie", je_kategorie, (texte(KATEGORIEN_GROSS),)),
]:
    ergebnisse[name] = zaehle_schritte(funktion, *argumente)
erwartet_gross = {
    "zusammenfuehren": EINGANG_GROSS,
    "pausen": pausen_von_hand(EINGANG_GROSS, 1),
    "bis_stunde": [sum(PRO_STUNDE_GROSS[: i + 1]) for i in range(24)],
    "je_kategorie": je_kategorie_von_hand(KATEGORIEN_GROSS),
}
falsch = [name for name, (ergebnis, _) in ergebnisse.items() if paare_von(ergebnis) != erwartet_gross[name]]
assert not falsch, f"Bei 20 000 Tickets stimmen die Ergebnisse dieser Auswertungen nicht: {', '.join(falsch)}."

# An der oberen Grenze: keine Python-Schleife, höchstens 10 ausgeführte Zeilen je Auswertung
zu_viele = {name: schritte for name, (_, schritte) in ergebnisse.items() if schritte > 10}
assert not zu_viele, (
    f"Bei 20 000 Tickets brauchen diese Auswertungen mehr als 10 ausgeführte Zeilen: {zu_viele}.\n"
    "Tipp: Lassen Sie numpy rechnen: np.concatenate, np.sort, np.diff, np.cumsum und np.unique kommen ohne "
    "Schleife aus."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "[475, 482, 490, 490, 503, 545, 610, 700]\n[(545, 610), (610, 700)]\n[3, 12, 18, 22, 22, 27]\n"
    "{'hardware': 2, 'netz': 3, 'zugang': 1}"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), (
    f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
    + (
        "\nTipp: In der Ausgabe stehen numpy-Werte wie np.int64(545) oder np.str_('netz'); .tolist() macht "
        "gewöhnliche Python-Werte daraus."
        if "np." in AUSGABE
        else ""
    )
)
