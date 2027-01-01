# Protocolo de recuperación intermedia de lotes T-002

> [Índice semántico](README.md) · [Pendientes de maGNUx](../../../../notas/PENDIENTES.md)

**Adoptado y precisado el 27-12-2026 por instrucción del autor.** Aplicable a los lotes siguientes y al trabajo que se retome. Una interrupción de sesión, cuota, red o entorno no debe obligar a repetir evidencias comprobadas. Un checkpoint NO es un lote terminado, no avanza el contador, no altera prioridades ni acredita revisión humana o ingeniería.

## Secuencia de trabajo y persistencia

1. **Fijación y adquisición.** Registrar lote, alcance y exclusiones, SHA base de maGNUx y revisiones exactas upstream, rutas, hashes Git/SHA-256 comprobados, consultas fallidas, inventarios (incluidas limitaciones de paginación) y ubicación de artefactos. Guardar un checkpoint al completar este paso o antes de esperar una recuperación larga.
2. **Análisis incremental.** Por cada grupo coherente de contratos/fichas, conservar borradores y evidencia de cada caso, estados (confirmado estáticamente, incertidumbre, pendiente), límites y acciones restantes. Guardar otro checkpoint al terminar cada grupo; si se aproxima una restricción o interrupción, guardar también el estado alcanzado sin esperar una ficha completa.
3. **Integración provisional.** Guardar manifiesto, borradores y detalle de pendientes antes de ejecutar auditorías de navegación, integridad o de publicación; anotar el resultado de cada prueba y la versión exacta a la que corresponde. Guardar inmediatamente si una auditoría falla o queda pendiente.
4. **Cierre del alcance.** Solo tras revisar los criterios de cierre documental del índice, verificar que el árbol preparado corresponde al auditado y publicar en la rama principal sin sobrescribir avances ajenos. Registrar commit y verificar head/manifiesto en remoto; distinguir cotejo estático focalizado, textual/bilingüe y ejecución. El siguiente lote se propone solo tras esta comprobación.
5. **Retirada de artefactos provisionales.** Una vez verificada la publicación definitiva y comprobado que no queda evidencia exclusiva en la rama provisional, eliminar la rama de recuperación y sus borradores/cachés exclusivos que ya no resulten necesarios. Conservar en master las fuentes identificadas, hashes, contratos, alcance, auditorías y pendientes necesarios para la revisión humana. Verificar que la rama provisional ya no existe; no confundir retirada de la referencia con borrado físico inmediato de objetos Git. Si la herramienta no permite eliminar la rama, registrar la retirada pendiente y comunicarlo; no marcarla eliminada sin comprobarlo.

## Formato y ubicación

- Rama separada por lote: `recuperacion/T-002-lote-NNN`. Cada actualización es un commit de avance no contabilizable, con parent verificable y sin forzar refs. Mantener el histórico únicamente mientras el lote esté abierto o no haya sido verificada su integración definitiva.
- Manifiesto `checkpoint-lote-NNN.json`: lote, fecha, `estado=checkpoint-incompleto-no-contabilizar`, SHA de base principal, refs upstream, rutas y hashes, artefactos redactados y sus hashes, pruebas realizadas/pendientes, incertidumbres, descripción exacta del siguiente paso. No registrar claves ni datos privados. No duplicar fuentes de terceros innecesariamente; conservar URL fijada y huella verificable, y archivo de origen autorizado cuando sea necesario para recuperar miembros exactos y no esté ya garantizada su disponibilidad.
- Guardar fichas parciales en la misma rama. Comprobar que commit/ref remoto existen y coinciden con el artefacto preparado; no confundir caché local, commit sin referencia ni borrador conversacional con persistencia remota. Si falla la publicación, declarar el checkpoint local no sincronizado y su ruta; no atribuirle persistencia remota.
- En la reanudación, leer primero el head de master y el último checkpoint; si ya está integrado, verificar y no duplicar. En caso contrario, comparar base, hashes y estado de artefactos, recuperar únicamente lo ausente o inconsistente, revalidar sin redescargar fuentes íntegras y continuar por los pendientes. Si cambió master, reconciliar explícitamente antes de integrar; nunca forzar la actualización. Si tarball/artefacto no disponible, conservar huellas y registrar limitación; no atribuir nueva comprobación al resultado histórico.
- No introducir la rama provisional en la tabla de lotes completados de master. El documento final debe ser autosuficiente: puede registrar la recuperación como dato histórico, pero no depender de enlaces a commits o ramas provisionales que se retirarán al cierre. Mantener los pendientes de ejecución y revisión humana; el presente procedimiento no es el futuro proceso de revisión humana, que sigue por desarrollar tras el cotejo.

## Primer ejercicio de recuperación

Lote 025 (checkpoint independiente verificado durante el trabajo): se recuperaron 205 blobs de fuentes, 103 rutas y cuatro fichas que contenían 19 contratos; sus hashes se comprobaban localmente y la rama provisional se confirmó remotamente antes de continuar. No se contabiliza el checkpoint. La reanudación conserva L025-T, pues no estaban accesibles los tarballs de man-pages. El [manifiesto del lote](lote-025.json) registra el alcance efectivamente integrado y los pendientes. Su publicación definitiva se verificó en el corte a089971b36c0a769abd4c60733245d9e05a31062; el árbol del candidato auditado coincide con el integrado. La rama de recuperación ya no es necesaria.

## Control de ramas entre iteraciones — 31-12-2026

Por instrucción del autor, en cada transición entre lotes (incluidas las reanudaciones tras interrupción) inventariar las ramas remotas, comparar las temporales con `master` y comunicar explícitamente al autor, junto al informe de avance, las ramas **prescindibles/borrables**, las **todavía necesarias** y las **ya retiradas y verificadas**. Identificar rama exacta, razón, estado de publicación y cualquier evidencia exclusiva o dependencia. Aun si no hay candidatas a retirada, indicarlo. No clasificar como borrable por antigüedad, por divergencia Git o por número de commits: cotejar el contenido, los manifiestos y los pendientes. No contabilizar checkpoints como lotes. La retirada sigue sujeta al paso 5 y a las capacidades disponibles; si requiere intervención del autor, informar con el nombre exacto de la rama y no afirmar que se borró. No retirar ramas funcionales o históricas sin decisión específica del autor.

### Inventario de referencia — 31-12-2026

| Rama | Clasificación | Razón |
|---|---|---|
| `master` | Principal, conservar | Corpus y registro de referencia. |
| `investigacion/ingenieria-emergente` | Funcional, conservar | [Registro de factores y aulas](https://github.com/DeRootty/maGNUx/blob/investigacion/ingenieria-emergente/docs/ingenieria-emergente/README.md), trabajo propio y T-015 programada. |
| `export-gcc-16.1.0-pendientes` | Fuente documental, conservar | Exportación numerada utilizada por el [registro de bloques GCC](../../../../laboratorios/gentoo/aula-gcc/manual/registro-bloques.md); necesaria para el cotejo y la trazabilidad todavía abiertos. No fusionar con master. |
| `archive/absorbed-docs-2026-05-26` | Archivo histórico, conservar | [Paquete de documentos históricos absorbidos](https://github.com/DeRootty/maGNUx/blob/archive/absorbed-docs-2026-05-26/README_ARCHIVE.md), no un checkpoint operativo; preservar memoria documental. |
| `recuperacion/T-002-lote-044` | Prescindible, retirada manual pendiente | Publicación definitiva [4e3d047](https://github.com/DeRootty/maGNUx/commit/4e3d047acf6463dbb4052ea6dd06e8e5df3f1abb); 14 de 15 archivos finales con blob idéntico en el master actual; el restante, PENDIENTES.md, conserva íntegra la versión del lote y añade PD-001. Las 78 rutas y sus hashes coinciden con el [manifiesto definitivo](lote-044.json); 19 contratos y 93 bloques de incertidumbre conservados. Solo el checkpoint provisional es exclusivo; las limitaciones y resultados necesarios están publicados. El checkpoint confirma que la retirada quedó pendiente. No se ha borrado en esta revisión. |

No existe rama de recuperación 045 en este corte; la próxima iteración debe comenzar por ese lote, sin repetir 044. Este inventario refleja la fecha indicada; no sustituye la comprobación remota de cada transición. [Ramas del repositorio](https://github.com/DeRootty/maGNUx/branches).

## Previsión móvil de finalización tras cada lote — 31-12-2026

**Mandato del autor:** incluir una previsión actualizada en cada informe de cierre de lote T-002, desde el corte 051 en adelante. Esta previsión es planificación, no criterio de certificación o cierre. No altera el orden natural de lotes, el alcance técnico, los pendientes existentes, la prioridad de la semilla ni la condición previa de T-015.

### Método reproducible

1. Leer el último lote **publicado y verificado** en master y los manifiestos anteriores; excluir checkpoints y contabilizar solo una vez cada ruta literal. Cruzar el inventario diferencial fijo (514 rutas de las cinco familias en este corte) con `evidencia[].ruta` (001–003), `fuentes_consultadas[].path` (004–006) y `fuentes[].path` (007 en adelante) acreditadas; ante formatos nuevos o ambiguos, detener el recuento y adaptarlo explícitamente. No convertir una mención o ausencia literal en cobertura semántica ni en prueba de ausencia de una operación.
2. Para cada lote, registrar número de contratos focalizados documentados (separando contexto y cambios cuando conste), rutas del inventario referenciadas por primera vez, residual por familia y bloques de incertidumbre conservados. Contabilizar por separado el volumen de fuentes auxiliares: no suma al avance literal del inventario. Cotejar el método y alcance si cambia el denominador, conservar los cortes previos y advertir cualquier falta.
3. Usar como previsión principal de agotamiento **literal** la media aritmética móvil de las diez últimas publicaciones: si R es el residual y v es el promedio de nuevas rutas del inventario por lote, N = ceil(R/v) es la proyección de lotes adicionales y último lote actual + N es el horizonte ordinal. Si v es cero o faltan datos, informar indeterminación, sin sustituir el valor por una conjetura. Mostrar sensibilidad de las ventanas de cinco y quince lotes cuando existan; son escenarios de ritmo, no intervalo estadístico de confianza.
4. Informar junto a esa estimación el promedio de contratos por lote y, solo si hay un inventario de contratos pendientes suficientemente delimitado, una previsión separada de agotamiento contractual. Si todavía no hay denominador contractual fiable, declararlo. No extrapolar un número de contratos a partir del número de rutas, ni presentar horizonte literal como fecha, porcentaje de cierre semántico, máximo o mínimo garantizado. Una ruta puede ser editorial, contextual o compartir contrato con otras; un contrato puede requerir muchas rutas y fuentes fuera de inventario. No descartar familias ni saltar pruebas y pendientes para alcanzar la previsión.
5. Conservar en el manifiesto de cada lote futuro un bloque `prevision_finalizacion` con corte, referencia al inventario, ventanas, numeradores, denominadores, media, residual, horizonte, comparación con la previsión anterior, circunstancias relevantes y límites; repetir la síntesis en el informe al autor. Si un cribado acreditado agrupa rutas o demuestra equivalencia, registrar su evidencia y motivo antes de descontar el residual. Revisar la previsión al variar ritmo o composición, sin cerrar T-002 hasta que se cumplan sus criterios documentales explícitos. Las revisiones humana/textual, pruebas e incertidumbres que correspondan se muestran separadas.

### Primer informe de previsión — corte 051

Base: [manifiesto 051](lote-051.json) y [inventario diferencial](../inventario.json), cotejo de manifiestos 001–051. Primeras referencias literales: 103/514 rutas. Residual literal: 411 rutas (97 Documentation/ABI, 162 Documentation/userspace-api —de ellas 152 bajo media—, 147 include/uapi, cinco arch/x86/include/uapi y cero tablas arch/x86/entry/syscalls). Se refiere exclusivamente a las rutas seleccionadas del inventario, no al porcentaje de superficie dernelizable ni al total de trabajo contractual. El 20,04 % literal no acredita cierre semántico del 20,04 %.

| Lote | Nuevas rutas de inventario por referencia literal | Contratos focalizados documentados |
|---|---:|---:|
| 042 | 0 | 14 |
| 043 | 1 | 18 |
| 044 | 3 | 19 |
| 045 | 0 | 15 |
| 046 | 3 | 14 |
| 047 | 1 | 11 |
| 048 | 1 | 14 |
| 049 | 2 | 15 |
| 050 | 8 | 19 |
| 051 | 3 | 17 |
| **Total (42–51)** | **22** | **156** |
| **Media por lote** | **2,2** | **15,6** |

| Ventana | Nuevas rutas | Media por lote | Lotes adicionales para residual 411 | Horizonte ordinal literal |
|---|---:|---:|---:|---:|
| 5 (047–051) | 15 | 3,00 | 137 | 188 |
| 10 (042–051, principal) | 22 | 2,20 | 187 | 238 |
| 15 (037–051) | 26 | 1,73 | 238 | 289 |
| 51 (001–051, histórico) | 103 | 2,02 | 204 | 255 |

**Previsión de planificación si se conserva el ritmo:** 187 lotes adicionales hasta agotar el residual literal, horizonte 238; sensibilidad 137–238 lotes adicionales (horizontes 188–289). No es un plazo de cierre T-002 acreditado. El histórico de la tarea no permite fijar todavía un total de contratos pendientes ni una fecha fiable. 259 rutas residuales son documentales (152 de media bajo userspace-api), y 152 son cabeceras públicas UAPI generales/x86; conviene reconocer equivalencias, cambios editoriales, traslados y contratos compartidos por familias mediante contraste y sin omitir fuentes. 61 añadidas, 11 retiradas, 339 modificadas; esas categorías no determinan por sí solas su repercusión contractual. La anterior estimación informal de 31–41 lotes ha quedado superada por el trabajo efectivamente publicado; no reutilizarla sin una nueva base acreditada.

El lote 052 mantiene el alcance previsto (Synclink y demás pendientes) y es el primer cierre que deberá incorporar el campo de previsión móvil. Este corte de previsión posterior a 051 no constituye lote 052 ni modifica el manifiesto histórico del lote 051.

### Informe de previsión — corte 052

[Manifiesto 052](lote-052.json). Residual literal 408/514; 106 rutas referenciadas; tres nuevas (Synclink, SCC, serial_core). Últimos diez lotes: 25 primeras referencias, 149 contratos/cambios declarativos, media 2,5 y 14,9 por lote. Previsión principal 164 lotes adicionales (horizonte 216), frente a 187 (horizonte 238) al corte 051. Ventanas 5/15: 120 y 212 lotes adicionales (172–264). Sin denominador contractual acreditado ni fecha. No cerrar T-002 por la proyección. Recuperación 051 ausente al iniciar 052; se preservan ramas permanentes. Recuperación 052 queda sujeta al cotejo candidato/master antes de poder retirarse.

### Informe de previsión — corte 053

[Manifiesto 053](lote-053.json). Residual literal 407/514; 107 rutas referenciadas; una nueva (i2c.h, cambio editorial). Últimos diez lotes: 25 primeras referencias, 142 entradas focalizadas, media 2,5 y 14,2 por lote. Previsión principal 163 lotes adicionales (horizonte 216), frente a 164 (horizonte 216) al corte 052. Ventanas 5/15: 120 y 227 lotes adicionales (173–280). Sin denominador contractual acreditado ni fecha. No cerrar T-002 por la proyección. Recuperación 052 ausente al iniciar 053; se preservan ramas permanentes. Recuperación 053 queda sujeta al cotejo candidato/master antes de poder retirarse.

### Informe de previsión — corte 054

[Manifiesto 054](lote-054.json). Residual literal 403/514; 111 rutas referenciadas; cuatro nuevas retiradas UAPI (baycom.h, capi.h, isdn/capicmd.h y kernelcapi.h). Últimos diez lotes: 26 primeras referencias, 137 entradas focalizadas, media 2,6 y 13,7 por lote. Previsión principal 155 lotes adicionales (horizonte 209), frente a 163 (horizonte 216) al corte 053. Ventanas 5/15: 107 y 195 lotes adicionales (161–249). Sin denominador contractual acreditado ni fecha. No cerrar T-002 por la proyección. Recuperación 053 ausente al iniciar 054; se preservan ramas permanentes. Recuperación 054 queda sujeta al cotejo candidato/master antes de poder retirarse.

### Informe de previsión — corte 055

[Manifiesto 055](lote-055.json). Residual literal 400/514; 114 rutas referenciadas; tres nuevas (cachefiles.h y efs_fs_sb.h retiradas; magic.h con cuatro adiciones declarativas y proveedores pendientes). Últimos diez lotes: 29 primeras referencias, 136 entradas focalizadas, media 2,9 y 13,6 por lote. Previsión principal 138 lotes adicionales (horizonte 193), frente a 155 (horizonte 209) al corte 054. Ventanas 5/15: 143 y 177 adicionales (horizontes 198 y 232). Sin denominador contractual acreditado ni fecha. No cerrar T-002 por la proyección. Recuperación 054 ausente al iniciar 055; se preservan ramas permanentes. Recuperación 055 queda sujeta al cotejo candidato/master antes de poder retirarse.

### Informe de previsión y recuperación — corte 056

[Manifiesto 056](lote-056.json). Reanudación: master seguía en 055 y recuperación 056 solo conservaba la apertura `640e4baf4bffcd2469240405eb854bc9875fa807`, sin fuentes/fichas. Se reobtuvieron las fuentes y se guardaron sucesivamente 53/84 instancias, Configfs, guest_memfd y contexto L003. Checkpoint de fichas `424504051cc97cb98ba9d758eea6eacc6cb455bc`; ver cadena en manifiesto. No repetir el trabajo acreditado L003. Recuperación 055 ausente; se preservan ramas permanentes. Recuperación 056 queda sujeta al cotejo candidato/master antes de poder retirarse.

Residual literal 399/514; 115 rutas referenciadas; una nueva (kvm.h). Últimos diez lotes: 27 primeras referencias y 136 entradas documentales (incluidas las dos contextuales de L056), medias 2,7 y 13,6. Previsión principal 148 adicionales (horizonte 204), frente a 138 (horizonte 193) al corte 055. Ventanas 5/15: 167 y 177 adicionales (horizontes 223 y 233). Sin denominador contractual acreditado ni fecha. No cerrar T-002 por la proyección.

### Informe de previsión y recuperación — corte 057

[Manifiesto 057](lote-057.json). Recuperación 056 presente al inicio, retirada comprobada por 404 de referencia y listado remoto sin rama tras apertura 057; master conserva la publicación íntegra verificada. Se mantuvieron checkpoints de 32 y 59 instancias, retirada/observabilidad, descriptores y heaps; checkpoint de fichas `8f861e4c0906762ac30fbe4a6536e76bfc74987c`; cadena en manifiesto. Se preservan ramas permanentes. Recuperación 057 queda sujeta al cotejo candidato/master antes de poder retirarse.

Residual literal 397/514; 117 rutas referenciadas; dos nuevas (ABI estadísticas DMA-BUF retirada y guía heaps modificada). Últimos diez lotes: 28 primeras referencias y 142 entradas documentales, medias 2,8 y 14,2. Previsión principal 142 adicionales (horizonte 199), frente a 148 (horizonte 204) al corte 056. Ventanas 5/15: 181 y 166 adicionales (horizontes 238 y 223); rango de tres ventanas 142–181. Sin denominador contractual acreditado ni fecha. No cerrar T-002 por la proyección.

### Informe de previsión y recuperación — corte 058

[Manifiesto 058](lote-058.json). Al abrir, master coincidía con 057 y recuperación 057 ausente en listado remoto; ramas permanentes conservadas. Checkpoints de adquisición en extremos, cuatro fuentes históricas y dos commits de cronología, retirada/formatos, proveedores, tokens SOF y cruce man-pages. Checkpoint de fichas `7c27d2ef94e777170958db332715fd5f053a81a5`; cadena en manifiesto. Recuperación 058 queda sujeta al cotejo candidato/master antes de poder retirarse.

Residual literal 394/514; 120 rutas referenciadas; tres nuevas (dos cabeceras SST retiradas y tokens SOF modificados). Últimos diez lotes: 30 primeras referencias y 141 entradas documentales, medias 3,0 y 14,1. Previsión principal 132 adicionales (horizonte 190), frente a 142 (horizonte 199) al corte 057. Ventanas 5/15: 152 y 156 adicionales (horizontes 210 y 214); rango 132–156. Sin denominador contractual acreditado ni fecha. No cerrar T-002 por la proyección.

### Informe de previsión y recuperación — corte 059

[Manifiesto 059](lote-059.json). Al abrir, master coincidía con 058 y recuperación 058 ausente en listado completo remoto. Ramas permanentes divergentes conservadas: archive/absorbed-docs-2026-05-26 (1 commit propio), export-gcc-16.1.0-pendientes (1), investigacion/ingenieria-emergente (10). No borrar ellas ni master. Checkpoints de adquisición AudioReach/ALSA, QAIF, flujo DSP, ALSA y cruce man-pages. Checkpoint de fichas `ee026d56f7b5ad9ad3f45f0d5f79150338ddbcb5`; cadena en manifiesto. Recuperación 059 queda sujeta al cotejo candidato/master antes de poder retirarse.

Rectificación de serie: se reconstruyeron los 58 manifiestos por SHA de contenido; las fuentes de 001–003 estaban bajo evidencia[].ruta y no contaban en el acumulado anterior; cinco rutas únicas antiguas (landlock.rst, asm-generic/fcntl.h, mount.h, prctl.h y sched.h) resultaron recuperadas, y siete primeras referencias reasignadas (incluye magic.h, 055 → 003). No se contabilizan como avance 059. Corte 058 corregido: 125/514, residual 389, ritmo 2,9, horizonte 193 (135 adicionales); conservar previsión publicada 058. Corte 059: 129/514, residual 385, cuatro primeras referencias nuevas, últimas diez publicaciones 31 y 140 entradas focalizadas, medias 3,1 y 14,0. Previsión principal 125 adicionales (horizonte 184), frente a 135 recalculados y 132 publicados al corte 058. Ventanas 5/15: 161 y 152 adicionales (horizontes 220 y 211). Serie previa sin rectificar: 124/514, 390 residuales, 122 adicionales (horizonte 181). Sin denominador contractual acreditado ni fecha. No cerrar T-002 por la proyección.

## Control referencial obligatorio de regresión — tras el corte 059

[Acta 001–059](auditoria-referencial-001-059.md) · [comprobador](../../../../../scripts/check-t002-references.py). En cada cierre, antes de publicar, ejecutar `python3 scripts/check-t002-references.py --through NNN` sobre el candidato íntegro; conservar su salida, resolver toda discrepancia y no avanzar si el control no se ejecutó íntegramente. Cuando esté disponible un repositorio Linux con las revisiones fijadas, usar también `--kernel /ruta/al/repositorio/linux`; en otro caso contrastar por API Git los objetos y límites de líneas de las nuevas referencias y registrar el alcance obtenido. Distinguir fuentes de archivo, contextos de árbol, antecedentes históricos y registros negativos de ausencia. Nunca contabilizar contextos, rectificaciones históricas ni URLs sin objeto como mérito del lote actual. No equivale al seguimiento HTTP, cotejo textual, semántico ni prueba de ejecución.

La comparación de la rama provisional 059 contra el master publicado confirmó identidad de todos los archivos excepto el checkpoint, 25 fuentes, 14 contratos, 10 inventarios de directorios y rectificación histórica conservados. `recuperacion/T-002-lote-059` es prescindible tras esta verificación; retirada manual pendiente. Ninguna rama permanente se modifica.

### Informe de previsión y recuperación — corte 060 (01-01-2027)

[Manifiesto 060](lote-060.json) · [control referencial 001–060](control-referencial-060.json). 138/514 rutas con referencia literal, residual 376. Nueve primeras referencias (cuatro cabeceras públicas y cinco documentos de media); 14 entradas focalizadas, 55 instancias de fuentes y 35 ausencias contrastadas, 244 incertidumbres anteriores conservadas y 15 nuevas. Ventanas 5/10/15: 19/32/47 primeras referencias, 72/135/208 entradas focalizadas, medias de rutas 3,8/3,2/3,1333 por lote. Previsión principal 118 lotes adicionales hasta agotamiento literal (horizonte 178), anterior 125 (184); sensibilidad 99/120 adicionales (159/180). Sin denominador contractual fiable, ni fecha ni cierre T-002.

Reanudación: master 0a136b6134c744d7e2c3cf0954736a2d6e4d8382. Auditoría de navegación del corte 059 exitosa; el [grafo documental](https://github.com/DeRootty/maGNUx/actions/runs/53095222836) falló solo por dos bloques generados obsoletos de SyncLink y SCC del lote 052. Se normalizan los separadores en ambas fichas conforme a document-graph.py, sin cambio técnico, de manifiesto ni mérito nuevo. La regresión referencial del nuevo corte se conserva por separado; los resultados del grafo y navegación globales del nuevo commit se verificarán remotamente. La recuperación 059 permanece y es prescindible (criterio ya comprobado en el acta 001–059); la 060 se mantiene hasta comprobar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 061: restante delta media/V4L2 de videodev2.h y v4l2-ioctl.c y proveedores asociados, sin repetir lo acreditado.

### Informe de previsión y recuperación — corte 061 (01-01-2027)

[Manifiesto 061](lote-061.json) · [control referencial 001–061](control-referencial-061.json). 144/514 rutas con referencia literal, residual 370. Seis primeras referencias modificadas, 13 entradas focalizadas, 64 instancias de fuentes y diez ausencias acreditadas; 259 incertidumbres anteriores conservadas y 14 nuevas. Ventanas 5/10/15: 24/35/50 primeras referencias, 71/131/207 entradas focalizadas, medias de rutas 4,8/3,5/3,3333 por lote. Previsión principal 106 lotes adicionales hasta agotamiento literal (horizonte 167), anterior 118 (178); sensibilidad 78/111 adicionales (139/172). Sin denominador contractual fiable, ni fecha ni cierre T-002.

Reanudación: master 0544b6598d9f194543cd186005e9240a6f4ef713. CI grafo y navegación del 060 exitosas; ramas provisionales 059 y 060 retiradas al inicio de este lote. Persistencia de adquisición, grupos y candidato 061; mantener la rama hasta comprobar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 062: restantes controles V4L2 (background detection, flash, Mali-C55 controles) y proveedores, sin repetir 060/061; mantener incertidumbres, sin abrir T-015 ni cláusulas de competencia.

### Informe de previsión y recuperación — corte 062 (01-01-2027)

[Manifiesto 062](lote-062.json) · [control referencial 001–062](control-referencial-062.json). 146/514 rutas con referencia literal, residual 368. Dos primeras referencias (documentos Mali-C55 y flash), 12 entradas focalizadas, 38 instancias de fuentes y seis ausencias acreditadas; 273 incertidumbres anteriores conservadas y 13 nuevas. Ventanas 5/10/15: 24/34/51 primeras referencias, 66/136/208 entradas focalizadas, medias de rutas 4,8/3,4/3,4 por lote. Previsión principal 109 lotes adicionales hasta agotamiento literal (horizonte 171), anterior 106 (167); sensibilidad 77/109 adicionales (139/171). Sin denominador contractual fiable, ni fecha ni cierre T-002.

Reanudación: master a6cb3056d2f54441e3df63c41de5bb9b27839f4f. CI grafo y navegación del 061 exitosas; recuperación 061 prescindible, 11/11 archivos definitivos idénticos y único exclusivo el checkpoint; retirada manual pendiente. Recuperado checkpoint remoto 062 de adquisición; revalidados sus 22 rutas, 38 blobs y objetos negativos. Persistencia de análisis y candidato 062; mantener esta rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 063: cambios Wave5 en colas y vida, otros proveedores media según inventario, sin repetir 060–062; mantener incertidumbres, sin abrir T-015 ni cláusulas de competencia.

### Informe de previsión y recuperación — corte 063 (01-01-2027)

[Manifiesto 063](lote-063.json) · [control referencial 001–063](control-referencial-063.json). 151/514 rutas con referencia literal, residual 363. Cinco primeras referencias documentales V4L2; 15 entradas focalizadas, 19 rutas, 38 instancias de fuentes y cuatro inventarios de directorios fijados; 286 incertidumbres anteriores conservadas y 16 nuevas. Ventanas 5/10/15: 26/38/55 primeras referencias, 68/140/209 entradas focalizadas, medias de rutas 5,2/3,8/3,67 por lote. Previsión principal 96 lotes adicionales hasta agotamiento literal (horizonte 159), anterior 109 (171); sensibilidad 70/99 adicionales (133/162). Sin denominador contractual fiable, ni fecha ni cierre T-002.

Reanudación: master 5e85a51a70503c9ce1037cf9d2396b0a08fb9c48. CI grafo y navegación del 062 exitosas; recuperaciones 061 y 062 ausentes en remoto. Adquisición y análisis 063 guardados; 38 instancias revalidadas (20 reutilizadas, 18 adquiridas), persistencia de candidato 063; mantener rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 064: eliminación de buffers y controles/subdispositivos en V4L2 según inventario, sin repetir 060–063; mantener incertidumbres, sin abrir T-015 ni cláusulas de competencia.

### Informe de previsión y recuperación — corte 064 (01-01-2027)

[Manifiesto 064](lote-064.json) · [control referencial 001–064](control-referencial-064.json). 159/514 rutas con referencia literal, residual 355. Ocho primeras referencias documentales V4L2; 15 entradas focalizadas, 24 rutas, 48 instancias de fuentes y diez inventarios de directorios fijados; 302 incertidumbres anteriores conservadas y 16 nuevas. Ventanas 5/10/15: 30/42/61 primeras referencias, 69/141/209 entradas focalizadas, medias de rutas 6/4,2/4,07 por lote. Previsión principal 85 lotes adicionales hasta agotamiento literal (horizonte 149), anterior 96 (159); sensibilidad 60/88 adicionales (124/152). Sin denominador contractual fiable, ni fecha ni cierre T-002.

Reanudación: master f7c999e7ce8bbe3393c7b5d83c8589cd571804dc. CI grafo y navegación del 063 exitosas; recuperaciones 061 y 062 ausentes en remoto; 063 prescindible, 12/12 archivos definitivos idénticos y único exclusivo checkpoint. Adquisición y análisis 064 guardados; 48 instancias revalidadas (8 reutilizadas, 40 adquiridas), persistencia de candidato 064; mantener rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 065: formato, selección y colorimetría V4L2 según inventario, sin repetir 060–064; mantener incertidumbres, sin abrir T-015 ni cláusulas de competencia.

### Informe de previsión y recuperación — corte 065 (01-01-2027)

[Manifiesto 065](lote-065.json) · [control referencial 001–065](control-referencial-065.json). 188/514 rutas con referencia literal, residual 326. Veintinueve primeras referencias (27 documentos exclusivamente editoriales, un documento sustantivo, una cabecera UAPI); 14 entradas focalizadas, 41 rutas, 82 instancias de fuentes y ocho inventarios de directorios fijados; 318 incertidumbres anteriores conservadas y 15 nuevas. Ventanas 5/10/15: 50/69/82 primeras referencias, 69/141/204 entradas focalizadas, medias de rutas 10/6,9/5,47 por lote. Previsión principal 48 lotes adicionales hasta agotamiento literal (horizonte 113), anterior 85 (149); sensibilidad 33/60 adicionales (98/125). La agrupación editorial acelera excepcionalmente la proyección; sin denominador contractual fiable, ni fecha ni cierre T-002.

Reanudación: master 7723006779553c8b37031d0b57c3f4ff8e12351c. CI grafo y navegación del 064 exitosas; recuperaciones 063 y 064 ausentes en remoto. Adquisición y análisis 065 guardados; 82 instancias revalidadas (14 reutilizadas, 68 adquiridas), persistencia de candidato 065; mantener rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 066: formatos de píxel específicos y proveedores pertinentes, priorizar cambios sustantivos y agrupar por igualdad editorial comprobada; mantener incertidumbres, sin abrir T-015 ni cláusulas de competencia.

### Informe de previsión y recuperación — corte 066 (01-01-2027)

[Manifiesto 066](lote-066.json) · [control referencial 001–066](control-referencial-066.json). 243/514 rutas con referencia literal, residual 271. Cincuenta y cinco primeras referencias (54 documentos exclusivamente editoriales y una cabecera UAPI C3 con cambios efectivos); 16 entradas focalizadas, 77 rutas, 151 instancias de fuentes y 22 inventarios de directorios fijados; 333 incertidumbres anteriores conservadas y 17 nuevas. Ventanas 5/10/15: 99/123/134 primeras referencias, 72/143/203 entradas focalizadas, medias de rutas 19,8/12,3/8,93 por lote. Previsión principal 23 lotes adicionales hasta agotamiento literal (horizonte 89), anterior 48 (113); sensibilidad 14/31 adicionales (80/97). La agrupación editorial acelera excepcionalmente la proyección; sin denominador contractual fiable, ni fecha ni cierre T-002.

Reanudación: master 73ac4c1f69a3e4b9a7d486ce19ecaa6ccdf46dbf. CI grafo y navegación del 065 exitosas; recuperaciones 064 y 065 ausentes en remoto. Adquisición y análisis 066 guardados; 151 instancias revalidadas (6 recuperadas localmente, 145 adquiridas de nuevo, incluyendo tres ya acreditadas); persistencia de candidato 066. Microensayo de layout UAPI C3 x86-64 incorporado con programa y salida; no prueba de ejecución del kernel. Mantener rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 067: completar documentos V4L2 pendientes de dispositivos, controles, estándares y ejemplos con contraste focal de proveedores; priorizar diferencias sustantivas, mantener incertidumbres, sin abrir T-015 ni cláusulas de competencia.

### Informe de previsión y recuperación — corte 067 (01-01-2027)

[Manifiesto 067](lote-067.json) · [control referencial 001–067](control-referencial-067.json). 276/514 rutas con referencia literal, residual 238. 33 primeras referencias (26 documentos exclusivamente de namespace y siete con otras diferencias); 15 entradas focalizadas, 47 pares de fuentes, 94 instancias y 16 inventarios de directorios fijados; 350 incertidumbres anteriores conservadas y 16 nuevas. Ventanas 5/10/15: 130/154/164 primeras referencias, 75/141/211 entradas focalizadas, medias de rutas 26/15,4/10,93 por lote. Previsión principal 16 lotes adicionales hasta agotamiento literal (horizonte 83), anterior 23 (89); sensibilidad 10/22 adicionales (77/89). La agrupación editorial acelera excepcionalmente la proyección; sin denominador contractual fiable, ni fecha ni cierre T-002.

Reanudación: master 36ceedcd41e4ddc7e916b34d581fb1f62348ad28. CI grafo y navegación del 066 exitosas; recuperación 066 ausente en remoto. Adquisición y análisis 067 guardados; 94 instancias revalidadas (12 recuperadas localmente, 82 adquiridas). Candidato sujeto a control; no Sphinx, kernel, firmware o hardware ejecutados. Mantener rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 068: CEC, DVB, media controller y RC del inventario de documentación media, priorizar diferencias sustantivas y contrastar proveedores focalizados, conservar incertidumbres, sin abrir T-015 ni cláusulas de competencia.

### Informe de previsión y recuperación — corte 068 (01-01-2027)

[Manifiesto 068](lote-068.json) · [control referencial 001–068](control-referencial-068.json). 290/514 rutas con referencia literal, residual 224. 14 primeras referencias (12 documentos media y dos cabeceras CEC); 17 entradas focalizadas, 48 pares de fuentes, 96 instancias y 24 inventarios de directorios fijados; 366 incertidumbres anteriores conservadas y 18 nuevas. Ventanas 5/10/15: 139/165/177 primeras referencias, 77/145/217 entradas focalizadas, medias de rutas 27,8/16,5/11,8 por lote. Previsión principal 14 lotes adicionales hasta agotamiento literal (horizonte 82), anterior 16 (83); sensibilidad 9/19 adicionales (77/87). Los lotes editoriales 065–067 siguen afectando a la media, sin denominador contractual fiable, ni fecha ni cierre T-002. Agotadas rutas literales de documentación media, no los proveedores.

Reanudación: master 51255f51d2c9193b2d3ba6ab8f6ce4d09a09698c. CI grafo y navegación del 067 exitosas; recuperación 067 ausente en remoto. Adquisición y análisis 068 guardados; 96 instancias revalidadas (84 adquiridas, diez copias de destinos idénticos y dos recuperadas localmente). Microensayos CEC x86-64: tres estructuras/5 ioctl iguales en muestra, 512 roundtrips de extensiones y vectores focales pasan aserciones; dos diagnósticos UBSan en SQID con signo alto, salida y código conservados. No kernel, Sphinx, firmware ni hardware ejecutados. Candidato sujeto a control; mantener rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 069: FWCTL, índice userspace-api según contexto, cabeceras/core/proveedor focalizado; mantener restantes documentación, ABI/UAPI, incertidumbres y T-015 bloqueada.

### Informe de previsión y recuperación — corte 069 (01-01-2027)

[Manifiesto 069](lote-069.json) · [control referencial 001–069](control-referencial-069.json). 296/514 rutas con referencia literal, residual 218. Seis primeras referencias, 13 entradas focalizadas, 29 rutas (24 pares y cinco incorporaciones), 53 instancias y 23 inventarios de directorios; 384 incertidumbres anteriores conservadas y 14 nuevas. Ventanas 5/10/15: 137/167/179 primeras referencias, 75/144/216 entradas focalizadas, medias de rutas 27,4/16,7/11,93. Previsión principal 14 lotes adicionales hasta agotamiento literal (horizonte 83) frente a 14 (82) en corte 068; sensibilidad 8/19 adicionales (77/88). No es cierre semántico ni fecha.

Reanudación: master bd2701bf1e3a0a9ec1c1890545af7268b2f8c733. CI grafo y navegación del 068 exitosas; recuperación 068 ausente en remoto. Adquisición y análisis 069 guardados, 53 instancias revalidadas (43 adquiridas y diez destinos idénticos). Microensayo x86-64: dos estructuras genéricas, offsets, dos ioctl y enumeraciones previas coinciden, BNXT 3, info 4, máscara 0xf y límite DMA por buffer 65536. No se abre dispositivo ni se ejecuta kernel, ioctl, firmware o Sphinx. HSI íntegro y llamantes pendientes. Candidato sujeto a control; mantener rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 070: rseq, ntsync/spec_ctrl según alcance, mantener otras rutas, ABI/UAPI, incertidumbres y T-015 bloqueada.

### Informe de previsión y recuperación — corte 070 (01-01-2027)

[Manifiesto 070](lote-070.json) · [control referencial 001–070](control-referencial-070.json). 299/514 rutas con referencia literal, residual 215. Tres primeras referencias documentales; 12 entradas focalizadas, 14 rutas (12 pares y dos incorporaciones), 26 instancias y 14 directorios fijados; 398 incertidumbres anteriores conservadas y 13 nuevas. Ventanas 5/10/15: 111/161/180 primeras referencias, 73/142/214 entradas focalizadas, medias de rutas 22,2/16,1/12. Previsión principal 14 lotes adicionales hasta agotamiento literal (horizonte 84) frente a 14 (83) en corte 069; sensibilidad 10/18 adicionales (80/88). No es cierre semántico ni fecha. Sólo queda netlink/intro.rst dentro del inventario literal userspace-api.

Reanudación: master 64cd850a516f7159a445378440ce0f0a7539311a. CI grafo y navegación del 069 exitosas; recuperación 069 prescindible, 12 archivos definitivos idénticos y único exclusivo checkpoint; rama no retirada. Adquisición y análisis 070 guardados y 26 instancias revalidadas. Microensayo x86-64: RSEQ sizeof 32→64, align 32 constante, end 28→33; NTSYNC layout y tres ioctl comparados iguales. No se ejecutan kernel, syscalls, ioctl, hardware ni Sphinx. Candidato sujeto a control; mantener rama hasta verificar integración y ausencia de evidencia necesaria exclusiva. Conservar permanentemente master, export GCC, archive e investigación. Siguiente 071: netlink/intro.rst y grupo coherente de ABI/UAPI restante según alcance, incertidumbres conservadas, T-015 bloqueada.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
