# CD-20261220-063 — Enlaces físicos y resolución de rutas

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-063.json) · [Base](https://github.com/DeRootty/maGNUx/commit/2a912941de926e3101e03e283c386d295e04a1ac)

20-12-2026. Se incorpora una página. El acumulado alcanza 442 de 501 (88,22 %). Quedan 59 pendientes.

## CD-20261220-063-01 — [link(2)](../link.md) · [Original roff](../original/link.2)

El borrador traducía los enlaces físicos como «enlaces difíciles», omitía el permiso de escritura en EACCES y dejaba ambiguo el tratamiento del enlace simbólico de origen. Se aclararon la resolución de rutas relativas, los permisos de directorio, el efecto de AT_SYMLINK_FOLLOW y la restricción entre montajes distintos del mismo sistema de archivos.

Se cotejaron 12 apartados, 2 subapartados y 7 bloques literales. Se verificaron los 2 indicadores y las 26 entradas de error.

### Pruebas independientes en Linux 6.18.64

Un programa en C compilado con GCC en un directorio temporal comprobó que los dos nombres compartían dispositivo e inodo y que el contador de enlaces pasó a 2. Se probaron rutas relativas con descriptores de directorio tanto en el origen como en el destino.

Mediante lstat y fstatat se verificó que link y linkat sin indicadores enlazaron el propio enlace simbólico. Con AT_SYMLINK_FOLLOW, el inodo resultante fue el del archivo de destino. También se comprobaron EEXIST, EBADF, ENOTDIR y EINVAL.

No se probaron NFS, enlaces entre montajes ni AT_EMPTY_PATH. Los 62 manifiestos anteriores contienen 441 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
