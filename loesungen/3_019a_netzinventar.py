# Musterlösung, automatisch erzeugt aus lehrkraft/muster/3_019a_netzinventar.py - nicht von Hand ändern.
# Erst ansehen, wenn Ihre eigene Lösung besteht: python pruefe.py 3_019a_netzinventar

"""Aufgabe 3_019a – Netzinventar                                 Stufe 3 ★★★☆☆

Ein Inventarskript fragt alle Geräte im Firmennetz ab und liefert eine
Liste von Tupeln (name, typ, raum, ping). raum ist eine dreistellige
Raumnummer als Text, deren erste Ziffer das Stockwerk ist ("003" liegt
im Erdgeschoss, "204" im zweiten Stock). ping ist die Antwortzeit in
Millisekunden, gerundet auf ganze Zahlen, oder None, wenn das Gerät
nicht geantwortet hat. 0 ms heißt: Das Gerät hat in weniger als einer
halben Millisekunde geantwortet, es ist also erreichbar.

    geraete = [
        ("router-1", "router", "101", 2),
        ("switch-a", "switch", "101", 0),
        ("drucker-2og", "drucker", "204", None),
        ("nas-backup", "server", "003", 14),
        ("ap-flur2", "accesspoint", "204", 35),
        ("drucker-1og", "drucker", "101", 8),
    ]

Schreiben Sie zwölf kurze Funktionen. Jede besteht aus einer return-
Anweisung mit einer Comprehension der genannten Art, ohne for- oder
while-Schleife als eigene Anweisung und ohne append.

Teil A, List Comprehension. Die Reihenfolge folgt der Liste geraete.

- `namen(geraete)` gibt die Namen aller Geräte zurück.
- `offline(geraete)` gibt die Namen der Geräte ohne Antwort zurück.
- `langsame(geraete, grenze)` gibt die Namen der erreichbaren Geräte
  zurück, deren ping größer als grenze ist.
- `statusliste(geraete)` gibt für jedes Gerät einen Text zurück:
  "router-1: 2 ms" für ein erreichbares, "drucker-2og: offline" für
  eines ohne Antwort.
- `ziele(geraete, ports)` gibt für einen Portscan alle Texte
  "name:port" zurück, für jedes erreichbare Gerät der Reihe nach alle
  Ports aus der Liste ports.

Teil B, Set Comprehension.

- `typen(geraete)` gibt die Menge aller Gerätetypen zurück.
- `raeume_mit_ausfall(geraete)` gibt die Menge der Räume zurück, in
  denen mindestens ein Gerät nicht geantwortet hat.
- `stockwerke(geraete)` gibt die Menge der Stockwerke als ganze Zahlen
  zurück.

Teil C, Dict Comprehension. Die Reihenfolge der Schlüssel ist egal.

- `ping_je_name(geraete)` ordnet jedem erreichbaren Gerät seinen ping
  zu.
- `in_sekunden(pings)` bekommt ein Dictionary wie von ping_je_name und
  gibt ein neues zurück, das jedem Namen die Antwortzeit in Sekunden
  zuordnet (ping / 1000).
- `anzahl_je_typ(geraete)` ordnet jedem Gerätetyp zu, wie viele Geräte
  dieses Typs es gibt.
- `geraete_je_raum(geraete)` ordnet jedem Raum die Liste der Namen
  seiner Geräte zu, in der Reihenfolge der Liste geraete.

    namen(geraete)        →  ["router-1", "switch-a", "drucker-2og",
                              "nas-backup", "ap-flur2", "drucker-1og"]
    offline(geraete)      →  ["drucker-2og"]
    langsame(geraete, 10) →  ["nas-backup", "ap-flur2"]
    statusliste(geraete)  →  ["router-1: 2 ms", "switch-a: 0 ms",
                              "drucker-2og: offline", "nas-backup: 14 ms",
                              "ap-flur2: 35 ms", "drucker-1og: 8 ms"]
    ziele(geraete[:3], [22, 443])
                          →  ["router-1:22", "router-1:443",
                              "switch-a:22", "switch-a:443"]
    typen(geraete)        →  {"router", "switch", "drucker", "server",
                              "accesspoint"}
    raeume_mit_ausfall(geraete)  →  {"204"}
    stockwerke(geraete)   →  {0, 1, 2}
    ping_je_name(geraete) →  {"router-1": 2, "switch-a": 0,
                              "nas-backup": 14, "ap-flur2": 35,
                              "drucker-1og": 8}
    in_sekunden({"router-1": 2, "nas-backup": 14})
                          →  {"router-1": 0.002, "nas-backup": 0.014}
    anzahl_je_typ(geraete)
                          →  {"router": 1, "switch": 1, "drucker": 2,
                              "server": 1, "accesspoint": 1}
    geraete_je_raum(geraete)
                          →  {"101": ["router-1", "switch-a", "drucker-1og"],
                              "204": ["drucker-2og", "ap-flur2"],
                              "003": ["nas-backup"]}

Keine Funktion verändert ihre Argumente.

Grenzen: geraete hat 0 bis 100 000 Einträge mit verschiedenen Namen,
höchstens 20 verschiedenen Typen und höchstens 20 verschiedenen
Räumen. ping und grenze sind ganze Zahlen von 0 bis 5000, ping kann
auch None sein. ports ist eine Liste mit 0 bis 20 verschiedenen
Portnummern (ganze Zahlen von 1 bis 65535). pings hat 0 bis 100 000
Einträge mit ganzen Zahlen von 0 bis 5000 als Werten. Jede Funktion
soll höchstens O(n · k) Schritte brauchen, n Geräte und k verschiedene
Typen bzw. Räume.

Hintergrund: Die drei Comprehensions aus den Aufgaben 3_017 bis 3_019
haben denselben Aufbau, nur die Klammern und der vordere Teil
unterscheiden sich:

    [name for name, typ, raum, ping in geraete]          # Liste
    {typ for name, typ, raum, ping in geraete}           # Menge
    {name: ping for name, typ, raum, ping in geraete}    # Dictionary

Teile des Tupels, die man nicht braucht, schreibt man oft als _:
[name for name, _, _, _ in geraete]. Hinten filtert ein if; vorn
wählt ein Ausdruck mit if und else zwischen zwei Werten, ohne etwas
wegzulassen:

    [x for x in werte if x > 0]                  # nur die positiven
    ["plus" if x > 0 else "nicht plus" for x in werte]   # alle, je ein Text

Eine Comprehension kann mehrere for haben. Sie stehen in derselben
Reihenfolge wie bei geschachtelten Schleifen, das erste for ist die
äußere Schleife:

    [f"{zeile}{spalte}" for zeile in "AB" for spalte in "12"]
                                   →  ["A1", "A2", "B1", "B2"]

Ein Dictionary lässt sich auch aus einem anderen bauen, über
d.items(): {name: wert * 2 for name, wert in d.items()}. Soll jeder
Schlüssel nur einmal vorkommen, geht man über die Menge der Schlüssel
und berechnet für jeden den Wert, etwa mit einer zweiten Comprehension
oder list.count. Würde man stattdessen über alle n Geräte gehen, käme
jeder Schlüssel viele Male vor und jedes Mal würde neu gezählt: n · n
statt n · k Schritte.

Vorsicht bei None: ping > grenze löst bei None einen TypeError aus.
ping is not None and ping > grenze prüft den Vergleich nur, wenn der
linke Teil wahr ist. if ping reicht nicht, denn auch 0 gilt als falsch.
"""


def namen(geraete):
    """Gibt die Namen aller Geräte zurück."""
    return [name for name, _, _, _ in geraete]


def offline(geraete):
    """Gibt die Namen der Geräte zurück, die nicht geantwortet haben."""
    return [name for name, _, _, ping in geraete if ping is None]


def langsame(geraete, grenze):
    """Gibt die Namen der erreichbaren Geräte mit ping größer als grenze zurück."""
    return [name for name, _, _, ping in geraete if ping is not None and ping > grenze]


def statusliste(geraete):
    """Gibt je Gerät den Text "name: ping ms" oder "name: offline" zurück."""
    return [f"{name}: offline" if ping is None else f"{name}: {ping} ms" for name, _, _, ping in geraete]


def ziele(geraete, ports):
    """Gibt für jedes erreichbare Gerät und jeden Port den Text "name:port" zurück."""
    return [f"{name}:{port}" for name, _, _, ping in geraete if ping is not None for port in ports]


def typen(geraete):
    """Gibt die Menge aller Gerätetypen zurück."""
    return {typ for _, typ, _, _ in geraete}


def raeume_mit_ausfall(geraete):
    """Gibt die Menge der Räume mit mindestens einem Gerät ohne Antwort zurück."""
    return {raum for _, _, raum, ping in geraete if ping is None}


def stockwerke(geraete):
    """Gibt die Menge der Stockwerke (erste Ziffer der Raumnummer) als ganze Zahlen zurück."""
    return {int(raum[0]) for _, _, raum, _ in geraete}


def ping_je_name(geraete):
    """Ordnet jedem erreichbaren Gerät seinen ping zu."""
    return {name: ping for name, _, _, ping in geraete if ping is not None}


def in_sekunden(pings):
    """Gibt ein neues Dictionary Name → Antwortzeit in Sekunden zurück."""
    return {name: ping / 1000 for name, ping in pings.items()}


def anzahl_je_typ(geraete):
    """Ordnet jedem Gerätetyp die Anzahl seiner Geräte zu."""
    alle_typen = [typ for _, typ, _, _ in geraete]
    return {typ: alle_typen.count(typ) for typ in set(alle_typen)}


def geraete_je_raum(geraete):
    """Ordnet jedem Raum die Liste der Namen seiner Geräte zu."""
    raeume = {raum for _, _, raum, _ in geraete}
    return {raum: [name for name, _, r, _ in geraete if r == raum] for raum in raeume}


geraete = [
    ("router-1", "router", "101", 2),
    ("switch-a", "switch", "101", 0),
    ("drucker-2og", "drucker", "204", None),
    ("nas-backup", "server", "003", 14),
    ("ap-flur2", "accesspoint", "204", 35),
    ("drucker-1og", "drucker", "101", 8),
]
for zeile in statusliste(geraete):
    print(zeile)
print(ping_je_name(geraete))


# Idee: Jede Funktion packt das Tupel gleich im for aus und nennt die Teile, die sie nicht braucht, _.
# Teil A: namen bildet nur ab, offline und langsame filtern hinten mit if, statusliste wählt vorn mit
# … if ping is None else … einen von zwei Texten für jedes Gerät, ziele hat zwei for: außen die Geräte
# (mit Filter), innen die Ports. Teil B ist dasselbe mit geschweiften Klammern, stockwerke wandelt
# raum[0] mit int um. Teil C: ping_je_name filtert wie offline, nur umgekehrt; in_sekunden geht über
# pings.items(); anzahl_je_typ und geraete_je_raum gehen über die Menge der Typen bzw. Räume und
# berechnen den Wert mit list.count bzw. einer inneren List Comprehension.
#
# Anderer Weg: anzahl_je_typ geht auch mit {typ: len([t for t in alle_typen if t == typ]) for typ in …}
# oder mit Counter (Aufgabe 4_059), geraete_je_raum mit setdefault in einer Schleife (Aufgabe 2_026a);
# die Schleifen sind hier nur nicht verlangt. In anzahl_je_typ kann man statt set(alle_typen) auch
# typen(geraete) aufrufen.
#
# Typische Fehler: if ping statt ping is not None (0 ms gilt dann als offline), ping > grenze ohne
# None-Prüfung (TypeError), das if-else hinten statt vorn (SyntaxError) oder nur ein if vorn ohne else,
# bei ziele die beiden for vertauscht, stockwerke als Texte "1" statt Zahlen, anzahl_je_typ über alle
# Geräte statt über die Menge der Typen (n · n Schritte, an der oberen Grenze zu langsam).
#
# Laufzeit: Teil A und B und ping_je_name, in_sekunden sind O(n). anzahl_je_typ zählt für jeden der k
# Typen einmal die Liste durch, geraete_je_raum geht für jeden der k Räume einmal über alle Geräte:
# O(n · k), bei k ≤ 20 also höchstens 20 Durchläufe.
