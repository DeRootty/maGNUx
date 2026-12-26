# CD-20261218-029 — Señales, control del módem, opciones IPv4 y herencia de prioridad

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-029.json) · [Base](https://github.com/DeRootty/maGNUx/commit/95788f3ebe67493f92faa335ec2bda0ede06aff2)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 378 de 501 (75,45 %). Quedan 123 pendientes.

Se cotejaron los apartados completos de Linux man-pages 6.20 directamente en roff con las traducciones, incluidos prototipos, valores, errores, referencias y tablas. Se conservaron los bloques literales y las licencias. Se verificaron los SHA-256 y blobs de las fuentes y versiones previas del lote y se cruzaron los nombres con los veintiocho manifiestos anteriores. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-029-01 | [rt_sigqueueinfo](../rt_sigqueueinfo.md) · [roff](../original/rt_sigqueueinfo.2) | EAGAIN se atribuía al número de señales consultadas y el nombre de la segunda llamada aparecía incompleto en ESRCH. | Se recupera el límite de señales en cola, se distinguen los destinatarios y se documentan las restricciones de si_code. | 10 / 2 |
| CD-20261218-029-02 | [TIOCMSET](../TIOCMSET.md) · [roff](../original/TIOCMSET.2const) | Se confundía la portadora de datos con un «portaaviones» y la espera parecía requerir que cambiaran los cuatro bits. | Se aclaran las señales, la selección por máscara y las transiciones que cuentan para RI. | 7 / 5 |
| CD-20261218-029-03 | [IPPROTO_IP](../IPPROTO_IP.md) · [roff](../original/IPPROTO_IP.2const) | La redacción mezclaba el nivel de protocolo con las opciones individuales y dejaba el título sin traducir adecuadamente. | Se diferencia la configuración de la consulta y se verifican las 31 referencias en el orden del original. | 7 / 2 |
| CD-20261218-029-04 | [FUTEX_LOCK_PI](../FUTEX_LOCK_PI.md) · [roff](../original/FUTEX_LOCK_PI.2const) | La traducción confundía los hilos en espera con camareros, la detección de interbloqueos con la de bloqueos y el plazo con un tiempo de salida. | Se aclaran la adquisición atómica, la cola del RT-mutex, la herencia según la política y el plazo absoluto medido con CLOCK_REALTIME. | 10 / 2 |

## Reservas sobre la fuente

En ESRCH se ha corregido `rt_tgsigqueinfo()` según la sinopsis (`rt_tgsigqueueinfo()`). Se ha conservado la referencia original a `<sigaction.h>` con una nota separada. GCC no encontró esa cabecera localmente y sí aceptó `siginfo_t info;` con `<signal.h>`. El ejemplo de TIOCMSET pasó `gcc -Wall -Wextra -fsyntax-only` sin ejecutarse. En IPPROTO_IP se ha mantenido la notación de la sinopsis del manual. Las 31 opciones se cotejaron por nombre y orden.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
