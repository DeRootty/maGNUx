# CD-20261222-116 — Operaciones de consola y teclado

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-116.json) · [Base](https://github.com/DeRootty/maGNUx/commit/f8aec8296f518c9f0de168628fd2a091754ce4d7)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 498 de 501 (99,40 %). Quedan 3 pendientes.

## CD-20261222-116-01 — [ioctl_kd(2)](../ioctl_kd.md) · [Original roff](../original/ioctl_kd.2)

El borrador confundía los bits de menor peso con pedazos, el bloqueo de mayúsculas con tapas, la tarjeta de vídeo con videoconferencia y vaciar una tabla con limpiar una mesa. Dañaba la expresión del tono (desplazamiento de 16 bits y Ctrl-G), omitía colores predeterminados y deformaba los mapas Unicode-a-fuente, la tecla Meta, los códigos de exploración y las cadenas terminadas en nulo.

Se cotejaron siete apartados, las 39 operaciones ioctl de Descripción y la entrada EINVAL. Se restituyeron la distinción de LED frente a indicadores de teclado, la dirección de las operaciones, el paso de puntero frente a valor según la fuente, máscaras 0x7 y 0x70, permisos de E/S, modos texto/gráficos, períodos en ciclos y duración en milisegundos, la expresión (125<<16) + 0x637 y Ctrl-G, los 16 colores predeterminados en orden, los tamaños 48 y 8192 bytes y las condiciones EINVAL y ENOMEM. Se precisaron invalidación del mapa Unicode, SIGWINCH, valores predeterminados del arranque, E_TABSZ, U+F000, nueve estructuras, cinco modos de teclado, tecla Meta, límites de tablas y códigos, cadenas de función, acentos, equivalencia de códigos entre 1 y 88, el intervalo de 89 a 255, KDSIGACCEPT y retornos. Se mantuvo la sustancia de los siete pasajes del cotejo parcial anterior.

El original incluye un comentario FIXME con siete operaciones sin documentar, dos de ellas no implementadas según Linux 2.6.27, y un comentario con el commit histórico de K_OFF. Se conservaron en el roff; la traducción del texto visible no afirma que la cobertura ioctl sea exhaustiva. Las formulaciones de tipos de argp (incluidas las referencias a long) y el rango de señal 1 <= argp <= NSIG se conservan como en la fuente; no se certifica su ABI ni su vigencia en 6.18.66. Se conserva la referencia histórica linux/drivers/char/keyboard.c sin sustituirla por una ruta contemporánea.

Se cotejaron los siete apartados del original (`NAME`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `SEE ALSO`), once bloques literales y cuatro tablas.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `c943a9fd4c3be88f6e1b0b50d7b4187b246a8970` | `c29936564f65069c713e0ae66f693b49869978621ede712e6fa6c477fe516bf2` |
| Traducción anterior | `7ed5c25854dbc2958a1c70ea31a5d7780e700898` | `7ed1e714d40341a6009b9c5053f2bbc01c21b58f04463064816a90ec21a2a487` |
| Traducción revisada | `62d701f0ee7814a5c981c308fa71470e75f00cc8` | `23e86e21e1714bdf41b6bf3965afe07f4a2548195728127cf54eb7878b2fe1a8` |

Se contrastó el inventario de los 115 manifiestos anteriores: sus 497 entradas corresponden a páginas únicas y ninguna corresponde a ioctl_kd(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
