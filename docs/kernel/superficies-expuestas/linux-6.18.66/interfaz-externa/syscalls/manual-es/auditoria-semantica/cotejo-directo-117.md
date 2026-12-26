# CD-20261222-117 — Gestión de fallos de página en el espacio de usuario

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-117.json) · [Base](https://github.com/DeRootty/maGNUx/commit/ca9755df19c0133cb8370df6310d15ac93ae1f13)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 499 de 501 (99,60 %). Quedan 2 pendientes.

## CD-20261222-117-01 — [userfaultfd(2)](../userfaultfd.md) · [Original roff](../original/userfaultfd.2)

El borrador confundía userfaultfd con objetos de usuario por defecto, fallos de página con defectos de hilos, protección contra lectura y escritura con protección solo de lectura, eventos no leídos descartados con desbordamiento, y el mapeo de memoria con conceptos ajenos. Omitía tramos esenciales de la gestión no cooperativa y la prevención de corrupción de memoria, confundía seguimiento del conjunto de trabajo, archivos dispersos, recuperación de páginas, permisos y registros, y deformaba los detalles del ejemplo y la condición ENOMEM.

Se cotejaron las doce secciones y siete subsecciones, incluidos los tres indicadores de creación, cuatro modos de registro, restricciones de combinación, negociación UFFDIO_API, UFFDIO_REGISTER, mecanismos de copia/cero/continuación, cierre del último descriptor, notificaciones sincronizadas y asíncronas, SIGBUS, herencia, versiones y tipos de memoria, WP y MINOR, RWP y RWP_ASYNC, recuperación y migración de páginas, invalidación, UFFDIO_SET_MODE, cinco tipos de eventos, cuatro indicadores de fallo, campos de uffd_msg, tamaño del búfer, comportamiento de poll/select/epoll, los cinco errores de creación, retorno, historia, notas, evento espurio y secuencia del programa de ejemplo. Se conservó la sustancia de los cinco pasajes del cotejo parcial anterior y los 49 identificadores específicos extraídos del original comprobados en la traducción. Se añadió una nota editorial explícita de alcance sobre RWP.

El original atribuye RWP, RWP_ASYNC, UFFDIO_RWPROTECT y UFFDIO_SET_MODE a Linux 7.2; se conserva esa atribución documental, no se presenta como funcionalidad de 6.18.66. La fuente utiliza UFFD_FEATURE_FORK en un pasaje y UFFD_FEATURE_EVENT_FORK en otro; UFFD_REGISTER_MODE_MINOR en la subsección de fallo menor frente a UFFDIO_REGISTER_MODE_MINOR en Descripción; pagefault.feat.pid en la descripción frente a ptid en la estructura; y uffd_msg.pagefault.flags como campo para desactivar UFFDIO_WRITEPROTECT_MODE_WP, aun cuando el propio texto presenta uffdio_writeprotect.mode como campo de la operación. Se conservan y señalan las discrepancias sin reescribir el original. También se conserva la referencia a PAGEMAP_SCAN en ioctl_userfaultfd(2), la formulación histórica «hasta/desde Linux 4.11», y la condición EPERM tal como aparece en la fuente (que por sí sola no detalla la interacción con UFFD_USER_MODE_ONLY). Los FIXME y comentarios históricos del roff quedan intactos; no se certifica el ABI ni se ejecutan pruebas.

Se cotejaron los doce apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), siete subsecciones y cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `aa43c10c58cfc8805b8a004622538cc9b14b2e32` | `b11b11e570081a69077914e51e8d9bc1c7fa50c30a2883d2a38539c0738203a1` |
| Traducción anterior | `11404fbdd855d33149a0a09a427c52b06d1ee13d` | `2bee28ffda067f5ded7b8b5eb7f3cef16f6333fdc844d022b745b1ed6fc2008d` |
| Traducción revisada | `14f473419fc3883bdf4f1aa7f594e687c4931cc7` | `79bdf52743a29dc7f21158f86a6138f346a2793b52bda6991dcc6f6803cd1d78` |

Se contrastó el inventario de los 116 manifiestos anteriores: sus 498 entradas corresponden a páginas únicas y ninguna corresponde a userfaultfd(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
