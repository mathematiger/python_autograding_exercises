# Automatisch erzeugt aus lehrkraft/muster/5_018_loeschfristen.py - nicht von Hand ändern.
# vorlage-hash: 8e04f88518db3667
# text-hash: 657fc788d3f2db99
# thema: datenanalyse
# inhalt: Projekt: bereinigen, verknüpfen, auswerten

def tage(spalte):
    """Wandelt eine Datumsspalte in eine Liste von Texten JJJJ-MM-TT um; None bei einem Typfehler."""
    try:
        return spalte.dt.strftime("%Y-%m-%d").tolist()
    except (AttributeError, TypeError, ValueError):
        return None


def als_csv(zeilen):
    """Baut aus Zeilen (id, kategorie, erstellt, kunde) den CSV-Text für lade."""
    text = "id,kategorie,erstellt,kunde\n"
    for zeile in zeilen:
        text += ",".join(str(wert) for wert in zeile) + "\n"
    return text


def fristen_csv(paare):
    """Baut aus Paaren (kategorie, frist_tage) den CSV-Text für lade."""
    text = "kategorie,frist_tage\n"
    for kategorie, frist in paare:
        text += f"{kategorie},{frist}\n"
    return text


STICHTAG = pd.Timestamp("2025-01-01")

# bereinige aus dem Beispiel
roh = lade(ROHDATEN)
roh_vorher = roh.copy()
daten = bereinige(roh)
assert list(daten.columns) == ["id", "kategorie", "erstellt", "kunde"], (
    f"bereinige liefert die Spalten {list(daten.columns)}, erwartet waren ['id', 'kategorie', 'erstellt', 'kunde']."
)

# bereinige: Kategorien ohne Leerzeichen am Rand und in Kleinbuchstaben
ergebnis = sorted(set(daten["kategorie"].tolist()))
assert ergebnis == ["bewerbung", "chatprotokoll", "newsletter", "rechnung"], (
    f"Nach bereinige(lade(ROHDATEN)) kommen die Kategorien {ergebnis!r} vor, erwartet waren "
    "['bewerbung', 'chatprotokoll', 'newsletter', 'rechnung'].\n"
    "Tipp: roh['kategorie'].str.strip().str.lower()."
)

# bereinige: erstellt ist ein Datum
assert tage(daten["erstellt"]) is not None, (
    f"Nach bereinige hat die Spalte erstellt den Datentyp {daten['erstellt'].dtype}, erwartet war ein Datum (datetime64).\n"
    'Tipp: pd.to_datetime(roh["erstellt"], format="%Y-%m-%d", errors="coerce").'
)

# bereinige: ungültige Daten und doppelte ids fallen weg
ergebnis = daten["id"].tolist()
assert ergebnis == [1, 2, 4, 5, 6], (
    f"bereinige(lade(ROHDATEN)) behält die ids {ergebnis!r}, erwartet war [1, 2, 4, 5, 6] "
    "(id 3 hat den 30. Februar, id 2 steht doppelt).\n"
    'Tipp: dropna(subset=["erstellt"]) und drop_duplicates(subset="id", keep="first").'
)

# bereinige: ids, Kategorien und Daten stimmen
ergebnis = (daten["id"].tolist(), daten["kategorie"].tolist(), tage(daten["erstellt"]))
erwartet = (
    [1, 2, 4, 5, 6],
    ["bewerbung", "rechnung", "newsletter", "chatprotokoll", "bewerbung"],
    ["2024-03-01", "2015-12-31", "2022-06-15", "2024-01-10", "2024-11-20"],
)
assert ergebnis == erwartet, (
    f"bereinige(lade(ROHDATEN)) ergibt ids, kategorien und erstellt {ergebnis!r}, erwartet war {erwartet!r}.\n"
    'Tipp: kategorie mit .str.strip().str.lower(), erstellt mit pd.to_datetime(…, format="%Y-%m-%d", '
    'errors="coerce"), dann dropna(subset=["erstellt"]) und drop_duplicates(subset="id", keep="first").'
)

# bereinige: Index neu nummeriert
assert daten.index.tolist() == [0, 1, 2, 3, 4], (
    f"Nach bereinige ist der Index {daten.index.tolist()}, erwartet war [0, 1, 2, 3, 4].\n"
    "Tipp: reset_index(drop=True) nummeriert neu."
)

# bereinige verändert roh nicht
assert isinstance(daten, pd.DataFrame) and roh.equals(roh_vorher), (
    "bereinige hat das übergebene DataFrame roh verändert; es soll unverändert bleiben.\n"
    "Tipp: Arbeiten Sie mit assign oder einer Kopie statt roh[...] = …"
)

# Erst ungültige Daten entfernen, dann Dubletten: die gültige zweite Zeile bleibt
roh = lade(als_csv([(7, "rechnung", "2020-02-30", "K-1"), (7, "rechnung", "2020-03-01", "K-1"),
                    (8, "rechnung", "", "K-2"), (9, "Rechnung", "01.03.2020", "K-3")]))
daten = bereinige(roh)
ergebnis = (daten["id"].tolist(), tage(daten["erstellt"]))
assert ergebnis == ([7], ["2020-03-01"]), (
    "Für id 7 mit ungültigem und danach gültigem Datum, id 8 ohne Datum und id 9 mit 01.03.2020 ergibt bereinige "
    f"ids und erstellt {ergebnis!r}, erwartet war ([7], ['2020-03-01']).\n"
    "Tipp: Entfernen Sie zuerst die Zeilen mit ungültigem Datum und erst danach die Dubletten."
)

# loeschtermine aus dem Beispiel
daten = bereinige(lade(ROHDATEN))
daten_vorher = daten.copy()
fristen = lade(FRISTEN)
termine = loeschtermine(daten, fristen).sort_values("id")
ergebnis = (termine["id"].tolist(), tage(termine["loeschen_ab"]))
erwartet = ([1, 2, 4, 6], ["2024-08-28", "2025-12-28", "2024-06-14", "2025-05-19"])
assert ergebnis == erwartet, (
    f"loeschtermine(daten, fristen) ergibt ids und loeschen_ab {ergebnis!r}, erwartet war {erwartet!r}.\n"
    'Tipp: daten.merge(fristen, on="kategorie") und loeschen_ab = erstellt + pd.to_timedelta(frist_tage, unit="D").'
)

# faellige aus dem Beispiel
ergebnis = faellige(daten, fristen, STICHTAG)
werte = (ergebnis["id"].tolist(), ergebnis["kategorie"].tolist(), tage(ergebnis["loeschen_ab"]))
erwartet = ([4, 1], ["newsletter", "bewerbung"], ["2024-06-14", "2024-08-28"])
assert werte == erwartet, (
    f"faellige(daten, fristen, 2025-01-01) ergibt ids, kategorien und loeschen_ab {werte!r}, "
    f"erwartet war {erwartet!r}."
)

# faellige hat genau die Spalten id, kategorie und loeschen_ab
spalten = list(ergebnis.columns)
assert spalten == ["id", "kategorie", "loeschen_ab"], (
    f"faellige liefert die Spalten {spalten}, erwartet waren ['id', 'kategorie', 'loeschen_ab'].\n"
    'Tipp: Wählen Sie am Ende die Spalten mit [["id", "kategorie", "loeschen_ab"]] aus.'
)

# ohne_frist aus dem Beispiel
ergebnis = ohne_frist(daten, fristen)
assert ergebnis == [5], (
    f"ohne_frist(daten, fristen) ergibt {ergebnis!r}, erwartet war [5] (chatprotokoll hat keine Frist).\n"
    'Tipp: daten["kategorie"].isin(fristen["kategorie"]) ist True für Kategorien mit Frist.'
)

# bericht aus dem Beispiel
ergebnis = bericht(daten, fristen, STICHTAG).values.tolist()
erwartet = [["bewerbung", 2, 1], ["newsletter", 1, 1], ["rechnung", 1, 0]]
assert ergebnis == erwartet, f"bericht(daten, fristen, 2025-01-01).values.tolist() ergibt {ergebnis!r}, erwartet war {erwartet!r}."

# bericht hat genau die drei Spalten kategorie, datensaetze und faellig
spalten = list(bericht(daten, fristen, STICHTAG).columns)
assert spalten == ["kategorie", "datensaetze", "faellig"], (
    f"bericht liefert die Spalten {spalten}, erwartet waren ['kategorie', 'datensaetze', 'faellig']."
)

# loeschtermine, faellige, ohne_frist und bericht lassen daten und fristen unverändert
richtig = bericht(daten, fristen, STICHTAG).values.tolist() == [["bewerbung", 2, 1], ["newsletter", 1, 1], ["rechnung", 1, 0]]
assert richtig and daten.equals(daten_vorher) and fristen.equals(lade(FRISTEN)), (
    "daten und fristen sollen nach den Aufrufen unverändert sein; daten "
    + ("ist unverändert" if daten.equals(daten_vorher) else "wurde verändert")
    + ", fristen "
    + ("ist unverändert." if fristen.equals(lade(FRISTEN)) else "wurde verändert.")
    + "\nTipp: Arbeiten Sie mit merge, assign oder einer Kopie statt daten[...] = …"
    if richtig
    else "Dieser Test zählt erst, wenn bericht(daten, fristen, 2025-01-01) aus dem Beispiel richtig ist "
    "([['bewerbung', 2, 1], ['newsletter', 1, 1], ['rechnung', 1, 0]])."
)

# Genau am Stichtag fällig; Frist 0 Tage (faellige)
roh = lade(als_csv([(1, "a", "2024-12-31", "K"), (2, "a", "2024-12-30", "K"), (3, "b", "2025-01-01", "K"),
                    (4, "b", "2025-01-02", "K")]))
daten = bereinige(roh)
fristen = lade(fristen_csv([("a", 1), ("b", 0)]))
ergebnis = faellige(daten, fristen, STICHTAG)["id"].tolist()
assert ergebnis == [2, 1, 3], (
    "Mit Fristen a: 1 Tag, b: 0 Tage und Stichtag 2025-01-01 ergibt faellige(…)['id'] "
    f"{ergebnis!r}, erwartet war [2, 1, 3].\nTipp: Am Stichtag selbst ist ein Datensatz schon fällig "
    "(loeschen_ab <= stichtag); sortiert wird nach loeschen_ab, dann nach id."
)

# Genau am Stichtag fällig; Frist 0 Tage (bericht)
ergebnis = bericht(daten, fristen, STICHTAG).values.tolist()
assert ergebnis == [["a", 2, 2], ["b", 2, 1]], (
    "Mit Fristen a: 1 Tag, b: 0 Tage und Stichtag 2025-01-01 ergibt bericht(…) "
    f"{ergebnis!r}, erwartet war [['a', 2, 2], ['b', 2, 1]].\nTipp: Am Stichtag selbst ist ein Datensatz schon fällig "
    "(loeschen_ab <= stichtag)."
)

# Gleicher Löschtermin: nach id sortiert
roh = lade(als_csv([(30, "x", "2020-05-05", "K"), (10, "x", "2020-05-05", "K"), (20, "y", "2020-05-04", "K")]))
fristen = lade(fristen_csv([("x", 10), ("y", 11)]))
ergebnis = faellige(bereinige(roh), fristen, STICHTAG)["id"].tolist()
assert ergebnis == [10, 20, 30], (
    f"Drei Datensätze mit demselben Löschtermin ergeben bei faellige die ids {ergebnis!r}, erwartet war [10, 20, 30]."
)

# Gleich viele fällige: nach kategorie sortiert
roh = lade(als_csv([(1, "zeugnis", "2000-01-01", "K"), (2, "akte", "2000-01-01", "K"), (3, "mail", "2024-12-01", "K")]))
fristen = lade(fristen_csv([("zeugnis", 1), ("akte", 1), ("mail", 365), ("fax", 3)]))
ergebnis = bericht(bereinige(roh), fristen, STICHTAG).values.tolist()
assert ergebnis == [["akte", 1, 1], ["zeugnis", 1, 1], ["mail", 1, 0]], (
    f"bericht ergibt {ergebnis!r}, erwartet war [['akte', 1, 1], ['zeugnis', 1, 1], ['mail', 1, 0]].\n"
    "Tipp: sort_values([\"faellig\", \"kategorie\"], ascending=[False, True]); Kategorien ohne Datensatz (fax) "
    "kommen nicht vor."
)

# Leere Rohdaten: bereinige
ergebnis = len(bereinige(lade(als_csv([]))))
assert ergebnis == 0, f"Bei leeren Rohdaten ergibt len(bereinige(…)) {ergebnis!r}, erwartet war 0."

# Leere Daten: faellige
leer = bereinige(lade(ROHDATEN)).iloc[:0]
fristen = lade(FRISTEN)
ergebnis = len(faellige(leer, fristen, STICHTAG))
assert ergebnis == 0, f"Bei leeren Daten ergibt len(faellige(…)) {ergebnis!r}, erwartet war 0."

# Leere Daten: ohne_frist
ergebnis = ohne_frist(leer, fristen)
assert ergebnis == [], f"Bei leeren Daten ergibt ohne_frist(…) {ergebnis!r}, erwartet war []."

# Leere Daten: bericht
ergebnis = len(bericht(leer, fristen, STICHTAG))
assert ergebnis == 0, f"Bei leeren Daten ergibt len(bericht(…)) {ergebnis!r}, erwartet war 0."

# Alle Kategorien ohne Frist
daten = bereinige(lade(als_csv([(9, "fotos", "2020-01-01", "K"), (3, "Fotos", "2021-01-01", "K")])))
ergebnis = (ohne_frist(daten, lade(FRISTEN)), len(bericht(daten, lade(FRISTEN), STICHTAG)))
assert ergebnis == ([3, 9], 0), (
    f"Bei zwei Datensätzen der Kategorie fotos ohne Frist ergeben ohne_frist und len(bericht(…)) {ergebnis!r}, "
    "erwartet war ([3, 9], 0)."
)


# Vergleichslösung in reinem Python
def auswertung_von_hand(zeilen, paare, stichtag):
    """Rechnet bereinigen, faellige, ohne_frist und bericht mit Schleifen und datetime nach."""
    import datetime

    frist_von = dict(paare)
    gesehen = set()
    sauber = []
    for nummer, kategorie, erstellt, _ in zeilen:
        try:
            datum = datetime.datetime.strptime(erstellt, "%Y-%m-%d")
        except ValueError:
            continue
        if nummer in gesehen:
            continue
        gesehen.add(nummer)
        sauber.append((nummer, kategorie.strip().lower(), datum))
    grenze = stichtag.to_pydatetime()
    faellig = []
    ohne = []
    zaehler = {}
    for nummer, kategorie, datum in sauber:
        if kategorie not in frist_von:
            ohne.append(nummer)
            continue
        termin = datum + datetime.timedelta(days=frist_von[kategorie])
        anzahl, faellige_anzahl = zaehler.get(kategorie, (0, 0))
        if termin <= grenze:
            faellig.append((termin, nummer))
            faellige_anzahl += 1
        zaehler[kategorie] = (anzahl + 1, faellige_anzahl)
    zeilen_bericht = [[kategorie, anzahl, fa] for kategorie, (anzahl, fa) in zaehler.items()]
    zeilen_bericht.sort(key=lambda zeile: (-zeile[2], zeile[0]))
    return [nummer for _, nummer in sorted(faellig)], sorted(ohne), zeilen_bericht, [nummer for nummer, _, _ in sauber]


def zufallsdaten(zufall, anzahl):
    """Erzeugt anzahl zufällige Rohzeilen mit Leerzeichen, Schreibweisen, ungültigen Daten und Dubletten."""
    kategorien = ["bewerbung", "rechnung", "newsletter", "kontakt", "fotos"]
    zeilen = []
    for _ in range(anzahl):
        kategorie = zufall.choice(kategorien)
        kategorie = zufall.choice([kategorie, kategorie.upper(), kategorie.capitalize(), f" {kategorie}  "])
        jahr, monat, tag = zufall.randint(1990, 2030), zufall.randint(1, 12), zufall.randint(1, 31)
        erstellt = zufall.choice([f"{jahr}-{monat:02d}-{tag:02d}"] * 4 + ["", "unbekannt", f"{tag:02d}.{monat:02d}.{jahr}"])
        zeilen.append((zufall.randint(1, anzahl + 3), kategorie, erstellt, f"K-{zufall.randint(1, 99)}"))
    return zeilen


# 60 zufällige Exporte: bereinige
zufall = Zufall(5018)
EXPORTE = []
for _ in range(60):
    zeilen = zufallsdaten(zufall, zufall.randint(0, 25))
    paare = [(kategorie, zufall.randint(0, 5000)) for kategorie in ["bewerbung", "rechnung", "newsletter", "kontakt"]
             if zufall.random() < 0.8]
    if not paare:
        paare = [("rechnung", 3650)]
    stichtag = pd.Timestamp(f"{zufall.randint(1995, 2035)}-{zufall.randint(1, 12):02d}-15")
    daten = bereinige(lade(als_csv(zeilen)))
    EXPORTE.append((zeilen, paare, stichtag, daten, lade(fristen_csv(paare)), auswertung_von_hand(zeilen, paare, stichtag)))
for zeilen, paare, stichtag, daten, fristen, erwartet in EXPORTE:
    ergebnis = daten["id"].tolist()
    assert ergebnis == erwartet[3], (
        f"Für die Rohdaten {zeilen} ergibt bereinige die ids {ergebnis!r}, erwartet war {erwartet[3]!r}."
    )

# 60 zufällige Exporte: faellige
for zeilen, paare, stichtag, daten, fristen, erwartet in EXPORTE:
    ergebnis = faellige(daten, fristen, stichtag)["id"].tolist()
    assert ergebnis == erwartet[0], (
        f"Für die Rohdaten {zeilen}, die Fristen {paare} und den Stichtag {stichtag.date()} ergibt "
        f"faellige(…)['id'] {ergebnis!r}, erwartet war {erwartet[0]!r}."
    )

# 60 zufällige Exporte: ohne_frist
for zeilen, paare, stichtag, daten, fristen, erwartet in EXPORTE:
    ergebnis = ohne_frist(daten, fristen)
    assert ergebnis == erwartet[1], (
        f"Für die Rohdaten {zeilen} und die Fristen {paare} ergibt ohne_frist {ergebnis!r}, erwartet war {erwartet[1]!r}."
    )

# 60 zufällige Exporte: bericht
for zeilen, paare, stichtag, daten, fristen, erwartet in EXPORTE:
    ergebnis = bericht(daten, fristen, stichtag).values.tolist()
    assert ergebnis == erwartet[2], (
        f"Für die Rohdaten {zeilen}, die Fristen {paare} und den Stichtag {stichtag.date()} ergibt "
        f"bericht(…).values.tolist() {ergebnis!r}, erwartet war {erwartet[2]!r}."
    )

# Obere Grenze: bereinige bei 100 000 Zeilen
zufall = Zufall(50180)
zeilen = zufallsdaten(zufall, 100000)
paare = [("bewerbung", 180), ("rechnung", 3650), ("newsletter", 730), ("kontakt", 36500)]
daten = bereinige(lade(als_csv(zeilen)))
fristen = lade(fristen_csv(paare))
erwartet_faellig, erwartet_ohne, erwartet_bericht, erwartet_ids = auswertung_von_hand(zeilen, paare, STICHTAG)
assert len(daten) == len(erwartet_ids), (
    f"Bei 100 000 Rohzeilen behält bereinige {len(daten)} Zeilen, erwartet waren {len(erwartet_ids)}."
)

# Obere Grenze: faellige bei 100 000 Zeilen
bekommen_faellig = faellige(daten, fristen, STICHTAG)["id"].tolist()
assert bekommen_faellig == erwartet_faellig, (
    f"Bei 100 000 Rohzeilen liefert faellige {len(bekommen_faellig)} ids, die ersten {bekommen_faellig[:5]}; "
    f"erwartet {len(erwartet_faellig)}, die ersten {erwartet_faellig[:5]}."
)

# Obere Grenze: ohne_frist bei 100 000 Zeilen
bekommen_ohne = ohne_frist(daten, fristen)
assert bekommen_ohne == erwartet_ohne, (
    f"Bei 100 000 Rohzeilen liefert ohne_frist {len(bekommen_ohne)} ids, die ersten {bekommen_ohne[:5]}; "
    f"erwartet {len(erwartet_ohne)}, die ersten {erwartet_ohne[:5]}."
)

# Obere Grenze: bericht bei 100 000 Zeilen
ergebnis = bericht(daten, fristen, STICHTAG).values.tolist()
assert ergebnis == erwartet_bericht, (
    f"Bei 100 000 Rohzeilen ergibt bericht {ergebnis!r}, erwartet war {erwartet_bericht!r}."
)

# Keine Schleife über die Zeilen
import ast
import inspect
import textwrap


def zeilenschleifen(funktion):
    """Gibt die Stellen in funktion zurück, die über Zeilen laufen: iterrows, itertuples, for über index oder range(len(…))."""
    try:
        quelltext = textwrap.dedent(inspect.getsource(funktion))
    except (OSError, TypeError):
        return []
    gefunden = [stueck for stueck in ["iterrows", "itertuples"] if stueck in quelltext]
    for knoten in ast.walk(ast.parse(quelltext)):
        if isinstance(knoten, (ast.For, ast.comprehension)):
            durchlaufen = ast.unparse(knoten.iter)
            if ".index" in durchlaufen or "range(len(" in durchlaufen:
                gefunden.append(f"for … in {durchlaufen}")
        if isinstance(knoten, ast.While):
            gefunden.append("while")
    return gefunden


schleifen = {}
for funktion in [bereinige, loeschtermine, faellige, ohne_frist, bericht]:
    gefunden = zeilenschleifen(funktion)
    if gefunden:
        schleifen[funktion.__name__] = gefunden
assert isinstance(bereinige(lade(ROHDATEN)), pd.DataFrame) and schleifen == {}, (
    f"Laut Aufgabe ohne Schleife über die Zeilen, gefunden: {schleifen}.\n"
    "Tipp: Bearbeiten Sie ganze Spalten auf einmal (.str, isin, merge, groupby), wie im Hintergrund gezeigt."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "[1, 2, 4, 5, 6]\n[4, 1]\n[5]\n[['bewerbung', 2, 1], ['newsletter', 1, 1], ['rechnung', 1, 0]]"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
