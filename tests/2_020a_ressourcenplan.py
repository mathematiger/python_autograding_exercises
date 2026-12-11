# Automatisch erzeugt aus lehrkraft/muster/2_020a_ressourcenplan.py - nicht von Hand ändern.
# vorlage-hash: ad8cea573c07d0d4
# text-hash: 2221176058a04680
# thema: datenstrukturen
# inhalt: Listen von Listen anlegen und kopieren

def neuer_plan(zeilen, spalten):
    """Baut im Test einen Plan aus Nullen, unabhängig von leerer_plan."""
    return [[0 for _ in range(spalten)] for _ in range(zeilen)]


def zeilen_geteilt(plan):
    """Gibt das erste Paar (i, j) von Zeilennummern zurück, deren Zeilen dasselbe Objekt sind, sonst None."""
    for i in range(len(plan)):
        for j in range(i + 1, len(plan)):
            if plan[i] is plan[j]:
                return (i, j)
    return None


TIPP_STERN = (
    "Tipp: [[0] * tage] * personen wiederholt den Verweis auf dieselbe Zeile. Hängen Sie in einer Schleife "
    "für jede Person ein neues [0] * tage an."
)

TIPP_KOPIE = (
    "Tipp: plan[:] kopiert nur die äußere Liste, die Zeilen bleiben dieselben. Kopieren Sie jede Zeile "
    "einzeln mit zeile[:] und hängen Sie die Kopie an eine neue Liste an."
)

# leerer_plan aus dem Beispiel
ergebnis = leerer_plan(3, 4)
assert ergebnis == [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], (
    f"leerer_plan(3, 4) ergibt {ergebnis!r}, erwartet war [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]].\n"
    "Tipp: [0] * 4 ist eine Zeile aus vier Nullen; der Plan braucht drei solche Zeilen."
)

# leerer_plan mit anderen Größen (nicht fest hinschreiben!)
for personen, tage in [(1, 1), (2, 5), (4, 2)]:
    ergebnis = leerer_plan(personen, tage)
    erwartet = neuer_plan(personen, tage)
    assert ergebnis == erwartet, f"leerer_plan({personen}, {tage}) ergibt {ergebnis!r}, erwartet war {erwartet!r}."

# leerer_plan: jede Zeile ist eine eigene Liste
plan = leerer_plan(3, 4)
paar = zeilen_geteilt(plan)
assert paar is None, (
    f"Bei leerer_plan(3, 4) sind Zeile {paar[0] if paar else 0} und Zeile {paar[1] if paar else 0} "
    "dieselbe Liste (plan[i] is plan[j] ist True), erwartet waren eigene Zeilen.\n" + TIPP_STERN
)

# leerer_plan: eine Buchung bei Person 0 ändert nur Zeile 0
plan = leerer_plan(3, 4)
plan[0][1] = 6
assert plan == [[0, 6, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], (
    f"Nach plan = leerer_plan(3, 4) und plan[0][1] = 6 ist plan {plan!r}, "
    "erwartet war [[0, 6, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]].\n" + TIPP_STERN
)

# leerer_plan: zwei Aufrufe liefern zwei getrennte Pläne
erster = leerer_plan(2, 2)
zweiter = leerer_plan(2, 2)
zweiter[1][0] = 5
assert erster == [[0, 0], [0, 0]], (
    f"Nach erster = leerer_plan(2, 2), zweiter = leerer_plan(2, 2) und zweiter[1][0] = 5 ist erster {erster!r}, "
    "erwartet war [[0, 0], [0, 0]].\nTipp: Legen Sie den Plan in der Funktion bei jedem Aufruf neu an."
)

# leerer_plan an der oberen Grenze: 200 Personen, 60 Tage, alle Zeilen eigene Listen
plan = leerer_plan(200, 60)
form_stimmt = len(plan) == 200 and all(zeile == [0] * 60 for zeile in plan)
assert form_stimmt and zeilen_geteilt(plan) is None, (
    "leerer_plan(200, 60) soll 200 eigene Zeilen aus je 60 Nullen liefern; "
    f"bekommen: {len(plan)} Zeilen, {len({id(zeile) for zeile in plan})} davon verschieden"
    f"{'' if form_stimmt else ', nicht alle aus 60 Nullen'}."
)

# buchen: eine einzelne Buchung
plan = neuer_plan(3, 4)
buchen(plan, [(2, 1, 4)])
assert plan == [[0, 0, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]], (
    f"Nach buchen(plan, [(2, 1, 4)]) mit einem leeren Plan aus 3 Zeilen zu 4 Tagen ist plan {plan!r}, "
    "erwartet war [[0, 0, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]].\n"
    "Tipp: Die erste Zahl ist die Person (Zeile), die zweite der Tag (Spalte): plan[person][tag]."
)

# buchen: Buchungen derselben Stelle addieren sich
plan = neuer_plan(3, 4)
buchen(plan, [(0, 1, 6), (0, 1, 2)])
assert plan[0][1] == 8, (
    f"Nach buchen(plan, [(0, 1, 6), (0, 1, 2)]) steht an plan[0][1] {plan[0][1]!r}, erwartet war 8.\n"
    "Tipp: Die Stunden kommen zu dem hinzu, was schon dasteht: plan[person][tag] += stunden."
)

# buchen: das Beispiel vollständig
plan = neuer_plan(3, 4)
buchen(plan, [(0, 1, 6), (2, 1, 4), (0, 1, 2)])
assert plan == [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]], (
    f"Nach buchen(plan, [(0, 1, 6), (2, 1, 4), (0, 1, 2)]) ist plan {plan!r}, "
    "erwartet war [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]]."
)

# buchen: gebuchte Stunden kommen zu vorhandenen hinzu
plan = [[3, 0], [0, 7]]
buchen(plan, [(1, 1, 1), (0, 1, 24), (1, 0, 5)])
assert plan == [[3, 24], [5, 8]], (
    f"Nach plan = [[3, 0], [0, 7]] und buchen(plan, [(1, 1, 1), (0, 1, 24), (1, 0, 5)]) ist plan {plan!r}, "
    "erwartet war [[3, 24], [5, 8]]."
)

# buchen ohne Buchungen lässt den Plan, wie er ist
plan = [[1, 2], [3, 4]]
buchen(plan, [])
assert plan == [[1, 2], [3, 4]], f"Nach buchen(plan, []) ist plan {plan!r}, erwartet war unverändert [[1, 2], [3, 4]]."

# buchen: der Plan hat nur eine Person und einen Tag
plan = [[0]]
buchen(plan, [(0, 0, 8), (0, 0, 8)])
assert plan == [[16]], f"Nach plan = [[0]] und buchen(plan, [(0, 0, 8), (0, 0, 8)]) ist plan {plan!r}, erwartet war [[16]]."

# buchen verändert den übergebenen Plan selbst
plan = neuer_plan(2, 3)
zeile_vorher = plan[1]
buchen(plan, [(1, 2, 5)])
assert plan[1] is zeile_vorher and zeile_vorher == [0, 0, 5], (
    f"Nach buchen(plan, [(1, 2, 5)]) ist plan {plan!r}; erwartet war, dass die Buchung in der Zeile plan[1] "
    "des übergebenen Plans steht.\nTipp: Schreiben Sie mit plan[person][tag] += stunden direkt in plan, statt "
    "einen neuen Plan anzulegen."
)

# kopie: der Inhalt ist derselbe
plan = [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]]
ergebnis = kopie(plan)
assert ergebnis == [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]], (
    f"kopie([[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]]) ergibt {ergebnis!r}, erwartet war derselbe Inhalt."
)

# kopie mit anderen Werten
for plan in [[[5]], [[1, 2, 3], [4, 5, 6]], [[0, 0], [9, 0], [0, 1]]]:
    ergebnis = kopie(plan)
    assert ergebnis == plan, f"kopie({plan!r}) ergibt {ergebnis!r}, erwartet war derselbe Inhalt."

# kopie: die äußere Liste ist neu
plan = [[1, 2], [3, 4]]
ergebnis = kopie(plan)
assert ergebnis is not plan, (
    "kopie(plan) gibt plan selbst zurück, erwartet war eine neue Liste.\n"
    "Tipp: return plan gibt nur einen zweiten Namen für dieselbe Liste zurück."
)

# kopie: keine Zeile der Kopie ist eine Zeile des Originals
plan = [[1, 2], [3, 4], [5, 6]]
ergebnis = kopie(plan)
geteilt = [i for i in range(len(plan)) if ergebnis is not None and i < len(ergebnis) and ergebnis[i] is plan[i]]
assert ergebnis is not None and not geteilt, (
    f"In kopie(plan) sind die Zeilen {geteilt} dieselben Listen wie im Original (ergebnis[i] is plan[i]).\n"
    + TIPP_KOPIE
)

# kopie: eine Buchung in der Kopie ändert das Original nicht
plan = [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]]
probe = kopie(plan)
probe[1][3] += 8
assert plan == [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]], (
    f"Nach probe = kopie(plan) und probe[1][3] += 8 ist plan {plan!r}, "
    "erwartet war unverändert [[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]].\n" + TIPP_KOPIE
)

# kopie: eine Änderung im Original ändert die Kopie nicht
plan = [[1, 2], [3, 4]]
probe = kopie(plan)
plan[0][0] = 99
assert probe == [[1, 2], [3, 4]], (
    f"Nach probe = kopie(plan) und plan[0][0] = 99 ist probe {probe!r}, erwartet war unverändert [[1, 2], [3, 4]].\n"
    + TIPP_KOPIE
)

# kopie lässt das Original unverändert
plan = [[1, 2], [3, 4]]
kopie(plan)
assert plan == [[1, 2], [3, 4]], f"Nach kopie(plan) ist plan {plan!r}, erwartet war unverändert [[1, 2], [3, 4]]."


def gebucht_von_hand(personen, tage, buchungen):
    """Vergleichslösung: zählt die Stunden je (person, tag) in einem Dictionary und baut daraus den Plan."""
    stunden_je_stelle = {}
    for person, tag, stunden in buchungen:
        stunden_je_stelle[(person, tag)] = stunden_je_stelle.get((person, tag), 0) + stunden
    return [[stunden_je_stelle.get((p, t), 0) for t in range(tage)] for p in range(personen)]


def zufallsbuchungen(zufall, personen, tage, anzahl):
    """Erzeugt anzahl zufällige Buchungen innerhalb der Grenzen."""
    return [(zufall.randrange(personen), zufall.randrange(tage), zufall.randint(1, 24)) for _ in range(anzahl)]


zufall = Zufall(2020)
ZUFAELLIGE = []
for _ in range(300):
    personen, tage = zufall.randint(1, 6), zufall.randint(1, 8)
    ZUFAELLIGE.append((personen, tage, zufallsbuchungen(zufall, personen, tage, zufall.randint(0, 12))))

# 300 zufällige Pläne: leerer_plan und danach buchen ergeben die nachgerechneten Stunden
fehlerfall = None
for personen, tage, buchungen in ZUFAELLIGE:
    plan = leerer_plan(personen, tage)
    buchen(plan, buchungen)
    erwartet = gebucht_von_hand(personen, tage, buchungen)
    if plan != erwartet:
        fehlerfall = (personen, tage, buchungen, plan, erwartet)
        break
assert fehlerfall is None, (
    f"plan = leerer_plan({fehlerfall[0]}, {fehlerfall[1]}), dann buchen(plan, {fehlerfall[2]}): "
    f"plan ist {fehlerfall[3]!r}, erwartet war {fehlerfall[4]!r}."
)

# Dieselben 300 Pläne: Buchungen in einer Kopie lassen das Original unverändert
fehlerfall = None
for personen, tage, buchungen in ZUFAELLIGE:
    original = gebucht_von_hand(personen, tage, buchungen)
    plan = gebucht_von_hand(personen, tage, buchungen)
    probe = kopie(plan)
    weitere = zufallsbuchungen(zufall, personen, tage, 3)
    buchen(probe, weitere)
    if plan != original or probe != gebucht_von_hand(personen, tage, buchungen + weitere):
        fehlerfall = (plan, weitere, original, probe)
        break
assert fehlerfall is None, (
    f"Nach probe = kopie(plan) und buchen(probe, {fehlerfall[1]}) ist plan {fehlerfall[0]!r} "
    f"(erwartet {fehlerfall[2]!r}) und probe {fehlerfall[3]!r}."
)

# An der oberen Grenze: 200 Personen, 60 Tage, 10 000 Buchungen
zufall = Zufall(20201)
buchungen = zufallsbuchungen(zufall, 200, 60, 10_000)
plan = leerer_plan(200, 60)
buchen(plan, buchungen)
erwartet = gebucht_von_hand(200, 60, buchungen)
abweichend = [p for p in range(200) if p >= len(plan) or plan[p] != erwartet[p]]
assert not abweichend, (
    f"Bei 200 Personen, 60 Tagen und 10 000 Buchungen weichen {len(abweichend)} Zeilen ab, zuerst Zeile {abweichend[0]}."
)

# An der oberen Grenze: die Kopie eines großen Plans ist vollständig getrennt
plan = gebucht_von_hand(200, 60, buchungen)
probe = kopie(plan)
for p in range(200):
    probe[p][0] += 1
unveraendert = plan == erwartet
assert unveraendert and probe[199][0] == erwartet[199][0] + 1, (
    "Bei einem Plan mit 200 Zeilen ändert eine Buchung in jeder Zeile der Kopie "
    f"{'die Kopie nicht richtig' if unveraendert else 'auch das Original'}.\n" + TIPP_KOPIE
)

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = (
    "[[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]\n[[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]]\n"
    "[[0, 8, 0, 0], [0, 0, 0, 8], [0, 4, 0, 0]]\n[[0, 8, 0, 0], [0, 0, 0, 0], [0, 4, 0, 0]]"
)
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"
