# Automatisch erzeugt aus lehrkraft/muster/3_019a_netzinventar.py - nicht von Hand ändern.
# vorlage-hash: 16bbb663cf7b2194
# text-hash: ce4f5b5484198da3
# thema: kontrollfluss
# inhalt: Übung: List, Set und Dict Comprehension

import ast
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
    "Tipp: Prüfen Sie zuerst, ob ping is not None ist. Der Teil hinter and wird nur ausgewertet, "
    "wenn der linke Teil wahr ist. Die Bedingung if ping reicht nicht, denn auch 0 ms gilt als falsch."
)
TIPP_MENGE = "Tipp: Mit geschweiften Klammern {… for …} entsteht eine Menge, mit eckigen eine Liste."


def kopie(wert):
    """Kopiert Listen und Dictionaries flach; ihre Tupel und Zahlen sind ohnehin unveränderlich."""
    if isinstance(wert, list):
        return list(wert)
    if isinstance(wert, dict):
        return dict(wert)
    return wert


def aufruf(funktion, *argumente):
    """Ruft funktion mit Kopien der Argumente auf; gibt (Ergebnis, Fehlertext) zurück."""
    try:
        return funktion(*[kopie(wert) for wert in argumente]), ""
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


def gleich(ergebnis, erwartet):
    """Vergleicht ein Ergebnis mit dem erwarteten: Texte locker, Kommazahlen bis auf Rundungsfehler."""
    if ergebnis == erwartet:
        return True
    if isinstance(erwartet, list):
        return texte(ergebnis) == texte(erwartet)
    if isinstance(erwartet, dict) and isinstance(ergebnis, dict) and ergebnis.keys() == erwartet.keys():
        return all(
            isinstance(ergebnis[k], (int, float)) and isinstance(erwartet[k], float)
            and math.isclose(ergebnis[k], erwartet[k])
            for k in erwartet
        )
    return False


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
assert gleich(ergebnis, erwartet), f"statusliste(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}.{tipp_status}"

# Teil A: ziele aus dem Beispiel
ergebnis, fehler = aufruf(ziele, BEISPIEL[:3], [22, 443])
erwartet = ["router-1:22", "router-1:443", "switch-a:22", "switch-a:443"]
if isinstance(ergebnis, list) and sorted(map(str, ergebnis)) == sorted(erwartet):
    tipp_ziele = "\nTipp: Das erste for ist die äußere Schleife; erst die Geräte, dann für jedes Gerät alle Ports."
elif isinstance(ergebnis, list) and any(str(text).startswith("drucker-2og") for text in ergebnis):
    tipp_ziele = "\nTipp: drucker-2og hat nicht geantwortet und gehört nicht in die Zielliste."
else:
    tipp_ziele = ""
assert gleich(ergebnis, erwartet), f"ziele(geraete[:3], [22, 443]) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}.{tipp_ziele}"

# Teil A: ziele ohne Ports
ergebnis, fehler = aufruf(ziele, BEISPIEL, [])
assert ergebnis == [], f"ziele(geraete, []) {ergibt(ergebnis, fehler)}, erwartet war []."

# Teil B: typen aus dem Beispiel
ergebnis, fehler = aufruf(typen, BEISPIEL)
erwartet = {"router", "switch", "drucker", "server", "accesspoint"}
assert ergebnis == erwartet, (
    f"typen(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}."
    + ("\n" + TIPP_MENGE if isinstance(ergebnis, list) else "")
)

# Teil B: raeume_mit_ausfall aus dem Beispiel
ergebnis, fehler = aufruf(raeume_mit_ausfall, BEISPIEL)
if isinstance(ergebnis, list):
    tipp_ausfall = "\n" + TIPP_MENGE
elif isinstance(ergebnis, set) and "101" in ergebnis:
    tipp_ausfall = "\n" + TIPP_NONE
else:
    tipp_ausfall = ""
assert ergebnis == {"204"}, f"raeume_mit_ausfall(geraete) {ergibt(ergebnis, fehler)}, erwartet war {{'204'}}.{tipp_ausfall}"

# Teil B: stockwerke aus dem Beispiel, als ganze Zahlen
ergebnis, fehler = aufruf(stockwerke, BEISPIEL)
if ergebnis == {"0", "1", "2"}:
    tipp_stock = "\nTipp: raum[0] ist ein Text; int(raum[0]) macht daraus eine Zahl."
elif isinstance(ergebnis, list):
    tipp_stock = "\n" + TIPP_MENGE
else:
    tipp_stock = ""
assert ergebnis == {0, 1, 2}, f"stockwerke(geraete) {ergibt(ergebnis, fehler)}, erwartet war {{0, 1, 2}}.{tipp_stock}"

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
assert gleich(ergebnis, {"router-1": 0.002, "nas-backup": 0.014}), (
    f"in_sekunden({pings}) {ergibt(ergebnis, fehler)}, erwartet war {{'router-1': 0.002, 'nas-backup': 0.014}}.\n"
    "Tipp: {name: ping / 1000 for name, ping in pings.items()} geht über Schlüssel und Werte zugleich."
)

# Teil C: anzahl_je_typ aus dem Beispiel
ergebnis, fehler = aufruf(anzahl_je_typ, BEISPIEL)
erwartet = {"router": 1, "switch": 1, "drucker": 2, "server": 1, "accesspoint": 1}
assert ergebnis == erwartet, (
    f"anzahl_je_typ(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}.\n"
    "Tipp: {typ: … .count(typ) for typ in typen(geraete)} zählt für jeden Typ einmal."
)

# Teil C: geraete_je_raum aus dem Beispiel
ergebnis, fehler = aufruf(geraete_je_raum, BEISPIEL)
erwartet = {"101": ["router-1", "switch-a", "drucker-1og"], "204": ["drucker-2og", "ap-flur2"], "003": ["nas-backup"]}
assert ergebnis == erwartet, (
    f"geraete_je_raum(geraete) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}.\n"
    "Tipp: {raum: [name for … if … == raum] for raum in raeume} baut für jeden Raum aus der Menge raeume eine Liste."
)


def leer(funktion, erwartet, *argumente):
    """Ruft funktion mit leeren Eingaben auf; gibt "" zurück oder eine Meldung, wenn nicht erwartet herauskommt."""
    ergebnis, fehler = aufruf(funktion, *argumente)
    if not fehler and ergebnis == erwartet and type(ergebnis) is type(erwartet):
        return ""
    aufruftext = ", ".join(repr(wert) for wert in argumente)
    return f"{funktion.__name__}({aufruftext}) {ergibt(ergebnis, fehler)}, erwartet war {erwartet!r}."


# Leere Geräteliste: namen
assert not (meldung := leer(namen, [], [])), meldung

# Leere Geräteliste: offline
assert not (meldung := leer(offline, [], [])), meldung

# Leere Geräteliste: langsame
assert not (meldung := leer(langsame, [], [], 5)), meldung

# Leere Geräteliste: statusliste
assert not (meldung := leer(statusliste, [], [])), meldung

# Leere Geräteliste: ziele
assert not (meldung := leer(ziele, [], [], [22])), meldung

# Leere Geräteliste: typen
assert not (meldung := leer(typen, set(), [])), meldung

# Leere Geräteliste: raeume_mit_ausfall
assert not (meldung := leer(raeume_mit_ausfall, set(), [])), meldung

# Leere Geräteliste: stockwerke
assert not (meldung := leer(stockwerke, set(), [])), meldung

# Leere Geräteliste: ping_je_name
assert not (meldung := leer(ping_je_name, {}, [])), meldung

# Leeres Dictionary: in_sekunden
assert not (meldung := leer(in_sekunden, {}, {})), meldung

# Leere Geräteliste: anzahl_je_typ
assert not (meldung := leer(anzahl_je_typ, {}, [])), meldung

# Leere Geräteliste: geraete_je_raum
assert not (meldung := leer(geraete_je_raum, {}, [])), meldung


def veraendert(funktion, *argumente):
    """Ruft funktion mit Kopien auf und gibt zurück, ob sie eines ihrer Argumente verändert hat."""
    kopien = [kopie(wert) for wert in argumente]
    try:
        funktion(*kopien)
    except Exception:
        pass
    return [kopie_ for kopie_ in kopien] != list(argumente)


# Keine Funktion verändert ihre Argumente
veraenderer = [
    f.__name__ for f, rest in [
        (namen, ()), (offline, ()), (langsame, (5,)), (statusliste, ()), (ziele, ([22],)), (typen, ()),
        (raeume_mit_ausfall, ()), (stockwerke, ()), (ping_je_name, ()), (anzahl_je_typ, ()), (geraete_je_raum, ()),
    ]
    if veraendert(f, BEISPIEL, *rest)
]
if veraendert(in_sekunden, {"a": 1000, "b": 0}):
    veraenderer.append("in_sekunden")
assert not veraenderer, f"Diese Funktionen verändern ihre Argumente: {', '.join(veraenderer)}; sie sollen unverändert bleiben."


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
    """Gibt "" zurück, wenn funktion passend gebaut ist, sonst eine Meldung dazu."""
    if bauweise(funktion, art) == (True, False):
        return ""
    namen_der_arten = {
        ast.ListComp: "List Comprehension [… for …]",
        ast.SetComp: "Set Comprehension {… for …}",
        ast.DictComp: "Dict Comprehension {…: … for …}",
    }
    mit_comprehension, mit_schleife = bauweise(funktion, art)
    return (
        f"{funktion.__name__} soll mit einer {namen_der_arten[art]} arbeiten, ohne for-/while-Anweisung und ohne append; "
        f"gefunden: Comprehension {'ja' if mit_comprehension else 'nein'}, Schleife oder append {'ja' if mit_schleife else 'nein'}."
    )


# namen benutzt eine List Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(namen, ast.ListComp)), meldung

# offline benutzt eine List Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(offline, ast.ListComp)), meldung

# langsame benutzt eine List Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(langsame, ast.ListComp)), meldung

# statusliste benutzt eine List Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(statusliste, ast.ListComp)), meldung

# ziele benutzt eine List Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(ziele, ast.ListComp)), meldung

# typen benutzt eine Set Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(typen, ast.SetComp)), meldung

# raeume_mit_ausfall benutzt eine Set Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(raeume_mit_ausfall, ast.SetComp)), meldung

# stockwerke benutzt eine Set Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(stockwerke, ast.SetComp)), meldung

# ping_je_name benutzt eine Dict Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(ping_je_name, ast.DictComp)), meldung

# in_sekunden benutzt eine Dict Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(in_sekunden, ast.DictComp)), meldung

# anzahl_je_typ benutzt eine Dict Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(anzahl_je_typ, ast.DictComp)), meldung

# geraete_je_raum benutzt eine Dict Comprehension, keine Schleife
assert not (meldung := bauweise_meldung(geraete_je_raum, ast.DictComp)), meldung


def von_hand(geraete, grenze, ports):
    """Vergleichslösung: die elf Ergebnisse außer in_sekunden mit gewöhnlichen Schleifen."""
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
    erg["in_sekunden"] = {name: ping / 1000 for name, ping in erg["ping_je_name"].items()}
    return erg


def zufalls_inventar(zufall, anzahl, typen_vorrat, raeume_vorrat):
    """Erzeugt eine zufällige Geräteliste; ping ist oft 0 oder None."""
    geraete = []
    for nummer in range(anzahl):
        ping = zufall.choice([None, 0, zufall.randint(0, 60), zufall.randint(0, 5000)])
        geraete.append((f"g{nummer}", zufall.choice(typen_vorrat), zufall.choice(raeume_vorrat), ping))
    return geraete


TYPEN_KLEIN = ["router", "switch", "drucker", "server", "ap"]
RAEUME_KLEIN = ["003", "101", "102", "204", "310"]
ZUFALL = Zufall(30191)
FAELLE = []
for _ in range(300):
    inventar = zufalls_inventar(ZUFALL, ZUFALL.randint(0, 8), TYPEN_KLEIN, RAEUME_KLEIN)
    fall = {"geraete": inventar, "grenze": ZUFALL.randint(0, 60), "ports": ZUFALL.sample([22, 80, 443, 445, 3389], ZUFALL.randint(0, 3))}
    fall["erwartet"] = von_hand(inventar, fall["grenze"], fall["ports"])
    FAELLE.append(fall)


def zufall_meldung(funktion, *weitere):
    """Prüft funktion an den 300 zufälligen Inventaren; weitere nennt die Zusatzargumente ("grenze", "ports")."""
    name = funktion.__name__
    for fall in FAELLE:
        if name == "in_sekunden":
            argumente = [fall["erwartet"]["ping_je_name"]]
        else:
            argumente = [fall["geraete"]] + [fall[schluessel] for schluessel in weitere]
        ergebnis, fehler = aufruf(funktion, *argumente)
        if fehler or not gleich(ergebnis, fall["erwartet"][name]):
            aufruftext = ", ".join(repr(wert) for wert in argumente)
            return f"{name}({aufruftext}) {ergibt(ergebnis, fehler)}, erwartet war {fall['erwartet'][name]!r}."
    return ""


# 300 zufällige Inventare: namen
assert not (meldung := zufall_meldung(namen)), meldung

# 300 zufällige Inventare: offline
assert not (meldung := zufall_meldung(offline)), meldung

# 300 zufällige Inventare: langsame
assert not (meldung := zufall_meldung(langsame, "grenze")), meldung

# 300 zufällige Inventare: statusliste
assert not (meldung := zufall_meldung(statusliste)), meldung

# 300 zufällige Inventare: ziele
assert not (meldung := zufall_meldung(ziele, "ports")), meldung

# 300 zufällige Inventare: typen
assert not (meldung := zufall_meldung(typen)), meldung

# 300 zufällige Inventare: raeume_mit_ausfall
assert not (meldung := zufall_meldung(raeume_mit_ausfall)), meldung

# 300 zufällige Inventare: stockwerke
assert not (meldung := zufall_meldung(stockwerke)), meldung

# 300 zufällige Inventare: ping_je_name
assert not (meldung := zufall_meldung(ping_je_name)), meldung

# 300 zufällige Inventare: in_sekunden
assert not (meldung := zufall_meldung(in_sekunden)), meldung

# 300 zufällige Inventare: anzahl_je_typ
assert not (meldung := zufall_meldung(anzahl_je_typ)), meldung

# 300 zufällige Inventare: geraete_je_raum
assert not (meldung := zufall_meldung(geraete_je_raum)), meldung

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "router-1: 2 ms\nswitch-a: 0 ms\ndrucker-2og: offline\nnas-backup: 14 ms\nap-flur2: 35 ms\ndrucker-1og: 8 ms\n"
    "{'router-1': 2, 'switch-a': 0, 'nas-backup': 14, 'ap-flur2': 35, 'drucker-1og': 8}"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"


def lesezugriffe(funktion, geraete):
    """Ruft funktion mit einer Zaehlliste auf; gibt (Zugriffe auf geraete, Fehlertext) zurück."""
    zaehlliste = Zaehlliste(geraete)
    try:
        funktion(zaehlliste)
    except Exception as fehler:
        return zaehlliste.lesezugriffe, f"{type(fehler).__name__}: {fehler}"
    return zaehlliste.lesezugriffe, ""


class Typname(str):
    """Ein Text, der mitzählt, wie oft er verglichen wird; so fällt auch count über alle Geräte auf."""

    vergleiche = 0

    def __eq__(self, anderer):
        """Vergleicht wie ein Text und zählt den Vergleich."""
        Typname.vergleiche += 1
        return str.__eq__(self, anderer)

    __hash__ = str.__hash__


MITTEL = zufalls_inventar(Zufall(30193), 500, [Typname(typ) for typ in TYPEN_KLEIN], RAEUME_KLEIN)
HOECHSTENS = 25 * len(MITTEL)
Typname.vergleiche = 0

# Laufzeit: anzahl_je_typ geht über die Menge der Typen, nicht über alle Geräte
zugriffe, fehler = lesezugriffe(anzahl_je_typ, MITTEL)
schritte = max(zugriffe, Typname.vergleiche)
assert not fehler and schritte <= HOECHSTENS, fehler or (
    f"anzahl_je_typ liest bei 500 Geräten mit 5 Typen {zugriffe}-mal ein Gerät und vergleicht {Typname.vergleiche}-mal "
    f"zwei Typen; erlaubt sind je höchstens {HOECHSTENS} (je Typ ein Durchlauf und ein paar Durchläufe mehr).\n"
    "Tipp: Gehen Sie mit for typ in typen(geraete) über die verschiedenen Typen, nicht über alle Geräte; "
    "sonst zählt count für jedes Gerät die ganze Liste neu."
)

# Laufzeit: geraete_je_raum geht über die Menge der Räume, nicht über alle Geräte
zugriffe, fehler = lesezugriffe(geraete_je_raum, MITTEL)
assert not fehler and zugriffe <= HOECHSTENS, fehler or (
    f"geraete_je_raum liest bei 500 Geräten in 5 Räumen {zugriffe}-mal ein Gerät; erlaubt sind höchstens {HOECHSTENS} "
    "(je Raum ein Durchlauf und ein paar Durchläufe mehr).\n"
    "Tipp: Bilden Sie zuerst die Menge der Räume und gehen Sie dann über diese Menge, nicht über alle Geräte."
)

TYPEN_GROSS = [f"typ{nummer}" for nummer in range(20)]
RAEUME_GROSS = [f"{stock}{nummer:02d}" for stock in range(4) for nummer in range(5)]
GROSS = zufalls_inventar(Zufall(30192), 10_000, TYPEN_GROSS, RAEUME_GROSS)
GROSS_PORTS = [22, 80, 443, 445, 3389, 8080, 8443, 5900, 21, 25, 53, 110, 143, 389, 636, 993, 995, 1433, 3306, 5432]
GROSS_ERWARTET = von_hand(GROSS, 100, GROSS_PORTS)


def kurz(ergebnis, fehler):
    """Beschreibt ein großes Ergebnis knapp: Fehler, Typ oder Anzahl der Einträge."""
    if fehler:
        return f"löst {fehler} aus"
    if not hasattr(ergebnis, "__len__"):
        return f"liefert {ergebnis!r}"
    return f"liefert {type(ergebnis).__name__} mit {len(ergebnis)} Einträgen"


def unterschied(ergebnis, erwartet):
    """Beschreibt, worin sich ein großes Ergebnis vom erwarteten unterscheidet."""
    if type(ergebnis) is not type(erwartet) or len(ergebnis) != len(erwartet):
        return f"Erwartet war {type(erwartet).__name__} mit {len(erwartet)} Einträgen."
    if isinstance(erwartet, list):
        for stelle, (wert, soll) in enumerate(zip(ergebnis, erwartet)):
            if not gleich([wert], [soll]):
                return f"Erster Unterschied an Stelle {stelle}: {wert!r} statt {soll!r}."
    if isinstance(erwartet, dict):
        for schluessel, soll in erwartet.items():
            if schluessel not in ergebnis:
                return f"Der Schlüssel {schluessel!r} fehlt."
            if not gleich({schluessel: ergebnis[schluessel]}, {schluessel: soll}):
                return f"Bei {schluessel!r} steht {ergebnis[schluessel]!r} statt {soll!r}."
    return "Die Anzahl stimmt, aber nicht alle Einträge."


def gross_meldung(funktion, *argumente):
    """Prüft funktion an 10 000 Geräten; gibt "" zurück oder eine Meldung zur ersten Abweichung."""
    name = funktion.__name__
    eingabe = GROSS_ERWARTET["ping_je_name"] if name == "in_sekunden" else GROSS
    ergebnis, fehler = aufruf(funktion, eingabe, *argumente)
    erwartet = GROSS_ERWARTET[name]
    if not fehler and gleich(ergebnis, erwartet):
        return ""
    if fehler:
        return f"{name} {kurz(ergebnis, fehler)} bei 10 000 Geräten."
    return f"{name} {kurz(ergebnis, fehler)} bei 10 000 Geräten. {unterschied(ergebnis, erwartet)}"


# An der oberen Grenze: namen mit 10 000 Geräten
assert not (meldung := gross_meldung(namen)), meldung

# An der oberen Grenze: offline mit 10 000 Geräten
assert not (meldung := gross_meldung(offline)), meldung

# An der oberen Grenze: langsame mit 10 000 Geräten
assert not (meldung := gross_meldung(langsame, 100)), meldung

# An der oberen Grenze: statusliste mit 10 000 Geräten
assert not (meldung := gross_meldung(statusliste)), meldung

# An der oberen Grenze: ziele mit 10 000 Geräten und 20 Ports
assert not (meldung := gross_meldung(ziele, GROSS_PORTS)), meldung

# An der oberen Grenze: typen mit 10 000 Geräten
assert not (meldung := gross_meldung(typen)), meldung

# An der oberen Grenze: raeume_mit_ausfall mit 10 000 Geräten
assert not (meldung := gross_meldung(raeume_mit_ausfall)), meldung

# An der oberen Grenze: stockwerke mit 10 000 Geräten
assert not (meldung := gross_meldung(stockwerke)), meldung

# An der oberen Grenze: ping_je_name mit 10 000 Geräten
assert not (meldung := gross_meldung(ping_je_name)), meldung

# An der oberen Grenze: in_sekunden mit allen erreichbaren der 10 000 Geräte
assert not (meldung := gross_meldung(in_sekunden)), meldung

# An der oberen Grenze: anzahl_je_typ mit 10 000 Geräten und 20 Typen
assert not (meldung := gross_meldung(anzahl_je_typ)), meldung

# An der oberen Grenze: geraete_je_raum mit 10 000 Geräten in 20 Räumen
assert not (meldung := gross_meldung(geraete_je_raum)), meldung
