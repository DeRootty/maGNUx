# CD-20261219-041 — Gestión de claves y reglas de Landlock

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-041.json) · [Base](https://github.com/DeRootty/maGNUx/commit/554bece36451c52f9777491255f52752a885d28f)

19-12-2026. Se incorporan 2 páginas. El acumulado alcanza 415 de 501 (82,83 %). Quedan 86 pendientes.

## CD-20261219-041-01 — [add_key(2)](../add_key.md) · [Original roff](../original/add_key.2)

El borrador atribuía el llavero de sesión al destinatario, confundía el hilo con un timbre y desfiguraba la restricción de lectura de logon. Se identifican los cinco llaveros especiales del invocante, las condiciones de actualización o sustitución del enlace y los cuatro tipos de clave. Se aclaran la lectura desde el espacio de usuario, las cuotas, los límites y el envoltorio de libkeyutils.

Se cotejaron los 11 apartados y los 4 bloques literales.

## CD-20261219-041-02 — [landlock_add_rule(2)](../landlock_add_rule.md) · [Original roff](../original/landlock_add_rule.2)

El borrador desfiguraba los campos quiet_*, la relación entre registro y denegación, el orden de bytes del puerto y el objeto del permiso de escritura en EPERM. Se recuperan las tres condiciones simultáneas de supresión del mensaje de auditoría, el tratamiento de allowed_access vacío y del puerto 0, la distinción entre EBADF y EBADFD y los cinco supuestos de EINVAL.

Se cotejaron los 10 apartados y los 4 bloques literales.

Se contrastaron la sesión de shell, el ejemplo C y las dos estructuras con el roff tras normalizar escapes, espacios y macros de presentación. Se conservó la notación de la sinopsis de add_key. Las referencias de Landlock a las versiones 4 y 10 de la ABI proceden de Linux man-pages 6.20 y no acreditan su disponibilidad en Linux 6.18.66.

Se conservaron los originales, comentarios, atribuciones y licencias. Los 40 manifiestos anteriores contienen 413 páginas distintas y ninguna coincide con este lote. Quedan pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
