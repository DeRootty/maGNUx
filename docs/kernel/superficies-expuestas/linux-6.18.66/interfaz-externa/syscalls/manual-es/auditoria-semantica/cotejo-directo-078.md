# CD-20261221-078 — Dominios de ejecución, espera de eventos y control de procesos

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-078.json) · [Base](https://github.com/DeRootty/maGNUx/commit/45e25f10a9b32b253c79089b06f8ac99d2d0a8e0)

21-12-2026. Se incorporan tres páginas de Linux man-pages 6.20. El acumulado alcanza 460 de 501 (91,82 %). Quedan 41 pendientes. La página anterior en el índice, `perf_event_open(2)`, se mantiene pendiente por su extensión (4.077 líneas de roff y 996 segmentos del borrador); se aborda por secciones y solo se contará cuando termine su cotejo íntegro.

## CD-20261221-078-01 — [personality(2)](../personality.md) · [Original roff](../original/personality.2)

La traducción confundía la personalidad con un «personaje», los tres bytes superiores con bytes desviados y la retirada del soporte IRIX con una reducción. En PER_OSF4 omitía el formato a.out y desfiguraba el significado de poner a cero los 32 bits superiores de iov_len. Alteraba los nombres históricos Sun OS y AT&T. Se restituyeron los once indicadores, los veintidós dominios disponibles, sus condiciones y efectos, las versiones históricas, las restricciones de arquitectura y el retorno de la personalidad anterior.

Se cotejaron los 9 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `SEE ALSO`) y los bloques literales (2).

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `59afeeeecf5afb323393d5b47960993b42da1105` | `b092c9344f9950b6793ee4f20f6a4c35367a81616cbc4c2a68d52b482294ab53` |
| Traducción anterior | `bc503ac01460f7facfad2daf182b3a1d96b78841` | `654ba1ee73d03f21df106c11282dc8ca74c00ce2624f45e362d8e8c03ea51d31` |
| Traducción revisada | `bd0901ba5814efd7a974b399df29b7fa3f13a91a` | `c10fcc4e342cb95cbd2cf02654d714f3885c66927947b3e20c10a08d545672c4` |

## CD-20261221-078-02 — [poll(2)](../poll.md) · [Original roff](../original/poll.2)

El borrador deformaba la condición de bloqueo y traducía la expiración del tiempo de espera como que el sistema «se ha programado». Se perdía precisión en POLLRDHUP, POLLHUP, el valor negativo de *tmo_p y las diferencias entre la llamada directa y el envoltorio de glibc. El párrafo del ejemplo omitía el sujeto de las tres acciones por descriptor. Se restituyeron las condiciones de retorno, los once bits descritos y la mención de POLLMSG, la equivalencia aproximada con cambio atómico de máscara, las cinco entradas de error, los dos niveles de ppoll y la descripción íntegra del ejemplo FIFO. Se conservaron los once bloques literales; se ajustaron líneas en blanco al roff del ejemplo sin modificar sus instrucciones.

Se cotejaron los 13 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`) y los bloques literales (11).

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `d931083a1e1b9b9638818b5d3998609c63497409` | `5b25095965996ebe6d115af4d4086892bd1774a0dc3215fa223630359b081b57` |
| Traducción anterior | `465db0fc7ff697ae2fa2b2dda54edf2dad8e8323` | `6716e1147f8e5441ec05f791f1411c404eb63d64b0f39256b1777042b0cc8698` |
| Traducción revisada | `c5173739b6aba15cde8ca87e4df3deb53bb87e39` | `e1c39bd1a4c300b8d938238018428c5a74742ac168e44010cc5b7214b4b1c0d6` |

## CD-20261221-078-03 — [prctl(2)](../prctl.md) · [Original roff](../original/prctl.2)

El borrador desfiguraba la advertencia sobre la anchura de los argumentos variádicos al decir que las constantes numéricas usan un sufijo sin indicar que debe utilizarse al pasarlas. Algunas formulaciones oscurecían los dos casos de EINVAL. Se restituyó la obligación de usar la anchura correcta, incluido 0L para una constante numérica, los dos errores y la distinción con la llamada IRIX. Se comprobó la lista completa de 62 operaciones y las 64 referencias de SEE ALSO.

Se cotejaron los 11 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `CAVEATS`, `SEE ALSO`) y los bloques literales (3).

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `ba4e7f5d335d861ca0a78895d6434b935a588452` | `9ecd0f7b12934aa7b415a6c784928efded5165ab1d444eefa3eb01bbe7b0683f` |
| Traducción anterior | `d0987b2bbcd913bdfed9fa486dfc60f6c8564296` | `f101e7063557f4b44bf4a38b897e23239dc4e457761cc5f5fc605a01728f3771` |
| Traducción revisada | `603bbfc0e4b873e86b2a63540497d42d33e20cef` | `9342bd19848d5fdfac3e696bde75bdad8db96a99461e79fa3192b228c853f09c` |

Se contrastaron los 77 manifiestos anteriores. Sus 457 entradas corresponden a páginas únicas y ninguna de las tres incorporaciones estaba ya contabilizada. Se conservaron originales, autorías, comentarios históricos del roff y licencias. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
