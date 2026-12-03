"""Aufgabe 3_078 – Schlüsselaustausch                            Stufe 3 ★★★☆☆

Zwei Standorte einer Firma verbinden ihre Netze über das Internet mit
einem VPN-Tunnel. Die beiden Router verschlüsseln alles, was durch den
Tunnel geht, und brauchen dafür denselben geheimen Schlüssel. Den dürfen
sie aber nicht einfach über das Internet schicken, denn dort kann jeder
mitlesen. Darum vereinbaren sie ihn mit dem Diffie-Hellman-Verfahren:

- Öffentlich bekannt sind eine Primzahl p und eine Basis g.
- Jeder Router wählt eine geheime Zahl (Router A die Zahl a, Router B
  die Zahl b) und schickt nur seinen öffentlichen Wert: Router A
  schickt g hoch a modulo p, Router B schickt g hoch b modulo p.
- Jeder Router nimmt den öffentlichen Wert des anderen hoch seine eigene
  geheime Zahl, modulo p. Beide erhalten dieselbe Zahl, denn
  (g hoch b) hoch a und (g hoch a) hoch b sind beide g hoch (a · b).
  Das ist der gemeinsame Schlüssel.

Wer mitliest, kennt p, g und die beiden öffentlichen Werte. Um den
Schlüssel auszurechnen, bräuchte er eine der geheimen Zahlen, also zu
einem öffentlichen Wert den Exponenten. Dafür ist kein schnelles
Verfahren bekannt; der einfachste Weg ist, die Exponenten 0, 1, 2, … der
Reihe nach auszuprobieren. Schreiben Sie drei Funktionen:

- `oeffentlicher_wert(g, geheim, p)` gibt g hoch geheim modulo p zurück.
- `gemeinsamer_schluessel(fremder_wert, geheim, p)` gibt den
  öffentlichen Wert des anderen Routers hoch geheim modulo p zurück.
- `knacke(g, oeffentlich, p)` spielt den Lauscher: Sie gibt den
  kleinsten Exponenten x ≥ 0 zurück, für den g hoch x modulo p gleich
  oeffentlich ist, oder None, wenn es keinen gibt.

    oeffentlicher_wert(2, 9, 29)          →  19
    oeffentlicher_wert(2, 20, 29)         →  23
    gemeinsamer_schluessel(23, 9, 29)     →  7
    gemeinsamer_schluessel(19, 20, 29)    →  7
    knacke(2, 19, 29)                     →  9
    knacke(4, 2, 29)                      →  None

Grenzen: Bei oeffentlicher_wert und gemeinsamer_schluessel ist p eine
Primzahl mit bis zu 2048 Bit (617 Stellen, so groß wie in echten VPNs),
2 ≤ g < p, 1 ≤ fremder_wert < p und 1 ≤ geheim ≤ p - 2; beide sollen
O(log geheim) Schritte brauchen. Bei knacke ist p eine Primzahl mit
3 ≤ p ≤ 10**6, 1 ≤ g < p und 1 ≤ oeffentlich < p; knacke soll O(p)
Schritte brauchen, also nicht für jeden Versuch wieder von vorn
multiplizieren.

Hintergrund: Python kann das schnelle Potenzieren aus Aufgabe 3_072
schon: pow(basis, exponent, modul) rechnet basis hoch exponent modulo
modul und nimmt dabei nach jedem Schritt den Rest. Mit
(basis ** exponent) % modul baut Python dagegen erst die ganze Potenz;
bei einem Exponenten mit 617 Stellen hätte sie mehr Stellen, als das
Universum Atome hat. Für den Lauscher ist es umgekehrt: Er probiert
x = 0, 1, 2, … und multipliziert den Wert dafür jedes Mal einmal mit g
(und nimmt % p), bis der öffentliche Wert herauskommt. Bei p bis 10**6
ist das schnell erledigt, bei 617 Stellen bräuchten alle Rechner der
Welt länger, als das Universum alt ist. Es gibt klügere Verfahren als
Ausprobieren, aber auch sie bräuchten bei 2048 Bit Millionen Jahre.
Diese Lücke zwischen „leicht hin“ und „schwer zurück“ macht das
Verfahren sicher gegen Mitleser. Nach p - 1
Versuchen kann man aufhören: g hoch (p - 1) modulo p ist bei einer
Primzahl p immer 1, danach wiederholen sich die Werte nur.
"""


def oeffentlicher_wert(g, geheim, p):
    """Gibt den öffentlichen Wert g hoch geheim modulo p zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def gemeinsamer_schluessel(fremder_wert, geheim, p):
    """Gibt den gemeinsamen Schlüssel fremder_wert hoch geheim modulo p zurück."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


def knacke(g, oeffentlich, p):
    """Gibt den kleinsten Exponenten x ≥ 0 mit g hoch x modulo p gleich oeffentlich zurück, sonst None."""
    pass  # ← Ersetzen Sie diese Zeile durch Ihren Code


router_a = oeffentlicher_wert(2, 9, 29)
router_b = oeffentlicher_wert(2, 20, 29)
print(router_a, router_b)
print(gemeinsamer_schluessel(router_b, 9, 29), gemeinsamer_schluessel(router_a, 20, 29))
print(knacke(2, router_a, 29))
