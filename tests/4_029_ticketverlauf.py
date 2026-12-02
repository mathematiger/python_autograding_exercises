# Automatisch erzeugt aus lehrkraft/muster/4_029_ticketverlauf.py - nicht von Hand ändern.
# vorlage-hash: 46314a65f987f563
# text-hash: 536d5c40c8b2970b
# thema: funktionen
# inhalt: functools.reduce

EREIGNISSE = ["eskalieren", "zurueckstufen", "loesen", "wiedereroeffnen"]


def vergleich_stufe(ereignisse, start):
    """Vergleichslösung mit einer for-Schleife."""
    stufe = start
    for ereignis in ereignisse:
        stufe = wende_an(stufe, ereignis)
    return stufe


def vergleich_summen(zaehlungen):
    """Vergleichslösung mit zwei for-Schleifen."""
    summen = {}
    for zaehlung in zaehlungen:
        for kategorie in zaehlung:
            summen[kategorie] = summen.get(kategorie, 0) + zaehlung[kategorie]
    return summen


def kopie(zaehlungen):
    """Kopiert eine Liste von Dictionaries, um später Veränderungen zu erkennen."""
    return [dict(zaehlung) for zaehlung in zaehlungen]


def aufruf(funktion, *argumente, **schluesselwoerter):
    """Ruft funktion auf; liefert (Ergebnis, None) oder (None, Beschreibung der Ausnahme)."""
    try:
        return funktion(*argumente, **schluesselwoerter), None
    except Exception as fehler:
        return None, f"{type(fehler).__name__}: {fehler}"


def zeige(wert, fehler):
    """Beschreibt ein Ergebnis für eine Meldung: die Ausnahme, falls es eine gab, sonst den Wert."""
    if fehler:
        return fehler
    return repr(wert)


# Das Beispiel: zweimal eskalieren, einmal zurückstufen
ergebnis, fehler = aufruf(endstufe, ["eskalieren", "eskalieren", "zurueckstufen"])
assert ergebnis == 2, (
    f'endstufe(["eskalieren", "eskalieren", "zurueckstufen"]) ergibt {zeige(ergebnis, fehler)}, erwartet war 2.\n'
    "Tipp: reduce(wende_an, ereignisse, start) wendet die Ereignisse der Reihe nach an."
)

# Ein anderer Verlauf mit eigenem Start (nicht fest hinschreiben!)
ergebnis, fehler = aufruf(endstufe, ["loesen", "wiedereroeffnen"], start=3)
assert ergebnis == 1, (
    f'endstufe(["loesen", "wiedereroeffnen"], start=3) ergibt {zeige(ergebnis, fehler)}, erwartet war 1.'
)

# start wird benutzt
ergebnis, fehler = aufruf(endstufe, ["zurueckstufen"], start=3)
assert ergebnis == 2, (
    f'endstufe(["zurueckstufen"], start=3) ergibt {zeige(ergebnis, fehler)}, erwartet war 2.\n'
    "Tipp: start ist der Anfangswert, das dritte Argument von reduce."
)

# Ohne Ereignisse kommt start zurück
laeufe = [aufruf(endstufe, []), aufruf(endstufe, [], start=0), aufruf(endstufe, [], 3)]
assert [ergebnis for ergebnis, _ in laeufe] == [1, 0, 3], (
    f"endstufe([]), endstufe([], start=0) und endstufe([], 3) ergeben {[zeige(*lauf) for lauf in laeufe]}, "
    "erwartet war [1, 0, 3]."
    + ("\nTipp: Ohne Anfangswert bricht reduce bei einer leeren Liste mit einem TypeError ab."
       if any(fehler and fehler.startswith("TypeError") for _, fehler in laeufe) else "")
)

# Ein gelöstes Ticket bleibt gelöst, bis es wiedereröffnet wird
ergebnis, fehler = aufruf(endstufe, ["loesen", "eskalieren", "zurueckstufen"], start=2)
assert ergebnis == 0, (
    f'endstufe(["loesen", "eskalieren", "zurueckstufen"], start=2) ergibt {zeige(ergebnis, fehler)}, erwartet war 0.'
)

# Das Beispiel: zwei Standorte
zaehlungen = [{"Drucker": 4, "Netz": 2}, {"Netz": 5, "Konto": 1}]
ergebnis, fehler = aufruf(zusammenfuehren, zaehlungen)
assert ergebnis == {"Drucker": 4, "Netz": 7, "Konto": 1}, (
    "zusammenfuehren([{'Drucker': 4, 'Netz': 2}, {'Netz': 5, 'Konto': 1}]) ergibt "
    f"{zeige(ergebnis, fehler)}, erwartet war {{'Drucker': 4, 'Netz': 7, 'Konto': 1}}."
)

# Die Kategorien stehen in der Reihenfolge ihres ersten Vorkommens
ergebnis, fehler = aufruf(zusammenfuehren, [{"Netz": 1}, {"Konto": 2, "Netz": 3}, {"Drucker": 1}])
reihenfolge = list(ergebnis) if isinstance(ergebnis, dict) else ergebnis
assert reihenfolge == ["Netz", "Konto", "Drucker"], (
    "zusammenfuehren([{'Netz': 1}, {'Konto': 2, 'Netz': 3}, {'Drucker': 1}]) hat die Schlüssel "
    f"{zeige(reihenfolge, fehler)}, erwartet war ['Netz', 'Konto', 'Drucker']."
)

# Drei Standorte (nicht fest hinschreiben!)
zaehlungen = [{"VPN": 3}, {"VPN": 1, "Mail": 2}, {"Mail": 10, "VPN": 6}]
ergebnis, fehler = aufruf(zusammenfuehren, zaehlungen)
assert ergebnis == {"VPN": 10, "Mail": 12}, (
    f"zusammenfuehren({zaehlungen}) ergibt {zeige(ergebnis, fehler)}, erwartet war {{'VPN': 10, 'Mail': 12}}."
)

# Die übergebenen Dictionaries bleiben unverändert
zaehlungen = [{"Drucker": 4, "Netz": 2}, {"Netz": 5, "Konto": 1}]
vorher = kopie(zaehlungen)
ergebnis, fehler = aufruf(zusammenfuehren, zaehlungen)
assert isinstance(ergebnis, dict) and zaehlungen == vorher and all(ergebnis is not zaehlung for zaehlung in zaehlungen), (
    f"Nach zusammenfuehren({vorher}) sind die Zählungen {zaehlungen}, das Ergebnis ist {zeige(ergebnis, fehler)}; "
    "die Zählungen dürfen sich nicht ändern, und das Ergebnis muss ein neues Dictionary sein.\n"
    "Tipp: Geben Sie reduce ein leeres Dictionary als Anfangswert und kopieren Sie in der Verrechnungsfunktion "
    "mit dict(bisher), bevor Sie addieren."
)

# Eine einzige Zählung: Ergebnis gleich, aber ein neues Dictionary
einzeln = {"Netz": 3}
ergebnis, fehler = aufruf(zusammenfuehren, [einzeln])
assert ergebnis == {"Netz": 3} and ergebnis is not einzeln, (
    f"zusammenfuehren([{{'Netz': 3}}]) ergibt {zeige(ergebnis, fehler)}; erwartet war ein neues Dictionary "
    "{'Netz': 3}, nicht das übergebene selbst."
)

# Leere Liste und leere Zählungen
laeufe = [aufruf(zusammenfuehren, []), aufruf(zusammenfuehren, [{}, {}]), aufruf(zusammenfuehren, [{"Netz": 0}])]
assert [ergebnis for ergebnis, _ in laeufe] == [{}, {}, {"Netz": 0}], (
    "zusammenfuehren([]), zusammenfuehren([{}, {}]) und zusammenfuehren([{'Netz': 0}]) ergeben "
    f"{[zeige(*lauf) for lauf in laeufe]}, erwartet war [{{}}, {{}}, {{'Netz': 0}}]."
    + ("\nTipp: Ohne Anfangswert bricht reduce bei einer leeren Liste mit einem TypeError ab."
       if laeufe[0][1] and laeufe[0][1].startswith("TypeError") else "")
)

# endstufe benutzt reduce
assert verwendet("reduce", in_funktion="endstufe"), "Benutzen Sie functools.reduce in endstufe."

# zusammenfuehren benutzt reduce
assert verwendet("reduce", in_funktion="zusammenfuehren"), (
    "Benutzen Sie functools.reduce in zusammenfuehren, mit einer Verrechnungsfunktion und {} als Anfangswert."
)

# Viele zufällige Verläufe
zufall = Zufall(4029)
for _ in range(300):
    start = zufall.randint(0, 3)
    ereignisse = [zufall.choice(EREIGNISSE) for _ in range(zufall.randint(0, 12))]
    ergebnis, fehler = aufruf(endstufe, ereignisse, start)
    erwartet = vergleich_stufe(ereignisse, start)
    assert ergebnis == erwartet, f"endstufe({ereignisse}, {start}) ergibt {zeige(ergebnis, fehler)}, erwartet war {erwartet}."

# Viele zufällige Monatszählungen
kategorien = ["Drucker", "Netz", "Konto", "Mail", "VPN", "Telefon"]
for _ in range(300):
    zaehlungen = [
        {kategorie: zufall.randint(0, 20) for kategorie in zufall.sample(kategorien, zufall.randint(0, 4))}
        for _ in range(zufall.randint(0, 5))
    ]
    vorher = kopie(zaehlungen)
    ergebnis, fehler = aufruf(zusammenfuehren, zaehlungen)
    erwartet = vergleich_summen(vorher)
    assert ergebnis == erwartet and list(ergebnis) == list(erwartet) and zaehlungen == vorher, (
        f"zusammenfuehren({vorher}) ergibt {zeige(ergebnis, fehler)}, erwartet war {erwartet}; "
        f"die Zählungen danach: {zaehlungen}."
    )

# Obere Grenze: 100 000 Ereignisse
ereignisse = [EREIGNISSE[(nummer * 7) % 9 % 4] for nummer in range(100_000)]
ergebnis, fehler = aufruf(endstufe, ereignisse, 2)
assert ergebnis == vergleich_stufe(ereignisse, 2), (
    f"endstufe mit 100 000 Ereignissen ergibt {zeige(ergebnis, fehler)}, erwartet war {vergleich_stufe(ereignisse, 2)}."
)
# Obere Grenze: 2000 Zählungen mit je 20 Kategorien
grosse = [{f"K{(nummer + spalte) % 50}": 10**6 for spalte in range(20)} for nummer in range(2000)]
ergebnis, fehler = aufruf(zusammenfuehren, grosse)
assert ergebnis == vergleich_summen(grosse), (
    f"zusammenfuehren mit 2000 Zählungen zu je 20 Kategorien ergibt {fehler or 'eine falsche Summe'}."
)
