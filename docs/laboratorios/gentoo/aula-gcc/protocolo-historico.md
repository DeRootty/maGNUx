# Protocolo de traducción — histórico hasta el corte 0383

**Archivo histórico, no operativo.** Los puntos de continuación y estados contenidos aquí corresponden a distintos cortes anteriores; la referencia vigente es el [protocolo refundido](protocolo.md) y el [registro vivo](manual/registro-bloques.md).

> [Aula de integración](README.md) · [Índice del manual](manual/README.md)

El objetivo es traducir la obra completa desde la edición exacta GCC 16.1.0. No se sustituirá la traducción por explicaciones abreviadas ni por una adaptación libre de las opciones. El manual anterior sigue accesible como material de estudio comentado, pero no constituye evidencia de traducción completa.

## Procedimiento

1. Recuperar la fuente Texinfo de la etiqueta `releases/gcc-16.1.0` y registrar ruta, SHA de blob, nodo, sección e intervalo de cobertura. Cotejar con el HTML oficial.
2. Traducir en orden la prosa y los títulos, conservar comandos, opciones, macros, ejemplos, referencias y condiciones. Los índices Texinfo deberán reconstruirse en el apéndice de índices; no fingir que ya se han traducido.
3. No corregir silenciosamente una afirmación del original: si se detecta un problema, anotarlo fuera del texto traducido.
4. Mantener el estado por sección: pendiente, parcial con punto de corte exacto, texto traducido completo pendiente de revisión, revisado.
5. Conservar licencias y secciones invariantes, incluir avisos de atribución y registrar revisión. La edición pública cerrada requiere comprobación del cumplimiento íntegro de GFDL.
6. Verificar enlaces relativos y rutas; no enlazar capítulos inexistentes.
7. Añadir la adaptación experimental únicamente en el plano del aula, con referencia a las secciones y resultados reproducibles.

## Inventario de procedencia inicial

| Archivo original | Identificador del blob | Cobertura |
|---|---|---|
| gcc/doc/frontends.texi | 97e49f4e1165185eda3260712dd5461d2ad07b52 | Capítulo 1 |
| gcc/doc/standards.texi | 2e345713c2c5157700b50198ab82b6a17b91f4b1 | Capítulo 2 |
| gcc/doc/invoke.texi | 9207a021e64224b74d5019719c3d7e39a2663807 | Introducción del capítulo 3; 3.1–3.23 |
| gcc/doc/cppenv.texi | 0469ecd3feb1f3d44762d3ffa47dd1f4f8f630a4 | Variables de entorno del preprocesador incluidas en 3.21, líneas 1–99 |
| gcc/doc/implement-c.texi | 0439d88fcc9d6a41e22f14d205940002bf619dff | Capítulo 4, 4.1–4.18, líneas 1–852 |
| gcc/doc/implement-cxx.texi | 19af6d9eb183eb28425b94ba52ae0d17303a3233 | Capítulo 5, 5.1–5.2, líneas 1–62 |
| gcc/doc/extend.texi | 47e0865c676c76377e411543cf44cea5270b6176 | Capítulo 6 completo según la cola (6.1–6.13), líneas 1–14911; capítulo 7 parcial (7.1–7.13 hasta RX inclusive), líneas 14912–28343 |
| gcc/doc/md.texi | 6af646e3e01e369c7e1fe13a0d183e854f225000 | Incluido en 6.11.3: líneas 1–4, 1235–1238, 1251–1270, 1283–1440, 1447–1468 y extractos 1473–4376 de los bloques 0232–0258, separadores 4480 y 11823 y comentario 8787–8790; se excluyen las ramas exclusivas del manual interno |
| gcc/doc/gcc.texi | 495f09bc9d3ec73daec1ebd3f32a5412c5fde34a | Portada y aviso |
| gcc/doc/include/fdl.texi | af1a9c1d1965b115dbdf325cce17743eb094db74 | Fuente original íntegra |
| gcc/doc/include/funding.texi | d1583fabc0d8bec19f49bd13e78821cb0bc04527 | Fuente original íntegra |

Fuente: [etiqueta de GCC 16.1.0](https://github.com/gcc-mirror/gcc/blob/releases/gcc-16.1.0/gcc/doc/gcc.texi) y [manual oficial](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/).

## Voz editorial

La traducción usa español técnico de registro impersonal. Para las instrucciones al lector se emplean fórmulas como «utilícese», «se puede» o «es necesario», según el grado de obligación del original, sin alternar entre el tuteo y el tratamiento de usted. Se mantiene la tercera persona cuando el sujeto es GCC, una opción u otro componente. Los literales, el código, las referencias y las advertencias conservan su contenido.

## Terminología de trabajo

| Inglés | Español adoptado |
|---|---|
| front end | frontal |
| back end | backend |
| driver | controlador del compilador |
| compilation proper | compilación propiamente dicha |
| assembler / assembly | ensamblador / ensamblado |
| linker / linking | enlazador / enlace |
| translation unit | unidad de traducción |
| header | cabecera |
| hosted / freestanding | alojado / independiente |
| target | objetivo |
| dump | volcado |
| flag / option | indicador u opción, según contexto |

El [glosario anterior](../../../gcc/docs/90-glosario-tecnico.md) se conserva como apoyo; los términos deben cotejarse con el original y con el uso técnico.

## Próxima unidad pendiente

Las secciones 3.1 y 3.2 se han traducido en una segunda incorporación, incluida la entrada `@file` procedente de `libiberty/at-file.texi` (blob `080d1951d62df67643aaffa7a5acabf5d756864e`). La sección 3.4 contiene los tres bloques 0001–0003 (líneas 2448–2989); está completa según la cola Texinfo y pendiente de revisión. La sección 3.5 contiene los diez bloques 0004–0013 (líneas 2990–5216); está completa según la cola Texinfo y pendiente de revisión. La sección 3.6 contiene los dos bloques 0014–0015 (líneas 5217–5488); está completa según la cola Texinfo y pendiente de revisión. La sección 3.7 contiene el bloque 0016 (líneas 5489–5612); está completa según la cola Texinfo y pendiente de revisión. La sección 3.8 contiene los cuatro bloques 0017–0020 (líneas 5613–6565); está completa según la cola Texinfo y pendiente de revisión. La sección 3.9 comienza en el bloque 0021, línea 6566; se han traducido los bloques 0021–0042 (invoke.texi, líneas 6566–11528; incluye cppwarnopts.texi, líneas 1–87, blob 354336c5b9091ec7ddc45ac928b7ad3b0070e3bc, en el punto de @include). La sección 3.9 está completa según la cola, pendiente de revisión humana y cotejo HTML. La sección 3.10 contiene los bloques 0043–0048, líneas 11529–12778, nodo Static Analyzer Options; queda completa según la cola, pendiente de revisión humana y cotejo HTML. El bloque 0048 aportado coincide por SHA de blob con la rama de exportación. La sección 3.11 contiene los bloques 0049–0051, líneas 12779–13306, nodo Debugging Options; completa según la cola, pendiente de revisión humana y cotejo HTML. Los archivos aportados coinciden por SHA de blob con la rama de exportación. La sección 3.12 contiene los bloques 0052–0066, líneas 13307–16818, nodo Optimize Options; completa según la cola, pendiente de revisión humana y cotejo HTML. La sección 3.13 contiene los bloques 0067–0073, líneas 16819–18275, nodo Instrumentation Options; completa según la cola, pendiente de revisión humana y cotejo HTML. La sección 3.14 contiene los bloques 0074–0078 (invoke.texi, líneas 18276–18336, con inclusión de cppopts.texi, líneas 1–636, blob 94490775509f4b240551d5e4b0592a721f99ad21); completa según la cola, pendiente de revisión humana y cotejo HTML. La sección 3.15 ya estaba traducida. La sección 3.16 contiene los bloques 0079–0081, líneas 18363–18831, nodo Link Options; completa según la cola, pendiente de revisión humana y cotejo HTML. La sección 3.17 contiene los bloques 0082–0084 (invoke.texi, líneas 18832–18940, con inclusión de cppdiropts.texi, líneas 1–200, blob 51432e50fd85f150b195180905673021f12c08b0); completa según la cola, pendiente de revisión humana y cotejo HTML. La sección 3.18 contiene los bloques 0085–0088, líneas 18941–19713, nodo Code Gen Options; completa según la cola, pendiente de revisión humana y cotejo HTML. La sección 3.19 contiene los bloques 0089–0094, líneas 19714–21144, nodo Developer Options; completa según la cola, pendiente de revisión humana y cotejo HTML. La sección 3.20 contiene los bloques 0095–0164, invoke.texi líneas 21145–37451, con inclusión de avr-mmcu.texi 1–83 (blob 37c4a41d53fd55f7ea4e561dc4ded7ecbe2cf435), riscv-ext.texi 1–753 (blob 36b4dff31ff4d58e45aa3a1a9730d3fd5a75ba7e), riscv-mcpu.texi 1–97 (blob f7b03a8f40fb14652322fd4d2df5e6b38f74bd75) y riscv-mtune.texi 1–67 (blob 6865bd6fbf708f36e4cfe41c20876fbca2991922), nodo Target-Specific Options; completa según la cola, pendiente de revisión humana y cotejo HTML. AArch64, Adapteva Epiphany, AMD GCN, ARC, ARM, AVR, Blackfin, C6X, CRIS, C-SKY, Cygwin/MinGW, Darwin, DEC Alpha, eBPF, FR30, FRV, FT32, GNU/Linux y H8/300, HPPA, IA-64, LM32, LoongArch, LynxOS, M32C, M32R/D, M680x0, MCore, MicroBlaze, MIPS, MMIX, MN10300, Moxie, MSP430, NDS32, Nvidia PTX, OpenRISC, PDP-11, Picolibc, referencia PowerPC, PRU, RISC-V, RL78, IBM RS/6000 y PowerPC, RX, S/390 y zSeries, SH, Solaris 2, SPARC, System V, V850, VAX, Visium, VMS, VxWorks, x86, x86 para Windows, Xstormy16, Xtensa y zSeries completos según la secuencia. La sección 3.21 contiene los bloques 0165–0167, nodo Environment Variables: invoke.texi, líneas 37452–37624, con inclusión de cppenv.texi, líneas 1–99. Está completa según la cola y cotejada con el HTML oficial de GCC 16.1.0, con revisión humana pendiente. La sección 3.22 contiene el bloque 0168, invoke.texi líneas 37625–37759, nodo Precompiled Headers. Está completa según la cola y cotejada con el HTML oficial, con revisión humana pendiente. La sección 3.23 contiene los bloques 0169–0170, invoke.texi líneas 37760–38116, nodo C++ Modules. Está completa según la cola y cotejada con el HTML oficial, con revisión humana pendiente. Cierra la traducción directa del capítulo 3. El capítulo 4 contiene los bloques 0171–0174, implement-c.texi líneas 1–852, nodo C Implementation; completo según la cola. Se verificaron los 18 apartados frente al HTML oficial; queda pendiente la revisión humana. El capítulo 5 contiene el bloque 0175, implement-cxx.texi líneas 1–62, nodo C++ Implementation; completo según la cola y cotejado con el HTML oficial, con revisión humana pendiente. El capítulo 6 contiene los bloques 0176–0269, extend.texi líneas 1–14911, nodo C Extensions, con inclusión de los extractos de md.texi indicados en la tabla. La traducción directa está completa según la cola (apartados 6.1–6.13); quedan pendientes el cotejo HTML íntegro y la revisión humana. El capítulo 7 contiene los bloques 0270–0328, extend.texi líneas 14912–28343, nodo Built-in Functions. Es una traducción parcial (apartados 7.1–7.12 y parte de 7.13 hasta RX inclusive), pendiente del cotejo HTML íntegro y la revisión humana. Siguiente: `0329-07-extend.texi`, desde la línea 28344, S/390 System z. Véase el [registro de entregas](manual/registro-bloques.md). Quedan pendientes el resto del capítulo 7, los capítulos 8–18 y anexos. El alcance es toda la obra, incluidos los lenguajes, objetivos de compilación, herramientas y apéndices que no sean relevantes para Gentoo. No se anuncia un porcentaje de cobertura basado en el número de archivos ni se da por terminada una sección por haberla resumido.

## Automatización por lotes

El [motor de traducción](../../../../tools/traduccion-gcc/README.md) utiliza el archivo HTML oficial generado de GCC 16.1.0 como representación desplegada de Texinfo. Mantiene separado el borrador automático de la edición editorial. La cobertura de segmentos no sustituye el cotejo de nodos, licencia y fidelidad técnica. La ejecución de pago es opt-in mediante secret y activación manual o variable de programación.

## Notas de investigación vinculadas a la traducción

Desde el corte 0020, en cada nueva entrega se evaluará si surgen observaciones relevantes. Las notas se incorporarán al [cuaderno GCC común](../../../notas/gcc/README.md) y al [cuaderno Gentoo](../../../notas/gcc/gentoo.md) cuando sean pertinentes, con fuente, versión, distinción documental/hipótesis/evidencia y límites. No se alterará el texto traducido para insertar interpretaciones del proyecto. Cuando se aborden Slackware, Arch y LFS, se seguirá el mismo método con sus fuentes y protocolos propios. La ausencia de una observación nueva también es válida; no se fabricará una nota por fragmento. Aclaración del 30-11-2026: la pausa del desarrollo conceptual no impide identificar mecanismos documentados y preguntas experimentales aprovechables por los laboratorios existentes. Conservar D/H/P separados de E y de nuevos postulados; actualizar referencias reservadas de los laboratorios II–IV sin iniciar sus protocolos. Recuperación del corte 0127–0150: GCC-N87–N95 y G-N40–G-N45; traducción sin cambios en aquella recuperación. Entrega 0151–0158: GCC-N96–N99 y G-N46–G-N49; referencias reservadas de II–IV. Entrega 0159: x86 parcial; no se abren protocolos de laboratorio nuevos. El registro de entregas se actualiza al publicar cada fragmento; las notas de investigación no sustituyen la traducción.

**Actualización 04-12-2026:** recuperación temática de 0159–0328 en GCC-N100–N117 y G-N50–G-N57, con referencias reservadas de II–IV. Se distinguen las notas documentales y propuestas de los resultados; no se ejecutan nuevos ensayos. El registro de entregas mantiene la continuación exacta 0329.


**Actualización 05-12-2026 (corte 0381):** prevalece el [registro de bloques](manual/registro-bloques.md) sobre los puntos de corte históricos anteriores de este protocolo. 381/383 bloques atendidos, 377 traducidos y cuatro GPLv3 con traducción informativa íntegra pendiente; original GFDL y traducción adicional publicados, colaboradores traducidos y original preservado. Siguiente 0382 (índices), después 0383 (revisión introducción). Cierre requiere reconstrucción real de índices, cotejo HTML íntegro, revisión humana, licencia, atribución y auditoría de navegación. El cuaderno común y los cuatro reservados/activos registran el corte, sin pruebas nuevas.


**Actualización 05-12-2026 (corte 0383):** cola original agotada. El [registro](manual/registro-bloques.md) distingue 379 bloques con texto traducido, incluido el apéndice con índices provisionales, y cuatro GPLv3 documentados con traducción íntegra adicional pendiente. Se han recuperado 6443 ocurrencias de índices; faltan comparación exhaustiva y validación. El cierre editorial no se certifica por recepción de fragmentos. Se mantienen revisión humana, licencia, auditoría de navegación y refundición de cuadernos como tareas independientes. No se ejecutan nuevos ensayos.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
