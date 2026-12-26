# CD-20261220-047 — Mapas, programas y verificación de eBPF

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-047.json) · [Base](https://github.com/DeRootty/maGNUx/commit/187d0607000127492d748a5cae48cdc019d1a3d4)

20-12-2026. Se incorpora una página. El acumulado alcanza 423 de 501 (84,43 %). Quedan 78 pendientes.

## CD-20261220-047-01 — [bpf(2)](../bpf.md) · [Original roff](../original/bpf.2)

El borrador confundía análisis estático con estadístico, indicaba eliminar campos y relleno en vez de ponerlos a cero y truncaba la explicación sobre el uso de mapas para configurar el programa. También dañaba los nombres con comodín y la distinción entre sustituciones atómicas y no atómicas. Se restablecieron la inicialización de union bpf_attr, las condiciones de búsqueda y actualización, el flujo de las llamadas de cola y el uso de contadores individuales. Se precisaron las referencias a mapas y programas, el registro del verificador, las condiciones de error, los permisos descritos por la fuente y las versiones por arquitectura.

Se cotejaron los 10 apartados y los 20 bloques literales. Los 18 bloques .EX coinciden con la traducción tras normalizar escapes de roff, líneas vacías y espacios marginales. Se cotejaron aparte la cabecera y el prototipo. Las tres entradas pendientes de documentación en el original siguen identificadas como tales. Las listas históricas de tipos, funciones y arquitecturas no se extrapolan a otra versión.

Los 46 manifiestos anteriores contienen 422 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
