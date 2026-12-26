# CD-20261221-092 — Adjunción y desvinculación de memoria compartida de System V

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-092.json) · [Base](https://github.com/DeRootty/maGNUx/commit/6a49a28b9cbbd7ea706c2893e4bf996a0054b55e)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 474 de 501 (94,61 %). Quedan 27 pendientes.

## CD-20261221-092-01 — [shmop(2)](../shmop.md) · [Original roff](../original/shmop.2)

El borrador omitía la dirección del redondeo de SHM_RND, no expresaba que SHM_EXEC exige permiso de ejecución según esta página, confundía los permisos de lectura/escritura, mapeo y adjunción, e introducía una rotura tipográfica en el valor de error (void *) -1. También desfiguraba el significado de SHMLBA, la herencia y desvinculación en fork/execve/_exit y la secuencia del ejemplo lector/escritor.

Se restituyeron los tres criterios de dirección, los cuatro indicadores (SHM_RND, SHM_EXEC, SHM_RDONLY, SHM_REMAP), las actualizaciones de shm_atime, shm_dtime, shm_lpid y shm_nattch, las condiciones de destrucción, valores de retorno y cinco entradas de error; se distinguieron punteros relativos y absolutos, alineación, caché y portabilidad. Se cotejaron las cinco subsecciones, las tres muestras de terminal, el encabezado y los dos programas del ejemplo, preservando los ocho bloques literales y sus licencias.

Discrepancia entre páginas: shmop(2) establece que SHM_EXEC requiere permiso de ejecución, mientras que shmctl(2), blob 2d4008a8735792c309e5bdbf35e771ef52a4594c, afirma expresamente que no es necesario. Se mantienen fieles las dos traducciones y se remite a revisión del kernel; ninguna afirmación se certifica aquí como política efectiva. La posibilidad de adjuntar el mismo segmento varias veces al mismo proceso también apoya la necesidad de distinguir el contador de vinculaciones de una cuenta de procesos en shmctl(2). Se conserva POSIX.1-2008 en STANDARDS y el cambio a SHM_FAILED de POSIX.1-2024 en HISTORY, sin cambiar el retorno histórico ni el código ejemplificativo. El ejemplo lector pasa dummy sin inicializador explícito a IPC_RMID; se conserva el código original, no compilado ni ejecutado.

Véase también el [cotejo de shmctl(2)](cotejo-directo-090.md) y su [original roff](../original/shmctl.2).

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `EXAMPLES`, `SEE ALSO`), cinco subsecciones y ocho bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `e0ccd52484f3032a7c5d79389ee0325cbcf36e6b` | `1c376f673064d641ae01367cb9066e32a86fccb0e7e089ce185d9dcef8fea000` |
| Traducción anterior | `ba70f8537df2dbefe7b356b1c56719a1a26f530c` | `3432df4032e74c4b8cc8d1f7e7342db376584aa73eaa685f9db7aacb3964f1a6` |
| Traducción revisada | `7fbd33b7fdd3f7a4b946d350502d1f0b1f0c5968` | `fc82f671534090e5e160e9f1d7e6e5d748e2e9f2c6c676759d3d0d6817459290` |

Se contrastaron los 91 manifiestos anteriores: sus 473 entradas corresponden a páginas únicas y ninguna corresponde a shmop(2). Se conservaron el original roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
