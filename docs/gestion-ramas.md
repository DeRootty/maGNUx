# Auditoría y propósito de las ramas de maGNUx

> [🏠 Inicio](../README.md) · [📚 Documentación](README.md)

**Fecha de corte histórico:** 23 de noviembre de 2026. **Actualización:** 30 de noviembre de 2026. **Alcance:** ramas observadas del repositorio DeRootty/maGNUx y su relación con la rama predeterminada master. Los cortes anteriores se conservan como instantáneas históricas; la refundición controlada actual se documenta por separado.

## Certificación documental de las ramas Alfa y RGBA

[Informe de certificación, correspondencias y trazabilidad](certificacion-ramas-alfa-rgba.md). Se preservan las fuentes originales, las precisiones compatibles y las revisiones posteriores; las hipótesis no ratificadas conservan su estado. Las cifras siguientes son anteriores a esta refundición. Se paralizan editorialmente la traducción GCC y nuevas aportaciones conceptuales durante la certificación, sin alterar sus contenidos ni mecanismos de automatización.

## Auditoría de publicación — 30 de noviembre de 2026

**Corte comparado:** [master, 0a04b8c](https://github.com/DeRootty/maGNUx/commit/0a04b8cfdc6a1141940badbbb965a9c5a9b3042c), 12:21 CET. Las cifras siguientes son las de ese corte, previo a los commits de esta revisión.

| Rama | Commits exclusivos / exclusivos de master | Decisión |
|---|---:|---|
| master | 0 / 0 | Publicación principal. |
| docs/nav-final-candidate | 0 / 315 | Ya integrada. |
| archive/absorbed-docs-2026-05-26 | 1 / 329 | Archivo histórico; conservar. |
| docs/alfa-helice-continuidad-20261125 | 16 / 269 | Revisar selectivamente; equivalencia integral no certificada. |
| feature/rgba-trilobytes-alpha | 25 / 269 | Mantener material de trabajo separado del corpus aprobado; no fusionar masivamente. |
| export-gcc-16.1.0-pendientes | 1 / 257 | Exportación original; conservar sin fusionar. |

Se agotó la paginación de ramas: seis ramas. El registro GCC contiene 126 filas consecutivas, 0001–0126, equivalentes al 32,90 % de los 383 fragmentos de la cola original (257 pendientes, no porcentaje de la obra completa). El índice del manual, las notas GCC hasta GCC-N86 y Gentoo hasta G-N39 coinciden en la continuación 0127, MIPS, opción -mcrc. No se repitió el cotejo independiente de todos los blobs, ni la revisión humana o HTML, ni se ejecutaron ensayos.

Se constató la presencia de las aportaciones del 28 de noviembre sobre legitimidad del kernel, economía de ingeniería y LinuxZ. Se añadió al [epílogo](manifesto/EPILOGO.md#29-de-noviembre--ram-semiótica-token-y-feed) el registro resumido de las precisiones atribuidas al autor sobre ID–Action–Reaction, Token, Feed y tablas semióticas, mediante [30b2fd2](https://github.com/DeRootty/maGNUx/commit/30b2fd264f327e7f1e8dfcbf4c0b897ad15b3357), con [enlace desde xGNUpeD](https://github.com/DeRootty/maGNUx/commit/ec787fe94ff9c31863db6e05898cf6d67734df1d). Se conserva pendiente la recuperación íntegra de la conversación, las aportaciones asistidas y la formalización. No se alteraron ramas de trabajo ni se realizó despliegue web externo. El árbol y las comprobaciones del 29 de noviembre conservan su condición de instantáneas históricas; no se certifica una nueva auditoría exhaustiva de enlaces, archivos ni implementación.

## Auditoría de publicación — 29 de noviembre de 2026

**Corte inspeccionado:** [master, f3db467](https://github.com/DeRootty/maGNUx/commit/f3db467be1a0e4d10564d2af39c047cb50b685d5), rama predeterminada pública. Las cifras de divergencia se refieren a ese corte, no al HEAD futuro.

| Rama | Commits exclusivos de la rama / de master | Situación y decisión |
|---|---:|---|
| master | 0 / 0 | Línea principal de publicación. |
| docs/nav-final-candidate | 0 / 288 | Refundición ya incorporada; conservar como referencia histórica. |
| archive/absorbed-docs-2026-05-26 | 1 / 302 | Archivo histórico; no fusionar masivamente. |
| docs/alfa-helice-continuidad-20261125 | 16 / 242 | Rama divergente. Los documentos centrales de Alfa están en master, con ampliaciones posteriores. No se ha certificado equivalencia de todos los cambios. |
| feature/rgba-trilobytes-alpha | 25 / 242 | [PR #48](https://github.com/DeRootty/maGNUx/pull/48) abierto en borrador; no fusionado. Requiere revisión selectiva antes de modificar el corpus principal. |
| export-gcc-16.1.0-pendientes | 1 / 230 | Instantánea de 383 fragmentos Texinfo originales; conservar inmutable como referencia de procedencia, no fusionar con la traducción. |

### Traducción y notas publicadas

Los 383 fragmentos de la rama de exportación tienen numeración consecutiva, sin duplicados. Se han cotejado las 118 filas de [registro de bloques](laboratorios/gentoo/aula-gcc/manual/registro-bloques.md) con el inventario original: coinciden archivo, blob, intervalo de líneas y sección. Los ocho adjuntos 0111–0118 coinciden por hash de blob con su exportación. La última entrega está en master: 118/383 (30,81 % de la cola, no de todo el manual). La continuación es 0119 (HPPA). Las [notas GCC](notas/gcc/README.md) llegan a GCC-N83 y el [cuaderno Gentoo](notas/gcc/gentoo.md) a G-N38; no son pruebas nuevas. La revisión humana, los índices generales y el cotejo íntegro con HTML siguen pendientes.

### Documentación RGBA pendiente de integración selectiva

Los cuatro documentos siguientes existen en la rama de trabajo y no en sus rutas homónimas de master. Se enlazan a su revisión exacta para evitar perderlos o confundirlos con postulados aprobados:

- [Constitución ecológica RGBA](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/manifesto/04-modelo-ecologico-rgba.md).
- [Especificación provisional de sesión RGBA](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/propuesta-tecnica/04-sesion-rgba-spec.md).
- [ADR-0001: composición y autoridad](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/propuesta-tecnica/adr-0001-composicion-rgba.md).
- [Matriz de refundición](https://github.com/DeRootty/maGNUx/blob/f132aa1cd6acb27a5abee8efaafa7e298fabc101/docs/propuesta-tecnica/matriz-refundicion-rgba.md).

En master se encuentran [Hélice y Alfa](manifesto/04-helice-alfa-continuidad.md), [dominio Alfa](arquitectura/07-dominio-alfa.md), [usuario Alfa](identidad/12-usuario-alfa.md) y [observabilidad](propuesta-tecnica/04-alfa-observabilidad-spec.md), con ampliaciones respecto de la rama de Alfa. Esto no equivale a afirmar que las ramas divergentes se hayan absorbido íntegramente. No se fusiona el PR #48 ni se elimina ninguna rama.

### Navegación y automatización

Se inspeccionó el árbol completo de master (296 entradas, 206 archivos Markdown), 48 documentos de la ruta principal, manual y notas; 656 enlaces relativos a archivos/directorios comprobados contra el árbol, sin destinos inexistentes detectados en esa muestra. No se verificaron todas las anclas ni todos los archivos Markdown. El informe histórico se conserva en [LINK_CHECK_REPORT.md](../LINK_CHECK_REPORT.md).

El workflow de GCC registró un fallo HTTP 404 el 27 de noviembre, y dos ejecuciones posteriores omitidas; se ha corregido la URL del tarball a la publicada por [GCC 16.1](https://gcc.gnu.org/onlinedocs/16.1.0/). Véase [commit de corrección](https://github.com/DeRootty/maGNUx/commit/61255f47356ddd75953a6207784518da0cc1e86f) y [ejecuciones](https://github.com/DeRootty/maGNUx/actions/workflows/gcc-translation.yml). La [primera ejecución corregida](https://github.com/DeRootty/maGNUx/actions/runs/46300374542) y la [segunda](https://github.com/DeRootty/maGNUx/actions/runs/46300489279) terminaron con éxito. En la segunda se verificaron los pasos selftest y audit; el log informa 0/525 páginas y 0/44363 segmentos en el motor automático, inventario distinto de la cola editorial. El job translate quedó omitido. No se ha activado traducción de pago ni cambiado la edición de trabajo.

### Límites de esta auditoría

Se conserva la distinción entre documentación publicada, hipótesis pendientes de aprobación, experimentos no ejecutados y ramas de trabajo. No se ha hecho una comprobación semántica exhaustiva de todas las ramas ni una validación de implementación. Las conversaciones conceptuales aún no consolidadas (incluida la formulación detallada de RAM semiótica, Token, ID–Action–Reaction y feed) necesitan una revisión documental específica que preserve autoría, aportaciones asistidas y decisiones abiertas; no se dan por incorporadas al manifiesto por la sola presencia de notas GCC relacionadas. No se ha desplegado el sitio web externo ni modificado el kernel.

---

## Auditoría histórica: tres ramas; tres funciones distintas

| Rama | Estado histórico comprobado | Uso aconsejado |
|---|---|---|
| **master** | Rama predeterminada, incorporó la refundición documental y actualizaciones posteriores del manifiesto, incluidos los volúmenes históricos y la dimensión de reciprocidad económica. | Línea principal de lectura, integración y desarrollo. |
| **docs/nav-final-candidate** | Antiguo trabajo de refundición; el PR [#47](https://github.com/DeRootty/maGNUx/pull/47) fue **fusionado en master el 26 de mayo de 2026**. Su punta ya es antecesora de master; no existen commits exclusivos pendientes de incorporar. | Conservación histórica o eventual eliminación por decisión del propietario. Una nueva fusión no aportaría cambios. |
| **archive/absorbed-docs-2026-05-26** | Rama divergente con un commit exclusivo respecto de master; su propio [README_ARCHIVE](https://github.com/DeRootty/maGNUx/blob/archive/absorbed-docs-2026-05-26/README_ARCHIVE.md) explica que se creó como paquete de seguridad de documentos antiguos antes de su retirada de la navegación candidata. | Archivo histórico, no sustituto de la rama principal. Mantener para recuperación selectiva. |

## Inspección de diferencias

Se revisó el historial Git mediante la comparación bidireccional con master, no sólo el nombre de las ramas.

### La rama de navegación ya está incorporada

- El PR [#47](https://github.com/DeRootty/maGNUx/pull/47) fue fusionado con éxito.
- En el corte inicial de la auditoría (punta de master **ec41af921f0b82384c5b46120620f8d07d7869d8**), su rama estaba **39 commits por detrás y 0 por delante**. Las incorporaciones posteriores a master incrementan esa distancia.
- Comparación del corte inicial (referencias fijas por commit): https://github.com/DeRootty/maGNUx/compare/ec41af921f0b82384c5b46120620f8d07d7869d8...a294ae8eb60b760c3aaabdb86a79d4256389100e
- **Decisión:** no abrir una fusión redundante.

### La rama de archivo no debe fusionarse sin revisión selectiva

- Se identificó un **commit exclusivo de archivo**: https://github.com/DeRootty/maGNUx/commit/2c683c2343f974ce58174e852ca9000928cd6421
- En el corte inicial, esta rama estaba un commit por delante del ancestro común y master contenía **53 commits no presentes en el archivo**.
- Una comparación de su punta respecto de master revela numerosas eliminaciones de archivos que hoy son centrales: LICENSE, README, documentación de arquitectura, identidad, herramientas GCC, corpus CONFIG_* del kernel y prototipos de Zalty. Esto refleja la naturaleza parcial y histórica de la rama; **no debe usarse como una actualización integral**.
- La comparación inversa muestra que master también contiene cambios y eliminaciones posteriores de documentos antiguos. Recuperar alguno podría ser útil, pero sólo mediante inspección de contenido y con una ruta explícita de archivo, no mediante fusión masiva.
- Comparación: https://github.com/DeRootty/maGNUx/compare/master...archive/absorbed-docs-2026-05-26
- **Decisión:** preservar la rama como copia histórica y no fusionarla automáticamente. Si un documento único no ha sido absorbido, rescatarlo individualmente indicando su procedencia, propósito y compatibilidad.

## Política operativa recomendada

1. **master**: documentación principal y prototipos que hayan superado las comprobaciones correspondientes.
2. **ramas de trabajo**: crear para una revisión o cambio delimitado; incorporar mediante PR verificable.
3. **ramas de archivo**: conservar como instantáneas recuperables, nunca como origen automático de actualizaciones destructivas.
4. **no borrar ni forzar fusiones** sin comprobar el ancestro común, historial, diferencias, enlaces, licencias y dependencias.
5. **limpieza opcional**: la rama de navegación ya integrada podría eliminarse tras decidir si se desea conservar como marca histórica; no es necesario hacerlo para que master funcione.
6. **revisión de coherencia**: los documentos del manifiesto deben estar enlazados desde README principal y sus índices de sección; Zalty conserva la implementación experimental y no se confunde con una teoría validada.

Esta auditoría no altera el histórico de Git ni resuelve por sí sola posibles documentos de archivo todavía no absorbidos. Su función es evitar fusiones accidentales y facilitar la recuperación responsable del corpus.
