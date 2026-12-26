# CD-20261222-119 — Monitorización del rendimiento y cierre del cotejo documental

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-119.json) · [Base](https://github.com/DeRootty/maGNUx/commit/3dbe5333eda9f7f978de34c7338e5be90f321ae9)

22-12-2026. Se incorpora la última página de Linux man-pages 6.20. El acumulado alcanza **501 de 501 (100,00 %)**. No quedan páginas pendientes de cotejo directo por asistente.

## CD-20261222-119-01 — [perf_event_open(2)](../perf_event_open.md) · [Original roff](../original/perf_event_open.2)

El borrador confundía procesos e hilos, agrupación y planificación de eventos, conteo y muestreo, períodos y frecuencias, máscaras y campos de atributos, desbordamientos, condiciones de autorización y retorno, distinciones de arquitectura, y semántica y orden de campos de registros binarios. La traducción automática también deformaba relaciones condicionales, unidades, negaciones, terminología técnica y restricciones históricas.

Se integró el tramo previo (líneas 7–767 del original) y se cotejó la totalidad del resto hasta el final de la página, desde sample_type en la línea 768. Se restituyeron condiciones de los argumentos, agrupación y permisos; tipos de eventos y parámetros; atributos y máscaras de muestra y lectura, registros de resultado, disposición MMAP, sincronización y barreras de memoria, escalado temporal, registros de muestras y AUX; notificaciones de desbordamiento, rdpmc, operaciones ioctl, prctl y ficheros de configuración; retornos, los dieciséis tipos de error, historial, fallos conocidos, ejemplo y referencias. Se contrastaron los 234 identificadores técnicos extraídos del texto visible y las versiones de Linux citadas. Se conservaron los 37 bloques literales completos.

Se conservan y señalan las incoherencias internas de la fuente: sample_frequency frente a sample_freq; PERF_SAMPLE_MMAP2 frente a PERF_RECORD_MMAP2; nr_namespace frente a nr_namespaces; wakeup_event frente a wakeup_events; PERF_SAMPLE_REGS_INTR se describe en un pasaje como registros de usuario pese a la distinción anterior de estado del núcleo cuando el desbordamiento ocurre en él. La fuente utiliza cap_usr_time y cap_usr_rdpmc en pseudocódigo y describe su antiguo solapamiento, emplea cap_usr_time_zero frente a cap_user_time_zero y usa time_zero sin incluirlo en la declaración de ejemplo. También emplea PERF_EVENT_MODIFY_ATTRIBUTES, ambas rutas /sys/devices/cpu/rdpmc y /sys/bus/event_source/devices/cpu/rdpmc, y POLL_IN/POLL_HUP. El texto de perf_event_mlock_kb habla de número de páginas y da un valor predeterminado en kB; PERF_FORMAT_ID se describe tanto como único en el grupo como globalmente único para el evento. Se conserva la advertencia y el carácter indefinido de REFRESH con argumento cero. No se resuelven por inferencia estas divergencias ni se comprueba su validez frente a cabeceras, código del núcleo o ejecución.

Se cotejaron los doce apartados (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), ocho subsecciones y 37 bloques literales. Los 37 bloques Markdown se conservaron idénticos al borrador; dos bloques de sinopsis proceden de una región nf del roff y fueron cotejados directamente, y los 35 restantes coinciden con el original tras normalizar escapes y espacios de presentación. No se compilaron fragmentos ni se ejecutaron eventos de rendimiento.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `dc9e69b75072a68dcf19543f4e05f1fd31228e9b` | `f804cde9c3d0cc934d93525eb70e9be34daadb9cacd54c38eb4ca313c2aee85e` |
| Traducción anterior | `496bb9ec894fbfa8bec44e14c000955aeb9d0f08` | `9c1914c56c9d9ffafab8fe81b8331666d1e190989de847008971bc87fb67625e` |
| Traducción revisada | `0992ac9f3219ac169cdee018732cea61afece5bb` | `a505da995c495c848993fb8aedc56c1194ec7c70d7e4d1ec5b46bf3b69c39056` |

## Cierre del inventario

Los 118 manifiestos anteriores contenían 500 entradas únicas. Con la presente entrada, las 501 páginas del índice se corresponden uno a uno con las entradas de los 119 manifiestos. Las 494 páginas registradas en metadatos tienen cotejo directo y sus huellas de fuente y traducción coinciden con las de los manifiestos correspondientes. Las siete traducciones previas (fork, execve, wait, kill, ioctl, mount, reboot) no se duplican ni se incorporan artificialmente a los metadatos de las 494 páginas nuevas: su evidencia permanece en los manifiestos correspondientes.

Se conservan el roff, autoría, licencia, comentarios históricos y las evidencias del [cotejo parcial](perf_event_open-parcial.md) y del cribado automático previo. No se confunde el número de páginas documentales con el número de interfaces del kernel ni con la validación del ABI en Linux 6.18.66. La cobertura documental está completa; quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
