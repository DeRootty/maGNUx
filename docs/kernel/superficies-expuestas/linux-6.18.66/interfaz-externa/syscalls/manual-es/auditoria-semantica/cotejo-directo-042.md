# CD-20261219-042 — Protección de páginas de memoria

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-042.json) · [Base](https://github.com/DeRootty/maGNUx/commit/fd962db029849edeee62ea16acbc9e0357c9581e)

19-12-2026. Se incorpora una página. El acumulado alcanza 416 de 501 (83,03 %). Quedan 85 pendientes.

## CD-20261219-042-01 — [mprotect(2)](../mprotect.md) · [Original roff](../original/mprotect.2)

La traducción confundía el orden de los accesos en PowerPC y la obtención de la clave mediante pkey_alloc(2). El ejemplo de ENOMEM dejaba ambiguo el número de mapeos en cada extremo. Se precisaron la alineación, los permisos, las cinco causas de EINVAL y las tres de ENOMEM. Se aclaró cuándo x86 puede asignar una clave implícita y cuándo se utiliza el valor -1.

Se cotejaron los 12 apartados y los 6 bloques literales.

El código C coincide con el original tras normalizar los escapes roff y los espacios. GCC aceptó el ejemplo con `-Wall -fsyntax-only`. Se conserva la advertencia sobre el uso de `printf()` en el manejador de señales.

Se conservaron los originales, comentarios, atribuciones y licencias. Los 41 manifiestos anteriores contienen 415 páginas distintas y ninguna coincide con este lote. Quedan pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
