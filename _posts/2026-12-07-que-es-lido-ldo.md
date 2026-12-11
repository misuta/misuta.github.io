---
layout: post
title: "¿Qué es Lido (LDO)? El staking líquido de Ethereum"
date: 2026-12-07 06:00:00 +0100
categories: Educación
tags: [lido, ldo, steth, staking, staking-liquido, ethereum, defi, criptomonedas]
author: Yukio Mizuta
image: /assets/images/que-es-lido-ldo.webp
description: "Qué es Lido (LDO): cómo funciona el staking líquido de ETH, qué son stETH y wstETH, Lido V3, para qué sirve el token LDO y qué riesgos tiene."
---

Si tienes ETH, seguramente te has preguntado cómo ganar recompensas de staking sin bloquear tus monedas ni montar tu propio validador. Esa es la pregunta que responde **Lido**, el mayor protocolo de staking de Ethereum. Si todavía no tienes claro cómo funciona la red, empieza por [¿Qué es Ethereum?](/2026/05/04/Que-es-Ethereum/). Si ya conoces protocolos DeFi como [Aave](/2026/10/12/que-es-aave/), verás que Lido encaja como una pieza más del mismo puzle. Te contamos qué es, cómo funciona, para qué sirve el token LDO y qué riesgos tiene, estés en España, Europa o Latinoamérica.

<!--more-->

> **Aviso de afiliado:** Este artículo contiene enlaces de afiliado a Trezor y Keystone. Si compras a través de ellos, recibimos una pequeña comisión sin coste adicional para ti. Esto nos ayuda a mantener el blog. Gracias por tu apoyo. 🙏

## El problema que resuelve Lido

Desde que Ethereum pasó a prueba de participación (proof of stake), la red la aseguran **validadores** que bloquean ETH como garantía y, a cambio, reciben recompensas. Pero hacer staking por tu cuenta tiene tres barreras:

- Necesitas **32 ETH** para tener un validador propio.
- Tienes que mantener un equipo **encendido y actualizado** las 24 horas; si falla, pierdes recompensas o incluso parte del depósito.
- Tu ETH queda **inmovilizado** mientras está en staking.

Lido elimina las tres: puedes depositar cualquier cantidad, otros se encargan de los validadores y, a cambio de tu ETH, recibes un token que puedes seguir usando. A esto se le llama **staking líquido**.

## Origen de Lido

Lido se lanzó en **diciembre de 2020**, pocas semanas después de que arrancara la Beacon Chain, la cadena de prueba de participación de Ethereum. Por aquel entonces el ETH en staking ni siquiera se podía retirar, así que la idea de recibir un token líquido a cambio resultó muy atractiva.

Los retiros llegaron con **Lido V2 en mayo de 2023**, tras la actualización Shapella de Ethereum. Desde entonces puedes cambiar tu stETH por ETH directamente en el protocolo, además de venderlo en el mercado.

Lido llegó a controlar **un tercio de todo el ETH en staking** a mediados de 2023. Desde entonces su cuota ha ido bajando, porque exchanges, ETF y otros protocolos han captado la mayor parte del ETH nuevo: a finales de **noviembre de 2026** rondaba el **22 %**, su nivel más bajo desde 2022. Aun así, sigue siendo el mayor proveedor de staking de Ethereum.

## Cómo funciona

### stETH y wstETH

Cuando depositas ETH en Lido recibes **stETH** en proporción 1:1. Ese token representa tu ETH en staking más las recompensas que va generando: **tu saldo de stETH crece solo cada día**, sin que tengas que hacer nada.

Como un saldo que cambia a diario no lo admiten todas las aplicaciones, existe **wstETH** («wrapped stETH»): la misma posición, pero con un saldo fijo cuyo valor en ETH va subiendo. Es la versión que más se usa en DeFi y en otras redes como Arbitrum o Base.

Lido se queda con un **10 % de las recompensas**, que se reparte entre los operadores de nodos y la tesorería de la DAO.

### Operadores y módulos

Lido no ejecuta validadores: reparte el ETH entre **operadores de nodos** organizados en módulos:

- **Módulo curado:** operadores profesionales seleccionados por la DAO.
- **Community Staking Module (CSM):** permite que cualquiera se convierta en operador aportando una fianza, algo pensado para dar entrada a operadores pequeños y descentralizar la red.

### Lido V3 y stVaults

En **enero de 2026** llegó **Lido V3**, que añadió las **stVaults**: bóvedas de staking aisladas en las que cada cliente (una institución, una red de capa 2, un custodio) elige sus operadores, sus comisiones y su perfil de riesgo, sin renunciar a poder emitir stETH. Es la apuesta de Lido por el staking institucional.

### Más allá del staking

Lido también ha empezado a ofrecer otros productos alrededor de stETH, como **Lido Earn** (bóvedas de rendimiento) y **Lido Lend**, una plataforma de préstamos que llegó a la red principal en **diciembre de 2026**.

### ETF y productos cotizados

stETH también ha llegado a los mercados tradicionales: en Europa, WisdomTree ofrece un producto cotizado (ETP) basado en stETH. En EE. UU., VanEck solicitó en 2025 el primer ETF de stETH, pero retiró la solicitud en octubre de 2026.

## Para qué sirve el token LDO

Aquí está la confusión más común: **LDO no es stETH**. Comprar LDO no te da recompensas de staking ni representa ETH en staking.

LDO es el **token de gobernanza** de la Lido DAO, un token ERC-20 de Ethereum con un suministro total de **1.000 millones**:

- **Gobernanza:** sus poseedores votan las actualizaciones del protocolo, las comisiones, la entrada de operadores y el uso de la tesorería.
- **Dual Governance:** desde 2025, los poseedores de stETH pueden **retrasar o bloquear** decisiones de los poseedores de LDO que les perjudiquen. Es un contrapeso que protege a quienes hacen staking, aunque también limita el poder de LDO.
- **Recompras:** en 2026 la DAO aprobó un programa puntual para comprar LDO con hasta **10.000 stETH** de la tesorería. Además ha puesto en marcha un mecanismo de recompras automáticas (NEST) que solo compra cuando los ingresos superan cierto umbral; a finales de 2026 todavía no había empezado a comprar.

El valor de LDO depende, por tanto, de las expectativas sobre el negocio de Lido y de esas recompras, no de un derecho directo sobre las recompensas del staking.

## Casos de uso

- **Staking sin 32 ETH:** cualquiera puede ganar recompensas de Ethereum con la cantidad que tenga.
- **Staking sin bloquear tu dinero:** puedes vender stETH en cualquier momento o pedir el retiro a ETH.
- **DeFi:** usar stETH o wstETH como garantía en protocolos de préstamo como Aave, o aportarlo a pools de liquidez.
- **Staking institucional:** empresas, custodios y emisores de productos cotizados usan stETH y las stVaults para ofrecer staking a sus clientes.

## Cómo guardar stETH y LDO de forma segura

Ambos son **tokens ERC-20**, así que se guardan en wallets compatibles con Ethereum (direcciones que empiezan por `0x`) y necesitarás un poco de ETH para pagar el gas al moverlos.

Para cantidades a largo plazo, lo más seguro es una wallet de hardware. Tanto [Trezor](https://affil.trezor.io/SH13Y) como [Keystone](https://keyst.one/?rfsn=6408359.378bf2&utm_source=refersion&utm_medium=affiliate&utm_campaign=6408359.378bf2) admiten Ethereum y sus tokens. Las bases de la autocustodia te las explicamos en [mejores wallets de Bitcoin](/2026/04/13/Mejores-Wallets-de-Bitcoin-en-2026-Guia-para-Principiantes/).

Si quieres comprar LDO, te explicamos cómo [comprar LDO en Kraken](/2026/12/11/como-comprar-ldo-en-kraken/) paso a paso.

## Riesgos a considerar

- **Contratos inteligentes:** tu ETH depende del código de Lido. Está muy auditado, pero un fallo podría causar pérdidas.
- **Slashing:** si un operador comete una falta grave, la red le quita parte del ETH en staking, y esa pérdida la acaban compartiendo los poseedores de stETH.
- **Descuento de stETH:** en momentos de pánico, stETH puede venderse por debajo de 1 ETH en el mercado, como pasó en junio de 2022. Los retiros directos reducen ese riesgo, pero pueden tardar días o semanas si hay mucha demanda.
- **Concentración:** que un solo protocolo controle una parte tan grande del staking es un riesgo para la descentralización de Ethereum, aunque su cuota ha bajado.
- **Gobernanza:** un ataque o una mala decisión de la DAO podría afectar al protocolo. Dual Governance mitiga este riesgo, pero no lo elimina.
- **Regulación:** en EE. UU. la SEC indicó en 2025 que ciertas actividades de staking líquido no son valores, y en Europa se aplica MiCA, pero el marco sigue evolucionando y la fiscalidad del staking varía mucho entre España, Europa y cada país de Latinoamérica.
- **Riesgos de LDO:** el token ha caído más de un 90 % desde su máximo de 2021, su valor depende de decisiones de la DAO y, como cualquier altcoin, puede ser muy volátil.

> ⚠️ *Este post es únicamente educativo y no constituye asesoramiento financiero. Siempre haz tu propia investigación antes de invertir.*

## Conclusión

Lido popularizó el **staking líquido** en Ethereum: depositas ETH, recibes stETH, ganas recompensas y sigues pudiendo usar tu dinero. Con Lido V3 apuesta por el staking institucional, aunque cada vez tiene más competencia. Su token, **LDO**, es otra cosa: sirve para gobernar el protocolo y su valor depende del éxito del negocio y de las recompras, no de las recompensas del staking.

¿Es mejor hacer staking con Lido o directamente en un exchange como Kraken? El miércoles los ponemos cara a cara.

---

*Aviso de afiliado: este artículo contiene enlaces de afiliado a Trezor y Keystone. Si usas estos enlaces, recibimos una pequeña comisión sin coste adicional para ti. Solo recomendamos servicios que consideramos de calidad.*

*Este contenido es meramente informativo y no constituye asesoramiento financiero. Invertir en criptomonedas conlleva riesgos.*
