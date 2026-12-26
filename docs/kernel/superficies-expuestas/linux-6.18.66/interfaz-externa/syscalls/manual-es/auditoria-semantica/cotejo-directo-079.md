# CD-20261221-079 — E/S vectorial y operaciones por llamada

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-079.json) · [Base](https://github.com/DeRootty/maGNUx/commit/92a4dfef1a539c727248c47a8f0273f0bd343808)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 461 de 501 (92,02 %). Quedan 40 pendientes. Las páginas extensas perf_event_open(2) y ptrace(2) permanecen pendientes; no se contabilizan parcialmente.

## CD-20261221-079-01 — [readv(2)](../readv.md) · [Original roff](../original/readv.2)

El borrador deformaba los conceptos scatter/gather, los requisitos de macros de prueba y de posicionamiento, el sondeo del dispositivo y la semántica por escritura de los indicadores RWF_*. En RWF_NOWAIT introducía un retorno inexistente; en RWF_ATOMIC mezclaba una afirmación de permiso con la prohibición del desplazamiento de 48 KiB, y desfiguraba el significado de torn-write protection. En RWF_DONTCACHE perdía el sentido de la retirada de caché y de writeback. También deterioraba la signatura ABI directa y la historia de los envoltorios de glibc.

Se restituyeron los seis prototipos, entrada dispersa y salida agrupada, orden de matriz, atomicidad respecto a otros procesos/hilos, los desplazamientos y sus actualizaciones, los ocho indicadores y sus límites, los dos casos de retorno de RWF_NOWAIT, la alineación natural, límites y protección ante fallos de RWF_ATOMIC, las garantías y excepciones de RWF_DONTCACHE, las cinco entradas de error, los dos argumentos de ABI cruda, los estándares, la historia, límites de IOV_MAX, el fallo de Linux 5.9/5.10 y el ejemplo. Se conservaron los seis bloques literales sin alteración; se mantuvo el roff original, con comentarios históricos y atribuciones.

Se cotejaron los 13 apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `VERSIONS`, `STANDARDS`, `HISTORY`, `NOTES`, `BUGS`, `EXAMPLES`, `SEE ALSO`), las cuatro subsecciones y los seis bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `26293219238ff51329f857d29ad2b5d66417c1e6` | `c993221abe0100b8bf5c8efb56f5653da60285999e2a1d9c0b89f28dfc9ca143` |
| Traducción anterior | `00dda91da0a4863d4e17cf3314eb301384a585e6` | `9ab19410e6c52e3a5ae8d21d296503c1cfdb4515bdfb8f83c56dfe204fc85593` |
| Traducción revisada | `e69f427a7d6affce7b21796283c02f1ef9aebc18` | `d843772e187340c80aa83aa1494e40010e3d96f4e1288dd87dfd99d20a2604f2` |

Se contrastaron los 78 manifiestos anteriores: sus 460 entradas son únicas y ninguna corresponde a readv(2). El original roff, autoría, licencia y comentarios históricos permanecen inalterados. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
