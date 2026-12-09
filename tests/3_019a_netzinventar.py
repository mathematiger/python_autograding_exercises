# Automatisch erzeugt aus lehrkraft/muster/3_019a_netzinventar.py - nicht von Hand ändern.
# vorlage-hash: 16bbb663cf7b2194
# text-hash: a1e55cc31d84d3d1
# thema: kontrollfluss
# inhalt: Übung: List, Set und Dict Comprehension

import ast
import copy
import inspect
import math
import textwrap

BEISPIEL = [
    ("router-1", "router", "101", 2),
    ("switch-a", "switch", "101", 0),
    ("drucker-2og", "drucker", "204", None),
    ("nas-backup", "server", "003", 14),
    ("ap-flur2", "accesspoint", "204", 35),
    ("drucker-1og", "drucker", "101", 8),
]

TIPP_NONE = (
    "Tipp: Prüfen Sie zuerst ping is not None; and wertet den rechten Teil nur aus, wenn der linke wahr ist. "
    "if ping reicht nicht, denn auch 0 ms gilt als falsch."
)


def aufruf(funktion, *argumente):
    """Ruft funktion mit Kopien der Argumente auf; gibt (Ergebnis, Fehlertext) zurück."""
    try:
        return funktion(*copy.deepcopy(argumente)), ""
    except Exception as fehler:
        return None, f"{type(fehler).__name__}: {fehler}"


def ergibt(ergebnis, fehler):
    """Beschreibt das Ergebnis eines Aufrufs für eine Meldung."""
    return f"löst {fehler} aus" if fehler else f"ergibt {ergebnis!r}"


def texte(werte):
    """Macht die Texte einer Liste mit vergleichbar unempfindlich gegen Leerzeichen und Schreibweise."""
    if not isinstance(werte, list):
        return werte
    return [vergleichbar(wert) if isinstance(wert, str) else wert for wert in werte]


def fast_gleich(ergebnis, erwartet):
    """Vergleicht zwei Dictionaries mit Kommazahlen als Werten bis auf Rundungsfehler."""
    if not isinstance(ergebnis, dict) or ergebnis.keys() != erwartet.keys():
        return False
    return all(isinstance(ergebnis[k], (int, float)) and math.isclose(ergebnis[k], erwartet[k]) for k in erwartet)


# Teil A: namen aus dem Beispiel
ergebnis, fehler = aufruf(namen, BEISPIEL)
erwartet = ["router-1", "switch-a", "drucker-2og", "nas-backup", "ap-flur2", "drucker-1og"]
assert ergebnis == erwartet, f"namen(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}."

# Teil A: offline aus dem Beispiel; switch-a mit 0 ms ist erreichbar
ergebnis, fehler = aufruf(offline, BEISPIEL)
assert ergebnis == ["drucker-2og"], (
    f"offline(geraete) {ergibt(ergebnis, fehler)}, erwartet war ['drucker-2og']."
    + ("\n" + TIPP_NONE if isinstance(ergebnis, list) and "switch-a" in ergebnis else "")
)

# Teil A: langsame aus dem Beispiel
ergebnis, fehler = aufruf(langsame, BEISPIEL, 10)
assert ergebnis == ["nas-backup", "ap-flur2"], (
    f"langsame(geraete, 10) {ergibt(ergebnis, fehler)}, erwartet war ['nas-backup', 'ap-flur2']."
    + ("\n" + TIPP_NONE if fehler.startswith("TypeError") else "")
)

# Teil A: langsame zählt einen ping genau gleich grenze nicht mit
ergebnis, fehler = aufruf(langsame, BEISPIEL, 14)
assert ergebnis == ["ap-flur2"], (
    f"langsame(geraete, 14) {ergibt(ergebnis, fehler)}, erwartet war ['ap-flur2']; "
    "nas-backup mit genau 14 ms ist nicht größer als die Grenze."
)

# Teil A: statusliste aus dem Beispiel
ergebnis, fehler = aufruf(statusliste, BEISPIEL)
erwartet = [
    "router-1: 2 ms", "switch-a: 0 ms", "drucker-2og: offline",
    "nas-backup: 14 ms", "ap-flur2: 35 ms", "drucker-1og: 8 ms",
]
if isinstance(ergebnis, list) and "switch-a: offline" in texte(ergebnis):
    tipp_status = "\n" + TIPP_NONE
elif isinstance(ergebnis, list) and len(ergebnis) < len(erwartet):
    tipp_status = "\nTipp: Ein if hinten lässt Geräte weg; vorn wählt x if bedingung else y für jedes Gerät einen Text."
else:
    tipp_status = ""
assert texte(ergebnis) == texte(erwartet), f"statusliste(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}.{tipp_status}"

# Teil A: ziele aus dem Beispiel
ergebnis, fehler = aufruf(ziele, BEISPIEL[:3], [22, 443])
erwartet = ["router-1:22", "router-1:443", "switch-a:22", "switch-a:443"]
if isinstance(ergebnis, list) and sorted(ergebnis) == sorted(erwartet):
    tipp_ziele = "\nTipp: Das erste for ist die äußere Schleife; erst die Geräte, dann für jedes Gerät alle Ports."
elif isinstance(ergebnis, list) and any(str(text).startswith("drucker-2og") for text in ergebnis):
    tipp_ziele = "\nTipp: drucker-2og hat nicht geantwortet und gehört nicht in den Portscan."
else:
    tipp_ziele = ""
assert texte(ergebnis) == texte(erwartet), f"ziele(geraete[:3], [22, 443]) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}.{tipp_ziele}"

# Teil A: ziele ohne Ports
ergebnis, fehler = aufruf(ziele, BEISPIEL, [])
assert ergebnis == [], f"ziele(geraete, []) {ergibt(ergebnis, fehler)}, erwartet war []."

# Teil A: leere Geräteliste
ergebnisse = [aufruf(funktion, [], *rest) for funktion, rest in [(namen, ()), (offline, ()), (langsame, (5,)), (statusliste, ()), (ziele, ([22],))]]
assert all(ergebnis == [] for ergebnis, _ in ergebnisse), (
    "Mit einer leeren Geräteliste ergeben namen, offline, langsame, statusliste und ziele "
    f"{[ergebnis if not fehler else fehler for ergebnis, fehler in ergebnisse]!r}, erwartet war jeweils []."
)

# Teil B: typen aus dem Beispiel
ergebnis, fehler = aufruf(typen, BEISPIEL)
erwartet = {"router", "switch", "drucker", "server", "accesspoint"}
assert ergebnis == erwartet, (
    f"typen(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}."
    + ("\nTipp: Mit geschweiften Klammern {… for …} entsteht eine Menge." if isinstance(ergebnis, list) else "")
)

# Teil B: raeume_mit_ausfall aus dem Beispiel
ergebnis, fehler = aufruf(raeume_mit_ausfall, BEISPIEL)
assert ergebnis == {"204"}, (
    f"raeume_mit_ausfall(geraete) {ergibt(ergebnis, fehler)}, erwartet war {{'204'}}."
    + ("\n" + TIPP_NONE if isinstance(ergebnis, set) and "101" in ergebnis else "")
)

# Teil B: stockwerke aus dem Beispiel, als ganze Zahlen
ergebnis, fehler = aufruf(stockwerke, BEISPIEL)
assert ergebnis == {0, 1, 2}, (
    f"stockwerke(geraete) {ergibt(ergebnis, fehler)}, erwartet war {{0, 1, 2}}."
    + ("\nTipp: raum[0] ist ein Text; int(raum[0]) macht daraus eine Zahl." if ergebnis == {"0", "1", "2"} else "")
)

# Teil B: leere Geräteliste
ergebnisse = [aufruf(funktion, []) for funktion in (typen, raeume_mit_ausfall, stockwerke)]
assert all(ergebnis == set() and isinstance(ergebnis, set) for ergebnis, _ in ergebnisse), (
    "Mit einer leeren Geräteliste ergeben typen, raeume_mit_ausfall und stockwerke "
    f"{[ergebnis if not fehler else fehler for ergebnis, fehler in ergebnisse]!r}, erwartet war jeweils set()."
)

# Teil C: ping_je_name aus dem Beispiel
ergebnis, fehler = aufruf(ping_je_name, BEISPIEL)
erwartet = {"router-1": 2, "switch-a": 0, "nas-backup": 14, "ap-flur2": 35, "drucker-1og": 8}
assert ergebnis == erwartet, (
    f"ping_je_name(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}."
    + ("\n" + TIPP_NONE if isinstance(ergebnis, dict) and "switch-a" not in ergebnis else "")
)

# Teil C: in_sekunden aus dem Beispiel
pings = {"router-1": 2, "nas-backup": 14}
ergebnis, fehler = aufruf(in_sekunden, pings)
assert fast_gleich(ergebnis, {"router-1": 0.002, "nas-backup": 0.014}), (
    f"in_sekunden({pings}) {ergibt(ergebnis, fehler)}, erwartet war {{'router-1': 0.002, 'nas-backup': 0.014}}.\n"
    "Tipp: {name: ping / 1000 for name, ping in pings.items()} geht über Schlüssel und Werte zugleich."
)

# Teil C: in_sekunden lässt pings unverändert
pings = {"a": 1000, "b": 0}
try:
    in_sekunden(pings)
except Exception:
    pass
assert pings == {"a": 1000, "b": 0}, f"Nach in_sekunden ist pings {pings!r}, erwartet war unverändert {{'a': 1000, 'b': 0}}."

# Teil C: anzahl_je_typ aus dem Beispiel
ergebnis, fehler = aufruf(anzahl_je_typ, BEISPIEL)
erwartet = {"router": 1, "switch": 1, "drucker": 2, "server": 1, "accesspoint": 1}
assert ergebnis == erwartet, f"anzahl_je_typ(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}."

# Teil C: geraete_je_raum aus dem Beispiel
ergebnis, fehler = aufruf(geraete_je_raum, BEISPIEL)
erwartet = {"101": ["router-1", "switch-a", "drucker-1og"], "204": ["drucker-2og", "ap-flur2"], "003": ["nas-backup"]}
assert ergebnis == erwartet, (
    f"geraete_je_raum(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}.\n"
    "Tipp: {raum: [name for … if r == raum] for raum in raeume} baut für jeden Raum aus der Menge raeume eine Liste."
)

# Teil C: leere Eingaben
ergebnisse = [aufruf(ping_je_name, []), aufruf(in_sekunden, {}), aufruf(anzahl_je_typ, []), aufruf(geraete_je_raum, [])]
assert all(ergebnis == {} for ergebnis, _ in ergebnisse), (
    "Mit leeren Eingaben ergeben ping_je_name, in_sekunden, anzahl_je_typ und geraete_je_raum "
    f"{[ergebnis if not fehler else fehler for ergebnis, fehler in ergebnisse]!r}, erwartet war jeweils {{}}."
)

# Alle Funktionen lassen geraete unverändert
kopie = copy.deepcopy(BEISPIEL)
for funktion, rest in [
    (namen, ()), (offline, ()), (langsame, (5,)), (statusliste, ()), (ziele, ([22],)), (typen, ()),
    (raeume_mit_ausfall, ()), (stockwerke, ()), (ping_je_name, ()), (anzahl_je_typ, ()), (geraete_je_raum, ()),
]:
    try:
        funktion(kopie, *rest)
    except Exception:
        pass
assert kopie == BEISPIEL, f"Nach den Aufrufen ist geraete {kopie!r}, es soll unverändert sein."


def bauweise(funktion, art):
    """Gibt zurück, ob funktion eine Comprehension der Art art und ob sie eine Schleife oder append enthält."""
    try:
        baum = ast.parse(textwrap.dedent(inspect.getsource(funktion)))
    except (OSError, TypeError, SyntaxError):
        return False, False
    mit_comprehension = any(isinstance(knoten, art) for knoten in ast.walk(baum))
    mit_schleife = any(
        isinstance(knoten, (ast.For, ast.While)) or (isinstance(knoten, ast.Attribute) and knoten.attr == "append")
        for knoten in ast.walk(baum)
    )
    return mit_comprehension, mit_schleife


def bauweise_meldung(funktion, art):
    """Baut die Meldung zur Bauweise einer Funktion."""
    namen_der_arten = {ast.ListComp: "List Comprehension [… for …]", ast.SetComp: "Set Comprehension {… for …}",
                       ast.DictComp: "Dict Comprehension {…: … for …}"}
    mit_comprehension, mit_schleife = bauweise(funktion, art)
    return (
        f"{funktion.__name__} soll mit einer {namen_der_arten[art]} arbeiten, ohne for-/while-Anweisung und ohne append; "
        f"gefunden: Comprehension {'ja' if mit_comprehension else 'nein'}, Schleife oder append {'ja' if mit_schleife else 'nein'}."
    )


# Teil A benutzt List Comprehensions, keine Schleifen
fehlende = [f for f in (namen, offline, langsame, statusliste, ziele) if bauweise(f, ast.ListComp) != (True, False)]
assert not fehlende, "\n".join(bauweise_meldung(f, ast.ListComp) for f in fehlende)

# Teil B benutzt Set Comprehensions, keine Schleifen
fehlende = [f for f in (typen, raeume_mit_ausfall, stockwerke) if bauweise(f, ast.SetComp) != (True, False)]
assert not fehlende, "\n".join(bauweise_meldung(f, ast.SetComp) for f in fehlende)

# Teil C benutzt Dict Comprehensions, keine Schleifen
fehlende = [f for f in (ping_je_name, in_sekunden, anzahl_je_typ, geraete_je_raum) if bauweise(f, ast.DictComp) != (True, False)]
assert not fehlende, "\n".join(bauweise_meldung(f, ast.DictComp) for f in fehlende)


def von_hand(geraete, grenze, ports):
    """Vergleichslösung: alle zwölf Ergebnisse (ohne in_sekunden) mit gewöhnlichen Schleifen."""
    erg = {"namen": [], "offline": [], "langsame": [], "statusliste": [], "ziele": [], "typen": set(),
           "raeume_mit_ausfall": set(), "stockwerke": set(), "ping_je_name": {}, "anzahl_je_typ": {},
           "geraete_je_raum": {}}
    for name, typ, raum, ping in geraete:
        erg["namen"].append(name)
        erg["typen"].add(typ)
        erg["stockwerke"].add(int(raum[0]))
        erg["anzahl_je_typ"][typ] = erg["anzahl_je_typ"].get(typ, 0) + 1
        erg["geraete_je_raum"].setdefault(raum, []).append(name)
        if ping is None:
            erg["offline"].append(name)
            erg["raeume_mit_ausfall"].add(raum)
            erg["statusliste"].append(name + ": offline")
            continue
        erg["statusliste"].append(name + ": " + str(ping) + " ms")
        erg["ping_je_name"][name] = ping
        if ping > grenze:
            erg["langsame"].append(name)
        for port in ports:
            erg["ziele"].append(name + ":" + str(port))
    return erg


def zufalls_inventar(zufall, anzahl):
    """Erzeugt eine zufällige Geräteliste mit wenigen Typen und Räumen, ping oft 0 oder None."""
    alle_typen = ["router", "switch", "drucker", "server", "ap"]
    alle_raeume = ["003", "101", "102", "204", "310"]
    geraete = []
    for nummer in range(anzahl):
        ping = zufall.choice([None, 0, zufall.randint(0, 60), zufall.randint(0, 5000)])
        geraete.append((f"g{nummer}", zufall.choice(alle_typen), zufall.choice(alle_raeume), ping))
    return geraete


def erste_abweichung_zufall(zufall):
    """Prüft alle Funktionen an 300 zufälligen Inventaren; gibt die erste Abweichung als Text zurück oder ""."""
    for _ in range(300):
        geraete = zufalls_inventar(zufall, zufall.randint(0, 8))
        grenze = zufall.randint(0, 60)
        ports = zufall.sample([22, 80, 161, 443, 3389], zufall.randint(0, 3))
        erwartet = von_hand(geraete, grenze, ports)
        for name, funktion, argumente in [
            ("namen", namen, ()), ("offline", offline, ()), ("langsame", langsame, (grenze,)),
            ("statusliste", statusliste, ()), ("ziele", ziele, (ports,)), ("typen", typen, ()),
            ("raeume_mit_ausfall", raeume_mit_ausfall, ()), ("stockwerke", stockwerke, ()),
            ("ping_je_name", ping_je_name, ()), ("anzahl_je_typ", anzahl_je_typ, ()),
            ("geraete_je_raum", geraete_je_raum, ()),
        ]:
            ergebnis, fehler = aufruf(funktion, geraete, *argumente)
            if texte(ergebnis) != texte(erwartet[name]) or fehler:
                rest = "".join(f", {wert!r}" for wert in argumente)
                return (
                    f"{name}(geraete{rest}) {ergibt(ergebnis, fehler)}, erwartet war {erwartet[name]!r}.\n"
                    f"Dabei war geraete = {geraete}."
                )
        pings = erwartet["ping_je_name"]
        ergebnis, fehler = aufruf(in_sekunden, pings)
        erwartet_sekunden = {name: ping / 1000 for name, ping in pings.items()}
        if not fast_gleich(ergebnis, erwartet_sekunden):
            return f"in_sekunden({pings}) {ergibt(ergebnis, fehler)}, erwartet war {erwartet_sekunden!r}."
    return ""


# 300 zufällige Inventare: alle zwölf Funktionen
abweichung = erste_abweichung_zufall(Zufall(30191))
assert not abweichung, abweichung

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "router-1: 2 ms\nswitch-a: 0 ms\ndrucker-2og: offline\nnas-backup: 14 ms\nap-flur2: 35 ms\ndrucker-1og: 8 ms\n"
    "{'router-1': 2, 'switch-a': 0, 'nas-backup': 14, 'ap-flur2': 35, 'drucker-1og': 8}"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"

GROSS = zufalls_inventar(Zufall(30192), 100_000)
GROSS_ERWARTET = von_hand(GROSS, 100, [22, 443])


def kurz(ergebnis, fehler):
    """Beschreibt ein großes Ergebnis knapp: Fehler, Typ oder Anzahl der Einträge."""
    if fehler:
        return f"löst {fehler} aus"
    if not hasattr(ergebnis, "__len__"):
        return f"liefert {ergebnis!r}"
    return f"liefert {type(ergebnis).__name__} mit {len(ergebnis)} Einträgen"


def erste_abweichung_gross(funktionen):
    """Prüft die genannten Funktionen an 100 000 Geräten; gibt die erste Abweichung als Text zurück oder ""."""
    for name, funktion, argumente in funktionen:
        ergebnis, fehler = aufruf(funktion, GROSS, *argumente)
        erwartet = GROSS_ERWARTET[name]
        if fehler or texte(ergebnis) != texte(erwartet):
            return f"Mit 100 000 Geräten {kurz(ergebnis, fehler)} aus {name}. {unterschied(ergebnis, erwartet)}"
    return ""


def unterschied(ergebnis, erwartet):
    """Beschreibt, worin sich ein großes Ergebnis vom erwarteten unterscheidet."""
    if type(ergebnis) is not type(erwartet) or len(ergebnis) != len(erwartet):
        return f"Erwartet war {type(erwartet).__name__} mit {len(erwartet)} Einträgen."
    if isinstance(erwartet, list):
        stelle = next(i for i, (a, b) in enumerate(zip(texte(ergebnis), texte(erwartet))) if a != b)
        return f"Erster Unterschied an Stelle {stelle}: {ergebnis[stelle]!r} statt {erwartet[stelle]!r}."
    return "Die Anzahl stimmt, aber nicht alle Einträge."



# An der oberen Grenze: Teil A mit 100 000 Geräten
abweichung = erste_abweichung_gross([
    ("namen", namen, ()), ("offline", offline, ()), ("langsame", langsame, (100,)),
    ("statusliste", statusliste, ()), ("ziele", ziele, ([22, 443],)),
])
assert not abweichung, abweichung

# An der oberen Grenze: Teil B mit 100 000 Geräten
abweichung = erste_abweichung_gross([("typen", typen, ()), ("raeume_mit_ausfall", raeume_mit_ausfall, ()), ("stockwerke", stockwerke, ())])
assert not abweichung, abweichung

# An der oberen Grenze: Teil C mit 100 000 Geräten
abweichung = erste_abweichung_gross([("ping_je_name", ping_je_name, ()), ("geraete_je_raum", geraete_je_raum, ())])
if not abweichung:
    pings = GROSS_ERWARTET["ping_je_name"]
    ergebnis, fehler = aufruf(in_sekunden, pings)
    if not fast_gleich(ergebnis, {name: ping / 1000 for name, ping in pings.items()}):
        abweichung = f"Mit {len(pings)} Einträgen {kurz(ergebnis, fehler)} aus in_sekunden, erwartet waren {len(pings)}."
assert not abweichung, abweichung

# An der oberen Grenze: anzahl_je_typ mit 100 000 Geräten, gezählt nur je verschiedenem Typ
abweichung = erste_abweichung_gross([("anzahl_je_typ", anzahl_je_typ, ())])
assert not abweichung, abweichung
