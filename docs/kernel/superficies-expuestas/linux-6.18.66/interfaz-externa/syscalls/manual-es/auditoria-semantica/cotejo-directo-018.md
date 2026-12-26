# CD-20261218-018 — Reflink, epoll, atributos, userfault, terminales y relaciones de espacios de nombres

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-018.json)

**18-12-2026.** 10 páginas canónicas nuevas; 326 de 501 acumuladas (65,07 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/a5e1b5c1f77d3f95a54384cbbe823a5778c6ed59). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los diecisiete lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas, historia y ejemplos. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (94 en total) y la conservación exacta de los 40 bloques literales de la traducción anterior tras inspección directa del roff; se restituyen los literales inline deformados. No se ha ejecutado un formateador roff. Las páginas de constantes y tipos son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-018-01 | [FICLONE](../FICLONE.md) / [roff](../original/FICLONE.2const) | Se omitía la privacidad de las modificaciones en regiones compartidas y se deformaban los desplazamientos y reflink. | Se restituyen la garantía de copia en escritura, el límite de bytes, la alineación, los casos de error y la finalidad de fallocate. | 10 / 3 |
| CD-20261218-018-02 | [epoll_create](../epoll_create.md) / [roff](../original/epoll_create.2) | FD_CLOEXEC se traducía como acceso a página web; EMFILE perdía el ámbito por proceso. | Se recupera cierre al ejecutar, límite por proceso y compatibilidad histórica del argumento size. | 9 / 2 |
| CD-20261218-018-03 | [listxattr](../listxattr.md) / [roff](../original/listxattr.2) | Se confundía la longitud de un nombre con la longitud de la lista y los espacios de nombres disjuntos. | Se precisan formato NUL, tamaño del búfer, omisión por falta de acceso, carrera entre consultas y reintento ERANGE. | 11 / 6 |
| CD-20261218-018-04 | [UFFDIO_POISON](../UFFDIO_POISON.md) / [roff](../original/UFFDIO_POISON.2const) | Se desfiguraba el efecto SIGBUS, el nivel de las tablas de páginas y la condición de proceso que produjo el fallo. | Se distingue envenenamiento virtual de físico, espera de resolución de fallo de página y operaciones pendientes. | 10 / 5 |
| CD-20261218-018-05 | [UFFDIO_COPY](../UFFDIO_COPY.md) / [roff](../original/UFFDIO_COPY.2const) | Se deformaban el registro userfault, la protección de escritura, el código de error negado y el proceso que ocasiona el fallo. | Se recuperan atomicidad, interceptación de escritura, conjunción de modos, campo de salida y condiciones históricas de error. | 10 / 5 |
| CD-20261218-018-06 | [TIOCPKT](../TIOCPKT.md) / [roff](../original/TIOCPKT.2const) | Tabla roff destruida, punteros mal expresados, colas vaciadas confundidas con desbordamiento y espacio de nombres no precisado. | Se reconstruyen seis bits y sus efectos, se restablece la desreferencia de mode/lock y el ámbito de montaje; se señalan dos incongruencias del original sin corregir la fuente. | 8 / 4 |
| CD-20261218-018-07 | [Q_QUOTAON](../Q_QUOTAON.md) / [roff](../original/Q_QUOTAON.2const) | Se desdibujaba la diferencia entre conservar la información de cuota y aplicar sus límites. | Se explicita la aplicación efectiva de límites en inodos ocultos y se conservan los formatos, cifras y capacidad CAP_SYS_ADMIN. | 9 / 4 |
| CD-20261218-018-08 | [PR_SET_MM](../PR_SET_MM.md) / [roff](../original/PR_SET_MM.2const) | Se confundía el descriptor del mapa de memoria del proceso con el de la memoria del núcleo. | Se identifica el objeto modificado, el proceso invocante, la capacidad y la condición de compilación histórica. | 9 / 2 |
| CD-20261218-018-09 | [NS_GET_USERNS](../NS_GET_USERNS.md) / [roff](../original/NS_GET_USERNS.2const) | Se confundían propiedad y parentesco, se rompían las rutas proc y st_ino no se identificaba como inodo. | Se recuperan las relaciones de namespace, el par dispositivo/inodo, EPERM por ámbito y ejemplos de descubrimiento. | 9 / 7 |
| CD-20261218-018-10 | [KEYCTL_SET_REQKEY_KEYRING](../KEYCTL_SET_REQKEY_KEYRING.md) / [roff](../original/KEYCTL_SET_REQKEY_KEYRING.2const) | Se traducía keyring por teclado y no se reconocía la herencia de la configuración ni el orden de selección. | Se recupera ámbito por hilo, prioridades y persistencia fork/execve; se señala la incongruencia del patrón de retorno del original. | 9 / 2 |

## Límites y reservas documentales

La sinopsis de TIOCPKT repite el nombre de la operación donde el texto describe también TIOCGPKT, y su retorno genérico de 0 no concuerda con el descriptor nuevo de TIOCGPTPEER; en KEYCTL_SET_REQKEY_KEYRING el patrón de constantes que menciona el retorno no abarca todas las opciones enumeradas. Se señalan estas incoherencias en las traducciones, sin modificar los originales ni resolverlas por conjetura. No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
