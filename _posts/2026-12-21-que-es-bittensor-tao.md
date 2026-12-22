---
layout: post
title: "¿Qué es Bittensor (TAO)? La red de IA descentralizada"
date: 2026-12-21 06:00:00 +0100
categories: Educación
tags: [bittensor, tao, ia, inteligencia-artificial, subredes, dtao, criptomonedas]
author: Yukio Mizuta
image: /assets/images/que-es-bittensor-tao.webp
description: "¿Qué es Bittensor (TAO)? Cómo funcionan sus subredes, mineros y validadores, qué cambió con dTAO, su halving y el tope de 21 millones, y sus riesgos."
---

La inteligencia artificial más potente está en manos de unas pocas empresas con centros de datos gigantescos. **Bittensor** propone otra cosa: una red abierta en la que cualquiera puede aportar modelos, datos o potencia de cálculo y cobrar en TAO según lo útil que sea su trabajo. Si leíste nuestro post sobre [Render](/2026/10/05/que-es-render-rndr/), que alquila potencia de GPU, aquí la idea va un paso más allá: no se paga por el hardware, sino por la inteligencia que produce. Te contamos qué es, cómo funciona, para qué sirve el token TAO y qué riesgos tiene, estés en España, Europa o Latinoamérica.

<!--more-->

## El problema que quiere resolver

Entrenar y servir modelos de IA exige muchísimo dinero, datos y hardware, así que el sector lo dominan unas pocas empresas que deciden qué modelos existen, quién puede usarlos y a qué precio.

Bittensor aplica a la IA la idea de [Bitcoin](/2026/04/20/bitcoin-que-es-y-como-funciona/): en lugar de pagar a los mineros por asegurar la red, les paga por **producir algo útil** (respuestas de un modelo, predicciones, potencia de cálculo) y deja que otros participantes evalúen ese trabajo. El objetivo es un mercado abierto de inteligencia en el que nadie necesita permiso para participar.

## Origen de Bittensor

Bittensor nació en **2019**, fundado por Jacob Steeves, exingeniero de Google, y Ala Shaabana, doctor en informática. El documento técnico se publicó bajo el seudónimo **Yuma Rao**, un guiño a Satoshi Nakamoto, y el desarrollo lo impulsó la **Opentensor Foundation**, una organización sin ánimo de lucro.

- **Enero de 2021:** arranca la primera red, **Kusanagi**. Unos meses después se detuvo por problemas en su mecanismo de consenso.
- **Noviembre de 2021:** se relanza como **Nakamoto**, conservando los TAO ya minados.
- **Marzo de 2023:** llega **Finney**, la red actual, sobre una cadena propia llamada Subtensor. Con ella se asienta el modelo de **subredes** que define a Bittensor.
- **Febrero de 2025:** se activa **dTAO** (Dynamic TAO), el cambio más importante de su historia, que vemos más abajo.
- **Febrero de 2026:** Steeves y Shaabana dejan sus cargos ejecutivos en la Opentensor Foundation, en un paso presentado como parte de la descentralización de la red. Steeves sigue participando en el desarrollo.

Como Bitcoin, TAO tuvo un **lanzamiento justo**: no hubo preminado ni tokens reservados para el equipo o los inversores. Todos los TAO se han emitido como recompensa por participar en la red.

## Cómo funciona

### Subredes

Bittensor no es una sola IA, sino un conjunto de **subredes**: cada una es un mercado independiente dedicado a una tarea concreta, como generar texto, entrenar modelos, servir modelos de IA abiertos (inferencia), hacer predicciones o alquilar GPU. Cada subred define sus propias reglas para medir la calidad del trabajo.

Desde el 23 de noviembre de 2026 caben hasta **160 subredes** (antes, 128). Para crear una nueva hay que pagar en TAO, y cuando no quedan huecos libres, la red da de baja a la que tiene peor valoración en el mercado (las subredes recién creadas tienen unos meses de inmunidad).

### Mineros y validadores

Dentro de cada subred hay dos papeles:

- **Mineros:** hacen el trabajo, por ejemplo responder a una consulta con su modelo.
- **Validadores:** ponen a prueba a los mineros y puntúan sus resultados.

### Yuma Consensus

Cada validador envía sus puntuaciones a la cadena, y el algoritmo **Yuma Consensus** las combina para repartir las recompensas. Da más peso a los validadores con más TAO en staking y penaliza a los que puntúan muy distinto del consenso, para que no compense hacer trampas ni favorecer a un minero amigo.

### dTAO: un token para cada subred

Antes de 2025, un grupo de 64 validadores decidía cuántas recompensas recibía cada subred. Con **dTAO**, cada subred tiene su propio token, llamado **token alfa**, y su propio pool de liquidez frente a TAO. Si crees que una subred aporta valor, haces staking de TAO en ella y recibes su token alfa. Así, el mercado influye en cómo se reparten las emisiones entre subredes.

### La cadena: Subtensor

La blockchain de Bittensor, **Subtensor**, está construida con **Substrate**, el mismo marco de desarrollo que usa [Polkadot](/2026/05/29/que-es-polkadot/), aunque Bittensor es una red independiente. Además, tiene una capa compatible con Ethereum (**Bittensor EVM**) para contratos inteligentes.

## El token TAO

TAO copia el calendario de Bitcoin, que te explicamos en [qué es el halving](/2026/04/29/Que-es-el-Bitcoin-Halving/):

- **Tope de 21 millones.** A finales de 2026 se habían emitido unos 11,8 millones.
- **Halvings.** La recompensa se reduce a la mitad cada vez que se emite la mitad de lo que queda. El primer halving llegó el **15 de diciembre de 2025** y bajó la emisión de unos 7.200 a unos 3.600 TAO al día. El siguiente será al llegar a 15,75 millones emitidos.
- **Quema.** Según la Opentensor Foundation, desde el **16 de diciembre de 2026** la red quema unos 1.000 TAO al día con una tasa sobre los pools de liquidez de las subredes, de modo que la emisión neta baja a unos 2.600 TAO diarios.

Para qué sirve:

- **Staking:** delegar TAO en validadores o en subredes y recibir parte de las recompensas.
- **Acceso a las subredes:** comprar tokens alfa y registrar subredes nuevas exige TAO.
- **Gobernanza:** TAO es la base del sistema con el que se decide la evolución de la red, aunque todavía está en transición (lo vemos en los riesgos).

TAO alcanzó su **máximo histórico en la primavera de 2024**, cerca de los **760 dólares**.

## Casos de uso

- **Inferencia:** subredes como Chutes sirven modelos de IA abiertos a quien quiera usarlos, pagando por consulta. Fue la primera subred en superar los 100 millones de dólares de capitalización tras la llegada de dTAO.
- **Entrenamiento descentralizado:** en 2026, Covenant AI entrenó en Bittensor un modelo de 72.000 millones de parámetros con más de 70 participantes conectados por internet, sin un gran centro de datos.
- **Predicciones, datos y computación:** hay subredes de previsión financiera, recopilación de datos, alquiler de GPU y detección de contenido generado por IA, entre otras.

## Dónde guardar TAO

El TAO nativo vive en la cadena Subtensor, con direcciones que empiezan por `5`, y se gestiona con wallets compatibles con Bittensor como Talisman, Nova o SubWallet. El soporte de las wallets de hardware para el TAO nativo es todavía limitado: Trezor, por ejemplo, solo lo admite en Bittensor EVM a través de MetaMask o Rabby. En la guía del viernes te contamos qué red elegir al retirarlo de un exchange y qué opciones tienes de verdad para guardarlo.

## Riesgos a considerar

- **Gobernanza y concentración.** Según la propia documentación de Bittensor, mientras dura la transición un pequeño grupo de miembros de la Opentensor Foundation (el «triunvirato») mantiene permisos especiales junto a un senado de validadores. En **abril de 2026**, Covenant AI, uno de los equipos de subredes más conocidos, anunció que dejaba Bittensor y acusó a Jacob Steeves de concentrar el control de la red; Steeves negó las acusaciones. TAO cayó en torno a un 15 % tras el anuncio.
- **Seguridad.** En **julio de 2024**, un atacante coló código malicioso en la versión 6.12.2 del paquete oficial de Python y robó claves privadas. Desaparecieron unos **32.000 TAO**, cerca de 8 millones de dólares de entonces, y la Opentensor Foundation detuvo las transacciones de la red mientras investigaba.
- **Complejidad.** dTAO, los tokens alfa y los pools de liquidez hacen que Bittensor sea difícil de entender, y cada actualización cambia las reglas del juego.
- **Tokens alfa.** Pueden ser muy volátiles y poco líquidos, y si una subred se da de baja, su token puede perder casi todo su valor.
- **Calidad real del trabajo.** Las subredes dependen de que sus reglas de evaluación premien el trabajo útil y no a quien sepa aprovecharlas.
- **Volatilidad.** TAO ha llegado a caer más de un 70 % desde su máximo de 2024.
- **Regulación y fiscalidad.** En Europa se aplica MiCA, pero el trato fiscal del staking y de los tokens de subredes varía mucho entre España, Europa y cada país de Latinoamérica.

> ⚠️ *Este post es únicamente educativo y no constituye asesoramiento financiero. Siempre haz tu propia investigación antes de invertir.*

## Conclusión

Bittensor intenta hacer con la inteligencia artificial lo que Bitcoin hizo con el dinero: un mercado abierto que paga en TAO a quien aporta trabajo útil, organizado en subredes que compiten entre sí. Su token copia la escasez de Bitcoin, con 21 millones y halvings, y dTAO ha convertido cada subred en un pequeño mercado propio. Su gran reto es demostrar que esa descentralización es real y que sus subredes producen algo que la gente quiere usar.

¿En qué se parece a Render, que también vive de la IA? El miércoles los ponemos cara a cara, y el viernes te explicamos cómo comprar TAO paso a paso.

---

*Este contenido es meramente informativo y no constituye asesoramiento financiero. Invertir en criptomonedas conlleva riesgos.*
