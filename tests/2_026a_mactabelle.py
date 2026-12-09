# Automatisch erzeugt aus lehrkraft/muster/2_026a_mactabelle.py - nicht von Hand ändern.
# vorlage-hash: 5f946c74596fb27d
# text-hash: e773bf6ad7bccf2d
# thema: datenstrukturen
# inhalt: Dictionaries pflegen: update, setdefault, pop

A, B, C, D = "3c:52:82:0a:11:f0", "00:1b:44:11:3a:b7", "f4:8e:38:2c:90:01", "aa:bb:cc:dd:ee:ff"


def beispiel():
    """Baut die Tabelle und die gelernten Einträge aus dem Beispiel neu."""
    return {A: 1, B: 5}, {C: 5, A: 2}


TIPP_KEYERROR = (
    "Tipp: tabelle.pop(mac, None) gibt bei einer fehlenden Adresse None zurück statt eines KeyError."
)

TIPP_SELBST = (
    "Tipp: Verändern Sie das übergebene Dictionary mit tabelle.update(…) bzw. tabelle.pop(…); "
    "tabelle = … in der Funktion legt nur ein neues Dictionary an, das der Aufrufer nicht sieht."
)

# lernen: neue MAC-Adressen kommen in die Tabelle
tabelle, gelernt = beispiel()
lernen(tabelle, gelernt)
assert C in tabelle and tabelle.get(C) == 5 and tabelle.get(B) == 5, (
    f"Nach lernen({beispiel()[0]}, {beispiel()[1]}) ist tabelle {tabelle!r}; erwartet waren darin {C!r}: 5 und {B!r}: 5.\n"
    + TIPP_SELBST
)

# lernen: bei einer schon bekannten MAC-Adresse gilt der neue Port
assert tabelle.get(A) == 2, (
    f"Nach lernen({beispiel()[0]}, {beispiel()[1]}) hat {A!r} den Port {tabelle.get(A)!r}, erwartet war 2, "
    "denn das Gerät wurde umgesteckt.\nTipp: update überschreibt vorhandene Schlüssel mit dem neuen Wert."
)

# lernen: das Beispiel vollständig
assert tabelle == {A: 2, B: 5, C: 5}, (
    f"Nach lernen({beispiel()[0]}, {beispiel()[1]}) ist tabelle {tabelle!r}, erwartet war {{{A!r}: 2, {B!r}: 5, {C!r}: 5}}."
)

# lernen lässt gelernt unverändert
tabelle, gelernt = beispiel()
lernen(tabelle, gelernt)
assert gelernt == beispiel()[1], (
    f"Nach lernen(…) ist gelernt {gelernt!r}, erwartet war unverändert {beispiel()[1]!r}.\n"
    "Tipp: Übernehmen Sie die Einträge mit tabelle.update(gelernt), nicht umgekehrt."
)

# lernen: andere Werte (nicht fest hinschreiben!)
tabelle = {"02:00:00:00:00:01": 7, "02:00:00:00:00:02": 7, "02:00:00:00:00:03": 48}
lernen(tabelle, {"02:00:00:00:00:03": 1, "02:00:00:00:00:04": 12})
erwartet = {"02:00:00:00:00:01": 7, "02:00:00:00:00:02": 7, "02:00:00:00:00:03": 1, "02:00:00:00:00:04": 12}
assert tabelle == erwartet, f"Nach lernen ist tabelle {tabelle!r}, erwartet war {erwartet!r}."

# lernen: nichts gelernt
tabelle = {A: 3}
lernen(tabelle, {})
assert tabelle == {A: 3}, f"Nach lernen({{{A!r}: 3}}, {{}}) ist tabelle {tabelle!r}, erwartet war unverändert."

# lernen: in eine leere Tabelle
tabelle = {}
lernen(tabelle, {A: 1, B: 2})
assert tabelle == {A: 1, B: 2}, f"Nach lernen({{}}, {{{A!r}: 1, {B!r}: 2}}) ist tabelle {tabelle!r}, erwartet war {{{A!r}: 1, {B!r}: 2}}."

# macs_pro_port aus dem Beispiel
tabelle = {A: 2, B: 5, C: 5}
ergebnis = macs_pro_port(tabelle)
assert ergebnis == {2: [A], 5: [B, C]}, (
    f"macs_pro_port({tabelle}) ergibt {ergebnis!r}, erwartet war {{2: [{A!r}], 5: [{B!r}, {C!r}]}}.\n"
    "Tipp: gruppen.setdefault(port, []).append(mac) legt die Liste beim ersten Mal an und hängt immer an; "
    "gruppen.get(port, []).append(mac) hängt an eine Liste an, die nicht im Dictionary steht."
)

# macs_pro_port lässt tabelle unverändert
assert tabelle == {A: 2, B: 5, C: 5}, f"Nach macs_pro_port ist tabelle {tabelle!r}, erwartet war unverändert {{{A!r}: 2, {B!r}: 5, {C!r}: 5}}."

# macs_pro_port: andere Werte, die Reihenfolge an einem Port folgt tabelle
tabelle = {"02:00:00:00:00:09": 3, "02:00:00:00:00:01": 1, "02:00:00:00:00:05": 3, "02:00:00:00:00:02": 3}
ergebnis = macs_pro_port(tabelle)
erwartet = {3: ["02:00:00:00:00:09", "02:00:00:00:00:05", "02:00:00:00:00:02"], 1: ["02:00:00:00:00:01"]}
if isinstance(ergebnis, dict) and {port: sorted(macs) for port, macs in ergebnis.items()} == {
    port: sorted(macs) for port, macs in erwartet.items()
}:
    tipp_reihenfolge = "\nTipp: Die Adressen eines Ports stehen in der Reihenfolge, in der sie in tabelle stehen, nicht sortiert."
else:
    tipp_reihenfolge = ""
assert ergebnis == erwartet, f"macs_pro_port({tabelle}) ergibt {ergebnis!r}, erwartet war {erwartet!r}.{tipp_reihenfolge}"

# macs_pro_port einer leeren Tabelle
ergebnis = macs_pro_port({})
assert ergebnis == {}, f"macs_pro_port({{}}) ergibt {ergebnis!r}, erwartet war {{}}."

# entferne_abgelaufene aus dem Beispiel: ein Eintrag entfernt
tabelle = {A: 2, B: 5, C: 5}
try:
    ergebnis = entferne_abgelaufene(tabelle, [B, D])
except KeyError as fehler:
    ergebnis = f"KeyError: {fehler}"
assert ergebnis == 1, (
    f"entferne_abgelaufene({{{A!r}: 2, {B!r}: 5, {C!r}: 5}}, [{B!r}, {D!r}]) ergibt {ergebnis!r}, erwartet war 1.\n"
    + TIPP_KEYERROR
    + " Zählen Sie nur, wenn etwas anderes als None zurückkommt."
)

# entferne_abgelaufene aus dem Beispiel: tabelle danach
assert tabelle == {A: 2, C: 5}, (
    f"Nach entferne_abgelaufene(…, [{B!r}, {D!r}]) ist tabelle {tabelle!r}, erwartet war {{{A!r}: 2, {C!r}: 5}}.\n"
    + TIPP_SELBST
)

# entferne_abgelaufene lässt abgelaufen unverändert
tabelle, abgelaufen = {A: 2, B: 5}, [B, D, A]
try:
    entferne_abgelaufene(tabelle, abgelaufen)
    abbruch = ""
except KeyError as fehler:
    abbruch = f"entferne_abgelaufene löst KeyError: {fehler} aus.\n{TIPP_KEYERROR}"
assert not abbruch and abgelaufen == [B, D, A], (
    abbruch or f"Nach entferne_abgelaufene ist abgelaufen {abgelaufen!r}, erwartet war unverändert {[B, D, A]!r}."
)

# entferne_abgelaufene: andere Werte, alle Adressen stehen in der Tabelle
tabelle = {A: 1, B: 1, C: 1, D: 2}
ergebnis = entferne_abgelaufene(tabelle, [D, A, C])
assert (ergebnis, tabelle) == (3, {B: 1}), (
    f"entferne_abgelaufene({ {A: 1, B: 1, C: 1, D: 2} }, {[D, A, C]}) ergibt {ergebnis!r} und tabelle {tabelle!r}, "
    f"erwartet waren 3 und {{{B!r}: 1}}."
)

# entferne_abgelaufene: eine Adresse steht doppelt in abgelaufen und zählt nur einmal
tabelle = {A: 1, B: 4}
try:
    ergebnis = entferne_abgelaufene(tabelle, [B, B])
except KeyError as fehler:
    ergebnis = f"KeyError: {fehler}"
assert ergebnis == 1 and tabelle == {A: 1}, (
    f"entferne_abgelaufene({{{A!r}: 1, {B!r}: 4}}, [{B!r}, {B!r}]) ergibt {ergebnis!r} und tabelle {tabelle!r}, "
    f"erwartet waren 1 und {{{A!r}: 1}}.\nTipp: Beim zweiten Mal steht die Adresse nicht mehr in tabelle; "
    "pop(mac, None) liefert dann None."
)

# entferne_abgelaufene: nichts abgelaufen
tabelle = {A: 1}
ergebnis = entferne_abgelaufene(tabelle, [])
assert (ergebnis, tabelle) == (0, {A: 1}), f"entferne_abgelaufene({{{A!r}: 1}}, []) ergibt {ergebnis!r} und tabelle {tabelle!r}, erwartet waren 0 und unverändert."

# entferne_abgelaufene: leere Tabelle
tabelle = {}
try:
    ergebnis = entferne_abgelaufene(tabelle, [A, B])
except KeyError as fehler:
    ergebnis = f"KeyError: {fehler}"
assert (ergebnis, tabelle) == (0, {}), f"entferne_abgelaufene({{}}, [{A!r}, {B!r}]) ergibt {ergebnis!r} und tabelle {tabelle!r}, erwartet waren 0 und {{}}."


def zufalls_mac(zufall):
    """Eine MAC-Adresse aus einem kleinen Vorrat, damit sich Adressen oft wiederholen."""
    return f"02:00:00:00:00:{zufall.randint(0, 20):02x}"


def zufalls_tabelle(zufall):
    """Eine kleine zufällige MAC-Tabelle."""
    return {zufalls_mac(zufall): zufall.randint(1, 48) for _ in range(zufall.randint(0, 12))}


def lernen_von_hand(tabelle, gelernt):
    """Vergleichslösung: neue Tabelle, erst alle alten Einträge, dann alle gelernten mit []."""
    ergebnis = {}
    for mac in tabelle:
        ergebnis[mac] = tabelle[mac]
    for mac in gelernt:
        ergebnis[mac] = gelernt[mac]
    return ergebnis


def pro_port_von_hand(tabelle):
    """Vergleichslösung: für jeden vorkommenden Port alle Adressen der Tabelle durchgehen."""
    ergebnis = {}
    for port in tabelle.values():
        ergebnis[port] = [mac for mac in tabelle if tabelle[mac] == port]
    return ergebnis


def entfernen_von_hand(tabelle, abgelaufen):
    """Vergleichslösung: neue Tabelle ohne die abgelaufenen Adressen und deren Anzahl."""
    weg = set(abgelaufen)
    rest = {mac: port for mac, port in tabelle.items() if mac not in weg}
    return len(tabelle) - len(rest), rest


# 300 zufällige Tabellen: lernen
zufall = Zufall(20261)
for _ in range(300):
    tabelle, gelernt = zufalls_tabelle(zufall), zufalls_tabelle(zufall)
    vorher = dict(tabelle)
    erwartet = lernen_von_hand(tabelle, gelernt)
    lernen(tabelle, gelernt)
    assert tabelle == erwartet, f"Nach lernen({vorher}, {gelernt}) ist tabelle {tabelle!r}, erwartet war {erwartet!r}."

# 300 zufällige Tabellen: macs_pro_port
zufall = Zufall(20262)
for _ in range(300):
    tabelle = {zufalls_mac(zufall): zufall.randint(1, 4) for _ in range(zufall.randint(0, 15))}
    ergebnis = macs_pro_port(tabelle)
    erwartet = pro_port_von_hand(tabelle)
    assert ergebnis == erwartet, f"macs_pro_port({tabelle}) ergibt {ergebnis!r}, erwartet war {erwartet!r}."

# 300 zufällige Tabellen: entferne_abgelaufene
zufall = Zufall(20263)
for _ in range(300):
    tabelle = zufalls_tabelle(zufall)
    abgelaufen = [zufalls_mac(zufall) for _ in range(zufall.randint(0, 10))]
    vorher = dict(tabelle)
    erwartet = entfernen_von_hand(tabelle, abgelaufen)
    try:
        ergebnis = entferne_abgelaufene(tabelle, abgelaufen), tabelle
    except KeyError as fehler:
        ergebnis = f"KeyError: {fehler}"
    assert ergebnis == erwartet, (
        f"entferne_abgelaufene({vorher}, {abgelaufen}) ergibt (Anzahl, tabelle) = {ergebnis!r}, erwartet war {erwartet!r}."
    )

def gekuerzt(wert):
    """repr(wert), bei langen Listen nach 100 Zeichen abgeschnitten."""
    text = repr(wert)
    return text if len(text) <= 100 else text[:100] + " …"


def erste_abweichung(ergebnis, erwartet):
    """Beschreibt den ersten Schlüssel, an dem zwei Dictionaries voneinander abweichen."""
    if not isinstance(ergebnis, dict):
        return f"Das Ergebnis ist kein Dictionary, sondern {gekuerzt(ergebnis)}."
    for schluessel, wert in erwartet.items():
        if schluessel not in ergebnis:
            return f"Erster Unterschied: {schluessel!r} fehlt, erwartet war der Wert {gekuerzt(wert)}."
        if ergebnis[schluessel] != wert:
            return f"Erster Unterschied bei {schluessel!r}: {gekuerzt(ergebnis[schluessel])} statt {gekuerzt(wert)}."
    for schluessel in ergebnis:
        if schluessel not in erwartet:
            return f"Erster Unterschied: {schluessel!r} sollte nicht vorkommen."
    return ""


GROSS = [f"02:00:00:{n >> 16:02x}:{(n >> 8) & 255:02x}:{n & 255:02x}" for n in range(150_000)]

# An der oberen Grenze: lernen mit je 100 000 Einträgen
tabelle = {mac: n % 48 + 1 for n, mac in enumerate(GROSS[:100_000])}
gelernt = {mac: 48 - n % 48 for n, mac in enumerate(GROSS[50_000:])}
erwartet = lernen_von_hand(tabelle, gelernt)
lernen(tabelle, gelernt)
assert tabelle == erwartet, (
    f"Nach lernen mit je 100 000 Einträgen hat tabelle {len(tabelle)} Einträge, erwartet waren 150000 mit den "
    f"neuen Ports.\n{erste_abweichung(tabelle, erwartet)}"
)

# An der oberen Grenze: macs_pro_port mit 100 000 Einträgen
tabelle = {mac: n % 48 + 1 for n, mac in enumerate(GROSS[:100_000])}
ergebnis = macs_pro_port(tabelle)
erwartet = {}
for mac, port in tabelle.items():
    if port not in erwartet:
        erwartet[port] = []
    erwartet[port].append(mac)
assert ergebnis == erwartet, (
    f"macs_pro_port mit 100 000 Einträgen liefert nicht die erwarteten 48 Ports mit je etwa 2083 Adressen.\n"
    f"{erste_abweichung(ergebnis, erwartet)}"
)

# An der oberen Grenze: entferne_abgelaufene mit 100 000 Einträgen und 100 000 Adressen
tabelle = {mac: n % 48 + 1 for n, mac in enumerate(GROSS[:100_000])}
abgelaufen = GROSS[50_000:150_000]
erwartet = entfernen_von_hand(tabelle, abgelaufen)
try:
    ergebnis = entferne_abgelaufene(tabelle, abgelaufen), tabelle
    abbruch = ""
except KeyError as fehler:
    ergebnis = None, tabelle
    abbruch = f"entferne_abgelaufene löst KeyError: {fehler} aus.\n{TIPP_KEYERROR}"
assert not abbruch and ergebnis[0] == erwartet[0] and ergebnis[1] == erwartet[1], abbruch or (
    f"entferne_abgelaufene mit 100 000 Einträgen und 100 000 Adressen ergibt {ergebnis[0]!r} und {len(tabelle)} "
    f"übrige Einträge, erwartet waren 50000 und 50000.\n{erste_abweichung(tabelle, erwartet[1])}"
)

# update wird benutzt
assert verwendet("update", in_funktion="lernen"), "Übernehmen Sie die Einträge in lernen mit tabelle.update(gelernt)."

# setdefault wird benutzt
assert verwendet("setdefault", in_funktion="macs_pro_port"), (
    "Sammeln Sie die Adressen in macs_pro_port mit gruppen.setdefault(port, []).append(mac)."
)

# pop wird benutzt
assert verwendet("pop", in_funktion="entferne_abgelaufene"), (
    "Entfernen Sie die Einträge in entferne_abgelaufene mit tabelle.pop(mac, None)."
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    f"{ {A: 2, B: 5, C: 5} }\n{ {2: [A], 5: [B, C]} }\n1\n{ {A: 2, C: 5} }"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
