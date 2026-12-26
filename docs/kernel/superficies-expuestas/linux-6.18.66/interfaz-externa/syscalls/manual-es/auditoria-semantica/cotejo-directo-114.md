# CD-20261222-114 — Bloqueos de registros y descripciones de archivo abiertas

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-114.json) · [Base](https://github.com/DeRootty/maGNUx/commit/483e19dfb518cd23c9b0aad78c63bbf960057395)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 496 de 501 (99,00 %). Quedan 5 pendientes.

## CD-20261222-114-01 — [fcntl_locking(2)](../fcntl_locking.md) · [Original roff](../original/fcntl_locking.2)

El borrador deformaba los bloqueos compartidos y exclusivos, omitía que un solo proceso solo puede tener un tipo de bloqueo en una región, confundía sus conversiones, interbloqueos, condiciones de espera, bloqueos de registros y descripciones de archivo abiertas. Truncaba la explicación sobre división, reducción o fusión de bloqueos OFD; deformaba la ausencia de detección de interbloqueos OFD y la desactivación del permiso de ejecución del grupo en el mecanismo histórico obligatorio. Era impreciso en las condiciones de pérdida y recuperación NFS y los falsos positivos/negativos del algoritmo de detección.

Se cotejaron las once secciones y nueve subsecciones. Se restituyeron los límites inclusivos de los intervalos, l_len=0 y negativo, SEEK_SET/CUR/END, los tres tipos l_type y las seis operaciones, errores EACCES/EAGAIN/EINTR, F_UNLCK de prueba sin adquisición y l_pid según el tipo de bloqueo. Se precisaron lectura/escritura, interbloqueo de procesos y EDEADLK, separación de bloqueos por proceso y por descripción de archivo abierta, cierre de cualquier descriptor frente a último cierre, herencia fork/execve/clone y CLONE_FILES, conflictos entre tipos, condiciones de hilos con open independiente, l_pid=0, ausencia de detección de interbloqueos OFD, la configuración histórica de bloqueos obligatorios y su retirada en Linux 5.15. Se cotejaron pérdidas NFS, EIO y SIGLOST, retornos y siete entradas de errores, estándares e historia, la duplicación del pasaje fcntl64 en Notas, l_sysid, plazo de concesión NFSv4 de 90 segundos, nfs.recover_lost_locks y riesgo de corrupción, límite de diez pasos y condiciones de carrera. Se conservó la sustancia del pasaje corregido anteriormente.

El original conserva el encabezado «non-POSIX» y la referencia a una propuesta de normalización de OFD, aunque Estándares e Historia consignan POSIX.1-2024. Se reproducen ambas afirmaciones, registrando la actualización desigual. El contenido histórico sobre bloqueo obligatorio se conserva junto con la advertencia expresa de que no existe desde Linux 5.15; no se presenta como funcionalidad de 6.18.66. Se preserva la repetición de fcntl64 en dos subsecciones, la formulación sobre l_sysid y las rutas de archivos de documentación tal como aparecen en la fuente. La mención de nfs.recover_lost_locks conserva la advertencia de corrupción y el valor predeterminado 0; no se aplicó dicho parámetro ni se ejecutaron pruebas de bloqueo.

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `SEE ALSO`), nueve subsecciones y cuatro bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `3f9f0855c8933725310f21503a3c817350c04132` | `49311c3e63fe8a5988efecdc1c2cec7aec73935563bf992c160044ae52561b1f` |
| Traducción anterior | `426284335e4471caf3409e501287ff964500ead9` | `16ba02c938b99f616b871a6ede5691d3b5e0eddcb3f5ca10aac5d0d0fd200a9a` |
| Traducción revisada | `aab04423b8929a304fde39ef2719558def4c9cb6` | `ddde8f8e15e9bd1806702e2d313cbf1f976359d263dc3dcc62ecf27df33aeeb2` |

Se contrastó el inventario de los 113 manifiestos anteriores: sus 495 entradas corresponden a páginas únicas y ninguna corresponde a fcntl_locking(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
