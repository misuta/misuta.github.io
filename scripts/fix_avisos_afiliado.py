"""Coloca el aviso de afiliado justo después de <!--more--> en todos los posts con enlaces de afiliado.
Uso: python3 scripts/fix_avisos_afiliado.py   (revisar con git diff; deshacer con git checkout -- _posts)"""
import re, glob, sys
SERV = [("Kraken", r"invite\.kraken\.com"), ("Coinbase", r"coinbase\.com/join"),
        ("Binance", r"binance\.com/referral"), ("Trezor", r"affil\.trezor\.io"),
        ("Keystone", r"keyst\.one")]
AFF = "|".join(p for _, p in SERV)
MORE = "<!--more-->"
NOTICE_RE = re.compile(r"\n*> \*\*Aviso de afiliado:\*\*[^\n]*(?:\n>[^\n]*)*\n*")

def lista(n):
    return n[0] if len(n) == 1 else ", ".join(n[:-1]) + " y " + n[-1]

def aviso(n):
    accion = "abres una cuenta o compras" if any(x in n for x in ("Kraken","Coinbase","Binance")) else "compras"
    return (f"> **Aviso de afiliado:** Este artículo contiene enlaces de afiliado a {lista(n)}. "
            f"Si {accion} a través de ellos, recibimos una pequeña comisión sin coste adicional para ti. "
            f"Esto nos ayuda a mantener el blog. Gracias por tu apoyo. 🙏")

cambiados, revisar, sin_final = [], [], []
for f in sorted(glob.glob("_posts/*.md")):
    t = open(f, encoding="utf-8").read()
    if not t.startswith("---"): continue
    _, fm, body = t.split("---", 2)
    if not re.search(AFF, body): continue
    n = [name for name, p in SERV if re.search(p, body)]
    if MORE not in body:
        revisar.append(f + "  (sin <!--more-->)"); continue
    intro, resto = body.split(MORE, 1)
    if re.search(AFF, intro):
        revisar.append(f + "  (enlace de afiliado antes de <!--more-->)"); continue
    # quitar avisos superiores existentes (en la intro o en el resto) y reinsertar justo tras <!--more-->
    intro2 = NOTICE_RE.sub("\n\n", intro).rstrip() + "\n\n"
    resto2 = NOTICE_RE.sub("\n\n", resto).lstrip("\n")
    nuevo_body = intro2 + MORE + "\n\n" + aviso(n) + "\n\n" + resto2
    nuevo = "---" + fm + "---" + nuevo_body
    if "*Aviso de afiliado:" not in resto2 and "afiliado" not in resto2[-1500:].lower():
        sin_final.append(f)
    if nuevo != t:
        open(f, "w", encoding="utf-8").write(nuevo); cambiados.append(f"{f}  [{lista(n)}]")
print("MODIFICADOS:", len(cambiados)); print("\n".join(cambiados))
print("\nREVISAR A MANO:", len(revisar)); print("\n".join(revisar))
print("\nSIN AVISO AL FINAL (revisar):", len(sin_final)); print("\n".join(sin_final))
