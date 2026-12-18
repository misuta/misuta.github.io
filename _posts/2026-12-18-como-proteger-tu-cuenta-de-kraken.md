---
layout: post
title: "Cómo proteger tu cuenta de Kraken (2026): passkeys y GSL"
date: 2026-12-18 06:00:00 +0100
categories: [guia]
tags: [kraken, seguridad, 2fa, passkeys, global-settings-lock, address-poisoning, autocustodia, guia]
description: "Protege tu cuenta de Kraken en 7 pasos: correo exclusivo, passkeys, Master Key, 2FA de retiros, Global Settings Lock y cómo detectar el soporte falso."
image: /assets/images/como-proteger-tu-cuenta-de-kraken.webp
author: Yukio Mizuta
faq:
  - question: "¿Cuál es el 2FA más seguro para Kraken?"
    answer: "Una passkey. A diferencia de los códigos de una app de autenticación, una passkey solo funciona en el sitio real de Kraken, así que no puedes introducirla por error en una web falsa ni dictársela a un estafador. Kraken permite registrar hasta cinco; te recomendamos tener al menos dos, en dispositivos distintos."
  - question: "¿Qué es el Global Settings Lock (GSL) de Kraken?"
    answer: "Es un bloqueo que impide cambiar los ajustes de la cuenta y las direcciones de retiro, aunque alguien consiga entrar. Para quitarlo hay que esperar el periodo de desbloqueo que elegiste al activarlo, salvo que tengas una Master Key, que permite desactivarlo al momento. Ni el soporte de Kraken puede acortar esa espera."
  - question: "¿Para qué sirve la Master Key de Kraken?"
    answer: "Impide que alguien restablezca tu contraseña aunque controle tu correo, sirve de respaldo de tu 2FA de inicio de sesión y permite desactivar el GSL al instante. Configúrala con un método distinto del que usas para iniciar sesión y actívala antes que el GSL."
  - question: "¿Kraken tiene lista blanca de direcciones de retiro?"
    answer: "En la práctica, sí: solo puedes retirar criptomonedas a direcciones que hayas añadido y confirmado antes. Si las añades desde un dispositivo que no es de confianza, Kraken te pide confirmarlas con un enlace por correo. Con el Global Settings Lock activado, esa lista queda congelada y nadie puede añadir direcciones nuevas."
  - question: "¿El soporte de Kraken me puede pedir la contraseña o acceso remoto?"
    answer: "No. Kraken afirma que su soporte nunca te pedirá la contraseña ni que instales software. Si alguien que dice ser de Kraken te pide eso, o te contacta por redes sociales o mensajería para «ayudarte», trátalo como una estafa y entra tú mismo en Kraken desde un marcador."
---

Esta semana la hemos dedicado a la seguridad. El lunes te explicamos el [address poisoning](/2026/12/14/que-es-address-poisoning/), la estafa de las direcciones que se parecen a la tuya, y el miércoles comparamos [Trezor y Keystone](/2026/12/16/trezor-vs-keystone/) para que elijas dónde guardar tus criptos a largo plazo. Hoy cerramos con la parte que más gente descuida: la cuenta del exchange. Si compraste con nuestra guía para [comprar Bitcoin en Kraken](/2026/04/14/como-comprar-bitcoin-en-kraken/) o cualquier otra de la serie, estos son los 7 ajustes que te recomendamos revisar hoy mismo, estés en España, Europa o Latinoamérica.

<!--more-->

> **Aviso de afiliado:** Este artículo contiene enlaces de afiliado a Kraken, Trezor y Keystone. Si abres una cuenta o compras a través de ellos, recibimos una pequeña comisión sin coste adicional para ti. Esto nos ayuda a mantener el blog. Gracias por tu apoyo. 🙏

## Por qué la seguridad de tu cuenta depende de ti

Kraken es uno de los exchanges más antiguos del mercado y tiene buena reputación en seguridad, pero la propia empresa lo dice claro en su guía: ninguna medida en su lado compensa una seguridad personal débil. La mayoría de las cuentas que se vacían no caen por un hackeo al exchange, sino por un correo comprometido, una contraseña reutilizada, un código 2FA tecleado en una web falsa o un «agente de soporte» que no lo era.

Los ajustes que te mostramos son los mismos en todos los países donde opera Kraken. Los nombres de los menús pueden variar un poco entre la web, la app de Kraken y Kraken Pro, y Kraken los cambia de vez en cuando, así que si no encuentras algo, búscalo en **Ajustes > Seguridad** (Settings > Security).

## Paso 1: Un correo solo para Kraken y una contraseña única

Quien controla tu correo puede pedir tu nombre de usuario, restablecer tu contraseña y aprobar acciones de tu cuenta. Por eso es el primer punto débil que hay que cerrar:

- **Usa un correo dedicado** a Kraken (o a tus exchanges), que no publiques en ningún sitio.
- **Protege ese correo** con una contraseña única y 2FA, a ser posible con passkey. Kraken recomienda además quitar tu número de teléfono de esa cuenta de correo, porque el SMS es la vía de los ataques de duplicado de SIM.
- **Contraseña de Kraken larga y única:** al menos 15 caracteres y que no uses en ninguna otra web. Lo más cómodo es un gestor de contraseñas, como 1Password o KeePass, que la genera y la recuerda por ti.

## Paso 2: Activa el 2FA de inicio de sesión con passkeys

El 2FA de inicio de sesión es, según Kraken, la función de seguridad más importante de tu cuenta. Puedes usar una app de autenticación (Google Authenticator, Authy…) o **passkeys**, y te recomendamos las passkeys:

- **No se pueden «pescar».** El navegador solo usa la passkey en el sitio real de Kraken. Un código de seis dígitos, en cambio, lo puedes teclear sin darte cuenta en una web falsa o dictárselo a un estafador por teléfono.
- **Puedes tener varias.** Kraken permite registrar hasta cinco: en tu móvil (con huella o cara), en tu gestor de contraseñas o en una llave física compatible con FIDO2, como una YubiKey. Añade al menos dos en dispositivos distintos, para no quedarte fuera si pierdes uno.
- **Si solo tienes SMS**, úsalo antes que nada, pero pásate a passkeys en cuanto puedas.

Lo encontrarás en **Ajustes > Seguridad**, en el apartado de 2FA de inicio de sesión.

## Paso 3: Configura una Master Key

La Master Key es la red de seguridad de todo lo demás:

- **Impide que restablezcan tu contraseña** aunque alguien controle tu correo: sin la Master Key, no hay reseteo.
- **Sirve de respaldo** de tu 2FA de inicio de sesión.
- **Desactiva el Global Settings Lock al instante** (lo vemos en el paso 5).

Kraken recomienda configurarla con un método **distinto** del de tu 2FA de inicio de sesión: por ejemplo, si inicias sesión con una llave física, usa para la Master Key una passkey en tu móvil. Está en **Ajustes > Seguridad > Ajustes avanzados > Master Key**.

## Paso 4: Protege los retiros y vigila tus direcciones

Aquí es donde se juega tu dinero:

- **Activa el 2FA de retiros** (Funding 2FA). Te pedirá un código o tu llave física cada vez que retires fondos. Ojo: este 2FA todavía no admite passkeys, así que Kraken recomienda una llave física; si no tienes, usa la app de autenticación. Activa también el 2FA para la API si usas claves API.
- **Usa tu libreta de direcciones como lista blanca.** En Kraken solo puedes retirar criptomonedas a direcciones que hayas añadido y confirmado antes. Si añades una desde un dispositivo que no es de confianza, te llega un correo con un enlace de confirmación (caduca en una hora) y otro para bloquear la cuenta si no fuiste tú.
- **Añade tus direcciones copiándolas de la fuente**, nunca del historial de transacciones. Es justo lo que explota el [address poisoning](/2026/12/14/que-es-address-poisoning/): una dirección falsa que empieza y termina igual que la tuya. Ponle a cada una una etiqueta clara («Trezor BTC», «Keystone ETH») y, a partir de ahí, retira siempre eligiéndola de la lista.

## Paso 5: Activa el Global Settings Lock (GSL)

El **Global Settings Lock** es la última línea de defensa: aunque alguien consiga tu contraseña y tu 2FA, no puede cambiar tus ajustes ni tus direcciones de retiro. Sin él, un atacante que entre en tu cuenta podría desactivar tu 2FA de retiros y añadir su propia dirección; con él, tu lista de direcciones queda congelada.

Cómo funciona:

- Se activa en **Ajustes > Seguridad > Ajustes avanzados > Global Settings Lock**, eligiendo un **periodo de desbloqueo** (entre 1 y 29 días; por defecto, 3).
- Para quitarlo, o lo haces al instante con tu **Master Key**, o esperas el periodo completo. Kraken te avisa por correo de cada intento de desbloqueo, para que te dé tiempo a reaccionar. **Ni el soporte de Kraken puede acortar esa espera.**
- Mientras está activo no puedes añadir ni cambiar tu 2FA ni tu Master Key, así que **configúralos antes** (pasos 2 y 3) y añade también las direcciones de retiro que vayas a usar.

Es especialmente útil si tienes un saldo alto o pasas temporadas sin entrar en tu cuenta.

## Paso 6: Revisa dispositivos, sesiones y claves API

Dedica cinco minutos cada cierto tiempo a revisar quién tiene acceso a tu cuenta:

- **Dispositivos y sesiones:** en la web y la app de Kraken, desde el icono de tu perfil > **Device Management** (en Kraken Pro, perfil > Seguridad > Device Management). Cierra cualquier sesión que no reconozcas.
- **Notificaciones por correo:** déjalas activadas, y actúa rápido ante cualquier aviso de seguridad que no esperabas.
- **Claves API:** si alguna vez conectaste Kraken a un bot, una app de impuestos o un portfolio tracker, borra las claves que ya no uses y da a las demás solo los permisos que necesiten. Una clave de solo lectura nunca debería poder retirar fondos.
- **Tu móvil también cuenta:** ponle PIN o biometría, no lo compartas y no instales apps fuera de las oficiales de Kraken (Kraken, Kraken Pro, Krak y Kraken Wallet).

## Paso 7: Aprende a reconocer el soporte falso

Las estafas de suplantación del soporte son de las más eficaces, en España y en Latinoamérica por igual. Estas reglas te protegen de casi todas:

- **El soporte de Kraken nunca te pedirá tu contraseña ni que instales software.** Si alguien te pide instalar AnyDesk, TeamViewer o cualquier programa de acceso remoto, cuelga.
- **Nunca dejes que otra persona cree o gestione una cuenta por ti**, aunque sea un familiar o un supuesto «asesor».
- **Entra siempre desde un marcador** de id.kraken.com/sign-in, no desde un resultado de Google: los anuncios de búsqueda falsos son una vía clásica de phishing.
- **Desconfía de quien te escriba primero** por Telegram, WhatsApp, X o un comentario en redes para «resolver un problema con tu cuenta». Si tienes una duda, contacta tú con Kraken desde su web.
- **Si un correo dice ser de Kraken**, no pulses sus enlaces: entra tú en la cuenta y comprueba si hay algún aviso real.

> ⚠️ **Si crees que alguien ha entrado en tu cuenta,** usa el enlace de bloqueo de los correos de seguridad de Kraken o contacta con su soporte desde la web oficial cuanto antes, cambia la contraseña de tu correo y revisa tus dispositivos y direcciones de retiro.

## Paso extra: no guardes en el exchange lo que no vas a mover

Con estos siete pasos, tu cuenta de Kraken queda mucho mejor protegida. Pero un exchange es un lugar para comprar y vender, no para guardar a largo plazo: lo que no vayas a mover en meses está más seguro en una wallet cuyas claves controles tú.

- **[Trezor](https://affil.trezor.io/aff_c?offer_id=399&aff_id=10383):** se conecta por USB-C (el Safe 7 también por Bluetooth) y se gestiona con Trezor Suite. Tiene ofertas de hasta un 40 % hasta el 5 de enero de 2027.
- **[Keystone](https://keyst.one/?rfsn=6408359.378bf2&utm_source=refersion&utm_medium=affiliate&utm_campaign=6408359.378bf2):** wallet air-gapped por defecto (firma vía código QR); su modelo 3 Pro también habilita firmar por USB si lo prefieres, aunque el modo air-gapped es el más seguro.

Si dudas entre las dos, tienes nuestra comparativa [Trezor vs Keystone](/2026/12/16/trezor-vs-keystone/), y más opciones en la guía de [mejores wallets](/2026/04/13/Mejores-Wallets-de-Bitcoin-en-2026-Guia-para-Principiantes/). Y añade la dirección de tu wallet de hardware a tu libreta de Kraken **antes** de activar el GSL.

## Conclusión

Proteger tu cuenta de Kraken no lleva más de media hora: un correo exclusivo y una contraseña única, passkeys para iniciar sesión, una Master Key, 2FA para los retiros, direcciones confirmadas y, para rematar, el Global Settings Lock. Con todo eso activo, aunque alguien consiga tu contraseña, lo tendrá muy difícil para llevarse tus fondos. Y lo que no vayas a mover, llévalo a tu propia wallet.

Mañana sábado estrenamos nuestros sábados de seguridad con una guía para guardar tu frase semilla sin errores.

¿Aún no tienes cuenta? Puedes abrirla en [Kraken usando este enlace](https://invite.kraken.com/JDNW/nmlddl67) y aplicar estos ajustes desde el primer día.

---

*Aviso de afiliado: este artículo contiene enlaces de afiliado a Kraken, Trezor y Keystone. Si usas estos enlaces, recibimos una pequeña comisión sin coste adicional para ti. Solo recomendamos servicios que consideramos de calidad.*

*Este contenido es meramente informativo y no constituye asesoramiento financiero. Invertir en criptomonedas conlleva riesgos.*
