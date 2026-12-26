# CD-20261222-113 — Operaciones sobre consolas virtuales

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-113.json) · [Base](https://github.com/DeRootty/maGNUx/commit/af96313e7f8cfe1c6d384c74b702480068736979)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 495 de 501 (98,80 %). Quedan 6 pendientes.

## CD-20261222-113-01 — [TIOCLINUX(2const)](../TIOCLINUX.md) · [Original roff](../original/TIOCLINUX.2const)

El borrador omitía la operación de volcado del subcódigo 0, confundía el resaltado de selección con un punto, el pegado de selección con sabores, el modo de ratón y sus teclas modificadoras con una modificación de información, y el apagado de la visualización con encender. Dañaba la expresión de C de TIOCL_SCROLLCONSOLE y traducía bracketed paste como pasta. Era impreciso en las rutas de dispositivos, permisos y coordenadas.

Se cotejaron los siete apartados, los diecinueve subcódigos, seis modos de selección, la estructura apuntada por argp, coordenadas y origen fila=columna=1, el permiso de superusuario o propietario del terminal, CAP_SYS_ADMIN desde Linux 6.7 para los cuatro modos indicados y los subcódigos PASTESEL y SELLOADLUT, y EINVAL al no habilitar notificación de ratón. Se restituyeron los subcódigos históricos 0, 1, 8, 9 y 16 con intervalos y dispositivos, la tabla 256 bits, shift_state, report_mouse, los tres modos VESA, la redirección de mensajes, los VT en primer plano, scroll, blank y unblank, el pegado entre delimitadores desde Linux 6.16, retornos y errores. Se mantuvo la sustancia del pasaje corregido anteriormente.

La afirmación inicial sobre superusuario o propietario se conserva junto con las restricciones adicionales CAP_SYS_ADMIN de Linux 6.7, sin derivar una política de autorización vigente. Se conserva la advertencia histórica sobre apagado frecuente de monitores dentro del pasaje VESA y su versión, sin generalizarla a pantallas modernas. Se restaura literalmente la expresión de direccionamiento de lines que aparece en el roff, sin promoverla como código compilado ni inferir alineamiento/ABI. No se realizaron operaciones ioctl de consola ni se comprobó su comportamiento.

Se cotejaron los siete apartados del original (`NAME`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `SEE ALSO`), diecinueve subcódigos, seis modos de selección, tres modos VESA y tres bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `65463d2bd002a1d6a067628bbdfe00bab7a1d716` | `66151aebae0eb13ce983e45add91be19675ffe132e24ab8edb2cafe37cd94ebf` |
| Traducción anterior | `ce4e167ec33aaa5d0ba5b16e787cca1c9187cdc0` | `ce59bd806c55f7c2cc15906cbbf13a402f15d9b27fe9d145b78eb61672fa2cd9` |
| Traducción revisada | `c1910719892359fa2ef125fe3ffb9fe1016c59e3` | `4ff1bb13d5447135d6f18d26e5cf8f08c446bb3dbc0650a27e1f1b051f4a46de` |

Se contrastó el inventario de los 112 manifiestos anteriores: sus 494 entradas corresponden a páginas únicas y ninguna corresponde a TIOCLINUX(2const). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
