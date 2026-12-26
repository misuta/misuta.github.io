---
layout: post
title: "¿Qué es Hyperliquid (HYPE)? El DEX con blockchain propia"
date: 2026-12-28 06:00:00 +0100
categories: Educación
tags: [hyperliquid, hype, dex, defi, perpetuos, hyperevm, criptomonedas]
author: Yukio Mizuta
image: /assets/images/que-es-hyperliquid-hype.webp
description: "¿Qué es Hyperliquid (HYPE)? Cómo funciona su exchange descentralizado, para qué sirve el token, qué pasó con JELLY y POPCAT, y qué riesgos tiene."
---

La mayoría de los exchanges descentralizados se construyen sobre una blockchain que ya existe. **Hyperliquid** hizo lo contrario: creó una blockchain entera pensada para que funcione un exchange. Si leíste nuestro post sobre [Uniswap](/2026/06/15/que-es-uniswap/), donde el precio lo fija un pool de liquidez, aquí el modelo es otro: un libro de órdenes como el de un exchange tradicional, pero registrado en la cadena. Te contamos qué es, cómo funciona, para qué sirve el token HYPE y qué riesgos tiene, estés en España, Europa o Latinoamérica.

<!--more-->

> **Aviso de afiliado:** Este artículo contiene enlaces de afiliado a Trezor y Keystone. Si compras a través de ellos, recibimos una pequeña comisión sin coste adicional para ti. Esto nos ayuda a mantener el blog. Gracias por tu apoyo. 🙏

## El problema que quiere resolver

En un exchange centralizado operas rápido, pero la empresa guarda tus fondos y tienes que confiar en ella. En uno descentralizado conservas el control de tu wallet, a cambio de operaciones más lentas y de pagar gas en cada una.

Hyperliquid intenta juntar lo mejor de los dos mundos: la rapidez de un exchange centralizado con órdenes, operaciones y liquidaciones visibles en la cadena. Es una idea cercana a la de Injective, que vimos en [Injective vs Osmosis](/2026/09/30/injective-vs-osmosis/).

## Origen de Hyperliquid

El desarrollo lo lidera **Hyperliquid Labs**, cofundada por **Jeff Yan**, que venía del trading de alta frecuencia, y por una persona que usa el seudónimo **iliensinc**. El proyecto se financió con recursos propios, **sin inversores de capital riesgo**, algo poco habitual en el sector.

- **2023:** arranca el exchange, centrado en futuros perpetuos.
- **29 de noviembre de 2024:** se lanza el token HYPE con un airdrop del **31 % del suministro** para los primeros usuarios.
- **Febrero de 2025:** llega **HyperEVM**, la capa de contratos inteligentes.
- **Octubre de 2025:** se activa **HIP-3**, que permite a terceros crear sus propios mercados de perpetuos.
- **Mayo de 2026:** se estrenan los mercados de predicción (**HIP-4**), abiertos a otros creadores desde finales de agosto.

## Cómo funciona

Hyperliquid es una blockchain de capa 1 con dos partes que comparten la misma seguridad.

### HyperCore: el exchange

**HyperCore** contiene los libros de órdenes de los mercados al contado y de futuros perpetuos. Las órdenes se cruzan dentro de la propia cadena, no en un servidor aparte. No pagas gas por cada orden, aunque sí comisiones de trading.

### HyperEVM: los contratos inteligentes

**HyperEVM** es una capa compatible con [Ethereum](/2026/05/04/Que-es-Ethereum/). En ella se construyen aplicaciones de préstamos, staking líquido y otros servicios DeFi que pueden conectarse con la liquidez de HyperCore. Aquí el gas se paga en HYPE.

### HyperBFT: el consenso

La red usa **HyperBFT**, un mecanismo de **prueba de participación delegada**: quienes tienen HYPE lo delegan en validadores, que confirman las transacciones.

### HLP: el fondo que da liquidez

**HLP** (Hyperliquidity Provider) es un fondo común en el que los usuarios depositan USDC. Ese dinero se usa para dar liquidez y para asumir posiciones liquidadas. Los depositantes comparten las ganancias y también las pérdidas, como verás en los riesgos.

## Qué son los futuros perpetuos

Son el producto principal de Hyperliquid, así que conviene entenderlos. Un **futuro perpetuo** es un contrato que sigue el precio de un activo **sin que tengas ese activo** y sin fecha de vencimiento. Permite apostar a que el precio sube o baja, normalmente con **apalancamiento**, es decir, con una posición mayor que el dinero que pones.

Ahí está el peligro. Con un apalancamiento de 10x, un movimiento de alrededor del 10 % en tu contra basta para perder todo lo que pusiste como garantía, y la liquidación suele llegar antes. **No es un producto para principiantes**, y no lo recomendamos para empezar en cripto.

## El token HYPE

El suministro inicial fue de **1.000 millones de HYPE**. Además del airdrop, un 38,888 % se reservó para emisiones futuras y recompensas a la comunidad, un 23,8 % para el equipo y un 6 % para la Hyper Foundation.

Para qué sirve:

- **Staking:** delegas HYPE en validadores y recibes recompensas. Según la documentación oficial, la delegación queda bloqueada un día y retirar del staking tarda **siete días**.
- **Descuentos:** tener HYPE en staking reduce las comisiones de trading.
- **Gas:** es la moneda con la que se pagan las transacciones en HyperEVM.
- **Gobernanza:** los validadores votan decisiones de la red, con un peso proporcional al HYPE que tienen delegado.
- **Creación de mercados:** quien quiera desplegar mercados propios con HIP-3 o HIP-4 debe bloquear **500.000 HYPE**, que puede perder si actúa de forma maliciosa.

### Recompras y quema

La mayor parte de las comisiones va al **Assistance Fund**, un fondo que compra HYPE en el mercado de forma automática. En diciembre de 2025, los validadores votaron considerar **quemados para siempre** los tokens de ese fondo. Esto ata el token a la actividad del exchange, para bien y para mal: si el volumen baja, también bajan las recompras.

HYPE alcanzó su **máximo histórico el 23 de septiembre de 2026**, cerca de los **98 dólares**.

## Casos de uso

- **Trading al contado y de perpetuos** desde tu propia wallet.
- **Mercados creados por terceros:** gracias a HIP-3 no solo hay criptomonedas, también contratos sobre acciones, índices o materias primas.
- **Mercados de predicción:** contratos sobre el resultado de un evento, con HIP-4.
- **DeFi en HyperEVM:** préstamos, staking líquido y otras aplicaciones.

### ¿Y la stablecoin USDH?

Quizá hayas leído sobre **USDH**, la stablecoin propia del ecosistema. Ya no está activa: su retirada se anunció en mayo de 2026 y sus mercados se cerraron en junio. Hoy la moneda de referencia en Hyperliquid es [USDC](/2026/07/01/que-es-usd-coin-usdc/). Si encuentras una guía que te recomienda USDH, está desactualizada.

### La relación con Kraken

En septiembre de 2026, Payward, la empresa matriz de Kraken, anunció que quiere ofrecer perpetuos regulados a clientes de Estados Unidos usando la infraestructura de Hyperliquid. **Al cierre de este artículo seguía siendo un plan**, pendiente de la aprobación del regulador.

## Dónde guardar HYPE

HYPE es la moneda nativa de Hyperliquid, pero puede estar en dos sitios de la misma blockchain, con saldos separados:

- **HyperCore**, la parte del exchange: es el HYPE que usas para operar o hacer staking.
- **HyperEVM**, la parte compatible con Ethereum: es el HYPE que usas en aplicaciones DeFi y para pagar el gas.

Puedes pasar HYPE de un lado a otro desde la propia aplicación de Hyperliquid. Para guardarlo con una wallet de hardware, **la red que debes usar es HyperEVM**:

- **[Trezor](https://affil.trezor.io/SH13Y):** admite **HyperEVM** en su propia aplicación, Trezor Suite, desde agosto de 2026. También puedes conectarlo con MetaMask o Rabby.
- **[Keystone](https://keyst.one/?rfsn=6408359.378bf2&utm_source=refersion&utm_medium=affiliate&utm_campaign=6408359.378bf2):** es compatible con las redes EVM, incluida **HyperEVM**. Se conecta por código QR con Rabby o MetaMask, que te muestran el saldo, mientras la clave y la firma se quedan en el dispositivo.

> ⚠️ **Comprueba la red antes de enviar.** Al retirar HYPE de un exchange, mira qué red ofrece: para recibirlo en Trezor o Keystone como te explicamos aquí, tiene que ser **HyperEVM**. No elijas Ethereum ni otra red solo porque la dirección empiece también por `0x`. Haz primero un envío pequeño de prueba.

Sea cual sea tu elección, protege bien tu [frase semilla](/2026/12/20/como-guardar-tu-frase-semilla/) y entra siempre en la web oficial desde un marcador, no desde un anuncio.

## Riesgos a considerar

- **Apalancamiento.** Es el mayor riesgo para un usuario: puedes perder toda tu garantía en minutos.
- **El caso JELLY (marzo de 2025).** Un trader manipuló el precio del memecoin JELLYJELLY y el fondo HLP llegó a acumular unos 12 millones de dólares en pérdidas no realizadas. Los validadores votaron retirar el contrato y lo liquidaron a un precio que evitó la pérdida. La Hyper Foundation anunció que reembolsaría a la mayoría de los afectados, pero la intervención desató críticas: Arthur Hayes, cofundador de BitMEX, puso en duda que Hyperliquid fuera descentralizado.
- **El caso POPCAT (noviembre de 2025).** Según la firma de análisis Lookonchain, otra manipulación dejó al fondo HLP una pérdida de unos **4,9 millones de dólares**. Ese día se pausaron temporalmente los depósitos y retiros a través de Arbitrum.
- **Interrupciones.** En julio de 2025, un fallo de su API impidió enviar órdenes durante unos 37 minutos. Hyperliquid lo atribuyó a un pico de tráfico, no a un ataque.
- **Centralización.** El grupo de validadores es pequeño: en una votación de junio de 2026 participaron 26. Pocos actores pueden tomar decisiones importantes, como se vio con JELLY.
- **Regulación.** Hyperliquid **no tiene licencia MiCA** en Europa. En mayo de 2026, el regulador británico (FCA) lo incluyó en su lista de advertencias por la posibilidad de que ofrezca servicios sin permiso. Si algo sale mal, no tendrás la protección de un proveedor autorizado.
- **Desbloqueos.** La parte del equipo se libera de forma gradual, lo que puede aumentar la oferta en circulación.
- **Volatilidad.** HYPE cayó más de un 40 % entre su máximo de septiembre de 2026 y principios de diciembre.

### ¿Se puede usar desde tu país?

- **España y Europa:** los términos de uso no excluyen a la UE, pero el servicio no está autorizado bajo MiCA. En febrero de 2026, el supervisor europeo (ESMA) recordó que los perpetuos probablemente entran en las restricciones que ya se aplican a los CFD.
- **Latinoamérica:** los términos no nombran a ningún país de la región, aunque sí excluyen los territorios sancionados, lo que puede afectar a **Cuba**. Las normas y los impuestos cambian en cada país, así que infórmate antes.
- **Estados Unidos y Canadá:** los términos excluyen a residentes en Estados Unidos y en la provincia de **Ontario**.

Comprar HYPE en un exchange regulado es distinto de operar en Hyperliquid: tienes el token sin tocar los perpetuos. Si eliges ese camino, empieza por [proteger bien tu cuenta](/2026/12/18/como-proteger-tu-cuenta-de-kraken/).

> ⚠️ *Este post es únicamente educativo y no constituye asesoramiento financiero. Los futuros perpetuos con apalancamiento pueden hacerte perder todo el dinero que aportes. Siempre haz tu propia investigación antes de invertir.*

## Conclusión

Hyperliquid demostró que un exchange descentralizado puede competir en velocidad con los centralizados, y lo hizo sin capital riesgo y repartiendo casi un tercio de su token entre los usuarios. HYPE está ligado a esa actividad a través de las recompras. Sus puntos débiles son igual de claros: un producto principal muy arriesgado, pocos validadores y una situación regulatoria sin resolver.

¿Qué cambia de verdad entre operar ahí o en un exchange de toda la vida? El miércoles comparamos Hyperliquid con Kraken, y el viernes te explicamos cómo comprar HYPE paso a paso.

---

*Aviso de afiliado: este artículo contiene enlaces de afiliado a Trezor y Keystone. Si usas estos enlaces, recibimos una pequeña comisión sin coste adicional para ti. Solo recomendamos servicios que consideramos de calidad.*

*Este contenido es meramente informativo y no constituye asesoramiento financiero. Invertir en criptomonedas conlleva riesgos.*
