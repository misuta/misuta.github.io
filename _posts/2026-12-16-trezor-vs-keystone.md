---
layout: post
title: "Trezor vs Keystone: qué wallet de hardware elegir"
date: 2026-12-16 06:00:00 +0100
categories: comparativa
tags: [trezor, keystone, wallets, hardware-wallet, autocustodia, seguridad, comparativa, bitcoin, criptomonedas]
author: Yukio Mizuta
description: "Trezor vs Keystone: USB y Bluetooth frente a QR air-gapped, pantallas, respaldo Shamir, criptos compatibles e incidentes de 2026. Cuál encaja contigo."
image: /assets/images/trezor-vs-keystone.webp
faq:
  - question: "¿Qué diferencia hay entre Trezor y Keystone?"
    answer: "Sobre todo la forma de conectarse. Trezor se conecta por USB-C (el Safe 7 también por Bluetooth) y se gestiona con la app Trezor Suite. El Keystone 3 Pro es air-gapped por defecto: firma las transacciones mediante códigos QR que lee con su cámara, sin cables ni conexiones inalámbricas. Si lo prefieres, también puede firmar por USB. Funciona con su app Keystone Nexus y con wallets como MetaMask, Rabby o Sparrow."
  - question: "¿Es más seguro un Keystone por ser air-gapped?"
    answer: "El modo air-gapped elimina el cable como vía de ataque, pero eso no lo hace automáticamente más seguro. Las dos marcas guardan las claves en chips de seguridad, publican su firmware como código abierto y te muestran la dirección completa en pantalla antes de firmar. En la práctica, tus hábitos importan más: dónde compras el dispositivo, cómo guardas la frase semilla y si compruebas cada dirección."
  - question: "¿Qué pasó con Trezor y Keystone en 2026?"
    answer: "Las dos sufrieron filtraciones de datos de clientes (nombres, contactos y direcciones de envío), pero ninguna afectó a las frases semilla ni a las claves privadas, según las propias empresas. Keystone comunicó además el robo de la clave con la que verifica que sus dispositivos son auténticos, y Trezor confirmó implantes espía en tres Safe 5 vendidos por un revendedor de Indonesia. Te lo contamos en detalle en el artículo."
  - question: "¿Qué wallet de hardware es mejor para empezar?"
    answer: "Si quieres lo más sencillo y barato, el Trezor Safe 3. Si buscas una pantalla grande y la opción de firmar sin cables, el Keystone 3 Pro. Si ya usas MetaMask o Rabby para DeFi, las dos te sirven. Elijas la que elijas, cómprala en la tienda oficial del fabricante."
  - question: "¿Puedo comprar Trezor o Keystone desde España o Latinoamérica?"
    answer: "Sí. Las dos marcas venden desde sus tiendas oficiales y envían a España, el resto de Europa y la mayoría de los países de Latinoamérica. Fuera de la Unión Europea puede haber aranceles o impuestos de importación, que dependen de cada país. Evita los revendedores no autorizados y los marketplaces."
---

Si leíste nuestro post sobre [address poisoning](/2026/12/14/que-es-address-poisoning/), ya sabes que una de las mejores defensas es comprobar la dirección en la pantalla de una wallet de hardware antes de firmar. Pero ¿cuál elegir? **Trezor** y **Keystone** son las dos marcas que recomendamos en el blog, y las dos son de código abierto, pero se parecen menos de lo que crees: una se conecta por cable (o Bluetooth) y la otra puede firmar con códigos QR, sin ninguna conexión. Además, las dos han sufrido incidentes en 2026 que debes conocer antes de comprar. Hoy las ponemos cara a cara, estés en España, Europa o Latinoamérica.

<!--more-->

> **Aviso de afiliado:** Este artículo contiene enlaces de afiliado a Trezor y Keystone. Si compras a través de ellos, recibimos una pequeña comisión sin coste adicional para ti. Esto nos ayuda a mantener el blog. Gracias por tu apoyo. 🙏

## Los modelos actuales

**Trezor** (de la empresa checa SatoshiLabs) vende hoy tres modelos de la familia Safe, cada uno también en versión solo Bitcoin:

- **Safe 3:** el modelo de entrada. Pantalla pequeña monocroma y dos botones físicos.
- **Safe 5:** pantalla táctil a color de 1,54 pulgadas con respuesta háptica.
- **Safe 7:** el más avanzado, lanzado en octubre de 2025. Pantalla táctil de 2,5 pulgadas, batería, carga inalámbrica, Bluetooth además de USB-C y un segundo chip de seguridad, el TROPIC01, que Trezor presenta como un elemento seguro abierto y auditable.

**Keystone** vende un único modelo, el **Keystone 3 Pro**: pantalla táctil de 4 pulgadas, cámara para leer códigos QR, lector de huella y tres chips de seguridad. Sus modelos anteriores (Essential y Pro) ya no se venden.

## Trezor vs Keystone: comparativa directa

| Característica | Trezor (Safe 3 / 5 / 7) | Keystone 3 Pro |
| --- | --- | --- |
| **Conexión** | USB-C; el Safe 7 también Bluetooth | Air-gapped por QR por defecto; también puede firmar por USB |
| **Chip de seguridad** | Elemento seguro certificado; el Safe 7 añade el TROPIC01 | Tres chips de seguridad |
| **Código abierto** | Firmware abierto | Firmware abierto |
| **Pantalla** | De 0,96" monocroma (Safe 3) a 2,5" táctil (Safe 7) | 4" táctil a color |
| **Batería** | Solo el Safe 7 | Sí, integrada y recargable |
| **Software** | Trezor Suite (escritorio y móvil) y wallets como MetaMask o Rabby | Keystone Nexus (móvil) y wallets como MetaMask, Rabby o Sparrow |
| **Respaldo** | 20 palabras (Single-share) o Multi-share (Shamir); también 12 o 24 palabras | 12 o 24 palabras, o Shamir |
| **Firmware solo Bitcoin** | Sí, en modelos específicos | Sí, firmware intercambiable |
| **Precio orientativo** | Desde la gama de entrada (Safe 3) hasta la alta (Safe 7) | Gama media |

## Conexión: cable y Bluetooth frente a códigos QR

Es la diferencia de fondo.

Con **Trezor** conectas el dispositivo por USB-C a tu ordenador o móvil y lo gestionas desde **Trezor Suite**. El **Safe 7** también funciona por Bluetooth, cómodo si lo usas con el móvil. El canal de comunicación está cifrado y las claves nunca salen del dispositivo, pero hay un vínculo físico o inalámbrico con un equipo conectado a internet.

El **Keystone 3 Pro** es **air-gapped por defecto**: firma vía código QR. Tu wallet en el móvil o el ordenador te muestra un QR con la transacción, el Keystone lo lee con su cámara, la muestra en su pantalla para que la revises y te devuelve otro QR con la firma. En ese modo no hay cable de datos ni Bluetooth de por medio. Su modelo 3 Pro también habilita firmar por USB si lo prefieres, aunque el modo air-gapped es el más seguro.

¿Es mejor una que otra? El modo air-gapped quita una vía de ataque, pero el cable no es el punto débil habitual: casi todos los robos llegan por una frase semilla mal guardada, una dirección falsa o un dispositivo manipulado antes de llegar a tus manos.

## Pantalla y verificación de direcciones

Aquí se nota la conexión con el address poisoning. Una wallet de hardware te enseña la **dirección de destino completa** en su propia pantalla antes de firmar, así que un malware en tu ordenador no puede cambiarla sin que lo veas.

- La pantalla de 4 pulgadas del **Keystone** muestra la dirección completa y los detalles de la transacción con mucha holgura, algo útil si interactúas con DeFi y quieres leer qué estás firmando.
- En **Trezor** depende del modelo: el Safe 3 tiene una pantalla pequeña que te obliga a leer la dirección por partes; el Safe 5 y, sobre todo, el Safe 7 la muestran con mucha más comodidad.

Recuerda: el dispositivo no sabe si la dirección es la correcta, solo te enseña la que has pegado. Compárala siempre con la de la fuente.

## Criptos compatibles y software

Las dos marcas cubren Bitcoin, Ethereum y sus tokens, redes EVM como Arbitrum o Base, Solana, Cardano, XRP y muchas más. Lo que cambia es cómo trabajas con ellas:

- **Trezor** gira en torno a **Trezor Suite**, su app de escritorio y móvil, donde ves tus saldos, envías y recibes. Para DeFi lo conectas a MetaMask, Rabby y otras wallets compatibles.
- **Keystone** tiene su propia app móvil, **Keystone Nexus**, para ver saldos, enviar y recibir. Además funciona como firmante de otras wallets, como **MetaMask**, **Rabby** o **Sparrow** (para Bitcoin).

Si te interesa la privacidad: Keystone admite Zcash en modo transparente con su firmware multimoneda, pero el ZEC blindado solo con su firmware **Cypherpunk**. Te explicamos la diferencia en [Zcash vs Monero](/2026/11/18/zcash-vs-monero/).

## Respaldo, passphrase y Shamir

Las dos marcas permiten una **passphrase** (una palabra extra que crea una wallet oculta) y un respaldo **Shamir**, que divide tu frase de recuperación en varias partes de modo que necesites, por ejemplo, 2 de 3 para recuperar la wallet.

- **Trezor** usa por defecto una copia de 20 palabras (**Single-share Backup**) que puedes ampliar más adelante a **Multi-share Backup** (su nombre para Shamir) sin mover tus fondos. También admite las clásicas frases de 12 o 24 palabras.
- **Keystone** usa por defecto la frase estándar de 12 o 24 palabras y ofrece Shamir como opción al crear la wallet. Además, tiene funciones antimanipulación: si detecta un intento de ataque físico, borra sus datos.

Si te planteas el multisig (varias wallets que firman juntas), las dos funcionan con coordinadores como Sparrow, y combinar un Trezor y un Keystone es una forma de no depender de un solo fabricante.

## Los incidentes de 2026

Las dos marcas han sufrido incidentes este año. Te contamos lo que comunicó cada empresa, porque afecta a cómo y dónde deberías comprar.

### Trezor

- **Agosto:** su proveedor de envíos **ShipMonk** sufrió un acceso no autorizado. Según Trezor, quedaron expuestos los datos de contacto y envío de 80.689 clientes.
- **Septiembre:** un atacante entró en **Brevo**, el servicio de correo de su boletín, y envió correos de phishing desde un dominio de Trezor. Brevo confirmó que se exportaron unas 347.000 direcciones de correo.
- **Octubre y noviembre:** Trezor confirmó que tres **Safe 5** comprados a **CryptoBilis**, un revendedor de Indonesia, llevaban una placa añadida capaz de copiar lo que se muestra o se introduce en la pantalla, incluidas las palabras de recuperación. Según Ledger, el mismo revendedor ya había distribuido dispositivos Ledger manipulados. Trezor publicó el firmware **2.13.1**, que impide que esos implantes capturen datos, ofreció reemplazos a quienes compraron a CryptoBilis desde marzo de 2026 y redujo su red de revendedores. Según la empresa, ningún afectado ha denunciado pérdidas de fondos.
- **Noviembre:** otro proveedor de envíos, **Skladon**, sufrió una filtración que afectó a unos 27.000 pedidos hechos entre el 9 de agosto y el 7 de noviembre.

### Keystone

- **Octubre:** el 20 de octubre Keystone detectó un acceso no autorizado a su web oficial, a través de una herramienta de terceros. Según la empresa, el atacante obtuvo 25.964 registros de compradores de 2024 a 2026 (nombres, contactos, direcciones de envío y pedidos), además de datos de compras sin completar. Keystone prometía borrar esos datos a los 180 días y reconoció que su herramienta de borrado automático no funcionó como debía.
- El 26 de octubre comunicó algo más grave: el atacante también obtuvo la **clave WebAuth** con la que su web comprueba si un dispositivo es auténtico. Esa clave se graba en fábrica y no se puede cambiar, así que un falsificador podría fabricar dispositivos que superen esa comprobación. Keystone anunció que destruirá las 18.835 unidades de su inventario con la clave antigua, que fabricará con una clave nueva y que, mientras tanto, vende en preventa.
- Según Keystone, la clave no interviene en la generación de la frase semilla, las claves privadas ni la firma de transacciones, así que los dispositivos auténticos siguen siendo seguros. Si recibiste tu Keystone después del 20 de octubre, la empresa pide que contactes con su soporte para verificarlo antes de usarlo.

### Qué significa para ti

Ninguno de estos incidentes expuso frases semilla ni claves privadas, según las propias empresas. Los riesgos reales son dos: **phishing** dirigido a clientes cuyos datos se filtraron y **dispositivos manipulados** o falsificados.

- Compra **solo en la tienda oficial** del fabricante, nunca a revendedores desconocidos ni en marketplaces.
- Si vas a comprar un Keystone, comprueba antes en su web el estado de los envíos con la clave nueva.
- Desconfía de cualquier llamada, correo o carta que te ofrezca un reemplazo, una devolución o una «actualización urgente».
- **Nunca** escribas tu frase semilla en un dispositivo que no hayas pedido tú, ni la compartas con nadie que diga ser del soporte.

## Precio y envío

Sin entrar en cifras, que cambian con las ofertas: el **Safe 3** es la opción más económica, el **Keystone 3 Pro** está en la gama media, cerca del **Safe 5**, y el **Safe 7** es el más caro. Trezor tiene ofertas de hasta un 40 % hasta el 5 de enero de 2027.

Las dos marcas envían desde sus tiendas oficiales a **España, el resto de Europa y la mayoría de los países de Latinoamérica**. Fuera de la Unión Europea puede haber aranceles o impuestos de importación, que dependen de cada país.

> ⚠️ *Este post es únicamente educativo y no constituye asesoramiento financiero. Siempre haz tu propia investigación antes de comprar o invertir.*

## ¿Cuándo encaja cada una?

**Trezor encaja si:**

- Buscas la opción más sencilla y barata para empezar (Safe 3)
- Quieres una app propia también en el escritorio (Trezor Suite), no solo en el móvil
- Quieres el respaldo Multi-share de Trezor y ampliarlo cuando quieras
- Te interesa el Bluetooth y la batería del Safe 7 para usarlo con el móvil

**Keystone encaja si:**

- Quieres poder elegir entre firmar por QR, sin cables, o por USB
- Usas DeFi a menudo con MetaMask o Rabby y quieres leer cada transacción en una pantalla grande
- Valoras funciones como el lector de huella o el firmware intercambiable (multimoneda o solo Bitcoin)

Si quieres comparar más opciones, tienes nuestra guía de [mejores wallets](/2026/04/13/Mejores-Wallets-de-Bitcoin-en-2026-Guia-para-Principiantes/). Y no, no incluimos Ledger entre nuestras recomendaciones.

## Conclusión

**Trezor** y **Keystone** resuelven el mismo problema con filosofías distintas. Trezor apuesta por una gama amplia, una app propia y la comodidad del cable o el Bluetooth; Keystone, por la firma air-gapped con códigos QR (con USB como alternativa) y una pantalla grande para revisar lo que firmas. Las dos son de código abierto y guardan tus claves en chips de seguridad, y las dos han tenido incidentes en 2026 que no afectaron a las claves de sus usuarios, pero que dejan una lección clara: compra siempre en la tienda oficial y verifica tu dispositivo.

Puedes ver los modelos actuales en las webs de [Trezor](https://affil.trezor.io/aff_c?offer_id=399&aff_id=10383) y [Keystone](https://keyst.one/?rfsn=6408359.378bf2&utm_source=refersion&utm_medium=affiliate&utm_campaign=6408359.378bf2).

Y si todavía guardas parte de tus criptos en un exchange, te explicamos paso a paso cómo [proteger tu cuenta de Kraken](/2026/12/18/como-proteger-tu-cuenta-de-kraken/).

---

*Aviso de afiliado: este artículo contiene enlaces de afiliado a Trezor y Keystone. Si usas estos enlaces, recibimos una pequeña comisión sin coste adicional para ti. Solo recomendamos servicios que consideramos de calidad.*

*Este contenido es meramente informativo y no constituye asesoramiento financiero. Invertir en criptomonedas conlleva riesgos.*
