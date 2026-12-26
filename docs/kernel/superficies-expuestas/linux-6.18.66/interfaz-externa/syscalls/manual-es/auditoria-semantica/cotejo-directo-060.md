# CD-20261220-060 — Envío de solicitudes de E/S asíncrona

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-060.json) · [Base](https://github.com/DeRootty/maGNUx/commit/85b86ceffe13fa48852f35f4a025b9e551db2273)

20-12-2026. Se incorpora una página. El acumulado alcanza 439 de 501 (87,62 %). Quedan 62 pendientes.

## CD-20261220-060-01 — [io_submit(2)](../io_submit.md) · [Original roff](../original/io_submit.2)

El borrador traducía el sondeo como votación, dejaba incompleta la explicación de RWF_NOAPPEND y deformaba la referencia al primer bloque de control. Se aclararon el vector de punteros, las condiciones de finalización, la escritura atómica y los errores de envío. Una nota señala que la introducción del original cita io_setup(3) mientras que Versiones remite a la función homónima io_submit(3).

Se cotejaron 10 apartados y 4 bloques literales. Se comprobó el orden de los 11 campos descritos, los 9 indicadores y las 10 entradas de error.

### Pruebas independientes en Linux 6.18.64

Un programa en C compilado con GCC invocó la interfaz del núcleo mediante syscall sobre un archivo temporal. Cada envío de una solicitud devolvió 1. Se recuperaron los eventos con io_getevents.

| Prueba | Resultado |
| --- | --- |
| IOCB_CMD_PWRITE | 4096 bytes escritos, data = 123 |
| IOCB_CMD_PREAD | 4096 bytes leídos, data = 124, contenido idéntico |
| n = 0 | 0 |
| n = −1 | −1 con EINVAL |
| Descriptor no válido en el primer bloque | −1 con EBADF |

No se probaron libaio ni los indicadores opcionales. Los 59 manifiestos anteriores contienen 438 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
