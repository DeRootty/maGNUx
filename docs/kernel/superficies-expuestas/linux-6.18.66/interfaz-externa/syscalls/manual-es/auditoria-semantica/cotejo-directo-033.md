# CD-20261218-033 — Registro de memoria, futex, aleatoriedad y acceso a archivos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-033.json) · [Base](https://github.com/DeRootty/maGNUx/commit/3323e22fcfc7acc4837e77ae0f971e4210845c02)

18-12-2026. Se incorporan 4 páginas nuevas. El acumulado alcanza 394 de 501 (78,64 %). Quedan 107 pendientes.

Se cotejaron todas las secciones con el roff de Linux man-pages 6.20. Se conservaron las licencias y todos los bloques literales salvo la reparación documentada de FUTEX_OP. Se verificaron SHA-256 y blobs de originales y borradores y se descartaron duplicados con los 32 manifiestos previos. No se ejecutó mandoc. Quedan pendientes la revisión humana y las pruebas de ejecución.

| ID | Página y fuente | Discrepancia | Corrección | Apartados / bloques |
|---|---|---|---|---:|
| CD-20261218-033-01 | [UFFDIO_REGISTER](../UFFDIO_REGISTER.md) · [roff](../original/UFFDIO_REGISTER.2const) | El texto deformaba hugetlbfs y reducía la protección RWP a la lectura. EBUSY perdía la referencia a otro objeto userfaultfd. | Se precisan los tipos de memoria, los accesos protegidos y la negociación previa de la función RWP. | 10 / 5 |
| CD-20261218-033-02 | [FUTEX_WAKE_OP](../FUTEX_WAKE_OP.md) · [roff](../original/FUTEX_WAKE_OP.2const) | Las líneas vacías interrumpían la macro FUTEX_OP y la tabla separaba el operador de asignación OR. El texto confundía hilos en espera con camareros. | Se restaura la macro, se conservan los cinco operadores y se precisa que la comparación utiliza el valor original. | 9 / 7 |
| CD-20261218-033-03 | [getrandom](../getrandom.md) · [roff](../original/getrandom.2) | El texto deformaba la referencia a la reserva de entropía y la explicación de señales y lecturas bloqueantes. | Se desglosan el estado de inicialización, el umbral de 256 bytes y las condiciones de retorno parcial, EAGAIN y EINTR. | 11 / 2 |
| CD-20261218-033-04 | [posix_fadvise](../posix_fadvise.md) · [roff](../original/posix_fadvise.2) | Se confundía el uso previsto con la accesibilidad de los datos y la liberación de páginas con su publicación. | Se aclaran la lectura anticipada, el descarte de páginas completas, los cambios históricos y la alineación de argumentos en ARM. | 12 / 4 |

## Observaciones

En FUTEX_WAKE_OP se eliminaron las líneas vacías que interrumpían la macro FUTEX_OP. El texto coincide con el roff tras interpretar el escape de barra inversa. GCC aceptó la comprobación estática `FUTEX_OP(2, 3, 4, 5) == 0x24003005`. La fuente de UFFDIO_REGISTER sitúa RWP en Linux 7.2, posterior al 6.18.66 del catálogo. Los límites de getrandom se reproducen con su referencia histórica a Linux 3.19.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
