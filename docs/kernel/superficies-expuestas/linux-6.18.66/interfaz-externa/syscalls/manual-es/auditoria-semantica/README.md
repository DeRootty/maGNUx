# Cotejo semántico de las traducciones de man-pages

> [Biblioteca española](../README.md) · [Método de incorporación](../metodo.md) · [Registro editorial](../../../../registro.md)

**17-12-2026. Registro histórico del cribado automatizado y de las correcciones parciales.** El estado actual del cotejo exhaustivo se mantiene en el [registro de cotejo directo, lote CD-20261217-001](cotejo-directo.md). Los datos inferiores corresponden al cribado anterior y no se recalculan tras cada lote.

Versión de partida: [commit 6b8ad52](https://github.com/DeRootty/maGNUx/commit/6b8ad525f58c1d79329f83f0bd3a2e8bb40dee36). Se cotejaron las versiones españolas publicadas con los originales exactos de man-pages 6.20 adjuntos. El análisis no valida la presencia ni el comportamiento de cada llamada en Linux 6.18.66.

## Cobertura y resultados

| Ámbito | Páginas | Frases o fragmentos fuente analizados | Alertas de comparación |
|---|---:|---:|---:|
| Nuevas traducciones automáticas | 494 | 29.918 | 2.375 pares con alerta, pertenecientes a 2.149 pasajes |
| Traducciones iniciales | 7 | 528 | 213 pares con alerta |
| Total del cribado | 501 | 30.446 | 2.588 pares con alerta |

Las unidades de comparación son frases delimitadas por puntuación, o fragmentos cuando la unidad editorial no es una oración completa (por ejemplo elementos de listas y celdas). No son un recuento lingüístico exacto de oraciones. Dentro del primer grupo, se incluyeron 5.099 encabezados como unidades de contraste y se mantuvieron 1.700 bloques literales; los bloques preformateados se excluyeron del análisis de la prosa. Los índices por frase conservan los resultados de la **versión de partida**, no son una certificación posterior a las correcciones.

Se inspeccionaron alertas por negación, obligación, exclusión, disyunción, modos de bloqueo, tipos de datos, valores de retorno, comparaciones y frases omitidas. Se corrigieron directamente contra el original **206 pasajes de 104 páginas**. Entre ellos, 164 corresponden a pasajes alertados por la retrotraducción; otros se localizaron mediante reglas de contraste directo o inspección del contexto. Las 7 páginas iniciales se conservaron; sus alertas no están cerradas individualmente. Los 1.985 pasajes alertados restantes del primer grupo, y las alertas del grupo inicial, no cuentan como errores confirmados ni equivalencias validadas. Una puntuación alta tampoco prueba equivalencia semántica. El cotejo directo exhaustivo sigue pendiente; no se atribuye aprobación al autor ni a un revisor humano.

Ejemplos de diferencias corregidas (consúltese el registro para los identificadores, procedencia y revisión de cada pasaje):

- [open(2)](../open.md): se restableció el significado de `O_NONBLOCK`; se recuperó la advertencia sobre el argumento `mode`.
- [copy_file_range(2)](../copy_file_range.md): la condición de error se aplica a cualquiera de los dos descriptores, no requiere ambos.
- [mmap(2)](../mmap.md): se corrigió la inversión de la obligación de rellenar con ceros una página parcial y el desenlace de la competencia atómica.
- [getrandom(2)](../getrandom.md): se restauraron las comparaciones de tamaño y el retorno de todos los bytes para la condición documentada.
- [F_DUPFD](../F_DUPFD.md): se restauró la comparación mayor o igual que `arg`.
- [UFFDIO_SET_MODE](../UFFDIO_SET_MODE.md): `.enable` activa y `.disable` desactiva.
- [semctl(2)](../semctl.md): se recuperó el requisito de permiso de modificación.

## Procedimiento y evidencias

1. Recuperar la alineación con el texto fuente y los fragmentos utilizados al traducir las 494 páginas, comprobar la coincidencia del texto reconstruido con el publicado y excluir los bloques literales. Para las 7 páginas iniciales, alinear por secciones de las fuentes y dividir el texto de cada sección en párrafos y frases; esa alineación es menos precisa, particularmente en listas de errno.
2. Generar una retrotraducción al inglés con un modelo local distinto: Argos es→en 1.9, SHA-256 `c54df2b62fceaf54a3ce5d97db6bf56efd7940063329f6778f4212d2acb370d4`. Los fragmentos con marcadores conservan el contexto de la versión de partida.
3. Separar frases por signos de fin de oración, preservando abreviaturas comunes. Comparar por alineación dinámica 1:1, 1:2, 2:1, 2:2 o salto; la puntuación heurística combina coincidencia de palabras inglesas simplificadas (72 %) y similitud de secuencia (28 %). Umbral auxiliar de baja coincidencia: 0,32 cuando hay al menos tres términos de contenido. Las reglas contrastan la presencia de negaciones, modalidad, condiciones, operadores, tipos y otros conceptos. Un cambio de forma lingüística, un error de retrotraducción o una alineación de listas imprecisa puede generar falsos positivos; también existen falsos negativos.
4. Inspeccionar directamente los pares y sus originales en los casos seleccionados; registrar correcciones con localizador estable, sección, extracto del fuente, motivo y huellas SHA-256 de los pasajes anterior/posterior. Mantener el aviso provisional de las traducciones y preservar los bloques de código y encabezados ya presentes en las páginas corregidas.

**Artefactos del cotejo:**

- [Registro de correcciones](correcciones.json): 206 entradas. Los IDs SEM-20261217-página-ordinal identifican el pasaje de la versión de partida; son identificadores de revisión editorial, no postulados de maGNUx.
- [Índice de resultados por frase](resultados-indice.json): particiones de las 494 páginas, con resultados automáticos detallados y huella de la versión examinada.
- [Resultados de las siete primeras páginas](resultados-previas.json): alineación por sección y puntuaciones/alertas de referencia; no certificación.
- [Metadatos de traducciones](../metadatos.json): huellas del texto publicado, de la primera versión cuando se modificó, y número de pasajes corregidos.
  
En los ficheros de resultados por frase, cada unidad usa el formato `[ordinal, sección, prefijo SHA256 del original, prefijo SHA256 de la versión española, comparaciones, ID de corrección o null]`. Cada comparación usa `[índice fuente, número de fragmentos fuente, índice retrotraducción, número de fragmentos retrotraducidos, puntuación × 1000, índices de alertas]`. El ordinal es base cero dentro del despiece de la página en la versión examinada, incluido el orden de encabezados, párrafos, definiciones, celdas y bloques literales. El campo `alerts` de cada fichero define los nombres asociados a sus índices. Los hashes de fragmento son localizadores, no se emplean para inferir identidad semántica. Las correcciones indican el fragmento original para su localización por texto y sección. Los resultados conservan las alertas previas incluso si el pasaje se corrigió, con vínculo a su ID editorial.

No se modificaron los originales ingleses ni los postulados constitutivos, el código del kernel o sus tablas. Antes de tomar decisiones sobre la autorización de una operación, se debe cotejar el original pertinente: el estado de una traducción no determina la semántica, permisos o ABI efectiva del kernel.


### Particiones del índice

- [resultados-01.json](resultados-01.json): 26 páginas (`_llseek.md` – `create_module.md`).
- [resultados-02.json](resultados-02.json): 34 páginas (`delete_module.md` – `getpid.md`).
- [resultados-03.json](resultados-03.json): 39 páginas (`getpriority.md` – `madvise.md`).
- [resultados-04.json](resultados-04.json): 25 páginas (`mbind.md` – `nice.md`).
- [resultados-05.json](resultados-05.json): 11 páginas (`open.md` – `pipe.md`).
- [resultados-06.json](resultados-06.json): 28 páginas (`pivot_root.md` – `sched_setaffinity.md`).
- [resultados-07.json](resultados-07.json): 30 páginas (`sched_setattr.md` – `shutdown.md`).
- [resultados-08.json](resultados-08.json): 28 páginas (`sigaction.md` – `time.md`).
- [resultados-09.json](resultados-09.json): 42 páginas (`timer_create.md` – `UFFDIO_POISON.md`).
- [resultados-10.json](resultados-10.json): 73 páginas (`UFFDIO_MOVE.md` – `PR_SET_FP_MODE.md`).
- [resultados-11.json](resultados-11.json): 73 páginas (`PR_SET_FPEXC.md` – `IP_TTL.md`).
- [resultados-12.json](resultados-12.json): 70 páginas (`IP_TRANSPARENT.md` – `FS_IOC_SETFLAGS.md`).
- [resultados-13.json](resultados-13.json): 15 páginas (`ioctl_fsmap.md` – `dqblk.md`).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md)

**Documentos de esta sección**

- [cotejo-directo-001.md](cotejo-directo-001.md)
- [cotejo-directo-002.md](cotejo-directo-002.md)
- [cotejo-directo-003.md](cotejo-directo-003.md)
- [cotejo-directo-004.md](cotejo-directo-004.md)
- [cotejo-directo-005.md](cotejo-directo-005.md)
- [cotejo-directo-006.md](cotejo-directo-006.md)
- [cotejo-directo-007.md](cotejo-directo-007.md)
- [cotejo-directo-008.md](cotejo-directo-008.md)
- [cotejo-directo-009.md](cotejo-directo-009.md)
- [cotejo-directo-010.md](cotejo-directo-010.md)
- [cotejo-directo-011.md](cotejo-directo-011.md)
- [cotejo-directo-012.md](cotejo-directo-012.md)
- [cotejo-directo-013.md](cotejo-directo-013.md)
- [cotejo-directo-014.md](cotejo-directo-014.md)
- [cotejo-directo-015.md](cotejo-directo-015.md)
- [cotejo-directo-016.md](cotejo-directo-016.md)
- [cotejo-directo-017.md](cotejo-directo-017.md)
- [cotejo-directo-018.md](cotejo-directo-018.md)
- [cotejo-directo-019.md](cotejo-directo-019.md)
- [cotejo-directo-020.md](cotejo-directo-020.md)
- [cotejo-directo-021.md](cotejo-directo-021.md)
- [cotejo-directo-022.md](cotejo-directo-022.md)
- [cotejo-directo-023.md](cotejo-directo-023.md)
- [cotejo-directo-024.md](cotejo-directo-024.md)
- [cotejo-directo-025.md](cotejo-directo-025.md)
- [cotejo-directo-026.md](cotejo-directo-026.md)
- [cotejo-directo-027.md](cotejo-directo-027.md)
- [cotejo-directo-028.md](cotejo-directo-028.md)
- [cotejo-directo-029.md](cotejo-directo-029.md)
- [cotejo-directo-030.md](cotejo-directo-030.md)
- [cotejo-directo-031.md](cotejo-directo-031.md)
- [cotejo-directo-032.md](cotejo-directo-032.md)
- [cotejo-directo-033.md](cotejo-directo-033.md)
- [cotejo-directo-034.md](cotejo-directo-034.md)
- [cotejo-directo-035.md](cotejo-directo-035.md)
- [cotejo-directo-036.md](cotejo-directo-036.md)
- [cotejo-directo-037.md](cotejo-directo-037.md)
- [cotejo-directo-038.md](cotejo-directo-038.md)
- [cotejo-directo-039.md](cotejo-directo-039.md)
- [cotejo-directo-040.md](cotejo-directo-040.md)
- [cotejo-directo-041.md](cotejo-directo-041.md)
- [cotejo-directo-042.md](cotejo-directo-042.md)
- [cotejo-directo-043.md](cotejo-directo-043.md)
- [cotejo-directo-044.md](cotejo-directo-044.md)
- [cotejo-directo-045.md](cotejo-directo-045.md)
- [cotejo-directo-046.md](cotejo-directo-046.md)
- [cotejo-directo-047.md](cotejo-directo-047.md)
- [cotejo-directo-048.md](cotejo-directo-048.md)
- [cotejo-directo-049.md](cotejo-directo-049.md)
- [cotejo-directo-050.md](cotejo-directo-050.md)
- [cotejo-directo-051.md](cotejo-directo-051.md)
- [cotejo-directo-052.md](cotejo-directo-052.md)
- [cotejo-directo-053.md](cotejo-directo-053.md)
- [cotejo-directo-054.md](cotejo-directo-054.md)
- [cotejo-directo-055.md](cotejo-directo-055.md)
- [cotejo-directo-056.md](cotejo-directo-056.md)
- [cotejo-directo-057.md](cotejo-directo-057.md)
- [cotejo-directo-058.md](cotejo-directo-058.md)
- [cotejo-directo-059.md](cotejo-directo-059.md)
- [cotejo-directo-060.md](cotejo-directo-060.md)
- [cotejo-directo-061.md](cotejo-directo-061.md)
- [cotejo-directo-062.md](cotejo-directo-062.md)
- [cotejo-directo-063.md](cotejo-directo-063.md)
- [cotejo-directo-064.md](cotejo-directo-064.md)
- [cotejo-directo-065.md](cotejo-directo-065.md)
- [cotejo-directo-066.md](cotejo-directo-066.md)
- [cotejo-directo-067.md](cotejo-directo-067.md)
- [cotejo-directo-068.md](cotejo-directo-068.md)
- [cotejo-directo-069.md](cotejo-directo-069.md)
- [cotejo-directo-070.md](cotejo-directo-070.md)
- [cotejo-directo-071.md](cotejo-directo-071.md)
- [cotejo-directo-072.md](cotejo-directo-072.md)
- [cotejo-directo-073.md](cotejo-directo-073.md)
- [cotejo-directo-074.md](cotejo-directo-074.md)
- [cotejo-directo-075.md](cotejo-directo-075.md)
- [cotejo-directo-076.md](cotejo-directo-076.md)
- [cotejo-directo-077.md](cotejo-directo-077.md)
- [cotejo-directo-078.md](cotejo-directo-078.md)
- [cotejo-directo-079.md](cotejo-directo-079.md)
- [cotejo-directo-080.md](cotejo-directo-080.md)
- [cotejo-directo-081.md](cotejo-directo-081.md)
- [cotejo-directo-082.md](cotejo-directo-082.md)
- [cotejo-directo-083.md](cotejo-directo-083.md)
- [cotejo-directo-084.md](cotejo-directo-084.md)
- [cotejo-directo-085.md](cotejo-directo-085.md)
- [cotejo-directo-086.md](cotejo-directo-086.md)
- [cotejo-directo-087.md](cotejo-directo-087.md)
- [cotejo-directo-088.md](cotejo-directo-088.md)
- [cotejo-directo-089.md](cotejo-directo-089.md)
- [cotejo-directo-090.md](cotejo-directo-090.md)
- [cotejo-directo-091.md](cotejo-directo-091.md)
- [cotejo-directo-092.md](cotejo-directo-092.md)
- [cotejo-directo-093.md](cotejo-directo-093.md)
- [cotejo-directo-094.md](cotejo-directo-094.md)
- [cotejo-directo-095.md](cotejo-directo-095.md)
- [cotejo-directo-096.md](cotejo-directo-096.md)
- [cotejo-directo-097.md](cotejo-directo-097.md)
- [cotejo-directo-098.md](cotejo-directo-098.md)
- [cotejo-directo-099.md](cotejo-directo-099.md)
- [cotejo-directo-100.md](cotejo-directo-100.md)
- [cotejo-directo-101.md](cotejo-directo-101.md)
- [cotejo-directo-102.md](cotejo-directo-102.md)
- [cotejo-directo-103.md](cotejo-directo-103.md)
- [cotejo-directo-104.md](cotejo-directo-104.md)
- [cotejo-directo-105.md](cotejo-directo-105.md)
- [cotejo-directo-106.md](cotejo-directo-106.md)
- [cotejo-directo-107.md](cotejo-directo-107.md)
- [cotejo-directo-108.md](cotejo-directo-108.md)
- [cotejo-directo-109.md](cotejo-directo-109.md)
- [cotejo-directo-110.md](cotejo-directo-110.md)
- [cotejo-directo-111.md](cotejo-directo-111.md)
- [cotejo-directo-112.md](cotejo-directo-112.md)
- [cotejo-directo-113.md](cotejo-directo-113.md)
- [cotejo-directo-114.md](cotejo-directo-114.md)
- [cotejo-directo-115.md](cotejo-directo-115.md)
- [cotejo-directo-116.md](cotejo-directo-116.md)
- [cotejo-directo-117.md](cotejo-directo-117.md)
- [cotejo-directo-118.md](cotejo-directo-118.md)
- [cotejo-directo-119.md](cotejo-directo-119.md)
- [perf_event_open-parcial.md](perf_event_open-parcial.md)

<!-- magnux:navigation:end -->
