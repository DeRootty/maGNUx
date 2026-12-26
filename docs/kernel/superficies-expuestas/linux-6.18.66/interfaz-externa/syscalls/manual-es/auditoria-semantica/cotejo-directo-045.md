# CD-20261220-045 — Comprobación de permisos de acceso

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-045.json) · [Base](https://github.com/DeRootty/maGNUx/commit/90299f6868b346358b8a6456e931f2d2e1fd474c)

20-12-2026. Se incorpora una página. El acumulado alcanza 421 de 501 (84,03 %). Quedan 80 pendientes.

## CD-20261220-045-01 — [access(2)](../access.md) · [Original roff](../original/access.2)

El borrador decía que access() «se desentiende» del enlace simbólico e invertía el efecto de AT_SYMLINK_NOFOLLOW. Se perdía el motivo para consultar los permisos del usuario que invocó un programa setuid. Se aclararon el seguimiento del enlace, los identificadores reales y efectivos, las capacidades y la comprobación de todos los permisos solicitados. Se distinguieron los tres argumentos de la llamada faccessat() de la interfaz de glibc y del soporte de flags en faccessat2(). Se recuperaron la advertencia sobre el intervalo entre comprobación y apertura, las condiciones de búsqueda, la traducción de UID en NFS y los límites históricos de ACL, X_OK y MS_NOEXEC.

Se cotejaron los 12 apartados y los 7 bloques literales.

Los 44 manifiestos anteriores contienen 420 páginas distintas. Ninguna se repite en este lote. Se conservaron los originales roff con sus comentarios, las atribuciones, las licencias y el historial de correcciones. El manifiesto recoge las secciones, los identificadores de blob de Git y las huellas SHA-256 del original, del borrador y de la traducción revisada. Quedan pendientes la revisión humana y la comprobación en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
