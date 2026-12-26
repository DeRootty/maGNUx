# CD-20261218-020 — Señales, nombres de host, sockets, ejecución y duplicación de descriptores

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-020.json)

**18-12-2026.** 5 páginas canónicas nuevas; 341 de 501 acumuladas (68,06 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/57d2aa27ee030df8877034c8a357e358d90a90d7). Originales roff fijados de Linux man-pages 6.20.

## Procedimiento y alcance

Lectura completa y comparación directa de cada roff y su Markdown castellano previo, en el orden de sus apartados, incluidos sinopsis, condiciones, operadores, permisos, capacidades, errores, notas, historia, ejemplos y referencias. Se conservan originales y licencias, así como la trazabilidad del cribado anterior. Se han contrastado los SHA-256 y blobs Git de originales y traducciones previas con los metadatos y GitHub, y calculado las huellas de las versiones corregidas. Se comprobó la correspondencia de los 53 apartados principales y la conservación exacta de los 14 bloques literales anteriores, inspeccionados contra el roff. No se ejecutó un formateador roff en este lote.

Durante la preparación se publicó concurrentemente el lote 019. Se cruzaron las 336 entradas de los diecinueve manifiestos anteriores y se verificó su unicidad. Las cinco páginas coincidentes se excluyen del presente lote; para las restantes se comprobaron de nuevo los blobs de original y traducción contra el HEAD actualizado, sin repetir ninguna página.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-020-01 | [sigwaitinfo](../sigwaitinfo.md) / [roff](../original/sigwaitinfo.2) | Se confundían señales encoladas y sondeo; faltaba precisión en el redondeo, ABI, manejadores y modalidad de recomendación. | Se recuperan la espera pendiente, eliminación de señal, cuatro argumentos de la syscall nueva, unión de pendientes y entrega a un solo hilo. | 11 / 3 |
| CD-20261218-020-02 | [gethostname](../gethostname.md) / [roff](../original/gethostname.2) | Se perdía el ámbito UTS del proceso y la condición del byte nulo tras truncamiento; la descripción del envoltorio mezclaba inglés. | Se restablecen el ámbito del namespace, tamaños, terminación NUL, CAP_SYS_ADMIN asociada y comportamiento histórico de glibc. | 10 / 4 |
| CD-20261218-020-03 | [listen](../listen.md) / [roff](../original/listen.2) | Se confundía el límite silencioso con cifrado y la cola TCP de conexiones establecidas con las incompletas. | Se restablecen los pasos socket/bind/listen/accept, los dos casos EADDRINUSE, retransmisión, límites de cola, SYN cookies y versiones. | 11 / 2 |
| CD-20261218-020-04 | [execveat](../execveat.md) / [roff](../original/execveat.2) | Se deformaba close-on-exec y su efecto sobre el intérprete; un error no tiene identificador en el propio roff. | Se distinguen rutas relativas, absolutas y vacías, máscara y condiciones de retorno; se recupera el cierre al ejecutar y la fuga de descriptores sin inventar el código omitido. | 11 / 3 |
| CD-20261218-020-05 | [pidfd_getfd](../pidfd_getfd.md) / [roff](../original/pidfd_getfd.2) | EMFILE perdía el límite por proceso; la comprobación ptrace y el contraste de cooperación estaban mal expresados. | Se precisan descripción de archivo abierto compartida, desplazamiento, FD_CLOEXEC, flags cero, autorización y diferencia con SCM_RIGHTS. | 10 / 2 |

## Límites y reservas documentales

En execveat(2) el roff presenta un caso de error por descriptor inválido sin identificar el código; se conserva esa omisión explícitamente. No se modifica la fuente ni se pretende resolver la cuestión por inferencia. Las sinopsis se conservan según la notación editorial de man-pages. El cotejo no equivale a aprobación humana, ejecución en Linux 6.18.66, comprobación contra el código fuente del núcleo ni auditoría de seguridad.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
