# Manifiesto de Zalty OS

**Prevalencia terminológica del 08-12-2026:** [definiciones vigentes de las cuatro propiedades](../docs/identidad/07-xgnuped.md). Las expresiones históricas «compatibilidad conmutativa» y «conmutación de distribuciones» describen perfiles admitidos y posibles focos de intervención, no la definición general de conmutativa. La compatibilidad con comunidades sobre el kernel común corresponde al objetivo distributivo. La exclusión inicial de conmutación entre perfiles no significa prohibición de todo mantenimiento o escalado autorizado. No se altera el conjunto experimental, sus recursos /LoaD/ ni se da por demostrada la compatibilidad.

> [Zalty OS](readme.md) · [Componentes](components/README.md) · [Fases de implementación](fases/readme.md) · [Manifiesto maGNUx](../docs/manifesto/01-manifiesto.md) · [Inicio](../README.md)

**Fecha:** 2 de diciembre de 2026. **Estado:** declaración de intenciones y programa experimental; no certificación de una distribución ya operativa.

**Desarrollo asociado:** [Reingeniería de la inicialización y cuatro demonios constitutivos](reingenieria/README.md). Este programa conserva la identidad única inicial y la exclusión conmutativa declarada en este manifiesto.

**Precisión aprobada 05-12-2026:** [Zalackware Rn](zalackware/README.md) denomina la construcción experimental pública; Zalty OS es el nombre de destino tras el cierre acreditado. Las declaraciones previas de distribución experimental se leen como horizonte, no como release existente. Se mantiene la identidad única y el programa Slackware–Portage.

## 1. Identidad propia

Zalty OS nace como la distribución GNU/Linux experimental destinada a materializar y contrastar la arquitectura maGNUx. Su intención inicial es componer un sistema de identidad propia sobre una base de procedencia Slackware, incorporando Portage de Gentoo como motor de construcción y gestión del software, conforme a una política de integración propia.

No se pretende instalar dos distribuciones completas sobre una misma raíz ni confundir sus autoridades de mantenimiento. Zalty OS deberá constituir una identidad sistémica única, aunque se nutra de varias comunidades. La convivencia de Slackware y Gentoo es una intención de desarrollo, no una compatibilidad ya acreditada.

## 2. La propiedad distributiva de xGNUpeD

La primera materialización que se propone estudiar es la propiedad distributiva de xGNUpeD: integrar una pluralidad de procedencias de software dentro de una identidad sistémica única.

Slackware aporta el fundamento inicial que se pretende estudiar y aprovechar. Gentoo aporta Portage y su ecosistema de recetas de construcción, resolución de dependencias y especialización de compilaciones. Zalty deberá determinar cómo integrar ambos sin asumir que todos los paquetes, versiones, dependencias o configuraciones son intercambiables.

xGNUpeD deberá aportar a Dernel los anclajes necesarios para representar las actualizaciones híbridas. Dernel establecerá las condiciones administrativas y contractuales de su integración. Trilobytes podrá asesorar al usuario final a partir de esos anclajes y condiciones. El usuario instalará y administrará Zalty OS, sin verse obligado a resolver manualmente las discrepancias entre las fuentes. La transparencia operativa no exige ocultar su procedencia ni sus riesgos.

Se plantea abstraer este problema en un programa especializado. Su finalidad es hacer gobernable la coexistencia de fuentes, no sustituir necesariamente sus gestores de paquetes ni conceder a xGNUpeD las competencias de ADMIN.

## 3. Términos de trabajo

| Frente | Intención experimental |
|---|---|
| Base Slackware | Establecer una base mínima reproducible y conocer su estado y propiedad de archivos. |
| Portage de Gentoo | Contrastar su incorporación aislada y su capacidad de construir paquetes destinados a Zalty. |
| Identidad y procedencia | Reconocer equivalencias sin confundir paquetes de distinto origen o significado. |
| Anclajes distributivos | Representar versiones, dependencias, ABI, archivos, procedencia, opciones de compilación y estado de mantenimiento. |
| Gobierno administrativo | Proporcionar a Dernel la información necesaria para determinar qué operaciones están legitimadas. |
| Asesoramiento | Permitir que Trilobytes comunique al usuario planes, conflictos, decisiones y evidencias de las actualizaciones híbridas. |
| Validación | Contrastar compatibilidad, integridad, reproducibilidad y recuperación antes de ejecutar cambios sobre un sistema real. |

Como secuencia técnica inicial se propone inventariar y contrastar las fuentes en solo lectura, elaborar planes de actualización y ensayar su ejecución en entornos aislados antes de introducirla en una raíz operativa. No deberán actuar dos gestores sobre los mismos archivos críticos sin una delimitación efectiva de autoridad y un plan de recuperación. Esta secuencia es una propuesta de ingeniería revisable, no una arquitectura de implementación cerrada.

El programa deberá poder comenzar a investigarse sin depender de Alfabeth. Las tareas formalizables podrán automatizarse mediante máquinas especializadas; la futura inferencia sistémica no sustituye la necesidad de pruebas.

## 4. Apertura a otras comunidades: Debian

Zalty OS no declara una dependencia exclusiva de Slackware y Gentoo. Queda abierta la posibilidad de incorporar capacidades, herramientas o partes de los ecosistemas de otras comunidades GNU/Linux, siempre que resulte técnica y contractualmente legítimo.

Debian constituye un ejemplo de ese horizonte, especialmente en lo relativo a su ecosistema de catálogo, descubrimiento, distribución y tienda de aplicaciones. Se investigará qué elementos pueden aprovecharse o asociarse a Zalty sin perder su identidad ni comprometer la coherencia de su sistema. No se presupone una tienda Debian concreta, la incorporación directa de paquetes DEB al sistema raíz, la adopción de APT como autoridad adicional ni una integración ya decidida.

Las aportaciones externas deberán respetar sus licencias originales y las condiciones de sus respectivas comunidades. No se implica colaboración oficial con ninguna de ellas.

## 5. Mapa conmutativo y alcance de la exclusión

La propiedad distributiva no equivale a la conmutativa. La primera permite estudiar la composición de una identidad a partir de múltiples procedencias; la segunda pertenece al horizonte de operación entre identidades o contextos distributivos diferenciados conforme al marco de maGNUx.

En la fase inicial Zalty OS será un sistema de identidad única. La propiedad conmutativa permanecerá inactiva mientras no existan otras identidades operativas sobre las cuales conmutar. Incorporar herramientas de una comunidad no constituye por sí solo conmutación.

**Ubuntu y sus distribuciones derivadas quedan excluidas expresamente del mapa conceptual de las propiedades conmutativas de Zalty OS.** Esta exclusión no se extiende automáticamente a Debian ni constituye una prohibición general de estudiar, citar o reutilizar software que pueda aparecer también en Ubuntu bajo una licencia compatible. Delimita el horizonte conmutativo del proyecto.

Slackware, Gentoo y Arch Linux conservan su condición de referencias de investigación en el horizonte previo de maGNUx, sin que ello acredite su conmutación operativa. Debian se contempla inicialmente por su ecosistema de aplicaciones; su eventual incorporación como identidad conmutable requeriría una decisión posterior.

### Adhesión voluntaria y convención Z

El horizonte conmutativo se dirige a comunidades interesadas voluntariamente en participar en maGNUx. Sus variantes acreditadas incorporarán Z como sufijo del nombre propio de la distribución (por ejemplo, ArchZ Linux o VoidZ Linux), no de la denominación genérica Linux. Véase [Ecosistema maGNUx — adhesión voluntaria y convención nominal Z](ECOSISTEMA-Z.md). Los ejemplos no acreditan adhesiones reales.

## 6. Competencias y desarrollo

- [xMETUpeD](components/xMETUpeD/README.md): interfaz del ámbito ROOT.
- [xGNUpeD](components/xGNUpeD/README.md): ámbito COMM, mediación distributiva y anclajes.
- [Dernel](components/Dernel/README.md): ámbito ADMIN, legitimidad y administración.
- [Trilobytes](components/Trilobytes/README.md): representación, coherencia y asesoramiento al usuario.

El código de estos componentes se desarrollará en sus espacios propios. El [laboratorio de arranque](initramfs/README.md) conserva su cometido y no queda sustituido por este manifiesto.

**maGNUx declara; Zalty OS integra y ensaya.** La pluralidad de fuentes no debe confundirse con pluralidad de autoridades sobre un mismo recurso.

### Ruta de desarrollo: soporte técnico

Zalty OS ensayará un modelo de mantenimiento en el que el usuario puede elegir proveedor. El soporte puede remunerarse sin cerrar el software ni reservar el acceso a un fabricante. La primera prueba es que dos equipos independientes puedan resolver el mismo fallo con permisos acotados, sin compartir credenciales y dejando evidencia para el relevo. Véase la [ruta de desarrollo y su criterio de aceptación](reingenieria/README.md#7-ruta-de-desarrollo-soporte-técnico-sin-proveedor-cautivo).

## 7. Procedencia y referencias

La elección de Slackware y Portage, la identidad única inicial, los anclajes xGNUpeD–Dernel para el asesoramiento de Trilobytes, la apertura a Debian y la exclusión conmutativa de Ubuntu y sus derivadas son decisiones e intenciones del autor. La secuencia de pruebas, los ejemplos de metadatos y las cautelas de integración constituyen una formalización técnica propuesta por el asistente; están sujetas a contraste.

Referencias internas: [identidad xGNUpeD y sus cuatro propiedades](../docs/identidad/07-xgnuped.md), [horizonte de identidad en transformación](../docs/manifesto/05-horizonte-identidad-temporal.md), [laboratorios](../docs/laboratorios/README.md), [política de licencia e inferencia](../LICENSING-AI.md).

Referencias de estudio externas: [Slackware](https://www.slackware.com/), [Gentoo](https://www.gentoo.org/), [Debian](https://www.debian.org/). La elección de versiones, herramientas de catálogo y mecanismos de integración queda pendiente de experimentación.

## Precisión constitutiva posterior — servicios 02 (05-12-2026)

El [corpus de servicios 02](components/servicios-02/README.md) desarrolla la distinción entre origen constitutivo y alcance transversal: Zortage/xuped 02 nace en ROOT como primer servicio consumidor de la semiosis declarada por xMETUpeD; los repositorios propios de cada estrato están regulados por contratos. Esto rectifica la adscripción inicial del mecanismo general de mantenimiento a COMM, sin suprimir la propiedad distributiva de xGNUpeD ni el programa Slackware–Portage. La configuración de ADMIN no convierte a Dernel en autoridad universal de repositorios. El marco de ingeniería ADMIN y la sesión DEV desarrollan el arquetipado del software mediante plantillas y [contratos derivados](../docs/relaciones/derivacion-contractual.md). Nombres, realizaciones y ensayos pendientes se distinguen en el registro del corpus.
