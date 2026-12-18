---
layout: post
title: "¿Qué es el address poisoning y cómo protegerte?"
date: 2026-12-14 06:00:00 +0100
categories: Educación
tags: [address-poisoning, envenenamiento-de-direcciones, seguridad, estafas, usdt, usdc, ethereum, tron, wallets]
author: Yukio Mizuta
image: /assets/images/que-es-address-poisoning.webp
description: "Address poisoning: cómo cuelan una dirección falsa en tu historial, casos reales de hasta 50 M$, 6 formas de protegerte y qué hacer si ya enviaste fondos."
---

Copias una dirección de tu historial, compruebas que empieza y termina igual que la de siempre y envías. Minutos después descubres que el dinero ha ido a parar a un estafador. Nadie te ha robado la frase semilla ni has instalado nada raro: has caído en el **address poisoning**, o envenenamiento de direcciones, una de las estafas más baratas y rentables del mundo cripto. Afecta sobre todo a quien mueve stablecoins como [USDT](/2026/06/29/que-es-tether-usdt/) o USDC, así que si seguiste nuestra guía para [comprar USDC en Kraken](/2026/07/17/como-comprar-usdc-en-kraken/) y retirarlo a tu wallet, este post te interesa. Te contamos cómo funciona y cómo protegerte, estés en España, Europa o Latinoamérica.

<!--more-->

> **Aviso de afiliado:** Este artículo contiene enlaces de afiliado a Trezor y Keystone. Si compras a través de ellos, recibimos una pequeña comisión sin coste adicional para ti. Esto nos ayuda a mantener el blog. Gracias por tu apoyo. 🙏

## Qué es el address poisoning

El address poisoning no es un hackeo: no rompe ninguna criptografía ni explota ningún fallo de un contrato. Se aprovecha de un hábito. Nadie escribe a mano una dirección de 42 caracteres como `0x…`; la copiamos y la pegamos, y muchas veces la sacamos del **historial de transacciones**, porque es lo más cómodo.

El atacante «envenena» ese historial: consigue que aparezca en él una dirección **casi idéntica** a otra que usas a menudo, con la esperanza de que, la próxima vez que vayas a enviar, copies la falsa.

El fenómeno es enorme. Un estudio de la Universidad Carnegie Mellon presentado en USENIX Security 2025 midió unos **270 millones de intentos** en Ethereum y BNB Smart Chain en dos años, dirigidos contra **17 millones de direcciones**, con al menos **83,8 millones de dólares** robados. Solo funciona aproximadamente una de cada 10.000 veces, pero el volumen es tan grande que a los grupos organizados que lo practican les sale muy rentable: según el mismo estudio, algunos ganan entre 10 y 20 veces lo que gastan.

## Cómo funciona, paso a paso

1. **Elige a la víctima.** Las blockchains son públicas, así que el atacante puede ver qué carteras tienen saldo y a qué direcciones envían con frecuencia.
2. **Genera una dirección parecida.** Con programas que prueban millones de combinaciones por segundo (a menudo con tarjetas gráficas) crea una dirección cuyos **primeros y últimos caracteres** coinciden con los de tu dirección habitual. Los del medio son distintos, pero muchas wallets y exploradores los acortan: `0x7a3F…c91E`.
3. **La cuela en tu historial.** Hace que aparezca una transacción entre tu cartera y su dirección falsa (ahora vemos cómo).
4. **Espera.** Si un día copias esa entrada del historial, el dinero va a su dirección y no hay forma de revertirlo.

### Tres formas de envenenar tu historial

- **Transferencias de 0 tokens.** En tokens como USDT o USDC, las reglas del contrato permiten registrar una transferencia de 0 tokens que parece salir **de tu dirección** hacia la falsa, sin que el atacante toque tus fondos. En tu historial aparece como si tú le hubieras enviado algo.
- **Polvo («dust»).** El atacante te envía una cantidad minúscula, pero real, desde su dirección falsa. Es más difícil de filtrar que una transferencia de 0.
- **Tokens falsos.** Crea su propio token con el **mismo nombre y símbolo** que uno real (por ejemplo, «USDT») y simula una transferencia con un importe parecido a los tuyos. Es la misma técnica de imitación de la que te advertimos en la guía de [ONDO](/2026/12/04/como-comprar-ondo-en-kraken/): el nombre no garantiza nada; lo que cuenta es la dirección del contrato.

### El momento más peligroso: justo después de un envío de prueba

Hacer un envío de prueba es una buena práctica, pero tiene un punto débil. Hay bots que vigilan la blockchain en tiempo real: en cuanto ven tu prueba, generan una dirección parecida y la cuelan en tu historial en cuestión de minutos. Si para el envío grande copias la dirección del historial en vez de volver a la fuente, puedes acabar copiando la del atacante. Es exactamente lo que pasó en el caso de 50 millones que te contamos más abajo.

## En qué redes es más común

El ataque prospera donde enviar transacciones es barato y circulan muchas stablecoins:

- **Ethereum y redes compatibles (EVM)**, como BNB Smart Chain. Según la firma de seguridad Blockaid, los intentos se dispararon de unos **628.000 en noviembre de 2025 a 3,4 millones en enero de 2026**, y en ese mes Ethereum superó por primera vez a BNB Smart Chain como la red más atacada. Varios analistas lo atribuyen a que la actualización Fusaka abarató las transacciones en Ethereum.
- **[Tron](/2026/10/26/que-es-tron-trx/)**, donde se mueve buena parte del USDT del mundo. Según TRM Labs, sus comisiones casi nulas facilitan campañas masivas de polvo en TRX desde direcciones que imitan a las de tus contactos.
- En general, **cualquier red con comisiones bajas**: cuanto menos cuesta cada transacción, más barato le sale al atacante envenenar millones de carteras.

## Casos reales

- **Mayo de 2024:** un trader envió unos **68 millones de dólares en WBTC** a una dirección envenenada. Tras el rastreo de los investigadores y una negociación, el atacante acabó devolviendo los fondos, algo muy poco habitual.
- **Diciembre de 2025:** una víctima retiró casi 50 millones en USDT de un exchange y, por precaución, envió primero **50 USDT de prueba**. Minutos después copió la dirección del historial, que ya estaba envenenado, y envió **49.999.950 USDT** al atacante. En menos de media hora, este cambió los fondos a DAI (una stablecoin que no se puede congelar), luego a ETH, y los pasó por Tornado Cash.
- **Enero de 2026:** otra víctima perdió **4.556 ETH**, unos 12,2 millones de dólares en ese momento, según Scam Sniffer.
- **Un año en Ethereum:** la firma de análisis Bitquery calculó que, en los 12 meses hasta julio de 2026, el address poisoning llegó a casi **8 millones de carteras** de Ethereum y se llevó **76 millones de dólares** de 1.635 personas.

No hace falta mover millones para ser objetivo: los bots envenenan carteras de forma masiva, y cualquier cartera con actividad en stablecoins puede recibir estas transacciones.

## Cómo protegerte

### 1. Nunca copies direcciones del historial

Es la regla de oro. Copia siempre la dirección **desde la fuente**: la pantalla de «Recibir» de la wallet de destino o la página de depósito del exchange. El historial sirve para consultar, no para copiar.

### 2. Usa una libreta de direcciones o lista de retiro

En **Kraken**, para retirar a una dirección nueva primero tienes que **añadirla con una etiqueta y confirmarla** por email. Una vez guardada, eliges la dirección de esa lista por su nombre («Mi Trezor», «Keystone ahorro») en lugar de pegarla cada vez. Si además activas el **Global Settings Lock**, nadie puede añadir nuevas direcciones de retiro a tu cuenta mientras esté activo; te explicamos cómo configurarlo en nuestra guía para [proteger tu cuenta de Kraken](/2026/12/18/como-proteger-tu-cuenta-de-kraken/). Muchas wallets también tienen libreta de contactos: guarda ahí tus direcciones de confianza una sola vez, comprobándolas bien.

### 3. Comprueba la dirección completa, no solo el principio y el final

El ataque está diseñado precisamente para que el inicio y el final coincidan. Compara también **los caracteres del medio**, por bloques, entre la dirección que pegaste y la de la fuente.

### 4. Haz un envío de prueba… y vuelve a la fuente

El envío de prueba sigue siendo útil, pero **solo si para el envío grande vuelves a copiar la dirección del origen**, no del historial. Si tu historial muestra de repente una transacción que no reconoces con una dirección parecida a la tuya, es una señal de alarma.

### 5. Verifica en la pantalla de tu wallet de hardware

Una wallet de hardware como [Trezor](https://affil.trezor.io/aff_c?offer_id=399&aff_id=10383) o [Keystone](https://keyst.one/?rfsn=6408359.378bf2&utm_source=refersion&utm_medium=affiliate&utm_campaign=6408359.378bf2) te muestra la **dirección de destino completa en su propia pantalla** antes de firmar. Ojo: el dispositivo no sabe si esa dirección es la correcta, solo te enseña la que has pegado. Por eso el hábito clave es comparar lo que ves en la pantalla con la dirección de la fuente, carácter a carácter. Además, te protege de programas maliciosos que cambian la dirección en el portapapeles de tu ordenador. Trezor tiene ofertas de hasta un 40 % hasta el 5 de enero de 2027. Si estás dudando entre una y otra, te explicamos las diferencias en nuestra guía de [mejores wallets](/2026/04/13/Mejores-Wallets-de-Bitcoin-en-2026-Guia-para-Principiantes/).

### 6. Oculta tokens desconocidos y activa las alertas de tu wallet

No interactúes con tokens que no reconoces: ni intentes venderlos ni visites las webs que aparecen en su nombre. Ocúltalos en tu wallet. Algunas wallets ya avisan de este ataque: desde junio de 2026, **MetaMask** detecta direcciones parecidas antes de que confirmes un envío en todas las redes EVM. Si tu wallet ofrece una opción así, actívala, pero no la uses como sustituto de las reglas anteriores.

## Qué hacer si ya enviaste fondos

Las transacciones en blockchain **no se pueden revertir**, pero si actúas rápido aún hay algo que puedes intentar:

- **Si eran USDT o USDC, avisa cuanto antes.** Tether y Circle pueden congelar fondos en direcciones concretas, normalmente a petición de las autoridades. Por eso los atacantes los cambian a otros tokens en minutos: cada minuto cuenta.
- **Denuncia.** En España, ante la Policía Nacional o la Guardia Civil; en Latinoamérica, ante la unidad de delitos informáticos de tu país. Lleva el hash de la transacción, las direcciones implicadas y capturas de pantalla.
- **Avisa a los exchanges.** Si los fondos salieron de un exchange como Kraken, o si ves que llegan a uno, contacta con su soporte: pueden marcar o bloquear la cuenta de destino.
- **Desconfía de los «servicios de recuperación».** Tras un robo aparecen muchos supuestos expertos que prometen recuperar tus fondos a cambio de un pago por adelantado. Es una segunda estafa.

> ⚠️ *Este post es únicamente educativo y no constituye asesoramiento financiero ni legal. Siempre haz tu propia investigación y, si has sufrido un robo, acude a las autoridades de tu país.*

## Conclusión

El address poisoning no necesita robarte nada: solo que copies la dirección equivocada. Por eso la defensa es sobre todo un hábito: **copia siempre la dirección desde la fuente, nunca desde el historial, y compruébala entera**, también en la pantalla de tu wallet de hardware. Usa listas de retiro y libretas de direcciones, y desconfía de cualquier transacción que no reconozcas.

¿Trezor o Keystone para verificar cada envío en su pantalla? Los ponemos cara a cara en nuestra comparativa [Trezor vs Keystone](/2026/12/16/trezor-vs-keystone/).

---

*Aviso de afiliado: este artículo contiene enlaces de afiliado a Trezor y Keystone. Si usas estos enlaces, recibimos una pequeña comisión sin coste adicional para ti. Solo recomendamos servicios que consideramos de calidad.*

*Este contenido es meramente informativo y no constituye asesoramiento financiero. Invertir en criptomonedas conlleva riesgos.*
