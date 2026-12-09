# Automatisch erzeugt aus lehrkraft/muster/1_030a_hostliste.py - nicht von Hand ändern.
# vorlage-hash: e656ad522edbccd7
# text-hash: 1d9eef2b5a96e577
# thema: datenstrukturen
# inhalt: Listen verändern: pop, extend, insert

EINGABEN = ["srv-web01,srv-db01,sw-etage2,ap-foyer", "2", "nas-backup,drucker-3og", "fw-zentrale"]


def ausgabe_zu(ausgefallen, liste):
    """Baut die Ausgabe des Programms für einen gemeldeten Host und die fertige Liste."""
    zeilen = [f"Störung gemeldet: {ausgefallen}", f"Überwacht werden {len(liste)} Hosts:"]
    for host in liste:
        zeilen.append(f"- {host}")
    return "\n".join(zeilen)


def erwartete_ausgabe(namen, nummer, neu, dringend):
    """Baut die erwartete Ausgabe mit Slices und + statt mit pop, extend und insert."""
    stelle = nummer - 1
    rest = namen[:stelle] + namen[stelle + 1 :]
    return ausgabe_zu(namen[stelle], [dringend] + rest + neu)


TIPP_EXTEND = (
    "\nTipp: Eine Zeile zeigt eckige Klammern, also steht eine ganze Liste als ein Element in hosts. "
    "hosts.extend(neue) hängt die neuen Hosts einzeln an, hosts.append(neue) die ganze Liste."
)


def hinweis_zu(ausgabe, namen, nummer, neu, dringend):
    """Gibt einen Tipp zu häufigen Fehlern, sonst einen leeren Text."""
    if not ausgabe:
        return "\nTipp: Ihr Programm hat nichts ausgegeben, es ist vermutlich abgebrochen; siehe die Fehlermeldung darüber."
    if ausgabe.startswith("(Abbruch"):
        return ""
    zeilen = [vergleichbar(zeile) for zeile in ausgabe.split("\n")]
    vorher_eingefuegt = [dringend] + namen
    if nummer - 1 < len(vorher_eingefuegt) and vergleichbar(f"Störung gemeldet: {vorher_eingefuegt[nummer - 1]}") == zeilen[0]:
        return (
            "\nTipp: Es wurde der falsche Host herausgenommen. Nehmen Sie ihn mit pop heraus, bevor Sie "
            "etwas einfügen; nach insert(0, …) rutschen alle Hosts eine Stelle nach hinten."
        )
    if nummer < len(namen) and vergleichbar(f"Störung gemeldet: {namen[nummer]}") == zeilen[0]:
        return (
            f"\nTipp: Host Nummer {nummer} steht an der Stelle {nummer - 1}, weil die Liste ab 0 zählt: "
            "hosts.pop(nummer - 1)."
        )
    if "[" in ausgabe:
        return TIPP_EXTEND
    if len(zeilen) > 2 and zeilen[2] != vergleichbar(f"- {dringend}"):
        return "\nTipp: Der dringende Host gehört ganz nach vorn, an die Stelle 0: hosts.insert(0, dringend)."
    return ""


def meldung(namen, nummer, neu, dringend, ausgabe, hinweis=""):
    """Baut die Fehlermeldung mit Eingaben, erwarteter und tatsächlicher Ausgabe."""
    return (
        f"Bei den Eingaben Hosts {','.join(namen)}, Nummer {nummer}, Neue {','.join(neu)}, Dringend {dringend} "
        "erwartet:\n"
        f"{erwartete_ausgabe(namen, nummer, neu, dringend)}\n"
        f"Ihr Programm gibt aus:\n{ausgabe}{hinweis or hinweis_zu(ausgabe, namen, nummer, neu, dringend)}"
    )


def pruefe_lauf(namen, nummer, neu, dringend):
    """Startet das Programm mit diesen Eingaben; liefert die Ausgabe oder eine Beschreibung des Abbruchs und einen Tipp."""
    try:
        return starte(",".join(namen), str(nummer), ",".join(neu), dringend), ""
    except Exception as fehler:
        if "IndexError" in str(fehler):
            return f"(Abbruch: {fehler})", (
                "\nTipp: IndexError heißt, es gibt keinen Host an dieser Stelle. Host Nummer 1 steht an der "
                "Stelle 0, also nehmen Sie hosts.pop(nummer - 1)."
            )
        if "TypeError" in str(fehler) and "integer" in str(fehler):
            return f"(Abbruch: {fehler})", (
                "\nTipp: Bei insert steht zuerst die Stelle, dann der Wert: hosts.insert(0, dringend)."
            )
        if "NameError" in str(fehler):
            return f"(Abbruch: {fehler})", (
                "\nTipp: Speichern Sie den herausgenommenen Host in der Variablen ausgefallen: "
                "ausgefallen = hosts.pop(nummer - 1)."
            )
        raise


def zeile_fuer_zeile(ausgabe):
    """Zerlegt die Ausgabe in Zeilen, jede vergleichbar gemacht."""
    return [vergleichbar(zeile) for zeile in ausgabe.split("\n")]


BEISPIEL = ["srv-web01", "srv-db01", "sw-etage2", "ap-foyer"]
NEU_BEISPIEL = ["nas-backup", "drucker-3og"]
TIPP_BEISPIEL = hinweis_zu(AUSGABE, BEISPIEL, 2, NEU_BEISPIEL, "fw-zentrale")
ZEILEN_BEISPIEL = zeile_fuer_zeile(AUSGABE)

# Im Beispiel: srv-db01 (Nummer 2) ist als Störung gemeldet
assert ZEILEN_BEISPIEL[0] == vergleichbar("Störung gemeldet: srv-db01"), (
    f"Im Beispiel erwartet als erste Zeile: „Störung gemeldet: srv-db01“.\nIhr Programm gibt aus:\n{AUSGABE}"
    f"{TIPP_BEISPIEL or chr(10) + 'Tipp: ausgefallen = hosts.pop(nummer - 1) nimmt den Host heraus und merkt ihn sich.'}"
)

# Im Beispiel: srv-db01 steht nicht mehr in der Liste
assert len(ZEILEN_BEISPIEL) > 1 and vergleichbar("- srv-db01") not in ZEILEN_BEISPIEL, (
    f"Im Beispiel erwartet: „- srv-db01“ steht nicht mehr in der Liste.\nIhr Programm gibt aus:\n{AUSGABE}"
    f"{TIPP_BEISPIEL or chr(10) + 'Tipp: hosts[nummer - 1] liest den Host nur; pop nimmt ihn auch aus der Liste heraus.'}"
)

# Im Beispiel: die neuen Hosts stehen einzeln am Ende der Liste
assert ZEILEN_BEISPIEL[-2:] == [vergleichbar("- nas-backup"), vergleichbar("- drucker-3og")] and "[" not in AUSGABE, (
    "Im Beispiel erwartet: die letzten beiden Zeilen „- nas-backup“ und „- drucker-3og“.\n"
    f"Ihr Programm gibt aus:\n{AUSGABE}{TIPP_EXTEND if '[' in AUSGABE else chr(10) + 'Tipp: hosts.extend(neue) hängt die neuen Hosts hinten an.'}"
)

# Im Beispiel: fw-zentrale steht ganz vorn in der Liste
assert len(ZEILEN_BEISPIEL) > 2 and ZEILEN_BEISPIEL[2] == vergleichbar("- fw-zentrale"), (
    f"Im Beispiel erwartet: „- fw-zentrale“ als erster Host der Liste.\nIhr Programm gibt aus:\n{AUSGABE}\n"
    "Tipp: hosts.insert(0, dringend) fügt den Host an der Stelle 0 ein, also ganz vorn."
)

# Das Beispiel aus der Aufgabe
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe(BEISPIEL, 2, NEU_BEISPIEL, "fw-zentrale")), meldung(
    BEISPIEL, 2, NEU_BEISPIEL, "fw-zentrale", AUSGABE
)

# Andere Eingaben (nicht fest hinschreiben!)
namen, neu = ["router-01", "srv-mail", "srv-wiki", "ap-lager", "kamera-tor"], ["srv-git"]
ausgabe, hinweis = pruefe_lauf(namen, 4, neu, "vpn-gateway")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(namen, 4, neu, "vpn-gateway")), meldung(
    namen, 4, neu, "vpn-gateway", ausgabe, hinweis
)

# Der erste Host der Liste fällt aus
namen, neu = ["srv-a", "srv-b", "srv-c"], ["srv-d", "srv-e"]
ausgabe, hinweis = pruefe_lauf(namen, 1, neu, "srv-x")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(namen, 1, neu, "srv-x")), meldung(
    namen, 1, neu, "srv-x", ausgabe, hinweis
)

# Der letzte Host der Liste fällt aus
namen, neu = ["sw-keller", "sw-eg", "sw-og"], ["sw-dach"]
ausgabe, hinweis = pruefe_lauf(namen, 3, neu, "sw-kern")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(namen, 3, neu, "sw-kern")), meldung(
    namen, 3, neu, "sw-kern", ausgabe, hinweis
)

# Nur ein Host in der Liste, und genau der fällt aus
namen, neu = ["drucker-eg"], ["drucker-og", "scanner-eg"]
ausgabe, hinweis = pruefe_lauf(namen, 1, neu, "fw-dmz")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(namen, 1, neu, "fw-dmz")), meldung(
    namen, 1, neu, "fw-dmz", ausgabe, hinweis
)

# 40 zufällige Änderungen
VORRAT = [f"{art}-{zahl:02d}" for art in ["srv", "sw", "ap", "pc", "nas"] for zahl in range(1, 13)]
zufall = Zufall(1030)
for _ in range(40):
    auswahl = zufall.sample(VORRAT, zufall.randint(3, 25))
    anzahl_hosts = zufall.randint(1, min(20, len(auswahl) - 2))
    anzahl_neu = zufall.randint(1, min(10, len(auswahl) - anzahl_hosts - 1))
    namen = auswahl[:anzahl_hosts]
    neu = auswahl[anzahl_hosts : anzahl_hosts + anzahl_neu]
    dringend = auswahl[anzahl_hosts + anzahl_neu]
    nummer = zufall.randint(1, len(namen))
    ausgabe, hinweis = pruefe_lauf(namen, nummer, neu, dringend)
    assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(namen, nummer, neu, dringend)), meldung(
        namen, nummer, neu, dringend, ausgabe, hinweis
    )

# Obere Grenze: 20 Hosts, 10 neue, Host Nummer 20 fällt aus
namen = [f"host-{zahl}" for zahl in range(1, 21)]
neu = [f"neu-{zahl}" for zahl in range(1, 11)]
ausgabe, hinweis = pruefe_lauf(namen, 20, neu, "dringend-1")
assert vergleichbar(ausgabe) == vergleichbar(erwartete_ausgabe(namen, 20, neu, "dringend-1")), meldung(
    namen, 20, neu, "dringend-1", ausgabe, hinweis
)

# pop wird benutzt
assert verwendet("pop"), "Nehmen Sie den ausgefallenen Host mit ausgefallen = hosts.pop(nummer - 1) heraus."

# extend wird benutzt
assert verwendet("extend"), "Hängen Sie die neuen Hosts mit hosts.extend(neue) an."

# insert wird benutzt
assert verwendet("insert"), "Setzen Sie den dringenden Host mit hosts.insert(0, dringend) nach vorn."
