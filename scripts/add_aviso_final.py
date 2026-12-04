"""Añade el aviso de afiliado al final de los posts que no lo tienen (uso puntual, 4 dic 2026)."""
import re
SERV=[("Kraken",r"invite\.kraken\.com"),("Coinbase",r"coinbase\.com/join"),("Binance",r"binance\.com/referral"),("Trezor",r"affil\.trezor\.io"),("Keystone",r"keyst\.one")]
L=lambda n: n[0] if len(n)==1 else ", ".join(n[:-1])+" y "+n[-1]
files="""2026-04-13-Mejores-Wallets-de-Bitcoin-en-2026-Guia-para-Principiantes
2026-05-04-Que-es-Ethereum
2026-05-13-bitcoin-vs-xrp
2026-05-18-como-comprar-litecoin-en-kraken
2026-05-22-que-es-cardano
2026-05-25-bitcoin-vs-cardano
2026-05-29-que-es-polkadot
2026-07-24-como-comprar-atom-en-kraken""".split()
for s in files:
    f=f"_posts/{s}.md"
    try: t=open(f,encoding="utf-8").read()
    except FileNotFoundError: print("NO EXISTE",f); continue
    if re.search(r"(?m)^\*Aviso de afiliado:", t): print("ya tiene",f); continue
    n=[a for a,p in SERV if re.search(p,t)]
    t=t.rstrip()+f"\n\n---\n\n*Aviso de afiliado: este artículo contiene enlaces de afiliado a {L(n)}. Si usas estos enlaces, recibimos una pequeña comisión sin coste adicional para ti. Solo recomendamos servicios que consideramos de calidad.*\n"
    open(f,"w",encoding="utf-8").write(t); print("añadido",f,"[",L(n),"]")
