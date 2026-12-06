# Automatisch erzeugt aus lehrkraft/muster/1_002_begruessung.py - nicht von Hand ändern.
# vorlage-hash: ce2e18d286be9b8d
# text-hash: 8505c56da11bfceb
# thema: texte_zahlen
# inhalt: Eingabe und Ausgabe

EINGABEN = ["Anna"]

# Begrüßung bei Eingabe "Anna" (Leerzeichen und Satzzeichen zählen hier noch nicht)
assert vergleichbar(AUSGABE) == vergleichbar("Hallo Anna!"), f'Bei Eingabe "Anna" erwartet: "Hallo Anna!" – Ihr Programm: "{AUSGABE}"'

# Begrüßung bei Eingabe "Bo" (nicht fest "Anna" hinschreiben!)
ausgabe_bo = starte("Bo")
assert vergleichbar(ausgabe_bo) == vergleichbar("Hallo Bo!"), f'Bei Eingabe "Bo" erwartet: "Hallo Bo!" – Ihr Programm: "{ausgabe_bo}"'

# Genau "Hallo Anna!" – jedes Leerzeichen und das "!" an der richtigen Stelle
if AUSGABE.endswith(" !"):
    hinweis = '\nTipp: print("Hallo", name, "!") setzt vor das "!" ein Leerzeichen. Mit + hängen Sie Texte ohne Leerzeichen aneinander.'
else:
    hinweis = ""
assert AUSGABE == "Hallo Anna!", f'Bei Eingabe "Anna" erwartet: "Hallo Anna!" – Ihr Programm: "{AUSGABE}"{hinweis}'

# Ränder: ein Name aus einem einzigen Buchstaben und einer aus 30 Buchstaben
for name_test in ["X", "Schwarzenbergerhöfflingmüßiger"]:
    ausgabe = starte(name_test)
    assert ausgabe == f"Hallo {name_test}!", (
        f'Bei Eingabe "{name_test}" erwartet: "Hallo {name_test}!" – Ihr Programm: "{ausgabe}"'
    )

# 40 zufällige Namen
zufall = Zufall(1002)
buchstaben = "abcdefghijklmnopqrstuvwxyzäöüßABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÜ"
for _ in range(40):
    name_test = "".join(zufall.choices(buchstaben, k=zufall.randint(1, 30)))
    ausgabe = starte(name_test)
    if name_test in ausgabe:
        hinweis = "Tipp: Der Name steht schon drin; prüfen Sie die Leerzeichen und das \"!\"."
    else:
        hinweis = 'Tipp: Fügen Sie die Variable name zwischen "Hallo " und "!" ein.'
    assert ausgabe == f"Hallo {name_test}!", (
        f'Bei Eingabe "{name_test}" erwartet: "Hallo {name_test}!" – Ihr Programm: "{ausgabe}"\n{hinweis}'
    )
