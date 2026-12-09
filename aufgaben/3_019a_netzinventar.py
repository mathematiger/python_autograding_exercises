"""Aufgabe 3_019a – Netzinventar                                 Stufe 3 ★★★☆☆

Ein Inventarskript pingt alle Geräte aus der Inventarliste der Firma an
und ergänzt jede Zeile um die Antwortzeit. Heraus kommt eine Liste von
Tupeln (name, typ, raum, ping). raum ist eine dreistellige Raumnummer
als Text, deren erste Ziffer das Stockwerk ist ("003" liegt im
Erdgeschoss, "204" im zweiten Stock). ping ist die Antwortzeit in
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

Ein Gerät ohne Antwort heißt hier vereinfacht „offline“. In der Praxis
kann es auch laufen und nur den Ping blockieren, etwa durch die
Windows-Firewall; echte Inventarskripte prüfen dann noch einen offenen
Port oder die ARP-Tabelle.

Schreiben Sie zwölf kurze Funktionen. Jede gibt das Ergebnis einer
Comprehension der genannten Art zurück, ohne for- oder while-Schleife
als eigene Anweisung und ohne append; eine Hilfsvariable davor ist
erlaubt.

Teil A, List Comprehension. Die Reihenfolge folgt der Liste geraete.

- `namen(geraete)` gibt die Namen aller Geräte zurück.
- `offline(geraete)` gibt die Namen der Geräte ohne Antwort zurück.
- `langsame(geraete, grenze)` gibt die Namen der erreichbaren Geräte
  zurück, deren ping größer als grenze ist.
- `statusliste(geraete)` gibt für jedes Gerät einen Text zurück:
  "router-1: 2 ms" für ein erreichbares, "drucker-2og: offline" für
  eines ohne Antwort.
- `ziele(geraete, ports)` gibt die Zielliste für einen Portscan zurück:
  für jedes erreichbare Gerät (in der Reihenfolge von geraete)
  nacheinander die Texte "name:port" für alle Ports aus ports.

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

Keine Funktion verändert ihre Argumente. Die Zielliste nur zu bauen
ist harmlos; einen Portscan selbst führt man nur im eigenen Netz und
mit Freigabe der IT-Leitung durch.

Grenzen: geraete hat 0 bis 10 000 Einträge mit verschiedenen Namen,
höchstens 20 verschiedenen Typen und höchstens 20 verschiedenen
Räumen. ping und grenze sind ganze Zahlen von 0 bis 5000, ping kann
auch None sein. ports ist eine Liste mit 0 bis 20 verschiedenen
TCP-Portnummern (ganze Zahlen von 1 bis 65535). pings hat 0 bis 10 000
Einträge mit ganzen Zahlen von 0 bis 5000 als Werten. Jede Funktion
soll höchstens O(n · k) Schritte brauchen; dabei ist n die Zahl der
Geräte (bei in_sekunden die der Einträge in pings) und k die Zahl der
verschiedenen Typen, Räume bzw. Ports.

Hintergrund: Die drei Comprehensions aus den Aufgaben 3_017 bis 3_019
haben denselben Aufbau, nur die Klammern und der vordere Teil
unterscheiden sich. Die Tupel packt man gleich im for aus (Aufgabe
3_017):

    [name for name, typ, raum, ping in geraete]          # Liste
    {typ for name, typ, raum, ping in geraete}           # Menge
    {name: ping for name, typ, raum, ping in geraete}    # Dictionary

Teile des Tupels, die man nicht braucht, schreibt man oft als _
(Aufgabe 2_045): [name for name, _, _, _ in geraete]. Hinten filtert
ein if und lässt Elemente weg. Vorn kann stattdessen ein bedingter
Ausdruck wert1 if bedingung else wert2 stehen: Er wählt für jedes
Element einen von zwei Werten und lässt nichts weg. Das else ist dort
Pflicht.

    [x for x in werte if x > 0]                          # nur die positiven
    ["plus" if x > 0 else "nicht plus" for x in werte]   # alle, je ein Text

Eine Comprehension kann mehrere for haben. Sie stehen in derselben
Reihenfolge wie bei geschachtelten Schleifen (Aufgabe 1_042), das
erste for ist die äußere Schleife. Hinter jedem for darf ein if
stehen; es gilt ab dort:

    [f"{zeile}{spalte}" for zeile in "AB" for spalte in "12"]
                                   →  ["A1", "A2", "B1", "B2"]

Ein Dictionary lässt sich auch aus einem anderen bauen, über
d.items() (Aufgabe 3_018): {name: wert * 2 for name, wert in d.items()}.
Hängt der Wert eines Schlüssels von vielen Geräten ab, etwa eine
Anzahl oder eine Liste, geht man über die Menge der Schlüssel
(Aufgabe 3_019) und berechnet jeden Wert genau einmal, mit einer
zweiten Comprehension oder mit count. count gibt es wie bei Texten
(Aufgabe 1_014) auch bei Listen: ["a", "b", "a"].count("a") ergibt 2.
Ginge man stattdessen über alle n Geräte, würde der Wert für denselben
Schlüssel bei jedem Gerät neu berechnet und überschrieben: n · n statt
n · k Schritte. Im Alltag zählt und gruppiert man oft besser mit einer
Schleife und get bzw. setdefault (Aufgaben 2_025 und 2_026a), denn die
braucht nur einen Durchlauf; hier geht es ums Üben der Comprehensions.

Vorsicht bei None: ping > grenze löst bei None einen TypeError aus.
Prüfen Sie deshalb zuerst ping is not None (Aufgabe 3_007) und hängen
Sie den Vergleich mit and an. Der Teil hinter and wird nur ausgewertet,
wenn der linke Teil wahr ist. Die kürzere Bedingung if ping reicht
nicht, denn auch 0 gilt als falsch.
"""


def namen(geraete):
    """Gibt die Namen aller Geräte zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def offline(geraete):
    """Gibt die Namen der Geräte zurück, die nicht geantwortet haben."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def langsame(geraete, grenze):
    """Gibt die Namen der erreichbaren Geräte mit ping größer als grenze zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def statusliste(geraete):
    """Gibt je Gerät den Text "name: ping ms" oder "name: offline" zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def ziele(geraete, ports):
    """Gibt für jedes erreichbare Gerät und jeden Port den Text "name:port" zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def typen(geraete):
    """Gibt die Menge aller Gerätetypen zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def raeume_mit_ausfall(geraete):
    """Gibt die Menge der Räume mit mindestens einem Gerät ohne Antwort zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def stockwerke(geraete):
    """Gibt die Menge der Stockwerke (erste Ziffer der Raumnummer) als ganze Zahlen zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def ping_je_name(geraete):
    """Ordnet jedem erreichbaren Gerät seinen ping zu."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def in_sekunden(pings):
    """Gibt ein neues Dictionary Name → Antwortzeit in Sekunden zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def anzahl_je_typ(geraete):
    """Ordnet jedem Gerätetyp die Anzahl seiner Geräte zu."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def geraete_je_raum(geraete):
    """Ordnet jedem Raum die Liste der Namen seiner Geräte zu."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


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
