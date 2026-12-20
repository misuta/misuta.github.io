---
layout: post
title: "Cómo guardar tu frase semilla de forma segura"
date: 2026-12-20 06:00:00 +0100
categories: seguridad
tags: [frase-semilla, seed-phrase, seguridad, autocustodia, wallets, trezor, keystone, backup]
author: Yukio Mizuta
image: /assets/images/como-guardar-tu-frase-semilla.webp
description: "Cómo guardar tu frase semilla: papel o metal, dónde guardarla, cuántas copias hacer, los errores que vacían wallets y qué hacer si se expone."
---

Cuando creas una wallet, te pide que apuntes 12, 20 o 24 palabras. Mucha gente las escribe deprisa en un papel y se olvida de ellas, pero esas palabras valen más que el propio dispositivo: si lo pierdes, con ellas recuperas todo; si alguien las encuentra, se lo lleva todo. Si estás empezando con la autocustodia, repasa antes nuestra guía de [mejores wallets](/2026/04/13/Mejores-Wallets-de-Bitcoin-en-2026-Guia-para-Principiantes/). Si ya tienes una, en este primer **sábado de seguridad** te contamos cómo guardar tu frase semilla, qué errores debes evitar y qué hacer si crees que está expuesta, estés en España, Europa o Latinoamérica.

<!--more-->

> **Aviso de afiliado:** Este artículo contiene enlaces de afiliado a Trezor y Keystone. Si compras a través de ellos, recibimos una pequeña comisión sin coste adicional para ti. Esto nos ayuda a mantener el blog. Gracias por tu apoyo. 🙏

## Qué es la frase semilla

La frase semilla (también llamada frase de recuperación o *seed phrase*) es una lista de palabras que tu wallet genera al crearla. La mayoría usa el estándar **BIP-39**: 12 o 24 palabras sacadas de una lista fija de 2.048. Trezor usa por defecto una copia de **20 palabras** con su propio estándar, pero la idea es la misma.

De esas palabras salen **todas tus claves privadas**: las de Bitcoin, las de Ethereum y las de cualquier otra red que uses con esa wallet. Por eso funciona como una llave maestra:

- **El dispositivo es reemplazable; la frase, no.** Si pierdes o rompes tu [Trezor](https://affil.trezor.io/aff_c?offer_id=399&aff_id=10383) o tu [Keystone](https://keyst.one/?rfsn=6408359.378bf2&utm_source=refersion&utm_medium=affiliate&utm_campaign=6408359.378bf2), compras otro (o una wallet compatible de otra marca), introduces la frase y recuperas tus fondos.
- **Quien tenga la frase tiene tus fondos.** No hay contraseña, ni 2FA, ni soporte que lo impida. Puede vaciar tu wallet desde cualquier lugar del mundo, y las transacciones no se pueden revertir.

Todo lo que sigue se resume en dos objetivos que tiran en sentido contrario: que **tú** no la pierdas nunca y que **nadie más** la vea jamás.

## Papel o metal

### Papel

La mayoría de wallets traen una tarjeta para apuntar las palabras. Es gratis y suficiente para empezar, con tres condiciones: escríbelas **a mano**, con bolígrafo de tinta permanente y letra clara (comprueba que cada palabra está en la lista oficial y en el orden correcto), y guarda la tarjeta en una funda que la proteja de la humedad.

Su punto débil es evidente: el papel no sobrevive a un incendio ni a una inundación, y la tinta se degrada con los años.

### Placas de metal

Para cantidades importantes, lo recomendable es grabar la frase en una **placa de acero inoxidable**. Hay dos tipos:

- **Placas para estampar o punzonar**, en las que marcas las letras con un punzón y un martillo. Son las más resistentes.
- **Sistemas de letras o fichas** que se colocan en ranuras. Son más cómodos, pero en las pruebas pueden soltarse piezas si la placa se deforma.

Jameson Lopp, que lleva años sometiendo estas placas a pruebas de resistencia, las calienta a unos **1.100 °C** porque, según explica, es la temperatura que conviene aguantar para sobrevivir a un incendio doméstico. Ojo con el material: el aluminio se funde a unos 660 °C, así que elige **acero inoxidable**.

Un truco útil: en la lista BIP-39 en inglés, **las cuatro primeras letras identifican cada palabra sin ambigüedad**, así que muchas placas solo tienen espacio para cuatro letras por palabra.

### Comprueba tu copia

Una copia con una sola letra mal escrita puede ser inútil justo cuando la necesites. Trezor y Keystone permiten **comprobar el respaldo** desde el propio dispositivo sin mover fondos. Hazlo justo después de crear la wallet y después de pasar las palabras a metal.

## Dónde guardarla

- **Lejos del dispositivo.** Si un ladrón se lleva la wallet y la frase en la misma caja, la protección del PIN ya no sirve de nada.
- **En un lugar discreto, sin etiquetas.** Nada de sobres que pongan «bitcoin» o «contraseñas».
- **En una bolsa con precinto de seguridad.** Son baratas y te permiten saber si alguien ha abierto tu copia.
- **Una segunda copia en otro lugar**, por ejemplo en casa de un familiar de confianza o en una caja de seguridad bancaria. Así un incendio o un robo en tu casa no se lleva las dos. Si usas una caja de seguridad, infórmate antes de las condiciones y los horarios de acceso, que varían mucho entre España y cada país de Latinoamérica.

## Varias copias sin multiplicar el riesgo

Cada copia completa es una llave completa: **dos copias en dos lugares** suelen ser un buen equilibrio. Más copias reducen el riesgo de perderla, pero aumentan el de que alguien la encuentre.

Un error muy extendido es **partir la frase por la mitad**, por ejemplo 12 palabras en un sitio y 12 en otro. Es mala idea: quien encuentre una mitad tiene que adivinar muchas menos palabras, y si pierdes una de las dos partes, pierdes los fondos.

Si quieres repartir la frase de verdad, usa un respaldo **Shamir**: Trezor (Multi-share Backup) y Keystone lo permiten. Por ejemplo, creas 3 partes y necesitas 2 cualesquiera para recuperar la wallet. Cada parte sola no revela nada, y puedes perder una sin perder tus fondos. Te explicamos cómo lo hace cada marca en [Trezor vs Keystone](/2026/12/16/trezor-vs-keystone/).

## Los errores que vacían wallets

- **Hacerle una foto.** Las fotos se sincronizan solas con iCloud, Google Fotos o OneDrive, y quedan expuestas si alguien entra en tu cuenta o en tu móvil.
- **Guardarla en la nube, en el correo o en una app de notas.** Por el mismo motivo: tu seguridad pasa a depender de la de una cuenta online.
- **Guardarla en un gestor de contraseñas.** Son buenos para contraseñas, que puedes cambiar. Tu frase semilla no se puede cambiar: si el gestor o tu cuenta se ven comprometidos, has perdido el control de tus fondos.
- **Escribirla en el ordenador o el móvil**, aunque sea para «guardarla un momento» o para pasarla a otra wallet. El malware que roba criptomonedas busca precisamente eso. La frase solo se escribe en la pantalla de tu wallet de hardware.
- **Dársela a «soporte».** Ningún fabricante, exchange ni wallet te la pedirá nunca. En 2025 y 2026 se han enviado **cartas en papel** que suplantaban a Trezor y Ledger y pedían escanear un código QR para una supuesta «verificación obligatoria»; el QR llevaba a una web falsa que pedía la frase. Desconfía también de llamadas, correos y mensajes por Telegram, WhatsApp o X.
- **Usar una frase que no generaste tú.** Si un dispositivo llega con una frase ya escrita, o te la da el vendedor, es una estafa. Compra siempre en la **tienda oficial**: en 2026 aparecieron dispositivos manipulados vendidos por revendedores, como te contamos en [Trezor vs Keystone](/2026/12/16/trezor-vs-keystone/).
- **Escribirla en una web «para comprobar si es correcta».** Ninguna web legítima te lo pedirá.

## Una nota sobre la passphrase

Las wallets de hardware permiten añadir una **passphrase**: una palabra extra que, junto con tu frase semilla, abre una wallet distinta. Protege tus fondos aunque alguien encuentre tu frase, pero si la olvidas, no hay forma de recuperarlos. Le dedicaremos un sábado de seguridad propio.

## Qué hacer si crees que tu semilla está expuesta

Si alguien ha podido verla (la fotografiaste, la escribiste en una web, la encontraste fuera de su sitio o tu dispositivo era sospechoso), da por hecho que está comprometida y **actúa ya**:

1. **Crea una wallet nueva con una frase nueva.** Restablece tu wallet de hardware o usa otra, genera una frase nueva y guárdala y compruébala como te hemos explicado. Restablecer el dispositivo con la **misma** frase no sirve de nada.
2. **Mueve todos tus fondos** a las direcciones de la wallet nueva, empezando por las cantidades más grandes. En redes como Ethereum necesitarás un poco de ETH para pagar las comisiones. Copia cada dirección desde la pantalla de «Recibir» de la wallet nueva, nunca del historial: te explicamos por qué en [address poisoning](/2026/12/14/que-es-address-poisoning/).
3. **Destruye las copias antiguas** cuando hayas terminado.
4. **Si ya te han robado, denuncia**: en España, ante la Policía Nacional o la Guardia Civil; en Latinoamérica, ante la unidad de delitos informáticos de tu país. Y desconfía de los «servicios de recuperación» que prometen devolverte los fondos a cambio de un pago: son una segunda estafa.

> ⚠️ *Este post es únicamente educativo y no constituye asesoramiento financiero ni legal. Siempre haz tu propia investigación y, si has sufrido un robo, acude a las autoridades de tu país.*

## Conclusión

Tu frase semilla es la llave de todos tus fondos: el dispositivo se puede reemplazar, la frase no. **Escríbela a mano, pásala a metal si guardas cantidades importantes, comprueba la copia y guárdala en dos lugares distintos**, lejos de la wallet. Nunca le hagas una foto, nunca la escribas en un ordenador ni en una web y nunca se la des a nadie.

Si todavía no tienes una wallet de hardware, Trezor tiene ofertas de hasta un 40 % hasta el 5 de enero de 2027. Si dudas entre una y otra, tienes las diferencias en [Trezor vs Keystone](/2026/12/16/trezor-vs-keystone/).

---

*Aviso de afiliado: este artículo contiene enlaces de afiliado a Trezor y Keystone. Si usas estos enlaces, recibimos una pequeña comisión sin coste adicional para ti. Solo recomendamos servicios que consideramos de calidad.*

*Este contenido es meramente informativo y no constituye asesoramiento financiero. Invertir en criptomonedas conlleva riesgos.*
