# CD-20261220-050 — Creación de procesos e hilos con clone() y clone3()

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-050.json) · [Base](https://github.com/DeRootty/maGNUx/commit/831b84ba40a885bc590296c03e3b40bb36421484)

20-12-2026. Se incorpora una página. El acumulado alcanza 427 de 501 (85,23 %). Quedan 74 pendientes.

## CD-20261220-050-01 — [clone(2)](../clone.md) · [Original roff](../original/clone.2)

El borrador confundía al proceso que llama con el padre, convertía el entero devuelto por fn en un «número de teléfono» y perdía la condición de señal cero. Traducía literalmente los nombres de las arquitecturas score, cris y blackfin y desfiguraba el tipo de TLS y ARCH_SET_FS. Se distinguieron la función de glibc, la llamada directa y clone3(). Se cotejaron las máscaras de la señal, las pilas y las variantes de ABI, los PID de set_tid, los 28 indicadores, las condiciones de envío de señales, las referencias a init, los cambios históricos y las 43 entradas de error. Se restituyeron la distinción entre PID, TID y TGID, el efecto de CLONE_PARENT, el alcance de wait(2) y los requisitos de CLONE_THREAD.

Se cotejaron los 13 apartados y los 15 bloques literales. La sección set_tid menciona CAP_CHECKPOINT_RESTORE desde Linux 5.9, mientras que la entrada EPERM correspondiente solo cita CAP_SYS_ADMIN. Se conserva esa diferencia de la fuente para revisión humana. El ejemplo UTS superó la comprobación de sintaxis de GCC (-std=gnu17 -Wall -Wextra -fsyntax-only). No se ejecutó el ejemplo.

Los 49 manifiestos anteriores contienen 426 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
