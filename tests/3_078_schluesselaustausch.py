# Automatisch erzeugt aus lehrkraft/muster/3_078_schluesselaustausch.py - nicht von Hand ändern.
# vorlage-hash: 32d7e4a2aabe3fb0
# text-hash: 66d35bfe9fb5da8f
# thema: algorithmen
# inhalt: Diffie-Hellman, pow mit Modul

import ast
import inspect

# Gruppe 14 aus RFC 3526: die 2048-Bit-Primzahl, mit der IPsec-VPNs den Schlüssel vereinbaren (Basis 2)
P_2048 = int(
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DD"
    "EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED"
    "EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F"
    "83655D23DCA3AD961C62F356208552BB9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B"
    "E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF6955817183995497CEA956AE515D2261898FA0510"
    "15728E5A8AACAA68FFFFFFFFFFFFFFFF",
    16,
)
KLEINE_PRIMZAHLEN = [3, 5, 7, 11, 13, 29, 101, 211, 1009, 7919]


def wert_von(funktion, *argumente):
    """Ruft funktion auf; ein Fehler wird als Text zurückgegeben."""
    try:
        return funktion(*argumente)
    except Exception as fehler:
        return f"{type(fehler).__name__}: {fehler}"


def pruefe(funktion, argumente, erwartet, hinweis=""):
    """Prüft funktion(*argumente) gegen erwartet; liefert (stimmt, Meldung)."""
    ergebnis = wert_von(funktion, *argumente)
    gezeigt = ", ".join(repr(argument) for argument in argumente)
    if ergebnis is None and erwartet is not None:
        hinweis = "\nTipp: Die Funktion gibt nichts zurück. Geben Sie das Ergebnis mit return zurück, nicht mit print."
    return ergebnis == erwartet, f"{funktion.__name__}({gezeigt}) ergibt {ergebnis!r}, erwartet war {erwartet!r}.{hinweis}"


def vergleich_potenz(basis, exponent, modul):
    """Vergleichslösung für kleine Exponenten: multipliziert exponent-mal und nimmt jedes Mal den Rest."""
    ergebnis = 1 % modul
    for _ in range(exponent):
        ergebnis = ergebnis * basis % modul
    return ergebnis


def vergleich_knacke(g, oeffentlich, p):
    """Vergleichslösung: rechnet für jeden Exponenten die Potenz mit pow neu aus."""
    for x in range(p - 1):
        if pow(g, x, p) == oeffentlich:
            return x
    return None


def baut_riesige_zahl():
    """Prüft, ob oeffentlicher_wert oder gemeinsamer_schluessel ** oder pow ohne Modul benutzt."""
    for funktion in (oeffentlicher_wert, gemeinsamer_schluessel):
        try:
            baum = ast.parse(inspect.getsource(funktion))
        except (OSError, TypeError, SyntaxError):
            continue
        for knoten in ast.walk(baum):
            ist_potenz = isinstance(knoten, (ast.BinOp, ast.AugAssign)) and isinstance(knoten.op, ast.Pow)
            exponent = knoten.right if isinstance(knoten, ast.BinOp) else getattr(knoten, "value", None)
            # Quadrieren mit ** 2 beim eigenen schnellen Potenzieren ist erlaubt, nur ein variabler Exponent nicht
            if ist_potenz and not isinstance(exponent, ast.Constant):
                return True
            ist_pow = isinstance(knoten, ast.Call) and isinstance(knoten.func, ast.Name) and knoten.func.id == "pow"
            if ist_pow and len(knoten.args) < 3:
                return True
    return False


RIESIG = baut_riesige_zahl()
SCHRITTE_POTENZ = None
SCHRITTE_KNACKE = None


def nur_schnelles_potenzieren():
    """Bricht den folgenden Test ab, wenn die Lösung für 2048 Bit ewig rechnen würde."""
    if RIESIG:
        raise RuntimeError(
            "Test übersprungen: Ihre Lösung rechnet mit ** oder pow ohne Modul und baut so erst die ganze Potenz. "
            "Mit 617-stelligen Exponenten wird sie nie fertig. Benutzen Sie pow(basis, exponent, modul)."
        )
    if SCHRITTE_POTENZ is None or SCHRITTE_POTENZ > 2000:
        raise RuntimeError(
            "Test übersprungen, weil der Laufzeittest von oeffentlicher_wert nicht bestanden ist: Mit "
            "617-stelligen Exponenten würde Ihre Lösung zu lange rechnen."
        )


def nur_schnelles_knacken():
    """Bricht den folgenden Test ab, wenn knacke für p bis 10**6 zu lange bräuchte."""
    if SCHRITTE_KNACKE is None or SCHRITTE_KNACKE > 20 * 211:
        raise RuntimeError(
            "Test übersprungen, weil der Laufzeittest von knacke nicht bestanden ist: Bei p bis 10**6 würde Ihre "
            "Lösung zu lange rechnen."
        )


# oeffentlicher_wert: das erste Beispiel aus der Aufgabe
stimmt, text = pruefe(oeffentlicher_wert, (2, 9, 29), 19, "\nTipp: 2 hoch 9 ist 512, und 512 % 29 ist 19.")
assert stimmt, text

# oeffentlicher_wert: das zweite Beispiel (nicht fest hinschreiben!)
stimmt, text = pruefe(oeffentlicher_wert, (2, 20, 29), 23)
assert stimmt, text

# oeffentlicher_wert: andere Zahlen
stimmt, text = pruefe(oeffentlicher_wert, (5, 1234, 999983), vergleich_potenz(5, 1234, 999983))
assert stimmt, text

# oeffentlicher_wert: geheim 1 ergibt g selbst
stimmt, text = pruefe(oeffentlicher_wert, (7, 1, 11), 7)
assert stimmt, text

# oeffentlicher_wert: g = p - 1 und geheim = p - 2, beides am Rand der Grenzen
stimmt, text = pruefe(oeffentlicher_wert, (28, 27, 29), 28)
assert stimmt, text

# gemeinsamer_schluessel: das Beispiel aus der Aufgabe
tipp = ""
if wert_von(gemeinsamer_schluessel, 23, 9, 29) == 19:
    tipp = "\nTipp: Nehmen Sie fremder_wert hoch geheim, nicht g hoch geheim."
stimmt, text = pruefe(gemeinsamer_schluessel, (23, 9, 29), 7, tipp)
assert stimmt, text

# gemeinsamer_schluessel: die Gegenseite kommt auf denselben Schlüssel
stimmt, text = pruefe(gemeinsamer_schluessel, (19, 20, 29), 7)
assert stimmt, text

# gemeinsamer_schluessel: andere Zahlen (nicht fest hinschreiben!)
stimmt, text = pruefe(gemeinsamer_schluessel, (100, 77, 211), vergleich_potenz(100, 77, 211))
assert stimmt, text

# gemeinsamer_schluessel: fremder_wert 1 ergibt 1
stimmt, text = pruefe(gemeinsamer_schluessel, (1, 150, 211), 1)
assert stimmt, text

# Ohne riesige Zwischenzahl: pow mit drei Argumenten statt **
assert not RIESIG and wert_von(oeffentlicher_wert, 2, 9, 29) == 19, (
    "oeffentlicher_wert oder gemeinsamer_schluessel rechnet mit ** oder pow ohne Modul. Das baut erst die ganze "
    "Potenz und wird bei 617-stelligen Zahlen nie fertig.\nTipp: pow(basis, exponent, modul)."
    if RIESIG
    else "Dieser Test zählt erst, wenn oeffentlicher_wert(2, 9, 29) richtig 19 ergibt."
)

zufall = Zufall(3078)

# Viele zufällige Schlüsselaustausche: beide Router kommen auf denselben Schlüssel (verglichen mit pow)
for _ in range(300):
    p = zufall.choice(KLEINE_PRIMZAHLEN)
    g = zufall.randint(2, p - 1)
    a = zufall.randint(1, p - 2)
    b = zufall.randint(1, p - 2)
    oeffentlich_a = wert_von(oeffentlicher_wert, g, a, p)
    oeffentlich_b = wert_von(oeffentlicher_wert, g, b, p)
    erwartet = (pow(g, a, p), pow(g, b, p))
    assert (oeffentlich_a, oeffentlich_b) == erwartet, (
        f"oeffentlicher_wert({g}, {a}, {p}) und oeffentlicher_wert({g}, {b}, {p}) ergeben "
        f"{oeffentlich_a!r} und {oeffentlich_b!r}, erwartet waren {erwartet[0]} und {erwartet[1]}."
    )
    schluessel_a = wert_von(gemeinsamer_schluessel, erwartet[1], a, p)
    schluessel_b = wert_von(gemeinsamer_schluessel, erwartet[0], b, p)
    erwarteter_schluessel = pow(g, a * b, p)
    assert schluessel_a == schluessel_b == erwarteter_schluessel, (
        f"Bei p = {p}, g = {g}, a = {a}, b = {b} kommt Router A auf {schluessel_a!r} und Router B auf "
        f"{schluessel_b!r}, erwartet war für beide {erwarteter_schluessel}."
    )

# Laufzeit: oeffentlicher_wert braucht O(log geheim) Schritte
erwartet = vergleich_potenz(5, 100_000, 999983)
ergebnis, SCHRITTE_POTENZ = zaehle_schritte(oeffentlicher_wert, 5, 100_000, 999983)
assert ergebnis == erwartet and SCHRITTE_POTENZ <= 2000, (
    f"oeffentlicher_wert(5, 100000, 999983) ergibt {ergebnis!r} mit {SCHRITTE_POTENZ} Schritten; erwartet war "
    f"{erwartet} mit höchstens 2000 Schritten (O(log geheim)). Wer 100000-mal multipliziert, braucht mindestens "
    "100000 Schritte.\nTipp: pow(g, geheim, p) oder das schnelle Potenzieren aus Aufgabe 3_072."
)

# Obere Grenze: öffentliche Werte mit der 2048-Bit-Primzahl
nur_schnelles_potenzieren()
a = zufall.randint(1, P_2048 - 2)
b = zufall.randint(1, P_2048 - 2)
oeffentlich_a = wert_von(oeffentlicher_wert, 2, a, P_2048)
oeffentlich_b = wert_von(oeffentlicher_wert, 2, b, P_2048)
assert oeffentlich_a == pow(2, a, P_2048) and oeffentlich_b == pow(2, b, P_2048), (
    "oeffentlicher_wert mit der 2048-Bit-Primzahl ergibt nicht g hoch geheim modulo p "
    f"(erste Stellen: {str(oeffentlich_a)[:20]}…, erwartet {str(pow(2, a, P_2048))[:20]}…)."
)

# Obere Grenze: gemeinsamer Schlüssel mit der 2048-Bit-Primzahl
nur_schnelles_potenzieren()
schluessel_a = wert_von(gemeinsamer_schluessel, pow(2, b, P_2048), a, P_2048)
schluessel_b = wert_von(gemeinsamer_schluessel, pow(2, a, P_2048), b, P_2048)
erwarteter_schluessel = pow(pow(2, a, P_2048), b, P_2048)
assert schluessel_a == schluessel_b == erwarteter_schluessel, (
    "Mit der 2048-Bit-Primzahl kommen die Router nicht auf denselben richtigen Schlüssel "
    f"(erste Stellen: {str(schluessel_a)[:20]}… und {str(schluessel_b)[:20]}…, "
    f"erwartet {str(erwarteter_schluessel)[:20]}…)."
)

# knacke: das Beispiel aus der Aufgabe
stimmt, text = pruefe(
    knacke, (2, 19, 29), 9,
    "\nTipp: Probieren Sie x = 0, 1, 2, … und multiplizieren Sie den Wert jedes Mal mit g (modulo p).",
)
assert stimmt, text

# knacke: andere Zahlen (nicht fest hinschreiben!)
stimmt, text = pruefe(knacke, (3, 100, 211), vergleich_knacke(3, 100, 211))
assert stimmt, text

# knacke: oeffentlich 1 ergibt 0, denn g hoch 0 ist 1
tipp = ""
if wert_von(knacke, 2, 1, 29) == 28:
    tipp = "\nTipp: Beginnen Sie bei x = 0 mit dem Wert 1 und vergleichen Sie, bevor Sie mit g multiplizieren."
stimmt, text = pruefe(knacke, (2, 1, 29), 0, tipp)
assert stimmt, text

# knacke: oeffentlich gleich g ergibt 1
stimmt, text = pruefe(knacke, (5, 5, 101), 1)
assert stimmt, text

# knacke: der größte mögliche Exponent p - 2
stimmt, text = pruefe(knacke, (2, pow(2, 27, 29), 29), 27)
assert stimmt, text

# knacke: viele zufällige öffentliche Werte, gefunden wird der kleinste Exponent
for _ in range(200):
    p = zufall.choice(KLEINE_PRIMZAHLEN[:-1])
    g = zufall.randint(1, p - 1)
    oeffentlich = pow(g, zufall.randint(0, p - 2), p)
    stimmt, text = pruefe(knacke, (g, oeffentlich, p), vergleich_knacke(g, oeffentlich, p))
    assert stimmt, text

# Laufzeit: knacke braucht O(p) Schritte
oeffentlich = pow(2, 209, 211)
ergebnis, SCHRITTE_KNACKE = zaehle_schritte(knacke, 2, oeffentlich, 211)
assert ergebnis == 209 and SCHRITTE_KNACKE <= 20 * 211, (
    f"knacke(2, {oeffentlich}, 211) ergibt {ergebnis!r} mit {SCHRITTE_KNACKE} Schritten; erwartet war 209 mit "
    "höchstens 4220 Schritten (O(p)). Wer für jeden Versuch die Potenz neu von vorn ausmultipliziert, braucht "
    "etwa 40000.\nTipp: Merken Sie sich den Wert des letzten Versuchs und multiplizieren Sie ihn nur einmal mit g."
)

# Obere Grenze: knacke bei p = 999983 und dem größten Exponenten
nur_schnelles_knacken()
stimmt, text = pruefe(knacke, (5, pow(5, 999981, 999983), 999983), 999981)
assert stimmt, text

# Die Ausgabe des Programms
assert AUSGABE == "19 23\n7 7\n9", f"Erwartete Ausgabe:\n19 23\n7 7\n9\nIhr Programm:\n{AUSGABE}"

# knacke: kein passender Exponent, dann None (nach p - 1 Versuchen aufhören)
stimmt, text = pruefe(
    knacke, (4, 2, 29), None,
    "\nTipp: Nach p - 1 Versuchen wiederholen sich die Werte; kommt bis dahin nichts heraus, geben Sie None zurück.",
) if wert_von(knacke, 2, 19, 29) == 9 else (False, "Dieser Test zählt erst, wenn knacke(2, 19, 29) richtig 9 ergibt.")
assert stimmt, text

# knacke: g = 1 erreicht nur die 1
stimmt, text = pruefe(knacke, (1, 5, 7), None) if wert_von(knacke, 2, 19, 29) == 9 else (
    False,
    "Dieser Test zählt erst, wenn knacke(2, 19, 29) richtig 9 ergibt.",
)
assert stimmt, text
