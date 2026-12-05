# Apéndice A — Índices

> [Índice del manual](README.md) · [Introducción general](introduccion-general.md) · [Edición y licencia](00-edicion-y-licencia.md)

**Fuente:** GCC 16.1.0, `gcc/doc/gcc.texi`, líneas 207–246, blob `495f09bc9d3ec73daec1ebd3f32a5412c5fde34a`. Bloque 0382. Traducción directa asistida del texto del apéndice, pendiente de revisión humana y cotejo HTML íntegro. Copyright © 1988–2026 Free Software Foundation, Inc. GFDL 1.3 o posterior.

<!-- @node Indices
@appendix Indices -->

**Índices principales vigentes:** [concordancia completa con los tres índices oficiales de GCC 16.1.0](indices-html/README.md), 7269 ocurrencias; los índices de marcadores explícitos se conservan como patrimonio auxiliar. La cobertura de filas está consolidada; revisión de traducción conceptual y precisión semántica pendiente.

## Bloque 0382

- [Índice de opciones](#a1-índice-de-opciones): índice de opciones de línea de órdenes.
- [Índice de atributos](#a2-índice-de-atributos): índice de atributos de las extensiones GNU.
- [Índice de conceptos y símbolos](#a3-índice-de-conceptos-y-símbolos): índice de conceptos y nombres de símbolos.

## A.1. Índice de opciones

<!-- @node Option Index
@appendixsec Option Index -->

Las opciones de línea de órdenes de GCC se indexan aquí sin ningún `-` o `--` inicial. Cuando una opción tiene tanto forma positiva como negativa (por ejemplo, `-fopción` y `-fno-opción`), las entradas pertinentes del manual se indexan bajo la forma más apropiada; a veces puede resultar útil buscar ambas formas.

<!-- @printindex op -->

[Consultar índice de opciones consolidado con el HTML oficial](indices-html/opciones.md) · [Concordancia literal de marcadores Texinfo](indice-opciones.md).

## A.2. Índice de atributos

<!-- @node Attribute Index
@appendixsec Attribute Index -->

Este índice enumera únicamente los atributos de las extensiones GNU, por ejemplo, aquellos que deben utilizar el prefijo del espacio de nombres `gnu::` en la sintaxis estándar de atributos de C y C++.

<!-- @printindex at -->

[Consultar índice de atributos consolidado con el HTML oficial](indices-html/atributos.md) · [Concordancia literal de marcadores Texinfo](indice-atributos.md).

## A.3. Índice de conceptos y símbolos

<!-- @node Concept and Symbol Index
@appendixsec Concept and Symbol Index
@printindex cp -->

[Consultar índice de conceptos y símbolos consolidado con el HTML oficial](indices-html/conceptos.md) · [Concordancia literal de marcadores Texinfo](indice-conceptos-simbolos.md).

## Nota editorial — reconstrucción provisional

**Corte histórico 0383:** los recuentos que siguen pertenecen a la primera reconstrucción. Para la concordancia principal vigente con el HTML oficial véase la sección final GCC-R01.02.

El original contiene las instrucciones de impresión `@printindex op`, `@printindex at` y `@printindex cp`. El propio `gcc.texi` define los índices `op` y `at` y fusiona `fn`, `vr`, `ky`, `pg` y `tp` en `cp` mediante `@syncodeindex`. Por ello, no se interpreta el apéndice como un listado completo de entradas.

Se analizaron 41 archivos Markdown correspondientes a los capítulos 1–18 y las subdivisiones de capítulo 3 en la revisión fija [21671b7a](https://github.com/DeRootty/maGNUx/commit/21671b7a30635e6f5f907ddeb98c20bb7f875130). Se extrajeron los marcadores reconocibles dentro de comentarios HTML, con o sin arroba inicial, incluyendo múltiples marcadores separados por punto y coma. Se agregó la entrada de introducción procedente del bloque 0383. Los términos se conservan como claves textuales originales, incluso con marcado Texinfo cuando existe. Se ordenan por clave, no se reinterpreta el formato Texinfo ni se expanden condicionales, inclusiones o macros. La referencia de cada ocurrencia apunta a la línea del Markdown en la revisión fija (no a la línea del Texinfo upstream).

| Índice | Ocurrencias | Claves distintas |
|---|---:|---:|
| Opciones (`opindex`) | 4667 | 4223 |
| Atributos (`atindex`) | 460 | 458 |
| Conceptos y símbolos (`cindex`, `findex`, `vindex`, `kindex`, `pindex`, `tindex`) | 1316 | 1281 |
| Total | 6443 | 5962 |

Los recuentos se refieren a los marcadores capturados, no a todas las entradas del manual original. En 14 de los 41 archivos no se recuperaron marcadores: capítulos 1 y 2, introducción y secciones 3.1–3.3 y 3.15, capítulos 9, 11–14, 17 y 18. Esto no demuestra que sus fuentes carezcan de entradas. Queda pendiente el contraste de la cobertura con Texinfo original y HTML oficial, recuperar los marcadores omitidos, validar los destinos y traducir las claves conceptuales cuando proceda. No se certifica el índice definitivo.

[Fragmento original 0382](originales/0382-24-indices-gcc.texi) · [Fragmento original 0383](originales/0383-25-introduccion-general-revisar-gcc.texi).

## Recuperación adicional GCC-R01.02

[Suplemento de recuperación](indices-suplemento.md): 128 ocurrencias explícitas de fuentes correspondientes a secciones sin marcadores Markdown, con fuente y línea original y enlace a la sección traducida. No se agregan automáticamente a los 5962 términos únicos anteriores. Las siete fuentes restantes de ese grupo no contienen marcadores explícitos de los tipos buscados; no se certifica ausencia de índices implícitos. Queda el cotejo global y la integración definitiva.


## Reconstrucción consolidada de marcadores explícitos (histórico)

| Índice | Ocurrencias | Claves distintas dentro del índice |
|---|---:|---:|
| [Opciones](indice-opciones.md) | 4707 | 4254 |
| [Atributos](indice-atributos.md) | 460 | 458 |
| [Conceptos y símbolos](indice-conceptos-simbolos.md) | 1406 | 1366 |
| Total (suma por índice) | 6573 | 6078 |

Se fusionan las 6443 ocurrencias históricas, las 128 del suplemento de fuentes fuera de cola y dos marcadores de anexos: `contributors` (0377, ya preservado, no incluido en el recorrido inicial) y `FDL, GNU Free Documentation License` (0374, restaurado en el Markdown en la rectificación). Se agrupan claves textuales idénticas dentro de cada índice y se mantienen las ocurrencias. Los 6078 son suma de claves por categoría, no necesariamente claves globalmente distintas. Los enlaces históricos conservan su revisión fija; los recuperados de fuentes iniciales apuntan a la sección española con el número de línea original indicado, no a una ubicación inferida en Markdown. La [auditoría estructural inicial](https://github.com/DeRootty/maGNUx/actions/runs/47533151983) verificó 383 bloques, cero incidencias estructurales y 6445 marcadores explícitos en los fragmentos de cola, con un candidato ausente (FDL) recuperado aquí. No se declara equivalencia al índice completo generado por Texinfo, que requiere expansión de condicionales, inclusiones, macros, entradas implícitas y cotejo con HTML oficial, además de traducción conceptual.

## GCC-R01.02 — consolidación de cobertura HTML oficial (vigente)

| Índice | Ocurrencias | Claves distintas | Nodo Texinfo ES | Encabezado numerado ES | Anexo ES |
|---|---:|---:|---:|---:|---:|
| [Opciones](indices-html/opciones.md) | 4705 | 4252 | 4665 | 40 | 0 |
| [Atributos](indices-html/atributos.md) | 460 | 458 | 460 | 0 | 0 |
| [Conceptos y símbolos](indices-html/conceptos.md) | 2104 | 1967 | 2013 | 88 | 3 |
| Total | 7269 | 6677 | 7138 | 128 | 3 |

Se recuperan todas las filas de los tres índices HTML oficiales de GCC 16.1.0, preservando orden, claves originales y destinos de cada ocurrencia. Las dos ejecuciones produjeron las mismas filas y enlaces originales; la segunda resuelve los destinos por nodo original único o encabezado numerado, y los tres anexos por su documento. Cero filas sin destino español; cero enlaces a mero apartado padre. Cada clave puede tener varias ocurrencias: los 6677 son suma de claves distintas dentro de cada categoría. La [evidencia de generación](indices-html/verificacion.json) registra los SHA-256 de las cuatro páginas oficiales, y la [concordancia JSON](indices-html/concordancia.json) conserva el enlace inglés exacto con ancla. Los archivos Markdown enlazan a la línea de sección española en la revisión fijada y a la página inglesa. No se afirma correspondencia exacta de cada término con una línea de su traducción ni equivalencia lingüística completa de los conceptos; sus claves originales se preservan para consulta y la traducción conceptual sigue pendiente de revisión. La reconstrucción literal de 6573 ocurrencias permanece independiente; no sumar los dos recuentos.

Ejecuciones: [primera extracción](https://github.com/DeRootty/maGNUx/actions/runs/47555069231) y [consolidación por nodos](https://github.com/DeRootty/maGNUx/actions/runs/47555226093). [Generador](../../../../../scripts/consolidate-gcc-indices.py). No se declara certificación editorial general.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
