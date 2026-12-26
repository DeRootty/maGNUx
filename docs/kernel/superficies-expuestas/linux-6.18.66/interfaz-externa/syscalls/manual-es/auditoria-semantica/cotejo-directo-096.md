# CD-20261221-096 — Creación de extremos de comunicación

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-096.json) · [Base](https://github.com/DeRootty/maGNUx/commit/8c0b81c75e355ee07aade4228894b7f9c8e5b4a1)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 478 de 501 (95,41 %). Quedan 23 pendientes.

## CD-20261221-096-01 — [socket(2)](../socket.md) · [Original roff](../original/socket.2)

El borrador deformaba el extremo de comunicación y el criterio del menor descriptor libre, las finalidades y referencias de varias familias AF_*, la semántica de SOCK_SEQPACKET (omitía la orientación a conexión), SOCK_CLOEXEC, la distinción entre descriptor y descripción de archivo abierto, la comprobación SO_KEEPALIVE, los límites de los recursos, y las constantes históricas. Había una frase truncada en la operación F_SETOWN: faltaba la condición de rotura inesperada de una conexión SOCK_STREAM para SIGPIPE. En ENOBUFS/ENOMEM faltaba la condición de memoria insuficiente. La descripción de SOCK_STREAM ya había recibido una rectificación parcial.

Se restituyeron los requisitos de domain, type y protocol (incluido el caso protocol=0), las 24 filas de familias de direcciones y referencias, los seis tipos de socket y sus propiedades de fiabilidad, orden, conexión y límites de mensajes, los dos indicadores combinables mediante OR bit a bit desde Linux 2.6.27, la transferencia de datos con y sin conexión, la comprobación de vitalidad, SIGPIPE y SIGURG, la equivalencia F_SETOWN/ioctl y SIGIO, la cola de errores, las opciones, el retorno, las ocho entradas de errores, SOCK_CLOFORK no admitido por Linux, los estándares, la historia, el ejemplo por referencia y la bibliografía. Se mantuvo la sustancia del pasaje ya corregido durante el cribado parcial.

Se conserva DECet en la descripción de AF_DECnet porque así aparece en el original; no se presenta como un nuevo nombre normativo. Se preserva la afirmación del roff de que SIGPIPE se genera al enviar o recibir sobre un flujo roto, sin certificar su alcance para cada operación de Linux. Los comentarios de commits y referencias históricas de las familias de direcciones se conservan en el roff. No se comprueba por ejecución la disponibilidad actual de cada familia ni se extrapola la semántica del manual a todas las implementaciones.

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `EXAMPLES`, `SEE ALSO`), dos bloques literales y las 24 filas de la tabla de familias de direcciones.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `1d67b26d47894a0088650a0eed599591d5194842` | `24c3e05fe0d95a1079e47df7d2a5f777335f0418cc0b0ee507f6772e50108f54` |
| Traducción anterior | `d98ae8d9564db2555a6d7fcf2ca1a8e5b1dcf77e` | `017c041d0275c770710f8ba2ca065ff4ad70c65114fd627db81e25805227650e` |
| Traducción revisada | `5fd7b10bae0f231a954d09a585608768c2392d07` | `b2e3d6d855bd35fe63f9811e4c52006be02b5eb90c9b42efc5181fde0508a76d` |

Se contrastaron los 95 manifiestos anteriores: sus 477 entradas corresponden a páginas únicas y ninguna corresponde a socket(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y la evidencia del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
