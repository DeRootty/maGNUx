# Método de incorporación y trazabilidad

> [Biblioteca española](README.md) · [Catálogo de syscalls](../README.md) · [Registro editorial](../../../registro.md)

**17-12-2026. Estado: texto completo disponible para consulta, revisión técnica pendiente.**

- Fuente: [man-pages 6.20](../fuentes-man-pages.md); tarball oficial SHA-256 `180f0d16a2142dd9671760ac0afeadcc25e861f695eb420293e1206a87ca083f`, cotejado con el listado de kernel.org (no se verificó la firma OpenPGP). Es una edición independiente de la versión del kernel.
- Alcance: las 260 páginas canónicas previamente localizadas para 447 denominaciones de las tablas x86 (25 por referencia de familia, no necesariamente nominal), y 241 páginas canónicas adicionales vinculadas a las 372 entradas de man2const/man2type. Total, 501 páginas canónicas, no 501 llamadas. Las 23 denominaciones sin página localizada siguen remitiendo al código fuente fijado.
- No se duplican las siete traducciones previas (fork, execve, wait, kill, ioctl, mount, reboot), ni las remisiones a páginas ya existentes.
- Procedimiento de las 494 nuevas páginas: renderizar el roff de cada original con mandoc, preservar todos los apartados principales y bloques preformateados, traducir los segmentos de texto con el motor local Argos en→es 1.0; proteger identificadores, argumentos, cifras y referencias antes de traducir; cotejar sus marcadores y conservar literalmente las páginas originales. SHA-256 del paquete del modelo: `d698d0ef87ad70d5d184b7fa6965905bf4368f09a2bb9ffb165a79bac96af0c4`.
- Comprobaciones automáticas: 494 originales cotejados con sus SHA-256; 4.698 apartados principales; 1.700 bloques literales cotejados con el texto preformateado renderizado; 19.242 segmentos, 10.090 distintos, 418 ocurrencias resueltas mediante traducción por fragmentos para conservar marcadores (413 segmentos distintos). No se hallaron marcadores de sustitución residuales ni discrepancias en número de apartados/bloques en el control final.
- [Metadatos por página](metadatos.json): fuente, SHA-256, licencia, ubicación, apartados, bloques, segmentos y SHA-256 de la versión española publicada. Los avisos y licencias originales se preservan por unidad; las traducciones se ofrecen conforme a la licencia original correspondiente.

[Cotejo semántico posterior (17-12-2026)](auditoria-semantica/README.md): se compararon automáticamente unidades de prosa y encabezados de las 501 páginas, se registraron alertas y se corrigieron 206 pasajes con contraste directo; la validación técnica íntegra no se declara cerrada. La huella original de publicación permanece consignada para las páginas modificadas.

**Límite:** estas traducciones automáticas son borradores, no una revisión semántica ni una certificación de la ABI. La totalidad de los apartados de una página no garantiza exactitud de cada frase, equivalencia de terminología, ni disponibilidad de la llamada, operación, tipo o constante en Linux 6.18.66. Para una decisión sobre el código o los privilegios se contrasta el original inglés, el árbol fijado y la configuración efectiva. No se declara cerrado el catálogo de suboperaciones, UAPI, ABI, sysfs/procfs ni otras superficies; no se traduce glibc en general ni se documenta ensamblador.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
