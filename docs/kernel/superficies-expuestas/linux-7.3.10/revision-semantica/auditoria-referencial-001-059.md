# Acta de auditoría transversal de integridad referencial — T-002, lotes 001–059

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Registro de evidencia reproducible](auditoria-referencial-001-059.json) · [Protocolo de recuperación](recuperacion-lotes.md)

**01-01-2027. Corte auditado:** [a869dfec28eeab6c50f8003c591a46ce9db42416](https://github.com/DeRootty/maGNUx/commit/a869dfec28eeab6c50f8003c591a46ce9db42416), último lote publicado 059; árbol `e05c3d442f82bb09a51286085c5a90d2c860d774`. Revisiones del kernel: `2c7bb1d0212c23234a9f85123eb7a36eecc76776` (6.18.66) y `ea5adf2e9e933a41805de530979d773340ee0cc0` (7.3.10). Encargo del autor: auditoría transversal antes de continuar con el 060. No es un lote ni certificación de revisión semántica, traducción, suficiencia de evidencia o ejecución.

## Resultado y alcance acreditado

| Control | Resultado del corte rectificado |
|---|---|
| Manifiestos, esquemas e índice | 59/59; 311/311 fichas indexadas y enlazadas al manifiesto correspondiente |
| Registros de rutas | 3.157 originales → 3.158 (2.539 → 2.540 rutas nominales distintas); sin duplicados por lote |
| Comparación de extremos Git | 6.316 instancias: 5.875 objetos positivos coincidentes y 441 ausencias comprobadas; cero discrepancias de objeto |
| Enlaces de fuente en fichas | 6.010 ocurrencias: 6.004 contra extremos fijados (incluye un árbol contextual), cuatro a archivos históricos y dos a commits históricos |
| Anclas | 677 ocurrencias; lectura de 256 archivos (incluye los cuatro archivos del antecedente Skylake), un límite inválido y un rango visible discordante rectificados; cero residuos confirmados |
| Contratos estructurados | 878 entradas; 3.578 referencias fuente comprobadas contra su manifiesto; cero faltantes o fichas ajenas |
| Inventario diferencial | Cinco familias, 514/514 cambios reconstruidos de árboles no truncados; ruta, tipo de cambio, modos y blobs coinciden. 129 referenciadas literalmente, 385 residuales |
| Cruce man-pages | 941 registros: 863 referentes a la selección central (717 con par de hashes, 146 por ruta/estado), 78 complementarios (19 originales distintos fuera de esa selección); 162 filas con hashes explícitos coincidentes; 501/501 traducciones presentes en el árbol |
| Navegación del corte original | 3.040 enlaces relativos en fichas e índices del diferencial y 11 anclas internas; cero destinos y anclas no resueltos; seis enlaces directos a manifiestos añadidos |
| Etiquetas visibles | 5.689 versiones explícitas y 589 rangos explícitos tras rectificar, sin discrepancias con URL/ancla |
| Regresión estructural | 80 errores en el corte original, código 1; cero en el rectificado, código 0; el error adicional de límite de línea fue confirmado por lectura upstream |

Las comparaciones de objetos se realizaron por consulta a árboles Git de ambos commits y de los subárboles requeridos (107 consultas de subárboles seleccionados sin truncamiento ni error, más raíces y los cinco pares de familias del inventario). Se conserva el detalle por lote, las verificaciones de anclas y las rectificaciones en el JSON asociado. Se verificaron también los tres commits históricos de Skylake con su filiación, y los cuatro archivos fijados para ese antecedente. No se computan como extremos nuevos del inventario. Los registros de fuentes sin enlace explícito en una ficha del mismo lote (785) son el universo de consultas adicionales o fuentes de contratos; no se convierten por defecto en omisión, porque el manifiesto preserva su identidad. Hay tres rutas consultadas con ausencia en ambos extremos, conservadas como registros negativos, no como archivos disponibles. No hay links positivos en el manifiesto a un extremo sin objeto.

## Incidencias y rectificaciones

| Lote | Incidencia | Tratamiento |
|---|---|---|
| 001 | `security/landlock/audit.c` citado en [Landlock](landlock.md), pero ausente del [manifiesto](lote-001.json) | Incorporación de la evidencia base ya citada (`60ff217ab95b5dcf4aee907a5d2971aa0ad7cfd8`); identidad del objeto destino `e02963834e4836296c6b99400c4b967a7fe10b78` contrastada ahora, sin nuevo cotejo semántico. Fuera del inventario de 514. |
| 002 y 003 | 19 campos URL positivos para objetos ausentes (16 rutas distintas; 6 extremos en 002 y 13 en 003) | Ausencia comprobada en el árbol fijado. URL nula en [002](lote-002.json) y [003](lote-003.json), conservando ruta y SHA nulos; original en registro JSON de rectificación. |
| 007 | Enlace a `kernel/bpf` no identificado como evidencia | Referencia [contextual a árbol](lote-007.json) con SHA `13716de0facaae1e9fdc8ff74cd1326193a9db80`; no es blob ni nueva cobertura. |
| 042 | 52 ocurrencias en seis fichas, 44 rutas, SHA mal transcrito `ea5adf2e9e933a42805de530979d773340ee0cc0` (404 comprobado) | Sustituido por el SHA destino fijado, con todas las rutas/blobs del [manifiesto](lote-042.json) confirmados. No se alteró el contenido técnico. |
| 053 | Etiqueta L1466–L1521 y URL hasta L1517 en [proveedores UART](serie-proveedores-moxa-bus.md) | Se confirmó que L1517–1521 incluye la copia a usuario, posible `-EFAULT`, retorno y cierre. Se extiende el enlace a L1521, conforme a la etiqueta y a la descripción previa. |
| 054 | Rango L749–L826 en [mISDN](misdn-retirada.md); el blob de base tiene 825 líneas | URL y etiqueta quedan L749–L825; se conserva el contenido del análisis. |
| 002, 003, 011–014 | Seis cruces de man-pages sin retroenlace directo al manifiesto de su lote | Añadido el enlace a cada manifiesto sin alterar los originales ni sus hashes. |
| 058 | Cuatro enlaces a archivos y dos a commits históricos inicialmente no comparables con los extremos | No es error: `control_fuentes.evidencia_historica` ya los acredita. Se contrastaron los objetos originales; se conservan sin modificación. |

Son 81 incidencias/ocurrencias de control tratadas: 80 estructurales (52 SHA, 19 campos URL, 6 retroenlaces, un registro de fuente, un contexto de árbol y un rango visible) más un límite de línea upstream. No se contabilizan como 81 rutas nuevas, ni se añaden avances al 059. La rectificación de las cinco rutas y las siete primeras referencias del cierre 059 queda íntegra y se comprueba nuevamente.

## Prevención de regresión

Se incorpora [comprobador referencial](../../../../../scripts/check-t002-references.py), código inferido por el asistente conforme a GPL-2.0-only. Distingue esquemas históricos (falla ante un formato desconocido), identidad de extremos, ruta, objetos cotejables con el inventario, fuentes de contratos, contextos de árbol, antecedentes históricos, citas, etiquetas, cruces de manual e índice. No deduce cobertura semántica de la existencia de una fuente.

```bash
python3 scripts/check-t002-references.py --through 59
# Con un repositorio Linux local que contenga ambas revisiones y antecedentes:
python3 scripts/check-t002-references.py --through 59 --kernel /ruta/al/repositorio/linux
```

El primer modo se ha ejecutado sobre los archivos exactos del corte y la versión rectificada. El segundo añade cotejo del árbol Git original, fuentes y límites de líneas, y contraste de los cinco subárboles; esta sesión efectuó esas comprobaciones por API Git/lectura directa de los blobs fijados, no mediante un clon Linux local. No se integró una nueva acción CI; el protocolo añade el control a los cierres futuros. Los estados de salida son 0 (sin discrepancias estructurales comprobadas), 1 (discrepancias), 2 (auditoría no ejecutada íntegramente). El control de disponibilidad HTTP sigue siendo independiente de este contraste de objetos.

## Continuidad, pendientes y dictamen

La rama `recuperacion/T-002-lote-059` en `c03a469fb7dd7138b24cb92ffa8c1e7235efccaf` solo difiere del master de referencia por `checkpoint-lote-059.json`. Sus 25 fuentes con hashes, 14 contratos, 10 inventarios de directorios, consulta sin contenido y rectificación histórica coinciden con la publicación 059; 229 incertidumbres previas conservadas y 244 finales. Queda prescindible, retirada manual pendiente; no se ha borrado. Conservar master y las tres ramas permanentes archive, export e investigación.

**Dictamen:** auditoría transversal referencial cerrada en el alcance definido de los lotes 001–059. Cero discrepancias confirmadas pendientes de tratamiento en ese alcance. No significa que todo lo semánticamente necesario se haya citado, que se haya releído cada frase de las fuentes, recalculado cada SHA-256 de los blobs o cada original de man-pages, firmado los tarballs, validado la traducción, probado el firmware/hardware ni ejecutado el kernel. No se revalidaron los tarballs de man-pages ni sus firmas; los 19 originales complementarios se acreditan aquí por coherencia de los registros históricos, no por nueva adquisición. Mantener todos los pendientes técnicos, humanos y textuales de T-002; T-015 sigue bloqueada hasta su cierre documental explícito, sin modificar la semilla Linux vanilla + SysVinit ni T-001/GCC.

No se abrió el lote 060. Último lote natural publicado: 059, siguiente: 060 conforme a su alcance ya registrado. La previsión del corte 059 se mantiene: 129/514 rutas con referencia literal (25,10 %), residual 385, media móvil 3,1 rutas/lote, estimación de 125 lotes adicionales (horizonte literal 184), sin plazo ni certificación de cierre semántico.
