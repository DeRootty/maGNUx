# CD-20261222-109 — Máscara de permisos de claves

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-109.json) · [Base](https://github.com/DeRootty/maGNUx/commit/14d283739f15e590b25db0864b625d391c3590dd)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 491 de 501 (98,00 %). Quedan 10 pendientes.

## CD-20261222-109-01 — [KEYCTL_SETPERM(2const)](../KEYCTL_SETPERM.md) · [Original roff](../original/KEYCTL_SETPERM.2const)

El borrador confundía propiedad y posesión de claves, traducía key de manera inconsistente como tecla o llave, omitía la relación del UID de sistema de archivos con el llamante y dejaba sin traducir la condición incondicional de setattr. Deformaba la posesión por enlace localizable mediante búsqueda, el carácter acumulativo de los permisos, la instanciación de una carga útil y la recursividad de búsqueda en llaveros.

Se cotejaron las diez secciones, la sinopsis de syscall, CAP_SYS_ADMIN, la condición de coincidencia del UID de sistema de archivos para propiedad y el requisito setattr independientemente de capacidades, tal como aparece en el original. Se distinguieron las cuatro categorías possessor, user, group y other, los GID suplementarios, la exclusión de user/group/other y la acumulación de possessor. Se precisaron las máscaras de ocho bits con seis usados, las seis operaciones view, read, write, search, link y setattr y las operaciones KEYCTL asociadas, los 24 bits de permiso y las cuatro macros ALL. Se conservaron el retorno 0 o -1, EINVAL por bit no válido, libkeyutils, estándares, historia y referencias.

El original incluye un comentario FIXME que pregunta si realmente se pretende que un proceso privilegiado no pueda invalidar la falta de permiso setattr. Se conserva la afirmación visible de que setattr es obligatorio independientemente de capacidades, con el FIXME intacto en el roff; no se eleva a garantía de autorización de Linux 6.18.66. Se preserva la mención de KEYCTL_REVOKE tanto en write como en setattr, sin inferir si se requieren conjuntamente o de modo alternativo. No se realizaron llamadas al sistema ni pruebas de cambio de permisos.

Se cotejaron los diez apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `SEE ALSO`), dos bloques literales y las cuatro categorías de permisos.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `279f238d87a7deaaf6f5b300336a0cc34763a5fb` | `31c84de345bac7aff4e7a4b0a4b4b9e6a3f88b1d816e0ad6a3c0ff40c7b379cc` |
| Traducción anterior | `a289844ae9f6de89b41026389156da00362c6dd5` | `c0f517b79fd90fa20893b4cbb2172a8fd18a9c0ec97c27948e30d46cd9a8744a` |
| Traducción revisada | `622da8bfdd434317a5fd7cac331893326f0b9d87` | `8a932738f3efcbeb2f80726625ee1ae7a434b8a0c871b35084553627b4fd2046` |

Se contrastaron los 108 manifiestos anteriores: sus 490 entradas corresponden a páginas únicas y ninguna corresponde a KEYCTL_SETPERM(2const). Se conservaron el roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
