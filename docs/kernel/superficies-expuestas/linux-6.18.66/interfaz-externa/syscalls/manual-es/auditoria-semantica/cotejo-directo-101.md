# CD-20261221-101 — Registro de mensajes del núcleo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-101.json) · [Base](https://github.com/DeRootty/maGNUx/commit/6c1cb771549913252c81753014723bdf5abdff14)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 483 de 501 (96,41 %). Quedan 18 pendientes.

## CD-20261221-101-01 — [syslog(2)](../syslog.md) · [Original roff](../original/syslog.2)

El borrador confundía vaciar con abrir en el nombre, las operaciones de lectura y sus límites, y el vaciado lógico del búfer circular. Era impreciso en los cambios históricos y reglas de privilegios (frase truncada tras CAP_SYS_ADMIN), el significado de dmesg_restrict, los valores predeterminados y mínimos de console_loglevel, las condiciones de impresión, los retornos y errores. Traducía argumentos como discusiones, una traza como rastro y la omisión de nivel explícito como omisión al nivel predeterminado.

Se restituyó la diferencia entre syslog(2), syslog(3) y el envoltorio klogctl, el tamaño del búfer y la historia de LOG_BUF_LEN y CONFIG_LOG_BUF_SHIFT, los once comandos 0–10 (incluidos bloqueo, lectura única, límite máximo, retorno, lectura no destructiva, efecto lógico de vaciado y argumentos ignorados), la conservación y restauración del nivel de consola, y los cambios de privilegios de Linux 2.6.37, incluida la condición dmesg_restrict=0 para procesos sin privilegios en 3 y 10. Se precisaron los cuatro enteros de /proc/sys/kernel/printk, los valores predeterminados e históricos, la comparación estricta de nivel inferior, la tabla de los ocho niveles, los retornos específicos, las cuatro entradas de errores, incluida la falta de CONFIG_PRINTK y la observación de ERESTARTSYS solo durante una traza, estándares, historia y referencias.

Se conservan los cuatro bloques literales, incluido el prototipo mostrado como int syscall. Se conservan len en los comandos 2 y 3 y buf y level en EINVAL porque así figuran en el roff, pese a que la sinopsis usa size y bufp; no se certifica una ABI a partir de esa nomenclatura. Se preserva la expresión «no se imprimen mensajes» del comando 6 y la explicación de nivel estrictamente inferior tal como las presenta la fuente, sin verificar posibles excepciones de comportamiento del núcleo. Los comentarios históricos de configuración y commits, libc4/libc5 y glibc 2.0 se mantienen en el roff. No se realizaron operaciones de lectura, modificación ni vaciado real de registros.

Se cotejaron los nueve apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `SEE ALSO`), cuatro subsecciones, cuatro bloques literales, los once comandos y los ocho niveles de registro.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `19a4541ca8835c3927b4ae05bdf1d056cecc5dd1` | `fe56d0846b6514d5812098cc77e86aeef1a477afde367b1e26b7bc2a2851bef4` |
| Traducción anterior | `75646eae1a7a4bc92bfe3df100411388f64b14cd` | `321e6e92835a400b0255f961a39d3f2aab2e4aa3eadbd1973f46f6c987dd50bc` |
| Traducción revisada | `f99eecf3ff79288a185c26a989fb6430d24ae4ad` | `b61f6a04019544f0e78939cc84ca48630d123c0ac2400ff9284fae742eb0145c` |

Se contrastaron los 100 manifiestos anteriores: sus 482 entradas corresponden a páginas únicas y ninguna corresponde a syslog(2). Se conservaron el roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
