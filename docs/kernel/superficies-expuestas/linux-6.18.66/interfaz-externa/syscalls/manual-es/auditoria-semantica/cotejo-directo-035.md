# CD-20261218-035 — Multiplexación de sockets, conexión, entradas de directorio y señales mediante PIDFD

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-035.json) · [Base](https://github.com/DeRootty/maGNUx/commit/ca1191c538c3af5735a4a78b08215441b5d0eecc)

18-12-2026. Se incorporan 4 páginas canónicas nuevas. El acumulado alcanza 402 de 501 (80,24 %). Quedan 99 pendientes.

Se cotejó la fuente roff íntegra de Linux man-pages 6.20 con cada traducción publicada, incluidos apartados, subapartados, prototipos, tablas, códigos de error, constantes, ejemplos y referencias. Se verificaron los SHA-256 y blobs Git de originales y borradores contra el HEAD y los metadatos. Los 34 manifiestos previos contienen 398 identidades distintas, ninguna coincidente con este lote. No se repite ninguna página. Los bloques literales Markdown de las cuatro páginas permanecen intactos. Se conserva el roff original con todos sus comentarios históricos y atribuciones; no se ejecutó mandoc ni se realizaron pruebas de ejecución. La revisión humana continúa pendiente.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-035-01 | [socketcall](../socketcall.md) · [roff](../original/socketcall.2) | En la tabla de 20 suboperaciones se habían perdido connect(2) y shutdown(2), se tradujeron listen(2), accept(2), send(2) como verbos y se escribió getockopt(2). | Se restituyen las seis referencias exactas y se contrasta el listado completo, el prototipo, la ausencia de envoltorio glibc y la distinción x86-32 frente a x86-64/ARM; se conserva la recomendación de usar las funciones habituales y el alcance de seccomp desde Linux 4.3. | 7 / 2 |
| CD-20261218-035-02 | [connect](../connect.md) · [roff](../original/connect.2) | Se confundía broadcast con radio, la cadena terminada en nulo con una cadena nula, y se desdibujaban las condiciones no bloqueantes y el puntero de EFAULT. Faltaba mencionar la segunda licencia del roff. | Se recupera la difusión del socket, la terminación nula de addr.sun_path, el alcance de EAGAIN y EFAULT, la distinción de EINPROGRESS y los requisitos de SO_ERROR/SOL_SOCKET. Se conserva la recomendación de cerrar el socket tras un fallo y se enlazan ambas licencias. | 12 / 2 |
| CD-20261218-035-03 | [getdents](../getdents.md) · [roff](../original/getdents.2) | La traducción desdibujaba el transporte de las estructuras al búfer y la distinción entre el argumento unsigned int de la syscall y el size_t del envoltorio. Aparecían «tubería llamada» y textos parcialmente en inglés. | Se restituye el significado de la lectura al búfer, tipos y anchuras, DT_FIFO, DT_SOCK, límites INT_MAX y d_name de 256 bytes del envoltorio, terminación nula, versiones, códigos de error y referencia a readdir; se cotejan las estructuras, salida de ejemplo y código completos. | 11 / 8 |
| CD-20261218-035-04 | [pidfd_send_signal](../pidfd_send_signal.md) · [roff](../original/pidfd_send_signal.2) | El alcance predeterminado de flags=0 y las condiciones de PIDFD_THREAD, CLONE_PIDFD y CLONE_THREAD aparecían en una frase deformada; la descripción de ESRCH y la identidad del invocante eran imprecisas. | Se recupera la inferencia del alcance a partir del pidfd, la distinción hilo/grupo de hilos/grupo de procesos, los campos de siginfo_t, los espacios de nombres PID, permisos y espera del proceso terminado; se cotejan firma, ejemplo y referencias. | 11 / 3 |

## Observaciones

- socketcall: se cotejaron las 20 correspondencias de la tabla sin españolizar identificadores ni nombres de páginas.
- connect: se mantienen las afirmaciones upstream sobre EAGAIN en otras familias, la caché de encaminamiento y el tiempo de espera con SYN cookies; no se infiere su vigencia mediante pruebas de ejecución. Se conserva el cribado parcial anterior.
- getdents: se conservan literalmente ambos tipos de estructura y los dos prototipos, incluso la notación de parámetro adelantado del envoltorio getdents64 y las diferencias de tipos del ejemplo histórico.
- pidfd_send_signal: se conservan los cinco valores implícitos de siginfo_t y los tres indicadores desde Linux 6.9. No se ejecutó el ejemplo que envía una señal.

El cotejo mide cobertura documental por página, no ausencia absoluta de errores ni certificación de la ABI del kernel.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
