# Automatisch erzeugt aus lehrkraft/muster/3_047_raumsensoren.py - nicht von Hand ändern.
# vorlage-hash: 3eee9af9df8ce075
# text-hash: 77ff55c6f69df496
# thema: datenanalyse
# inhalt: pandas: fehlende Werte

import math

import pandas as pd

SPALTEN = ["sensor", "raum", "temperatur", "feuchte"]
BEISPIEL = [
    {"sensor": "T-01", "raum": "Labor", "temperatur": 21.5, "feuchte": 40.0},
    {"sensor": "T-02", "raum": None, "temperatur": 23.0, "feuchte": 55.0},
    {"sensor": "T-03", "raum": "Lager", "temperatur": None, "feuchte": 61.0},
    {"sensor": "T-04", "raum": "Büro", "temperatur": 19.0, "feuchte": None},
    {"sensor": "T-05", "raum": "Flur", "temperatur": 20.1, "feuchte": 45.0},
]


def tabelle(zeilen):
    """Baut einen DataFrame mit den vier Spalten, auch wenn zeilen leer ist."""
    return pd.DataFrame(zeilen, columns=SPALTEN)


def ergebnis_von(funktion, zeilen):
    """Ruft die Funktion mit einer neuen Tabelle auf; ein Fehler wird als Text zurückgegeben."""
    try:
        return funktion(tabelle(zeilen))
    except Exception as fehler:
        return f"{type(fehler).__name__}: {fehler}"


def spalte(ergebnis, name):
    """Die Werte einer Spalte als Liste, fehlende Werte als None; sonst eine Beschreibung des Ergebnisses."""
    if not isinstance(ergebnis, pd.DataFrame):
        return f"kein DataFrame, sondern {type(ergebnis).__name__}: {ergebnis!r}"
    if name not in ergebnis.columns:
        return f"ein DataFrame ohne Spalte {name} (Spalten: {list(ergebnis.columns)})"
    werte = []
    for wert in ergebnis[name].tolist():
        if wert is None or (isinstance(wert, float) and math.isnan(wert)):
            werte.append(None)
        else:
            werte.append(wert)
    return werte


def fehlt(wert):
    """True, wenn der Wert in den Testdaten fehlt."""
    return wert is None


def vergleich_luecken(zeilen):
    """Vergleichslösung ohne pandas."""
    anzahlen = {name: 0 for name in SPALTEN}
    for zeile in zeilen:
        for name in SPALTEN:
            if fehlt(zeile[name]):
                anzahlen[name] += 1
    return anzahlen


def vergleich_vollstaendige(zeilen):
    """Vergleichslösung: die Sensoren der Zeilen ohne Lücke."""
    return [zeile["sensor"] for zeile in zeilen if not any(fehlt(zeile[name]) for name in SPALTEN)]


def vorhandene_temperaturen(zeilen):
    """Die Temperaturen, die nicht fehlen."""
    return [zeile["temperatur"] for zeile in zeilen if not fehlt(zeile["temperatur"])]


def meldung(name, zeilen, ergebnis, erwartet, tipp=""):
    """Fehlermeldung mit den Zeilen der Tabelle, dem Ergebnis und dem erwarteten Wert."""
    zeilen_text = "\n".join(f"    {zeile}" for zeile in zeilen[:8])
    if len(zeilen) > 8:
        zeilen_text += f"\n    … ({len(zeilen)} Zeilen)"
    return f"Für die Tabelle\n{zeilen_text}\nergibt {name} {ergebnis!r},\nerwartet war {erwartet!r}.{tipp}"


def temperatur_passt(wert, zeile, mittel):
    """True, wenn eine vorhandene Temperatur gleich bleibt und eine Lücke den gerundeten Mittelwert bekommt."""
    if wert is None:
        return False
    if not fehlt(zeile["temperatur"]):
        return abs(wert - zeile["temperatur"]) <= 1e-9
    # pandas und Python runden Grenzfälle wie 20.25 nicht immer gleich, beides ist richtig
    gerundet = abs(wert * 10 - round(wert * 10)) < 1e-6
    return gerundet and abs(wert - mittel) <= 0.05 + 1e-9


def temperatur_fehler(ergebnis, zeilen):
    """Beschreibt die erste falsche Temperatur in aufgefuellt(...) oder gibt None zurück."""
    werte = spalte(ergebnis, "temperatur")
    if not isinstance(werte, list):
        return f"aufgefuellt ergibt {werte}."
    if len(werte) != len(zeilen):
        return f"Die Spalte temperatur hat {len(werte)} Werte, erwartet waren {len(zeilen)}."
    vorhanden = vorhandene_temperaturen(zeilen)
    mittel = sum(vorhanden) / len(vorhanden)
    for nummer, (wert, zeile) in enumerate(zip(werte, zeilen)):
        if temperatur_passt(wert, zeile, mittel):
            continue
        if fehlt(zeile["temperatur"]):
            return (
                f"In Zeile {nummer} ({zeile['sensor']}) fehlt die Temperatur; aufgefüllt wurde {wert!r}, erwartet war "
                f"{round(mittel, 1)} (Mittelwert {mittel:.4f}, auf eine Stelle gerundet)."
            )
        return f"In Zeile {nummer} ({zeile['sensor']}) ist die Temperatur {wert!r}, erwartet war unverändert {zeile['temperatur']}."
    return None


def temperaturen_passen(ergebnis, zeilen):
    """True, wenn vorhandene Temperaturen gleich bleiben und Lücken den gerundeten Mittelwert bekommen."""
    return temperatur_fehler(ergebnis, zeilen) is None


def erster_unterschied(name, erhalten, erwartet):
    """Beschreibt bei zwei langen Listen die Länge oder die erste abweichende Stelle."""
    if not isinstance(erhalten, list):
        return f"{name} ergibt {erhalten}."
    for nummer, (wert, soll) in enumerate(zip(erhalten, erwartet)):
        if wert != soll:
            return f"{name} hat an Stelle {nummer} {wert!r}, erwartet war {soll!r}."
    return f"{name} hat {len(erhalten)} Einträge, erwartet waren {len(erwartet)}."


# luecken im Beispiel: ein Dictionary mit allen vier Spalten
ergebnis = ergebnis_von(luecken, BEISPIEL)
assert isinstance(ergebnis, dict) and list(ergebnis) == SPALTEN, meldung(
    "luecken", BEISPIEL, ergebnis, vergleich_luecken(BEISPIEL),
    "\nTipp: messungen.isna().sum() zählt die Lücken je Spalte; mit .items() wird daraus ein Dictionary.",
)

# luecken im Beispiel: je eine Lücke in raum, temperatur und feuchte
assert ergebnis == vergleich_luecken(BEISPIEL), meldung("luecken", BEISPIEL, ergebnis, vergleich_luecken(BEISPIEL))

# luecken mit einer anderen Tabelle (nicht fest hinschreiben!)
zeilen = [
    {"sensor": "H-1", "raum": None, "temperatur": None, "feuchte": None},
    {"sensor": "H-2", "raum": None, "temperatur": 22.0, "feuchte": 50.0},
    {"sensor": "H-3", "raum": "Küche", "temperatur": 24.5, "feuchte": None},
]
ergebnis = ergebnis_von(luecken, zeilen)
assert ergebnis == vergleich_luecken(zeilen), meldung("luecken", zeilen, ergebnis, vergleich_luecken(zeilen))

# luecken: eine Tabelle ohne Lücken
zeilen = [{"sensor": "K-1", "raum": "Halle", "temperatur": 15.0, "feuchte": 70.0}]
ergebnis = ergebnis_von(luecken, zeilen)
assert ergebnis == vergleich_luecken(zeilen), meldung("luecken", zeilen, ergebnis, vergleich_luecken(zeilen))

# luecken: leere Tabelle
ergebnis = ergebnis_von(luecken, [])
assert ergebnis == vergleich_luecken([]), meldung("luecken", [], ergebnis, vergleich_luecken([]))

# vollstaendige im Beispiel: nur T-01 und T-05 sind ganz
ergebnis = ergebnis_von(vollstaendige, BEISPIEL)
assert spalte(ergebnis, "sensor") == ["T-01", "T-05"], meldung(
    "vollstaendige(...)[\"sensor\"]", BEISPIEL, spalte(ergebnis, "sensor"), ["T-01", "T-05"],
    "\nTipp: dropna() entfernt jede Zeile, in der irgendein Wert fehlt.",
)

# vollstaendige: eine Lücke nur im Raum zählt auch (nicht nur die Messwerte)
zeilen = [
    {"sensor": "A-1", "raum": None, "temperatur": 20.0, "feuchte": 30.0},
    {"sensor": "A-2", "raum": "Archiv", "temperatur": 18.0, "feuchte": 35.0},
    {"sensor": "A-3", "raum": "Archiv", "temperatur": 18.5, "feuchte": None},
]
ergebnis = ergebnis_von(vollstaendige, zeilen)
assert spalte(ergebnis, "sensor") == vergleich_vollstaendige(zeilen), meldung(
    "vollstaendige(...)[\"sensor\"]", zeilen, spalte(ergebnis, "sensor"), vergleich_vollstaendige(zeilen),
    "\nTipp: Ohne subset betrachtet dropna alle Spalten.",
)

# vollstaendige behält alle Spalten
assert isinstance(ergebnis, pd.DataFrame) and list(ergebnis.columns) == SPALTEN, (
    f"vollstaendige(...) hat die Spalten {list(ergebnis.columns) if isinstance(ergebnis, pd.DataFrame) else ergebnis!r}, "
    f"erwartet waren {SPALTEN}."
)

# vollstaendige: die einzige Zeile hat eine Lücke
zeilen = [{"sensor": "B-1", "raum": "Bad", "temperatur": None, "feuchte": 80.0}]
ergebnis = ergebnis_von(vollstaendige, zeilen)
assert spalte(ergebnis, "sensor") == [], meldung("vollstaendige(...)[\"sensor\"]", zeilen, spalte(ergebnis, "sensor"), [])

# vollstaendige: eine einzige Zeile ohne Lücke bleibt
zeilen = [{"sensor": "B-2", "raum": "Bad", "temperatur": 24.0, "feuchte": 80.0}]
ergebnis = ergebnis_von(vollstaendige, zeilen)
assert spalte(ergebnis, "sensor") == ["B-2"], meldung("vollstaendige(...)[\"sensor\"]", zeilen, spalte(ergebnis, "sensor"), ["B-2"])

# aufgefuellt im Beispiel: der fehlende Raum heißt "unbekannt"
ergebnis = ergebnis_von(aufgefuellt, BEISPIEL)
erwartet = ["Labor", "unbekannt", "Lager", "Büro", "Flur"]
assert spalte(ergebnis, "raum") == erwartet, meldung(
    "aufgefuellt(...)[\"raum\"]", BEISPIEL, spalte(ergebnis, "raum"), erwartet,
    '\nTipp: neu["raum"] = neu["raum"].fillna("unbekannt") auf einer Kopie.',
)

# aufgefuellt im Beispiel: die fehlende Temperatur wird zum Mittelwert 20.9
erwartet = [21.5, 23.0, 20.9, 19.0, 20.1]
werte = spalte(ergebnis, "temperatur")
assert isinstance(werte, list) and len(werte) == 5 and werte[2] is not None and abs(werte[2] - 20.9) < 0.01, meldung(
    "aufgefuellt(...)[\"temperatur\"]", BEISPIEL, werte, erwartet,
    "\nTipp: messungen[\"temperatur\"].mean() übergeht die Lücke; fillna(mittel) setzt den Wert ein.",
)

# aufgefuellt: der Mittelwert ist auf eine Nachkommastelle gerundet
rund = [
    {"sensor": "R-1", "raum": "Labor", "temperatur": 30.0, "feuchte": 40.0},
    {"sensor": "R-2", "raum": "Labor", "temperatur": 18.0, "feuchte": 40.0},
    {"sensor": "R-3", "raum": "Labor", "temperatur": 19.1, "feuchte": 40.0},
    {"sensor": "R-4", "raum": "Labor", "temperatur": None, "feuchte": 40.0},
]
ergebnis_rund = ergebnis_von(aufgefuellt, rund)
assert temperaturen_passen(ergebnis_rund, rund), meldung(
    "aufgefuellt(...)[\"temperatur\"]", rund, spalte(ergebnis_rund, "temperatur"), [30.0, 18.0, 19.1, 22.4],
    "\nDer Mittelwert ist 22.366…, gerundet 22.4.\nTipp: round(mittel, 1) rundet auf eine Stelle.",
)

# aufgefuellt im Beispiel: die fehlende Luftfeuchte bleibt leer
erwartet = [40.0, 55.0, 61.0, None, 45.0]
assert spalte(ergebnis, "feuchte") == erwartet, meldung(
    "aufgefuellt(...)[\"feuchte\"]", BEISPIEL, spalte(ergebnis, "feuchte"), erwartet,
    "\nTipp: Füllen Sie nur raum und temperatur auf, nicht die ganze Tabelle.",
)

# aufgefuellt im Beispiel: alle Zeilen bleiben in ihrer Reihenfolge
erwartet = ["T-01", "T-02", "T-03", "T-04", "T-05"]
assert spalte(ergebnis, "sensor") == erwartet, meldung(
    "aufgefuellt(...)[\"sensor\"]", BEISPIEL, spalte(ergebnis, "sensor"), erwartet,
    "\nTipp: aufgefuellt füllt Lücken, es entfernt keine Zeilen.",
)

# aufgefuellt mit einer anderen Tabelle (nicht fest hinschreiben!)
zeilen = [
    {"sensor": "C-1", "raum": None, "temperatur": None, "feuchte": 50.0},
    {"sensor": "C-2", "raum": None, "temperatur": 30.0, "feuchte": None},
    {"sensor": "C-3", "raum": "Serverraum", "temperatur": 18.0, "feuchte": 20.0},
    {"sensor": "C-4", "raum": "Kantine", "temperatur": None, "feuchte": 50.0},
]
ergebnis = ergebnis_von(aufgefuellt, zeilen)
erwartet = ["unbekannt", "unbekannt", "Serverraum", "Kantine"]
assert spalte(ergebnis, "raum") == erwartet, meldung("aufgefuellt(...)[\"raum\"]", zeilen, spalte(ergebnis, "raum"), erwartet)

# aufgefuellt mit einer anderen Tabelle: zwei fehlende Temperaturen (nicht fest hinschreiben!)
assert temperaturen_passen(ergebnis, zeilen), meldung(
    "aufgefuellt(...)[\"temperatur\"]", zeilen, spalte(ergebnis, "temperatur"), [24.0, 30.0, 18.0, 24.0]
)

# aufgefuellt: negative Temperaturen im Mittelwert
zeilen = [
    {"sensor": "D-1", "raum": "Kühlraum", "temperatur": -18.0, "feuchte": 90.0},
    {"sensor": "D-2", "raum": "Kühlraum", "temperatur": None, "feuchte": 90.0},
    {"sensor": "D-3", "raum": "Kühlraum", "temperatur": -20.5, "feuchte": 88.0},
    {"sensor": "D-4", "raum": "Kühlraum", "temperatur": -19.6, "feuchte": 88.0},
]
ergebnis = ergebnis_von(aufgefuellt, zeilen)
assert temperaturen_passen(ergebnis, zeilen), meldung("aufgefuellt(...)[\"temperatur\"]", zeilen, spalte(ergebnis, "temperatur"), [-18.0, -19.4, -20.5, -19.6])

# aufgefuellt: eine Tabelle ohne Lücken bleibt, wie sie ist
zeilen = [{"sensor": "E-1", "raum": "Foyer", "temperatur": 21.0, "feuchte": 42.0}]
ergebnis = ergebnis_von(aufgefuellt, zeilen)
zeilen_erhalten = ergebnis.to_dict("records") if isinstance(ergebnis, pd.DataFrame) else ergebnis
assert zeilen_erhalten == zeilen, meldung("aufgefuellt", zeilen, zeilen_erhalten, zeilen)

# Leere Tabelle: vollstaendige gibt eine leere Tabelle zurück
ergebnis = ergebnis_von(vollstaendige, [])
assert isinstance(ergebnis, pd.DataFrame) and len(ergebnis) == 0, (
    f"Für eine leere Tabelle ergibt vollstaendige {ergebnis!r}, erwartet war ein leerer DataFrame."
)

# Leere Tabelle: aufgefuellt gibt eine leere Tabelle zurück
ergebnis = ergebnis_von(aufgefuellt, [])
assert isinstance(ergebnis, pd.DataFrame) and len(ergebnis) == 0, (
    f"Für eine leere Tabelle ergibt aufgefuellt {ergebnis!r}, erwartet war ein leerer DataFrame."
)

# Die übergebene Tabelle bleibt unverändert
original = tabelle(BEISPIEL)
for funktion in [luecken, vollstaendige, aufgefuellt]:
    try:
        funktion(original)
    except Exception:
        pass
assert int(original.isna().sum().sum()) == 3 and len(original) == 5, (
    f"Nach dem Aufruf der Funktionen hat die übergebene Tabelle {int(original.isna().sum().sum())} Lücken und "
    f"{len(original)} Zeilen, erwartet waren 3 Lücken und 5 Zeilen.\nTipp: Arbeiten Sie auf messungen.copy()."
)

# Viele zufällige Tabellen
zufall = Zufall(3047)
raeume = ["Labor", "Lager", "Büro", "Flur", "Halle"]


def zufallszeilen(anzahl):
    """Erzeugt anzahl Zeilen mit zufälligen Lücken; mindestens eine Temperatur ist vorhanden."""
    zeilen = []
    for nummer in range(anzahl):
        zeilen.append(
            {
                "sensor": f"S-{nummer}",
                "raum": None if zufall.random() < 0.2 else zufall.choice(raeume),
                "temperatur": None if zufall.random() < 0.2 else zufall.randint(-400, 600) / 10,
                "feuchte": None if zufall.random() < 0.2 else zufall.randint(0, 1000) / 10,
            }
        )
    if anzahl > 0 and not vorhandene_temperaturen(zeilen):
        zeilen[0]["temperatur"] = 20.0
    return zeilen


zufallstabellen = [zufallszeilen(zufall.randint(1, 10)) for _ in range(40)]

# Viele zufällige Tabellen: luecken
for zeilen in zufallstabellen:
    ergebnis = ergebnis_von(luecken, zeilen)
    assert ergebnis == vergleich_luecken(zeilen), meldung("luecken", zeilen, ergebnis, vergleich_luecken(zeilen))

# Viele zufällige Tabellen: vollstaendige
for zeilen in zufallstabellen:
    ergebnis = spalte(ergebnis_von(vollstaendige, zeilen), "sensor")
    assert ergebnis == vergleich_vollstaendige(zeilen), meldung("vollstaendige(...)[\"sensor\"]", zeilen, ergebnis, vergleich_vollstaendige(zeilen))

# Viele zufällige Tabellen: aufgefuellt füllt die Räume
for zeilen in zufallstabellen:
    ergebnis = spalte(ergebnis_von(aufgefuellt, zeilen), "raum")
    erwartet = ["unbekannt" if fehlt(zeile["raum"]) else zeile["raum"] for zeile in zeilen]
    assert ergebnis == erwartet, meldung("aufgefuellt(...)[\"raum\"]", zeilen, ergebnis, erwartet)

# Viele zufällige Tabellen: aufgefuellt füllt die Temperaturen
for zeilen in zufallstabellen:
    fehler = temperatur_fehler(ergebnis_von(aufgefuellt, zeilen), zeilen)
    assert fehler is None, f"Für die zufällige Tabelle mit den Temperaturen {[zeile['temperatur'] for zeile in zeilen]} stimmt aufgefuellt nicht:\n{fehler}"

# Obere Grenze: 10 000 Zeilen
zeilen = zufallszeilen(10000)
ergebnis = ergebnis_von(luecken, zeilen)
assert ergebnis == vergleich_luecken(zeilen), f"Bei 10 000 Zeilen ergibt luecken {ergebnis!r}, erwartet war {vergleich_luecken(zeilen)!r}."
# Obere Grenze: vollstaendige bei 10 000 Zeilen
ergebnis = spalte(ergebnis_von(vollstaendige, zeilen), "sensor")
erwartet = vergleich_vollstaendige(zeilen)
assert ergebnis == erwartet, "Bei 10 000 Zeilen stimmt vollstaendige nicht: " + erster_unterschied("Die Spalte sensor", ergebnis, erwartet)
# Obere Grenze: aufgefuellt bei 10 000 Zeilen
fehler = temperatur_fehler(ergebnis_von(aufgefuellt, zeilen), zeilen)
assert fehler is None, f"Bei 10 000 Zeilen stimmt aufgefuellt nicht: {fehler}"
