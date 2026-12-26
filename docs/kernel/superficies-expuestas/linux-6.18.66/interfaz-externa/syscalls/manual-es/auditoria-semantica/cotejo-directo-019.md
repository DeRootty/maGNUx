# CD-20261218-019 — Errores IP, fallos de página, vectores, direcciones etiquetadas, llaveros, prioridad e inotify

> [Registro central](cotejo-directo.md) · [Biblioteca española](../README.md) · [Manifiesto SHA-256 y blobs](cotejo-directo-019.json)

**18-12-2026.** 10 páginas canónicas nuevas; 336 de 501 acumuladas (67,07 %). Base: [commit previo](https://github.com/DeRootty/maGNUx/commit/4d80e3b1e5dcdf5503b090155a9fd4581d3e9848). Originales roff fijados de Linux man-pages 6.20. No se repiten páginas de los dieciocho lotes anteriores.

## Procedimiento y alcance

Comparación directa de todos los apartados visibles del original roff y de su traducción, incluida la sinopsis, condiciones, operadores, argumentos, errores, notas e historia. Se conservan las rectificaciones anteriores, los originales y licencias; se corrigen las unidades de sentido deformadas u omitidas. El manifiesto registra las huellas SHA-256 y los blobs Git del texto original, de la traducción previa y de la corregida. Se comprueba el número de secciones (95 en total) y la conservación exacta de los 26 bloques literales de la traducción anterior tras inspección directa del roff; se restituyen los literales inline deformados. No se ha ejecutado un formateador roff. Las páginas de constantes y tipos son páginas canónicas del inventario y se cuentan una sola vez, no como llamadas independientes.

## Correcciones y evidencia

| ID | Traducción / fuente | Discrepancia | Corrección y justificación | Secciones / bloques literales |
|---|---|---|---|---:|
| CD-20261218-019-01 | [IP_RECVERR](../IP_RECVERR.md) / [roff](../original/IP_RECVERR.2const) | La cola por socket se traducía como apagado de errores; se deformaban el indicador y la vía de retorno en TCP. | Restituye cola de datagramas, mensaje auxiliar, campos de origen y MTU, condiciones de TCP y sockets raw. | 8 / 5 |
| CD-20261218-019-02 | [UFFDIO_CONTINUE](../UFFDIO_CONTINUE.md) / [roff](../original/UFFDIO_CONTINUE.2const) | Se desfiguraba el fallo de página y el proceso que lo causó, así como la operación pendiente. | Se recuperan las PTE, caché de páginas, semántica de DONTWAKE, retorno de bytes y condiciones de error. | 10 / 5 |
| CD-20261218-019-03 | [PR_SVE_SET_VL](../PR_SVE_SET_VL.md) / [roff](../original/PR_SVE_SET_VL.2const) | Se deformaban el límite en bytes, la secuencia de execve y la advertencia de seguridad (complejidad convertida en seguridad). | Se recuperan la selección de límite superior, los cuatro modos temporales, herencia e interpretación de condiciones de uso seguro; ámbito arm64 conservado. | 11 / 2 |
| CD-20261218-019-04 | [PR_SET_TAGGED_ADDR_CTRL](../PR_SET_TAGGED_ADDR_CTRL.md) / [roff](../original/PR_SET_TAGGED_ADDR_CTRL.2const) | Desreferenciar se convertía en desestimar, ABI usuario/núcleo en 'usuario/carne' y la advertencia perdía complejidad. | Se restituye el significado del puntero, la lista de exclusiones, la herencia y el restablecimiento; se señala la discrepancia support/mode de la fuente. | 11 / 2 |
| CD-20261218-019-05 | [PR_SET_FPEXC](../PR_SET_FPEXC.md) / [roff](../original/PR_SET_FPEXC.2const) | Underflow se perdía como 'flujo'; la habilitación y las excepciones asíncronas estaban deformadas. | Se distinguen los diez modos y clases de excepción, incluidos overflow, underflow, resultado inexacto y recuperabilidad; conserva ámbito PowerPC. | 9 / 2 |
| CD-20261218-019-06 | [KEYCTL_GET_KEYRING_ID](../KEYCTL_GET_KEYRING_ID.md) / [roff](../original/KEYCTL_GET_KEYRING_ID.2const) | Nombre sin traducir y confusión entre clave, llavero, UID y proceso generado. | Restituye los identificadores, alcances, momento de disponibilidad de autorización, creación condicional y permiso de búsqueda. | 10 / 2 |
| CD-20261218-019-07 | [IP_MTU_DISCOVER](../IP_MTU_DISCOVER.md) / [roff](../original/IP_MTU_DISCOVER.2const) | Se desfiguraban el descubrimiento PMTU, los indicadores DF y la cola de actualizaciones; la tabla estaba mal formada. | Se recupera la política por tipo de socket, los cuatro modos, actualización por destino, descartes iniciales y pruebas de MTU; se conserva con reserva la expresión ambigua de la fuente sobre cabeceras. | 8 / 2 |
| CD-20261218-019-08 | [IPPROTO_IPV6](../IPPROTO_IPV6.md) / [roff](../original/IPPROTO_IPV6.2const) | Nombre y sentido del indicador booleano mal expresados. | Se restituye el ámbito de las opciones, su lectura/establecimiento y los valores booleanos; se verifica la lista completa de 19 opciones del texto visible. | 7 / 2 |
| CD-20261218-019-09 | [getpriority](../getpriority.md) / [roff](../original/getpriority.2) | Faltaban los significados de who=0 y la distinción histórica antes/después de 2.6.12; nice y el alcance por hilo resultaban ininteligibles. | Restaura planificación, límites, privilegios, identidad real/efectiva, -1 válido, fórmula de glibc y NPTL; deja reserva por discrepancia entre descripción y retorno del original. | 11 / 2 |
| CD-20261218-019-10 | [inotify_add_watch](../inotify_add_watch.md) / [roff](../original/inotify_add_watch.2) | Watch se traducía como reloj; faltaban los eventos especificados por mask y se perdía el permiso de lectura en EACCES. | Se restaura la vigilancia por objeto/inodo, descriptor por instancia, reutilización, eventos y condiciones de error. | 10 / 2 |

## Límites y reservas documentales

El original de PR_SET_TAGGED_ADDR_CTRL cambia de nombre de argumento (support/mode); IP_MTU_DISCOVER emplea una expresión ambigua sobre cabeceras de hasta 64 kilobytes; el retorno de getpriority alude al hilo invocante, aunque la descripción abarca otros ámbitos de consulta. Se dejan explícitas estas reservas sin alterar el original ni resolverlas por conjetura. El porcentaje mide cobertura de este cotejo documental por página, no certificación individual de equivalencia de todas las frases ni ausencia de errores. No se atribuye aprobación al autor ni se modifican postulados constitutivos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
