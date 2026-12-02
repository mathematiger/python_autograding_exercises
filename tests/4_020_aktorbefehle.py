# Automatisch erzeugt aus lehrkraft/muster/4_020_aktorbefehle.py - nicht von Hand ändern.
# vorlage-hash: 994284f3ca024920
# text-hash: 3394e40b5d9b523b
# thema: funktionen
# inhalt: Schlüsselwort-only-Parameter

import inspect


def arten(funktion):
    """Gibt zu jedem Parameter Namen, Art und Standardwert zurück."""
    namen = {
        inspect.Parameter.POSITIONAL_OR_KEYWORD: "normal",
        inspect.Parameter.KEYWORD_ONLY: "nur mit Namen",
    }
    ergebnis = []
    for parameter in inspect.signature(funktion).parameters.values():
        standard = "ohne" if parameter.default is inspect.Parameter.empty else parameter.default
        ergebnis.append((parameter.name, namen.get(parameter.kind, str(parameter.kind)), standard))
    return ergebnis


def ausnahme_bei(aufruf):
    """Führt aufruf() aus und gibt die Ausnahme zurück, oder None, wenn keine kam."""
    try:
        aufruf()
    except Exception as fehler:
        return fehler
    return None


def nachricht(topic, payload, qos=0, retain=False):
    """Baut die erwartete Nachricht."""
    return {"topic": topic, "payload": payload, "qos": qos, "retain": retain}


def tipp_befehl(ergebnis, erwartet):
    """Gibt einen Tipp zurück, wenn die Nachricht nur in der Payload oder in qos/retain abweicht, sonst ""."""
    if not isinstance(ergebnis, dict) or ergebnis == erwartet:
        return ""
    if ergebnis.get("payload") != erwartet["payload"] and str(ergebnis.get("payload")) == erwartet["payload"]:
        return f'\nTipp: Die Payload ist ein Text: str({ergebnis.get("payload")!r}) ist {erwartet["payload"]!r}.'
    if (ergebnis.get("qos"), ergebnis.get("retain")) != (erwartet["qos"], erwartet["retain"]):
        return "\nTipp: Übernehmen Sie qos und retain aus den Parametern, nicht die Standardwerte."
    return ""


def tipp_dimme(ergebnis, erwartet):
    """Gibt einen Tipp zurück, wenn dimme die richtigen Werte, aber falsches qos oder retain liefert, sonst ""."""
    if not isinstance(ergebnis, list) or len(ergebnis) != len(erwartet):
        return ""
    for ist, soll in zip(ergebnis, erwartet):
        if not isinstance(ist, dict) or str(ist.get("payload")) != soll["payload"]:
            return ""
        if (ist.get("qos"), ist.get("retain")) != (soll["qos"], soll["retain"]):
            return "\nTipp: Reichen Sie qos und retain mit Namen an befehl weiter: befehl(topic, wert, qos=qos, retain=retain)."
    return ""


def tipp_rampe(start, ziel, schritte, ergebnis):
    """Gibt einen Tipp zurück, wenn ergebnis zu einem typischen Fehler in der Formel passt, sonst ""."""
    zaehler = range(1, schritte + 1)
    if ergebnis == [start + (ziel - start) * i // schritte for i in range(schritte)]:
        return "\nTipp: i läuft von 1 bis schritte: ohne start, aber mit ziel."
    if [type(wert) for wert in ergebnis] != [int] * schritte and ergebnis == [start + (ziel - start) * i / schritte for i in zaehler]:
        return "\nTipp: Mit / entstehen Kommazahlen; // teilt ganzzahlig und rundet ab."
    if ergebnis == [start + int((ziel - start) * i / schritte) for i in zaehler]:
        return "\nTipp: // rundet auch bei negativen Zahlen ab: -10 // 3 ist -4; int(...) schneidet nur die Nachkommastellen ab."
    if ergebnis == [start + round((ziel - start) * i / schritte) for i in zaehler]:
        return "\nTipp: Die Werte werden abgerundet, nicht gerundet; benutzen Sie //."
    if ergebnis == [start + (ziel - start) // schritte * i for i in zaehler]:
        return "\nTipp: Erst multiplizieren, dann teilen: start + (ziel - start) * i // schritte."
    return ""


# Die Parameterlisten sind unverändert
ergebnis = [arten(befehl), arten(rampe), arten(dimme)]
erwartet = [
    [("topic", "normal", "ohne"), ("wert", "normal", "ohne"), ("qos", "nur mit Namen", 0), ("retain", "nur mit Namen", False)],
    [("start", "normal", "ohne"), ("ziel", "normal", "ohne"), ("schritte", "nur mit Namen", "ohne")],
    [
        ("topic", "normal", "ohne"), ("start", "normal", "ohne"), ("ziel", "normal", "ohne"),
        ("schritte", "nur mit Namen", "ohne"), ("qos", "nur mit Namen", 0), ("retain", "nur mit Namen", False),
    ],
]
assert ergebnis == erwartet, (
    f"Die Parameter sind {ergebnis}, erwartet war {erwartet}.\nTipp: Ändern Sie die vorgegebenen Funktionsköpfe nicht."
)

# befehl aus dem Beispiel, mit Standardwerten
ergebnis = befehl("etage2/raum204/jalousie", 75)
erwartet = nachricht("etage2/raum204/jalousie", "75")
assert ergebnis == erwartet, (
    f'befehl("etage2/raum204/jalousie", 75) ergibt {ergebnis!r}, erwartet war {erwartet!r}.'
    + tipp_befehl(ergebnis, erwartet)
)

# befehl mit Namen in beliebiger Reihenfolge
ergebnis = befehl("etage2/raum204/licht", 40, retain=True, qos=1)
erwartet = nachricht("etage2/raum204/licht", "40", 1, True)
assert ergebnis == erwartet, (
    f'befehl("etage2/raum204/licht", 40, retain=True, qos=1) ergibt {ergebnis!r}, erwartet war {erwartet!r}.'
    + tipp_befehl(ergebnis, erwartet)
)

# Andere Werte, auch Texte und die Ränder (nicht fest hinschreiben!)
for argumente, optionen, erwartet in [
    (("a/b", "an"), {"qos": 2}, nachricht("a/b", "an", 2)),
    (("lüfter", 0), {"retain": True}, nachricht("lüfter", "0", 0, True)),
    (("x", 100), {"qos": 0, "retain": False}, nachricht("x", "100")),
]:
    ergebnis = befehl(*argumente, **optionen)
    assert ergebnis == erwartet, (
        f"befehl{argumente} mit {optionen} ergibt {ergebnis!r}, erwartet war {erwartet!r}." + tipp_befehl(ergebnis, erwartet)
    )

# Falsches qos: ValueError
for falsch in [3, -1, 10]:
    fehler = ausnahme_bei(lambda: befehl("a/b", 1, qos=falsch))
    assert isinstance(fehler, ValueError), (
        f"befehl('a/b', 1, qos={falsch}) muss einen ValueError auslösen; bekommen: {fehler!r}.\n"
        "Tipp: Prüfen Sie mit qos not in (0, 1, 2)."
    )

# Falsches qos: ValueError mit dem Wert
for falsch in [3, -1, 10]:
    fehler = ausnahme_bei(lambda: befehl("a/b", 1, qos=falsch))
    if isinstance(fehler, ValueError):
        tipp = '\nTipp: Schreiben Sie den Wert in die Meldung, etwa f"qos muss 0, 1 oder 2 sein, nicht {qos}".'
    else:
        tipp = ""
    assert isinstance(fehler, ValueError) and str(falsch) in str(fehler), (
        f"befehl('a/b', 1, qos={falsch}) muss einen ValueError auslösen, dessen Meldung {falsch} enthält; "
        f"bekommen: {fehler!r}.{tipp}"
    )

# qos und retain nach Position: TypeError
fehler = ausnahme_bei(lambda: befehl("etage2/raum204/licht", 40, 1))
assert isinstance(fehler, TypeError), (
    f'befehl("etage2/raum204/licht", 40, 1) muss einen TypeError auslösen, weil qos nur mit Namen übergeben werden darf; '
    f"bekommen: {fehler!r}.\nTipp: Der einzelne Stern in der Parameterliste muss stehen bleiben."
)

# rampe aus dem Beispiel: hoch
ergebnis = rampe(0, 100, schritte=4)
assert ergebnis == [25, 50, 75, 100], (
    f"rampe(0, 100, schritte=4) ergibt {ergebnis!r}, erwartet war [25, 50, 75, 100]." + tipp_rampe(0, 100, 4, ergebnis)
)

# rampe aus dem Beispiel: runter
ergebnis = rampe(80, 20, schritte=4)
assert ergebnis == [65, 50, 35, 20], (
    f"rampe(80, 20, schritte=4) ergibt {ergebnis!r}, erwartet war [65, 50, 35, 20]." + tipp_rampe(80, 20, 4, ergebnis)
)

# rampe aus dem Beispiel: mit Abrunden
ergebnis = rampe(0, 10, schritte=3)
assert ergebnis == [3, 6, 10], (
    f"rampe(0, 10, schritte=3) ergibt {ergebnis!r}, erwartet war [3, 6, 10]." + tipp_rampe(0, 10, 3, ergebnis)
)

# Abrunden auch beim Herunterdimmen und Ränder
for start, ziel, schritte, erwartet in [
    (10, 0, 3, [6, 3, 0]),
    (50, 50, 3, [50, 50, 50]),
    (0, 100, 1, [100]),
    (100, 0, 1, [0]),
    (0, 1, 2, [0, 1]),
]:
    ergebnis = rampe(start, ziel, schritte=schritte)
    assert ergebnis == erwartet, (
        f"rampe({start}, {ziel}, schritte={schritte}) ergibt {ergebnis!r}, erwartet war {erwartet}."
        + tipp_rampe(start, ziel, schritte, ergebnis)
    )

# schritte nur mit Namen und ohne Standardwert
fehler_position = ausnahme_bei(lambda: rampe(0, 100, 4))
fehler_ohne = ausnahme_bei(lambda: rampe(0, 100))
assert isinstance(fehler_position, TypeError) and isinstance(fehler_ohne, TypeError), (
    f"rampe(0, 100, 4) und rampe(0, 100) müssen einen TypeError auslösen; bekommen: {fehler_position!r} und {fehler_ohne!r}."
)

# dimme aus dem Beispiel
ergebnis = dimme("flur/licht", 0, 100, schritte=2, qos=1)
erwartet = [nachricht("flur/licht", "50", 1), nachricht("flur/licht", "100", 1)]
assert ergebnis == erwartet, (
    f'dimme("flur/licht", 0, 100, schritte=2, qos=1) ergibt {ergebnis!r}, erwartet war {erwartet!r}.'
    + tipp_dimme(ergebnis, erwartet)
)

# dimme mit Standardwerten
ergebnis = dimme("b", 0, 0, schritte=1)
assert ergebnis == [nachricht("b", "0")], (
    f'dimme("b", 0, 0, schritte=1) ergibt {ergebnis!r}, erwartet war {[nachricht("b", "0")]!r}.'
)

# dimme mit retain
ergebnis = dimme("a", 30, 0, schritte=3, retain=True)
erwartet = [nachricht("a", "20", 0, True), nachricht("a", "10", 0, True), nachricht("a", "0", 0, True)]
assert ergebnis == erwartet, (
    f'dimme("a", 30, 0, schritte=3, retain=True) ergibt {ergebnis!r}, erwartet war {erwartet!r}.'
    + tipp_dimme(ergebnis, erwartet)
)

# dimme mit falschem qos: ValueError mit dem Wert
fehler = ausnahme_bei(lambda: dimme("a", 0, 10, schritte=2, qos=5))
if isinstance(fehler, ValueError):
    tipp = "Schreiben Sie in befehl den Wert in die Meldung, etwa f\"qos muss 0, 1 oder 2 sein, nicht {qos}\"."
else:
    tipp = "Reichen Sie qos mit Namen an befehl weiter: befehl(topic, wert, qos=qos, retain=retain)."
assert isinstance(fehler, ValueError) and "5" in str(fehler), (
    f"dimme('a', 0, 10, schritte=2, qos=5) muss wie befehl einen ValueError mit 5 in der Meldung auslösen; bekommen: {fehler!r}.\n"
    f"Tipp: {tipp}"
)

# dimme benutzt rampe und befehl
assert verwendet("rampe", in_funktion="dimme") and verwendet("befehl", in_funktion="dimme"), (
    "dimme soll die Werte mit rampe(…) berechnen und die Nachrichten mit befehl(…) bauen, statt beides noch einmal zu programmieren."
)


# Vergleichslösung: Werte über Brüche und Abrunden mit math.floor
def rampe_von_hand(start, ziel, schritte):
    """Rechnet jeden Zwischenwert mit fractions.Fraction exakt aus und rundet dann ab."""
    import fractions
    import math

    return [math.floor(start + fractions.Fraction((ziel - start) * i, schritte)) for i in range(1, schritte + 1)]


# 300 zufällige Rampen und Befehle
zufall = Zufall(4020)
fehler_bei = {}  # Name der Funktion → Meldung zum ersten falschen Ergebnis
for _ in range(300):
    start = zufall.randint(0, 100)
    ziel = zufall.randint(0, 100)
    schritte = zufall.choice([1, 2, 3, 7, zufall.randint(1, 120)])
    qos = zufall.randint(0, 2)
    retain = zufall.choice([True, False])
    erwartet = rampe_von_hand(start, ziel, schritte)
    try:
        ergebnis = rampe(start, ziel, schritte=schritte)
    except Exception as fehler:
        ergebnis = repr(fehler)
    if ergebnis != erwartet and "rampe" not in fehler_bei:
        fehler_bei["rampe"] = f"rampe({start}, {ziel}, schritte={schritte}) ergibt {ergebnis!r}, erwartet war {erwartet!r}."
    try:
        ergebnis = dimme("raum/licht", start, ziel, schritte=schritte, qos=qos, retain=retain)
    except Exception as fehler:
        ergebnis = [repr(fehler)]  # als Liste, damit die Meldung unten ergebnis[:3] zeigen kann
    erwartet = [nachricht("raum/licht", str(wert), qos, retain) for wert in erwartet]
    if ergebnis != erwartet and "dimme" not in fehler_bei:
        fehler_bei["dimme"] = (
            f"dimme('raum/licht', {start}, {ziel}, schritte={schritte}, qos={qos}, retain={retain}) ergibt "
            f"{ergebnis[:3]!r} …, erwartet war {erwartet[:3]!r} …"
        )

# 300 zufällige Rampen: rampe
assert "rampe" not in fehler_bei, fehler_bei.get("rampe")

# 300 zufällige Rampen und Befehle: dimme
assert "dimme" not in fehler_bei, fehler_bei.get("dimme")

# An der oberen Grenze: 10 000 Schritte
ergebnis = dimme("halle/licht", 100, 0, schritte=10000, qos=2, retain=True)
erwartet = [nachricht("halle/licht", str(wert), 2, True) for wert in rampe_von_hand(100, 0, 10000)]
assert ergebnis == erwartet, (
    f"dimme('halle/licht', 100, 0, schritte=10000, qos=2, retain=True) liefert {len(ergebnis)} Befehle, "
    f"die ersten {ergebnis[:2]!r}; erwartet waren 10000, die ersten {erwartet[:2]!r}."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "{'topic': 'etage2/raum204/jalousie', 'payload': '75', 'qos': 0, 'retain': False}\n"
    "[25, 50, 75, 100] [65, 50, 35, 20] [3, 6, 10]\n2"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
