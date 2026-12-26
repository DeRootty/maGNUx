# CD-20261221-085 — Computación segura y filtros de llamadas al sistema

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-085.json) · [Base](https://github.com/DeRootty/maGNUx/commit/536a7666f33fbd083df728d8074652abbf341a7d)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 467 de 501 (93,21 %). Quedan 34 pendientes.

## CD-20261221-085-01 — [seccomp(2)](../seccomp.md) · [Original roff](../original/seccomp.2)

El borrador deformaba la relación entre el proceso invocante, las condiciones de privilegio, la mitigación de Speculative Store Bypass y los criterios de sincronización de hilos. Omitía la regla de selección de la acción de mayor precedencia encontrada primero; confundía el volcado de memoria con «basurero», la dirección de SIGSYS y el registro de auditoría con el inicio de sesión. También alteraba el sentido de varios párrafos de ABI, los operandos BPF, el nombre Tile y las referencias bibliográficas.

Se restituyeron las cuatro operaciones, los seis indicadores de filtro, las restricciones de modo estricto, los requisitos CAP_SYS_ADMIN/no_new_privs y los resultados de sincronización; se cotejaron las tres estructuras de filtros, el contexto arquitectónico, el truncamiento de argumentos, la composición del valor de retorno de 32 bits y las ocho acciones de retorno en precedencia decreciente. Se recuperaron los dos archivos de /proc, las cinco reglas de auditoría, los retornos y las doce entradas de error, los límites BPF, la lista de arquitecturas y versiones, las particularidades vDSO, los envoltorios, los tres detalles de BPF, los cinco ejemplos de terminal, el programa y sus referencias. Se mantuvieron los quince bloques literales y los comentarios históricos del roff; se restauraron las referencias bibliográficas y sus destinos.

Discrepancias de la fuente, no rectificadas unilateralmente: (i) la sección RETURN VALUE presenta 0 como retorno de éxito y el ID del hilo para TSYNC, mientras que DESCRIPTION también documenta el descriptor de notificación de NEW_LISTENER y el error ESRCH de TSYNC_ESRCH; (ii) el párrafo introductorio del ejemplo indica ENOSYS para arquitectura incorrecta, mientras que el código de la misma página devuelve SECCOMP_RET_KILL_PROCESS en ese caso; (iii) el bloque struct seccomp_notif_sizes carece de llave de apertura en el roff y se conserva tal cual; (iv) la entrada de EACCES conserva la disyunción del original, aunque la descripción anterior establece requisitos alternativos. Queda pendiente su cotejo frente al código del núcleo y la revisión humana; no se ha compilado ni ejecutado el ejemplo.

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `EXAMPLES`, `SEE ALSO`), siete subsecciones y quince bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `af1d147bc98b361be7e3d4c86680cc78882bf82e` | `7dd603b9c0e46845fb7c45d6ab16f8992fa39e4d5262658bfba82f994eef497c` |
| Traducción anterior | `9d50d668aefc2d2e37a3a6382df89ba80380b733` | `8558d254e56d8044d84d9fa1c296c22a8c2dc32a1b21d652b1383b3d29b0a790` |
| Traducción revisada | `cb60121840781899a2ba442bd29d16a9130ff527` | `16a6a3d314ae907d41f69a86fc2400dfa71e4c33a2e22a1dbde009c58a6dfcfd` |

Se contrastaron los 84 manifiestos anteriores: sus 466 entradas corresponden a páginas únicas y ninguna corresponde a seccomp(2). Se conservaron los originales roff, autoría, licencia y comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
