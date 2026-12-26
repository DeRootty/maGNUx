# CD-20261221-082 — Solicitud e instanciación de claves del núcleo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-082.json) · [Base](https://github.com/DeRootty/maGNUx/commit/28a53ea822c5c91bc81044edd76dc74c620607a6)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 464 de 501 (92,61 %). Quedan 37 pendientes.

## CD-20261221-082-01 — [request_key(2)](../request_key.md) · [Original roff](../original/request_key.2)

El borrador confundía claves con llaveros, omitía la recursividad y desfiguraba el recorrido en anchura («pantalón»), el permiso search y la instanciación de claves. Alteraba el significado del contexto de seguridad, los permisos del poseedor y usuario de la clave, las operaciones de autorización y la terminación de request_key; también confundía la revocación de la clave de autorización con la instanciación de esta última.

Se restituyeron la búsqueda recursiva en anchura, los permisos search y write y el contexto de acceso del solicitante, los cinco ID especiales de llavero y la selección de los seis llaveros predeterminados en orden; se revisaron los cuatro pasos de instanciación, los seis atributos de la clave V, los ocho argumentos de línea de órdenes, la asunción de autoridad, los casos de instanciación negativa y revocación y el reemplazo de claves por tipo y descripción. Se cotejaron las doce entradas de error, los límites en bytes, los estándares, la historia, los ejemplos y las referencias. Se mantuvo callout donde el roff utiliza esa grafía y callout_info donde así aparece; se conservó el comentario FIXME del original sobre KEY_REQKEY_DEFL_REQUESTOR_KEYRING sin resolverlo como hecho de ejecución.

Se cotejaron los diez apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `EXAMPLES`, `SEE ALSO`), las dos subsecciones y los cinco bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `7dc8d3c85ca5f9ffb39c70fedcd6bb9069d9cd98` | `dfc23e166d78fa98a70ab3da036a9261bf797c2a9db3f3d02f2329c094dd2b02` |
| Traducción anterior | `21cbffc36915b58397025dcbec2d75cd4b7ce1a3` | `933512b61e33319e0560f13a3a3c09c27ae0ac6d1cbe2d8662285caabdd55fd8` |
| Traducción revisada | `16227d91721e3ec76caf6dfc34aef38a3629ed37` | `bf60c647ddfacacde6b3658ead00af42c2214ca1242af32cffe35dd6eca85a12` |

Se contrastaron los 80 manifiestos anteriores y el nuevo manifiesto 081, publicado en la base de este lote: sus 463 entradas corresponden a páginas únicas y ninguna corresponde a request_key(2). Se conservaron los originales roff, autoría, licencia y comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
