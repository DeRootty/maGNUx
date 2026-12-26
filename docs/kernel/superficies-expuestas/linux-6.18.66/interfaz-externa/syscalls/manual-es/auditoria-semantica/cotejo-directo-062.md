# CD-20261220-062 — Gestión de claves del núcleo

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-062.json) · [Base](https://github.com/DeRootty/maGNUx/commit/6df9e138ad0fab7873c017b6f65ff3572f3c2256)

20-12-2026. Se incorpora una página. El acumulado alcanza 441 de 501 (88,02 %). Quedan 60 pendientes.

## CD-20261220-062-01 — [keyctl(2)](../keyctl.md) · [Original roff](../original/keyctl.2)

El borrador traducía la instanciación de claves como «instantánear» y alternaba entre «llave» y «clave». La advertencia del ejemplo resultaba ambigua. Se precisaron la cuota, los límites en bytes y la relación entre la clave solicitada, la clave de autorización y el llavero de destino. Se destacó la advertencia del original sobre la sustitución temporal de request-key.

Se cotejaron 11 apartados, 1 subapartado y 6 bloques literales. Se verificaron el orden de las 25 operaciones enumeradas y las 9 entradas de error. Los ejemplos se compararon con el texto visible del original tras normalizar los escapes de roff y los espacios.

### Comprobación estática

En el entorno Linux 6.18.64, GCC aceptó con `-Wall -Werror -fsyntax-only` referencias a SYS_keyctl y a las 25 constantes del manual en las cabeceras locales. No se compiló ni ejecutó el programa de ejemplo. No se consultaron ni modificaron claves y no se sustituyó request-key.

Los 61 manifiestos anteriores contienen 440 páginas distintas. Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
