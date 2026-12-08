# /LoaD/ — materialización de la compatibilidad conmutativa de xGNUpeD

**Prevalencia terminológica del 08-12-2026:** [definiciones vigentes de las cuatro propiedades](../identidad/07-xgnuped.md). Las expresiones históricas «compatibilidad conmutativa» y «conmutación de distribuciones» describen perfiles admitidos y posibles focos de intervención, no la definición general de conmutativa. La compatibilidad con comunidades sobre el kernel común corresponde al objetivo distributivo. La exclusión inicial de conmutación entre perfiles no significa prohibición de todo mantenimiento o escalado autorizado. No se altera el conjunto experimental, sus recursos /LoaD/ ni se da por demostrada la compatibilidad.

> [Notas](README.md) · [xGNUpeD](../identidad/07-xgnuped.md) · [Especificación técnica](../propuesta-tecnica/01-xgnuped-spec.md) · [Inicio](../../README.md)

**Fecha:** 28-11-2026. **Estado:** precisión constitutiva propuesta por el autor, con desarrollo técnico asistido por IA; no implementada ni comprobada.

## 1. Precisión del autor

El autor relaciona su concepción inicial de un directorio montado sobre la raíz del sistema, denominado /LoaD/, con la materialización de las compatibilidades pretendidas por xGNUpeD. La propiedad conmutativa delimita las distribuciones que una compilación concreta se propone admitir. Si se configura xGNUpeD para Debian, Fedora y Manjaro, ampliar ese conjunto con una distribución adicional requiere recompilar xGNUpeD y modificar el contenido correspondiente de /LoaD/.

El ejemplo no implica que esas comunidades participen en maGNUx, ni que sus adaptadores existan actualmente. Tampoco sustituye el itinerario experimental ya establecido: Gentoo, Slackware, Arch y LFS como referencia vanilla. El [epílogo](../manifesto/EPILOGO.md) recogía retrospectivamente la grafía /loadD; aquí se adopta provisionalmente /LoaD/ conforme a la formulación explícita de esta conversación. La variante /Load/ también aparece en ella. Linux distingue mayúsculas de minúsculas; no se presupone que las tres rutas sean equivalentes, ni se cambian automáticamente las referencias históricas. Queda por ratificar la grafía definitiva.

## 2. Distinción entre compilación y operación

Una compilación de xGNUpeD declara el universo de compatibilidad que pretende admitir. /LoaD/ constituye su proyección material: contiene los recursos de compatibilidad correspondientes. No se presupone que todos deban estar activos simultáneamente.

| Estado | Significado |
|---|---|
| Declarado y compilado | La versión de xGNUpeD incorpora soporte previsto para ese contexto. |
| Desplegado | Los recursos correspondientes están presentes en /LoaD/ y son coherentes con esa versión. |
| Validado | Se han comprobado requisitos, interfaces y contratos de compatibilidad para el entorno efectivo. |
| Autorizado | La política del sistema permite la operación concreta. |
| Activo | El contexto está efectivamente en uso. |

La presencia de un directorio no crea soporte compilado ni acredita compatibilidad. Una distribución declarada tampoco queda automáticamente validada, autorizada o en ejecución. La compatibilidad puede depender de versiones, arquitectura, ABI, recursos del kernel y condiciones del contrato.

La conmutación entre contextos ya soportados, desplegados, validados y autorizados no exige recompilar por ese solo hecho: se trata de la operación COMM prevista en el [horizonte de identidad temporal](../manifesto/05-horizonte-identidad-temporal.md), con las restricciones de continuidad y autoridad allí establecidas. Ampliar el universo declarado es, en cambio, una nueva constitución de capacidades de xGNUpeD. La recompilación no garantiza por sí sola una transición en caliente a la nueva versión.

## 3. Ejemplo conceptual

~~~text
xGNUpeD, compilación A
  propiedad conmutativa: {Debian, Fedora, Manjaro}
  /LoaD/ → recursos de compatibilidad de A

Solicitud de Gentoo
  → fuera del conjunto declarado de A
  → no se habilita mediante la mera copia de archivos

xGNUpeD, compilación B
  propiedad conmutativa: {Debian, Fedora, Manjaro, Gentoo}
  /LoaD/ → recursos de compatibilidad de B
  → verificar, desplegar y autorizar antes de conmutar
~~~

El conjunto del ejemplo es ilustrativo; no fija distribuciones obligatorias ni garantiza que cada par de ellas pueda conmutarse. La identidad común de xGNUpeD no se fragmenta por tener perfiles de compilación diferentes. La propiedad conmutativa especifica el alcance de cada instancia.

### Coexistencia y perspectiva

La ampliación del autor del 28-11-2026 permite que varios contextos previamente declarados, desplegados, validados y autorizados estén activos simultáneamente. Distinguir el conjunto admitido, el conjunto operativo, los compromisos de recursos de cada actividad y la perspectiva desde la que el usuario aborda la sesión. Una conmutación de perspectiva no implica desactivar los restantes contextos ni ampliar el conjunto compilado. /LoaD/ aporta recursos de compatibilidad, pero no sustituye la configuración de RAM semiótica, los contratos ni el aislamiento efectivo. Véase [coexistencia de semiosis](../identidad/07-xgnuped.md#coexistencia-de-semiosis-bajo-contrato).

## 4. Desarrollo técnico candidato, no formato cerrado

Para preservar la correspondencia compilación–recursos, se propone estudiar un manifiesto de compatibilidad versionado, asociado a la identidad del binario y a las revisiones, hashes y requisitos de sus recursos. Los nombres de archivos, esquema, medio de almacenamiento y mecanismo de montaje quedan abiertos. /LoaD/ es una ruta propuesta bajo la raíz; no se ha decidido que deba ser una partición independiente ni un tipo de sistema de archivos determinado.

Una actualización de xGNUpeD y /LoaD/ debe considerarse una unidad coherente de despliegue. Una versión nueva no debería operar silenciosamente con recursos de la anterior sin comprobar la compatibilidad declarada. Se propone validar antes de activar, mantener posibilidad de retorno a una versión coherente y registrar denegaciones. No se modifica la autoridad del kernel sobre los recursos ni se concede a COMM competencias ADMIN o ROOT por montar o leer un directorio.

Se distingue el lenguaje de implementación de xGNUpeD de la filosofía de compilación: el trabajo actual de GCC investiga el kernel C. Si xGNUpeD se implementa en Go, habrá que investigar la cadena Go efectivamente utilizada; no se presupone que GCC genere un .i de ese código. El paralelismo es la relación decisión de entrada → selección de componentes → construcción → artefactos → evidencia.

El [fundamento general Linux](kernel-fundamento-magnux.md) es distinto del universo de compatibilidad de xGNUpeD. Por precisión posterior del autor, las comunidades deberán aportar sus compatibilidades sobre la base común: la meta es ampliar xGNUpeD y /LoaD/ sin alterar el kernel por cada distribución. GentooZ designa provisionalmente una posible adaptación de Gentoo a ese principio. Si una peculiaridad requiere una capacidad no disponible, no se presume compatible; se estudia su adaptación o una evolución general de ROOT. Las garantías que correspondan al kernel se contrastarán con el kernel efectivo; el formato de /LoaD/ no se le impone.

## Ampliación del autor (01-12-2026): acceso y metaconfiguración

xMETUpeD puede inicializar /LoaD/ para acceder al despliegue distributivo desengranado. /LoaD/ explica a xGNUpeD cómo interactuar con el kernel efectivo; su contenido no se limita a presencia de archivos ni a cambiar de perspectiva. La metaconfiguración persigue reorientar los mecanismos disponibles sin recompilar el kernel. No rectifica el requisito anterior de recompilar xGNUpeD para ampliar su universo de compatibilidad. [Anillos y recuperación](../arquitectura/08-anillos-anclajes-arranque.md) · [Potencial dinámico](metaconfiguracion-xgnuped.md).

## 5. Preguntas de ensayo

Después de los ensayos GCC/Gentoo ya priorizados, comprobar perfiles reducidos de xGNUpeD sobre un prototipo controlado: A y B con un único cambio de compatibilidad; comparar configuración, artefactos y manifiestos; denegar una distribución fuera del conjunto y un recurso no correspondiente a la compilación; verificar aceptación únicamente tras validación y autorización. Contrastar la continuidad de sesión durante una conmutación admitida y diferenciarla de la actualización de xGNUpeD. No se han definido aquí flags, comandos de compilación, estructuras ABI ni implementaciones efectivas.

**Relación con el trabajo actual:** [GCC — notas comunes](gcc/README.md), [Gentoo](gcc/gentoo.md), [kernel particular y upstream](continuidad-upstream-zalbyte.md). Se mantiene la pausa de traducción antes de 0021.
