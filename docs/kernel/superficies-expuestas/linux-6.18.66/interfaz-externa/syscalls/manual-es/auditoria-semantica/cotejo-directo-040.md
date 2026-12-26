# CD-20261219-040 — Semáforos System V y aceptación de conexiones

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-040.json) · [Base](https://github.com/DeRootty/maGNUx/commit/1aa8696ba2ef0dedf0d94fddb0101737a2cd472a)

19-12-2026. Se incorporan 2 páginas. El acumulado alcanza 413 de 501 (82,44 %). Quedan 88 pendientes.

## CD-20261219-040-01 — [semget(2)](../semget.md) · [Original roff](../original/semget.2)

El prototipo estaba fragmentado y ENOSPC confundía el número de conjuntos con el total de semáforos. El texto atribuía a la aplicación una posible obligación futura de la implementación. Se recuperan la firma, las condiciones de creación, los permisos, la inicialización de semid_ds y los límites SEMMNI, SEMMSL y SEMMNS con sus campos y valores. Se distingue la inicialización explícita recomendada para aplicaciones portables.

Se cotejaron los 12 apartados y los 5 bloques literales.

## CD-20261219-040-02 — [accept(2)](../accept.md) · [Original roff](../original/accept.2)

El borrador omitía la necesidad de que addr señalara memoria escribible en EFAULT y desfiguraba el bloqueo al desaparecer la conexión pendiente y el cierre al ejecutar un programa. Se precisan el tamaño de entrada y salida de addrlen, el truncamiento, el modo no bloqueante del socket de escucha y los indicadores del nuevo descriptor. Se recuperan la semántica de DECnet y los tipos de puntero históricos.

Se cotejaron los 12 apartados y los 4 bloques literales.

En el segundo ejemplo de semget se conserva la referencia a `semctl(2)` de la prosa original, aunque el código de `t_semget.c` llama a `semget()`. Se cotejó el código con el roff descontando escapes y espacios. GCC aceptó su sintaxis con `-Wall -Wextra -Werror -fsyntax-only` sin ejecutar el programa. En accept se conserva la mención de SOCK_SEQPACKET en la descripción y la formulación específica de EOPNOTSUPP del original. Se cuenta accept4 dentro de la misma página canónica.

Se conservaron los originales, comentarios, atribuciones y licencias. Los 39 manifiestos anteriores contienen 411 páginas distintas y ninguna coincide con este lote. Quedan pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
