# CD-20261221-086 — Operaciones de control de semáforos System V

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-086.json) · [Base](https://github.com/DeRootty/maGNUx/commit/296eaedafa70cb27050b3422ab4b238d5bcab82c)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 468 de 501 (93,41 %). Quedan 33 pendientes.

## CD-20261221-086-01 — [semctl(2)](../semctl.md) · [Original roff](../original/semctl.2)

El borrador deformaba union semun como «sindicato», el significado de permiso de lectura como un permiso ya leído, la distinción entre propietario y creador, los índices de semáforo, la pertenencia de las capacidades a espacios de nombres y el significado de entradas de deshacer. También confundía el valor de sempid y las versiones de POSIX.1, y no trasladaba el resaltado de los campos configurables de ipc_perm.

Se restituyeron los cuatro campos de semid_ds, los campos configurables de ipc_perm, la tabla de permisos octales y los catorce valores válidos de op, incluyendo los permisos de lectura, modificación, las capacidades y las excepciones. Se distinguieron índice de semid e identificador, semncnt y semzcnt, el alcance de SEM_UNDO y las actualizaciones de sem_ctime y sempid. Se cotejaron los ocho retornos específicos, los seis errores, los límites del tipo y de SEMVMX, los requisitos de portabilidad, las versiones históricas y las referencias. Se conservaron los seis bloques literales y se aclaró qué campos estaban resaltados en el roff.

Se señalan tres inconsistencias del original sin corregir la fuente: (i) sem_ctime menciona IPCSET, mientras la operación se documenta como IPC_SET; (ii) el párrafo de los bits de permiso de ipc_perm habla de un segmento de memoria compartida, pese al contexto de conjuntos de semáforos; (iii) EACCES incluye SEM_STAT_ANY, aunque la descripción excluye la comprobación de permisos de lectura para esa operación. Las precisiones se identifican explícitamente como notas del original en la traducción. No se infiere de ellas el comportamiento efectivo del núcleo.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `EXAMPLES`, `SEE ALSO`), una subsección y seis bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `5b6876655bc0dea042bf90eca27fadaf099aea15` | `1fc9b67da35b88c6575c85ca9dd15b37b35ee666a716899fc4bc6fa18ade0434` |
| Traducción anterior | `7f4ecb0a5efac14783881ceb817777e42a78a2d7` | `833850ea4564f0e9bc757e83b51da07f0ce2a0b88f7a6014f9817f388578ac03` |
| Traducción revisada | `1f0ac0cc3e3d269665aef3ee8a860407a728ed32` | `e1c1c3db6950364c93ae7e3148f05ae1c85d7f8e0996f49521660affcbd7f05b` |

Se contrastaron los 85 manifiestos anteriores: sus 467 entradas corresponden a páginas únicas y ninguna corresponde a semctl(2). Se conservaron el original roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
