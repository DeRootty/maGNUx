# CD-20261221-073 — Control, envío y recepción en colas de mensajes de System V

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-073.json) · [Base](https://github.com/DeRootty/maGNUx/commit/87671ae830753198ec967cf092ee5cd77f50fd2a)

21-12-2026. Se incorporan 2 páginas de Linux man-pages 6.20. El acumulado alcanza 453 de 501 (90,42 %). Quedan 48 pendientes.

## CD-20261221-073-01 — [msgctl(2)](../msgctl.md) · [Original roff](../original/msgctl.2)

El borrador confundía tener permiso de lectura con «haber leído el permiso», traducía la conversión de tipo como «reparto» y presentaba la omisión de la comprobación de modo como falta de registro. Se distinguieron índice e identificador, los nueve campos de msqid_ds, los campos de ipc_perm modificables y las siete operaciones. Se separaron las dos causas de EPERM y las capacidades CAP_IPC_OWNER, CAP_SYS_ADMIN y CAP_SYS_RESOURCE.

Se cotejaron los 10 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `SEE ALSO`) y se conservaron los bloques literales (5).

Se recuperó en prosa el resaltado de `uid`, `gid` y `mode` que se perdía al pasar del roff al bloque literal. Los bits de ejecución no se utilizan. La omisión de la comprobación de modo en `MSG_STAT_ANY` se refiere a la consulta de metadatos. En [ipc/msg.c de Linux 6.18.66](https://github.com/gregkh/linux/blob/v6.18.66/ipc/msg.c#L527-L552) se distingue esta operación de `MSG_STAT` y se conserva la llamada a `security_msg_queue_msgctl()`.

En Linux 6.18.64 se creó una cola privada con modo `0600`. Se consultó con `IPC_STAT` y se redujo `msg_qbytes` a 8 con `IPC_SET`. Tras dos envíos de cuatro bytes se observaron dos mensajes, ocho bytes acumulados y el PID del emisor. `IPC_RMID` eliminó la cola al finalizar.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `690ed9f8126c2c9251daf177d714104ae47d69ff` | `63eec54f561c4a9ada099b3e38449fdb4f29aa052eb19b0500425c5d0f5baec7` |
| Traducción anterior | `b412501aa05f5e8580f037beec219e03c51a7e86` | `dffce6d07fdb34622a90bbc73afb484edcfcab66e0ab35b8e15ddf3e4bba3233` |
| Traducción revisada | `28fa787a7ee1e82041215cd1cf2790e381b24df4` | `cb71f472ce7dc4fb09243f05d9e8788de1fe6d14dbf7c5bb2d7ad1b07b26ad10` |

## CD-20261221-073-02 — [msgop(2)](../msgop.md) · [Original roff](../original/msgop.2)

La versión provisional confundía el permiso de lectura con «leer el permiso», la memoria bloqueada con memoria «cerrada» y deformaba los tipos de puntero históricos. La selección por tipo o posición y las condiciones de espera requerían separar cada supuesto. Se aclararon los dos límites de llenado, la selección por el menor tipo admisible, la copia sin extracción, el truncamiento y el efecto de las señales. Se contrastaron las siete entradas de error de envío, las once de recepción y el programa completo.

Se cotejaron los 12 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`) y se conservaron los bloques literales (7).

### Selección y copia de mensajes

En [ipc/msg.c de Linux 6.18.66](https://github.com/gregkh/linux/blob/v6.18.66/ipc/msg.c#L1073-L1096), `SEARCH_NUMBER` compara con un contador iniciado en cero. Si la cola contiene N mensajes, la posición N ya queda fuera. La segunda entrada de `ENOMSG` en el manual menciona solo el caso en que el número de mensajes es estrictamente menor que `msgtyp`. Se conserva su texto y se explica el límite. [La ruta de copia](https://github.com/gregkh/linux/blob/v6.18.66/ipc/msg.c#L1149-L1179) evita la retirada y la actualización de contadores, hora y PID. La errata `MSC_EXCEPT` de *BUGS* se identifica de forma explícita y se contrasta con [la comprobación de MSG_EXCEPT](https://github.com/gregkh/linux/blob/v6.18.66/ipc/msg.c#L1109-L1117). Blob consultado `ee6af4fe52bff59a63c1b7a1806b1ebb4f4e294e`.

### Pruebas locales en Linux 6.18.64

Se compiló el programa publicado sin cambiarlo con GCC, `-Wall -Wextra -Werror`. Se usó `-k` para elegir una cola de prueba creada en exclusiva con modo `0600`. La secuencia `-s`, `-r`, `-r` devolvió el texto enviado y después avisó de que no quedaban mensajes.

En otra cola se enviaron por este orden mensajes de tipos 5 y 2. Con `msgtyp = -5`, un búfer corto produjo `E2BIG` sin retirar mensajes. Con `MSG_NOERROR` se recibió un byte del tipo 2. Con `MSG_EXCEPT` y tipo 2 se obtuvo el tipo 5. Con la cola vacía se obtuvo `ENOMSG` sin espera. Un límite de 8 permitió ocho mensajes de longitud cero. El noveno envío sin espera dio `EAGAIN`.

`MSG_COPY | IPC_NOWAIT` devolvió `ENOSYS`. Al añadir `MSG_EXCEPT` se obtuvo `EINVAL`. No se pudo comprobar una copia válida en ejecución ni se deduce de ello la configuración del núcleo de destino. Las colas de prueba se eliminaron con `IPC_RMID`.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `f3ef59fd12a258e452740d118a1a4d909a1080fc` | `5ffa78a074c46a7ad03cd0213cf0eb717627a51f3ae676bdcddde77ceae92daf` |
| Traducción anterior | `4788b9f199d3a767d4263d4e2a9aec007fb92e25` | `64e8e4948f0e3ea1a8a9c100a5e96e3752b0b6a819e08743014646e5513d8118` |
| Traducción revisada | `6dc523ff5634ab72d972449901843e27fc25fdc3` | `844ffa854eda63f33da38668f043025848458a2230a734a5ae669e54aaf4a0a9` |

Se han conservado los originales, los comentarios históricos, la autoría y las licencias. Quedan pendientes la revisión humana y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
