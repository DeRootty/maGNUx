# CD-20261219-039 — Reconfiguración de sistemas de archivos y prioridades de E/S

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-039.json) · [Base](https://github.com/DeRootty/maGNUx/commit/00f8d9b9be1a2b2f05be399869fac22fcc2a2655)

19-12-2026. Se incorporan 2 páginas. El acumulado alcanza 411 de 501 (82,04 %). Quedan 90 pendientes.

## CD-20261219-039-01 — [fspick(2)](../fspick.md) · [Original roff](../original/fspick.2)

El borrador confundía el cierre al ejecutar un programa con acceso web y deformaba la referencia a las llamadas *at(). Se restituyen la resolución de rutas, los cuatro indicadores, la exigencia de CAP_SYS_ADMIN y el efecto de reconfigurar solo los parámetros modificados explícitamente. Se revisaron las 13 entradas de errores, incluidas las dos causas de ENOENT.

Se cotejaron los 10 apartados y los 4 bloques literales.

## CD-20261219-039-02 — [ioprio_set(2)](../ioprio_set.md) · [Original roff](../original/ioprio_set.2)

Se omitía el criterio de orden dentro de una clase y se invertía quién puede sufrir inanición en la clase de tiempo real. El selector de usuario perdía la condición de coincidencia del UID real. Se recupera la relación inversa entre nivel y número de prioridad, el grupo del invocante, las tres macros, el alcance por hilo y los dos criterios de permisos. Se distingue el riesgo para el resto del sistema en tiempo real del riesgo para el propio proceso en la clase inactiva.

Se cotejaron los 11 apartados y los 4 bloques literales.

Los cuatro ejemplos se verificaron contra el roff normalizando el formato de las órdenes y los espacios. Se conserva la referencia histórica a CFQ en Linux 2.6.17. El original deja abierta la interpretación de who igual a cero para IOPRIO_WHO_USER. No se modificaron montajes ni planificadores.

Se conservaron los originales, comentarios, atribuciones y licencias. Los 38 manifiestos anteriores contienen 409 páginas distintas y ninguna coincide con este lote. Quedan pendientes la revisión humana y las pruebas de ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
