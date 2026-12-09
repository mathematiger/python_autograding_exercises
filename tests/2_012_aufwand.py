# Automatisch erzeugt aus lehrkraft/muster/2_012_aufwand.py - nicht von Hand ändern.
# vorlage-hash: e4e78d9a7e4d055a
# text-hash: 922c71bd89fbc3da
# thema: funktionen
# inhalt: Schlüsselwort-Argumente

TIPP_RETURN = "\nTipp: Ihre Funktion gibt nichts zurück. Fehlt das return, oder steht dort print?"


def tipp_zum_team(story_points, personen, ergebnis):
    """Sucht zum falschen Ergebnis von aufwand_im_team den Tipp, der zum Fehlerbild passt; sonst ""."""
    if ergebnis is None:
        return TIPP_RETURN
    if ergebnis == aufwand(story_points, personen):
        return (
            "\nTipp: aufwand(story_points, personen) übergibt personen als stunden_pro_punkt. "
            "Geben Sie personen beim Aufruf von aufwand mit Namen an: aufwand(story_points, personen=personen)."
        )
    selbst_geteilt = aufwand(story_points) / personen
    if ergebnis in (selbst_geteilt, round(selbst_geteilt, 1)):
        return (
            "\nTipp: Teilen Sie nicht selbst durch personen; aufwand teilt vor dem Runden. "
            "Geben Sie personen an aufwand weiter: aufwand(story_points, personen=personen)."
        )
    return ""


# Das Beispiel aus der Aufgabe: zu dritt
ergebnis = aufwand_im_team(10, 3)
if ergebnis is None:
    hinweis = TIPP_RETURN
elif ergebnis == aufwand(10, 3):
    hinweis = (
        "\nTipp: aufwand(story_points, personen) übergibt personen als stunden_pro_punkt. "
        "Geben Sie personen beim Aufruf von aufwand mit Namen an: aufwand(story_points, personen=personen)."
    )
else:
    hinweis = ""
assert ergebnis == 3.0, f"aufwand_im_team(10, 3) ergibt {ergebnis!r}, erwartet war 3.0.{hinweis}"

# Weitere Teams (nicht fest hinschreiben!)
for story_points, personen, erwartet in [(8, 2, 3.6), (13, 4, 2.9), (10, 1, 9.0), (20, 5, 3.6), (3, 2, 1.3)]:
    ergebnis = aufwand_im_team(story_points, personen)
    assert ergebnis == erwartet, (
        f"aufwand_im_team({story_points}, {personen}) ergibt {ergebnis!r}, erwartet war {erwartet}."
        + tipp_zum_team(story_points, personen, ergebnis)
    )

# Das Beispiel aus der Aufgabe: ohne Puffer
ergebnis = aufwand_ohne_puffer(10)
if ergebnis is None:
    hinweis = TIPP_RETURN
elif ergebnis == aufwand(10, 0):
    hinweis = (
        "\nTipp: aufwand(story_points, 0) setzt stunden_pro_punkt auf 0, nicht puffer. "
        "Geben Sie puffer beim Aufruf von aufwand mit Namen an: aufwand(story_points, puffer=0)."
    )
else:
    hinweis = ""
assert ergebnis == 7.5, f"aufwand_ohne_puffer(10) ergibt {ergebnis!r}, erwartet war 7.5.{hinweis}"

# Weitere Einträge ohne Puffer
for story_points, erwartet in [(8, 6.0), (13, 9.8), (1, 0.8), (0, 0.0)]:
    ergebnis = aufwand_ohne_puffer(story_points)
    if ergebnis is None:
        hinweis = TIPP_RETURN
    else:
        hinweis = "\nTipp: Ohne Puffer heißt puffer=0. Die anderen Werte bleiben die Standardwerte."
    assert ergebnis == erwartet, (
        f"aufwand_ohne_puffer({story_points}) ergibt {ergebnis!r}, erwartet war {erwartet}.{hinweis}"
    )

# Die Ausgabe des Programms stimmt
erwartete_ausgabe = "Allein mit Puffer: 9.0 Tage\nZu dritt: 3.0 Tage\nOhne Puffer: 7.5 Tage"
assert vergleichbar(AUSGABE) == vergleichbar(erwartete_ausgabe), f"Erwartete Ausgabe:\n{erwartete_ausgabe}\nIhr Programm:\n{AUSGABE}"

# Viele zufällige Teams, verglichen mit einem Aufruf, der alle Werte ausschreibt
zufall = Zufall(2011)
for _ in range(500):
    story_points = zufall.randint(0, 40)
    personen = zufall.randint(1, 20)
    ergebnis = aufwand_im_team(story_points, personen)
    erwartet = aufwand(story_points, 6, 0.2, personen)
    assert ergebnis == erwartet, (
        f"aufwand_im_team({story_points}, {personen}) ergibt {ergebnis!r}, erwartet war {erwartet}."
        + tipp_zum_team(story_points, personen, ergebnis)
    )

# Viele zufällige Einträge ohne Puffer, verglichen mit einem Aufruf, der alle Werte ausschreibt
zufall = Zufall(2011)
for _ in range(500):
    story_points = zufall.randint(0, 40)
    ergebnis = aufwand_ohne_puffer(story_points)
    erwartet = aufwand(story_points, 6, 0, 1)
    assert ergebnis == erwartet, f"aufwand_ohne_puffer({story_points}) ergibt {ergebnis!r}, erwartet war {erwartet}."

# An den Grenzen: 0 und 40 Story Points, 1 und 20 Personen
for aufruf, ergebnis, erwartet in [
    ("aufwand_im_team(40, 20)", aufwand_im_team(40, 20), 1.8),
    ("aufwand_im_team(40, 1)", aufwand_im_team(40, 1), 36.0),
    ("aufwand_im_team(0, 20)", aufwand_im_team(0, 20), 0.0),
    ("aufwand_ohne_puffer(40)", aufwand_ohne_puffer(40), 30.0),
]:
    assert ergebnis == erwartet, f"{aufruf} ergibt {ergebnis!r}, erwartet war {erwartet}."

# Die Kollegin ändert ihre Standardwerte: 5 Stunden pro Story Point, 50 Prozent Puffer
aufwand_alt = aufwand


def aufwand(story_points, stunden_pro_punkt=5, puffer=0.5, personen=1):
    """Neue Fassung der Kollegin mit anderen Standardwerten."""
    stunden = story_points * stunden_pro_punkt * (1 + puffer)
    return round(stunden / (8 * personen), 1)


TIPP_ABGESCHRIEBEN = (
    "\nTipp: Schreiben Sie die Standardwerte nicht ab. Geben Sie beim Aufruf von aufwand nur den Wert an, "
    "der sich ändert, und zwar mit seinem Namen."
)

# aufwand_im_team benutzt die neuen Standardwerte von aufwand
for story_points, personen, erwartet in [(8, 2, 3.8), (13, 4, 3.0)]:
    ergebnis = aufwand_im_team(story_points, personen)
    if ergebnis == aufwand_alt(story_points, personen=personen):
        hinweis = TIPP_ABGESCHRIEBEN
    else:
        hinweis = tipp_zum_team(story_points, personen, ergebnis)
    assert ergebnis == erwartet, (
        f"Mit den neuen Standardwerten der Kollegin ergibt aufwand_im_team({story_points}, {personen}) "
        f"{ergebnis!r}, erwartet war {erwartet}.{hinweis}"
    )

# aufwand_ohne_puffer benutzt die neuen Standardwerte von aufwand
ergebnis = aufwand_ohne_puffer(10)
if ergebnis == aufwand_alt(10, puffer=0):
    hinweis = TIPP_ABGESCHRIEBEN
else:
    hinweis = ""
assert ergebnis == 6.2, (
    f"Mit den neuen Standardwerten der Kollegin ergibt aufwand_ohne_puffer(10) {ergebnis!r}, erwartet war 6.2."
    f"{hinweis}"
)

aufwand = aufwand_alt
