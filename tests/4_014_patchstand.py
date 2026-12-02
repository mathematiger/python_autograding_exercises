# Automatisch erzeugt aus lehrkraft/muster/4_014_patchstand.py - nicht von Hand ändern.
# vorlage-hash: 837cda54315c135b
# text-hash: 384b3dfd55af14b9
# thema: klassen
# inhalt: dataclass: frozen, order, `__post_init__`

import dataclasses

# Version ist eine Datenklasse mit genau diesen Feldern in dieser Reihenfolge
felder = [feld.name for feld in dataclasses.fields(Version)] if dataclasses.is_dataclass(Version) else None
assert felder == ["major", "minor", "patch"], (
    f"Version soll eine Datenklasse mit den Feldern major, minor, patch sein; gefunden: {felder}.\n"
    "Tipp: Schreiben Sie @dataclass(...) über die Klasse und die Felder mit Typangabe in den Klassenkörper."
)

# Felder anlegen und lesen
v = Version(2, 10, 1)
ergebnis = (v.major, v.minor, v.patch)
assert ergebnis == (2, 10, 1), f"Version(2, 10, 1) hat major, minor, patch {ergebnis}, erwartet war (2, 10, 1)."

# patch hat den Standardwert 0
ohne_patch = Version(3, 4)
ergebnis = (ohne_patch.major, ohne_patch.minor, ohne_patch.patch)
assert ergebnis == (3, 4, 0), (
    f"Version(3, 4) hat major, minor, patch {ergebnis}, erwartet war (3, 4, 0).\n"
    "Tipp: Ein Feld bekommt seinen Standardwert wie ein Parameter: patch: int = 0."
)

# Gleichheit über die Felder
assert Version(2, 1) == Version(2, 1, 0) and Version(2, 1) != Version(2, 1, 1), (
    "Version(2, 1) soll gleich Version(2, 1, 0) und ungleich Version(2, 1, 1) sein."
)

# Vergleichen wie Zahlen, nicht wie Texte
paare = [
    (Version(2, 9), Version(2, 10)),
    (Version(1, 99, 99), Version(2, 0)),
    (Version(2, 10, 1), Version(2, 10, 2)),
    (Version(0, 0, 0), Version(0, 0, 1)),
]
for kleiner, groesser in paare:
    try:
        ergebnis = (kleiner < groesser, kleiner <= groesser, groesser > kleiner, groesser >= kleiner, groesser < kleiner)
    except TypeError as fehler:
        ergebnis = fehler
    assert ergebnis == (True, True, True, True, False), (
        f"Für {kleiner!r} und {groesser!r} ergeben <, <=, >, >= und das umgekehrte < {ergebnis!r}, erwartet war "
        "(True, True, True, True, False).\nTipp: order=True im Dekorator erzeugt die Vergleiche; verglichen wird "
        "Feld für Feld in der Reihenfolge der Klasse."
    )

# Gleiche Versionen sind <= und >=, aber nicht <
v = Version(5, 5, 5)
w = Version(5, 5, 5)
try:
    ergebnis = (v <= w, v >= w, v < w, v > w)
except TypeError as fehler:
    ergebnis = fehler
assert ergebnis == (True, True, False, False), (
    f"Für zwei gleiche Versionen 5.5.5 ergeben <=, >=, < und > {ergebnis!r}, erwartet war (True, True, False, False)."
    + ("\nTipp: order=True im Dekorator erzeugt die Vergleiche." if isinstance(ergebnis, TypeError) else "")
)

# Sortieren ohne key
versionen = [Version(2, 10, 1), Version(2, 9, 3), Version(10, 0), Version(2, 9)]
try:
    ergebnis = [str(version) for version in sorted(versionen)]
except TypeError as fehler:
    ergebnis = fehler
assert ergebnis == ["2.9.0", "2.9.3", "2.10.1", "10.0.0"], (
    f"sorted(...) ergibt {ergebnis!r}, erwartet war ['2.9.0', '2.9.3', '2.10.1', '10.0.0']."
    + ("\nTipp: order=True im Dekorator erzeugt die Vergleiche, die sorted braucht." if isinstance(ergebnis, TypeError) else "")
)

# Versionen sind unveränderlich
v = Version(2, 10, 1)
try:
    v.patch = 2
    fehler = None
except AttributeError as ausnahme:
    fehler = ausnahme
assert fehler is not None and v.patch == 1, (
    f"v.patch = 2 soll einen FrozenInstanceError auslösen und nichts ändern; Ausnahme: {fehler!r}, patch danach: "
    f"{v.patch!r}.\nTipp: frozen=True im Dekorator."
)

# Versionen lassen sich in Mengen und als Schlüssel verwenden
try:
    menge = {Version(2, 1), Version(2, 1, 0), Version(2, 2)}
    zaehler = {Version(1, 0): "alt"}
    ergebnis = (len(menge), zaehler.get(Version(1, 0, 0)))
except TypeError as ausnahme:
    ergebnis = ausnahme
assert ergebnis == (2, "alt"), (
    f"{{Version(2, 1), Version(2, 1, 0), Version(2, 2)}} und das Nachschlagen von Version(1, 0, 0) ergeben "
    f"{ergebnis!r}, erwartet war (2, 'alt').\nTipp: Mit frozen=True bekommt die Datenklasse ein __hash__."
)

def ausnahme_bei(argumente):
    """Legt Version(*argumente) an und beschreibt, welche Ausnahme dabei auftritt."""
    try:
        Version(*argumente)
        return "keine Ausnahme"
    except ValueError:
        return "ValueError"
    except TypeError as fehler:
        return f"TypeError ({fehler})"


# Negative Zahlen lösen einen ValueError aus
for argumente in [(1, -1), (-1, 0), (1, 0, -1), (-10**6, 0)]:
    ausgeloest = ausnahme_bei(argumente)
    assert ausgeloest == "ValueError", (
        f"Version{argumente} muss einen ValueError auslösen; aufgetreten ist: {ausgeloest}.\n"
        "Tipp: Prüfen Sie in __post_init__ jedes der drei Felder, nicht nur major."
    )

# Kommazahlen und Texte lösen einen ValueError aus
for argumente in [(1.5, 0), (1, "2"), (1, 2.0)]:
    ausgeloest = ausnahme_bei(argumente)
    assert ausgeloest == "ValueError", (
        f"Version{argumente} muss einen ValueError auslösen; aufgetreten ist: {ausgeloest}.\n"
        "Tipp: Prüfen Sie in __post_init__ jedes der drei Felder mit type(wert) is int und wert >= 0, "
        "den Typ zuerst; sonst vergleicht wert < 0 einen Text mit 0 (TypeError)."
    )

# True und False lösen einen ValueError aus
for argumente in [(True, 0), (1, 0, False)]:
    ausgeloest = ausnahme_bei(argumente)
    if ausgeloest == "keine Ausnahme":
        hinweis = "\nTipp: isinstance(True, int) ist True, weil bool eine Unterklasse von int ist; type(wert) is int nicht."
    else:
        hinweis = ""
    assert ausgeloest == "ValueError", (
        f"Version{argumente} muss einen ValueError auslösen; aufgetreten ist: {ausgeloest}.{hinweis}"
    )

# Die Ränder 0 und 10**6 sind gültig
try:
    ergebnis = str(Version(0, 0, 0)) + " " + str(Version(10**6, 10**6, 10**6))
except ValueError as ausnahme:
    ergebnis = ausnahme
assert ergebnis == "0.0.0 1000000.1000000.1000000", (
    f"Version(0, 0, 0) und Version(10**6, 10**6, 10**6) sollen gültig sein; ergeben {ergebnis!r}.\n"
    "Tipp: Ungültig sind nur negative Zahlen, 0 ist erlaubt."
)

# Schlüsselwort-Argumente
v = Version(major=4, patch=7, minor=2)
assert str(v) == "4.2.7", f"Version(major=4, patch=7, minor=2) ergibt {str(v)!r}, erwartet war '4.2.7'."

# veraltet aus dem Beispiel
server = {"web01": Version(2, 9, 3), "db01": Version(2, 10, 1), "mail": Version(1, 4, 0)}
ergebnis = veraltet(server, Version(2, 10))
assert ergebnis == ["mail", "web01"], (
    f"veraltet(server, Version(2, 10)) ergibt {ergebnis!r}, erwartet war ['mail', 'web01'] (alphabetisch)."
)

# Genau die Mindestversion ist nicht veraltet
ergebnis = veraltet(server, Version(2, 10, 1))
if ergebnis == ["db01", "mail", "web01"]:
    hinweis = "\ndb01 hat genau die Mindestversion und ist nicht veraltet. Tipp: Veraltet heißt echt kleiner, also <."
elif ergebnis == ["mail"]:
    hinweis = "\nTipp: Vergleichen Sie die Version-Objekte selbst (version < mindest), nicht ihre Texte."
else:
    hinweis = ""
assert ergebnis == ["mail", "web01"], (
    f"veraltet(server, Version(2, 10, 1)) ergibt {ergebnis!r}, erwartet war ['mail', 'web01'].{hinweis}"
)

# Kein Server und alle Server veraltet
for mindest, erwartet in [(Version(1, 4), []), (Version(3, 0), ["db01", "mail", "web01"])]:
    ergebnis = veraltet(server, mindest)
    assert ergebnis == erwartet, f"veraltet(server, {mindest!r}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# Ohne Server
assert veraltet({}, Version(1, 0)) == [], f"veraltet({{}}, Version(1, 0)) ergibt {veraltet({}, Version(1, 0))!r}, erwartet war []."

# 300 zufällige Rechenzentren, verglichen mit Tupeln
zufall = Zufall(4014)
for _ in range(300):
    server = {}
    tupel = {}
    for nummer in range(zufall.randint(0, 8)):
        zahlen = (zufall.randint(0, 3), zufall.choice([zufall.randint(0, 12), 9, 10]), zufall.randint(0, 3))
        name = zufall.choice(["web", "db", "mail", "app", "dns"]) + f"{nummer:02d}"
        server[name] = Version(*zahlen)
        tupel[name] = zahlen
    mindest = (zufall.randint(0, 3), zufall.randint(0, 12), zufall.randint(0, 3))
    erwartet = sorted(name for name, zahlen in tupel.items() if zahlen < mindest)
    ergebnis = veraltet(server, Version(*mindest))
    assert ergebnis == erwartet, (
        f"veraltet({server!r}, {Version(*mindest)!r}) ergibt {ergebnis!r}, erwartet war {erwartet}."
    )
    erwartet_sortiert = sorted(tupel.values())
    ergebnis_sortiert = [(v.major, v.minor, v.patch) for v in sorted(server.values())]
    assert ergebnis_sortiert == erwartet_sortiert, (
        f"sorted({list(server.values())!r}) ergibt die Reihenfolge {ergebnis_sortiert}, erwartet war {erwartet_sortiert}."
    )

# An der oberen Grenze: 100 000 Server
server = {f"srv{nummer:06d}": Version(nummer % 3, nummer % 17, nummer % 5) for nummer in range(100000)}
ergebnis = veraltet(server, Version(1, 0))
anzahl_erwartet = len([nummer for nummer in range(100000) if nummer % 3 == 0])
assert len(ergebnis) == anzahl_erwartet and ergebnis[:2] == ["srv000000", "srv000003"] and ergebnis[-1] == "srv099999", (
    f"Bei 100 000 Servern liefert veraltet(server, Version(1, 0)) {len(ergebnis)} Namen, die ersten {ergebnis[:2]}, "
    f"erwartet waren {anzahl_erwartet} Namen, beginnend mit ['srv000000', 'srv000003']."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "['mail', 'web01']\n1.4.0, 2.9.3, 2.10.1"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
