---
layout: post
title: "Cómo comprar ATOM (Cosmos) en Kraken: guía paso a paso"
date: 2026-07-24 06:00:00 +0200
last_modified_at: 2026-12-09
categories: [guia]
tags: [atom, cosmos, kraken, guia, comprar-cripto]
description: "Cómo comprar ATOM en Kraken paso a paso desde España o México, y cómo retirarlo sin errores: red Cosmos Hub, cuándo hace falta el memo y qué wallet usar."
faq:
  - question: "¿Necesito memo para enviar ATOM?"
    answer: "Depende del destino. Muchos exchanges usan una sola dirección de ATOM para todos sus clientes y necesitan un memo para saber de quién es cada depósito: si el exchange te lo muestra, es obligatorio. Para enviar ATOM a tu propia wallet, como Keplr, no hace falta memo."
  - question: "¿Por qué red retiro ATOM desde Kraken?"
    answer: "Por la red nativa de Cosmos Hub, con una dirección que empiece por cosmos1. Otras cadenas del ecosistema Cosmos usan direcciones con otro prefijo, como osmo1, y no son intercambiables."
  - question: "¿Puedo guardar ATOM en Trezor?"
    answer: "Trezor Suite no admite el ATOM nativo de Cosmos Hub. Para una wallet de hardware, Keystone admite ATOM conectada a Keplr."
image: /assets/images/como-comprar-atom-en-kraken.webp
author: Yukio Mizuta
---

Ya vimos [qué es Cosmos y cómo funciona su ecosistema de blockchains conectadas]({% post_url 2026-07-20-que-es-cosmos-atom %}). Ahora toca la parte práctica: cómo comprar ATOM, el token nativo de Cosmos Hub, de forma segura. En esta guía te mostramos el proceso completo en Kraken, tanto si estás en España/Europa como en Latinoamérica, y sobre todo cómo retirarlo sin errores: el *memo* y la red.

<!--more-->

> **Aviso de afiliado:** Este artículo contiene enlaces de afiliado a Kraken y Keystone. Si abres una cuenta o compras a través de ellos, recibimos una pequeña comisión sin coste adicional para ti. Esto nos ayuda a mantener el blog. Gracias por tu apoyo. 🙏

## Por qué Kraken para comprar ATOM

Kraken es uno de los exchanges más antiguos del mercado, con buena reputación en seguridad y presencia regulatoria tanto en Europa como en varios países de Latinoamérica. Además, permite comprar ATOM directamente contra euros o dólares, sin pasos intermedios.

## Paso 1: Crea tu cuenta

Entra en Kraken a través de este enlace:

👉 [**Registrarse en Kraken**](https://invite.kraken.com/JDNW/nmlddl67)

Regístrate con tu email y crea una contraseña robusta. Te recomendamos activar la autenticación de dos factores (2FA) desde el primer momento, antes incluso de depositar fondos.

## Paso 2: Verifica tu identidad

Kraken pide verificación de identidad (KYC) para operar con más límites. El proceso varía según el país: en España/Europa suele bastar con DNI o pasaporte y una foto; en Latinoamérica algunos países requieren un paso adicional de verificación de domicilio. Tenlo en cuenta para no dejarlo para última hora si tienes prisa.

## Paso 3: Deposita fondos

- **España/Europa:** transferencia SEPA (sin comisión, pero puede tardar 1-2 días hábiles) o tarjeta (instantáneo, con comisión).
- **México:** transferencia SPEI en pesos desde una cuenta a tu nombre (la CLABE tiene que estar registrada con tu CURP o RFC). Kraken convierte los pesos a dólares al recibirlos, así que comprarás con el par ATOM/USD.
- **Resto de Latinoamérica:** depende del país; Kraken ofrece distintos métodos locales, y en algunos casos conviene depositar primero en una stablecoin y cambiarla por ATOM dentro de la plataforma.

## Paso 4: Compra ATOM

Busca el par ATOM/EUR o ATOM/USD. Tienes dos opciones:
- **Orden de mercado:** compras al precio actual, ejecución inmediata.
- **Orden límite:** fijas el precio al que quieres comprar, y se ejecuta solo si el mercado llega a ese nivel.

Para quien recién empieza, la orden de mercado es más simple; la orden límite te da más control sobre el precio de entrada.

## Paso 5 (opcional pero recomendado): Retira tus ATOM

Dejar tus fondos en el exchange es cómodo, pero no es tu custodia. Si piensas mantener tus ATOM a mediano o largo plazo, considera retirarlos a una wallet propia. Con ATOM hay dos cosas que revisar antes de enviar: la **red** y el **memo**.

### La red: siempre Cosmos Hub

ATOM vive en el **Cosmos Hub**, y sus direcciones empiezan por **cosmos1**. Otras cadenas del ecosistema Cosmos usan direcciones parecidas pero con otro prefijo (por ejemplo, **osmo1** en Osmosis), y no son intercambiables. Al retirar desde Kraken, usa una dirección **cosmos1** de tu wallet.

### El memo: se necesita al depositar en un exchange

Muchos exchanges usan **una sola dirección de ATOM para todos sus clientes**. Para saber a quién pertenece cada depósito, piden un número extra: el ***memo***. Por eso el memo lo pone **quien recibe**: lo necesitas cuando **depositas** ATOM en un exchange, no cuando lo envías a tu propia wallet.

| Envío | ¿Hace falta memo? |
| --- | --- |
| **Depositar en Kraken** desde otra wallet o exchange | Si la pantalla de depósito de Kraken te muestra un memo, es obligatorio: inclúyelo |
| **Retirar de Kraken a otro exchange** (para ese exchange es un depósito) | **Sí, si ese exchange te lo muestra**: sin él, el depósito puede retrasarse o perderse |
| **Retirar de Kraken a tu propia wallet** (Keplr, Leap…) | No: la dirección es solo tuya. Déjalo vacío |

> 💡 **Regla práctica:** si el destino te da un memo, cópialo siempre junto con la dirección. Si no te da ninguno, no te inventes uno.

### Cómo hacer el retiro

1. En tu wallet, pulsa «Recibir» en **Cosmos Hub** y **copia** la dirección **cosmos1…**. Si envías a un exchange, copia también su **memo**.
2. En Kraken, ve a **Retirar**, elige **ATOM** y añade la dirección (y el memo, si hace falta).
3. Comprueba que la dirección coincide **entera**: hay estafas que generan direcciones parecidas.
4. **Haz un envío de prueba** con una cantidad pequeña y, cuando llegue, envía el resto.

### Qué wallet usar

- **Keplr:** la wallet más usada del ecosistema Cosmos, con staking integrado. Ten en cuenta que, si haces staking de ATOM, **retirarlo del staking tarda 21 días**.
- **[Keystone](https://keyst.one/?rfsn=6408359.378bf2&utm_source=refersion&utm_medium=affiliate&utm_campaign=6408359.378bf2):** wallet air-gapped por defecto (firma vía código QR); su modelo 3 Pro también habilita firmar por USB si lo prefieres, aunque el modo air-gapped es el más seguro. Admite ATOM conectada a Keplr.

> ⚠️ **Trezor Suite no admite el ATOM nativo de Cosmos Hub.** Si tienes un Trezor, no envíes ATOM a direcciones de Trezor Suite.

---

¿Listo para dar el paso? Puedes abrir tu cuenta en [Kraken usando este enlace](https://invite.kraken.com/JDNW/nmlddl67) y empezar el proceso descrito arriba.

---

*Aviso de afiliado: este artículo contiene enlaces de afiliado a Kraken y Keystone. Si usas estos enlaces, recibimos una pequeña comisión sin coste adicional para ti. Solo recomendamos servicios que consideramos de calidad.*

*Este contenido es meramente informativo y no constituye asesoramiento financiero. Invertir en criptomonedas conlleva riesgos.*
