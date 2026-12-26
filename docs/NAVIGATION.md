# Política de navegación Markdown de maGNUx

> [🏠 Inicio](../README.md)

Este documento fija el patrón mínimo para que los archivos `.md` sean navegables en GitHub, en un editor local o en cualquier visor Markdown.

## Regla general

Cada documento debe permitir:

1. volver al documento padre;
2. volver al índice principal;
3. evitar enlaces huérfanos;
4. conservar rutas relativas simples;
5. distinguir documentación conceptual de implementación experimental.

## Numeración editorial de los índices

La numeración es editorial y local a cada índice. Las ampliaciones temáticas se ordenan como 4.1, 4.2, 4.3… (antes bis, ter, quater); no son números de archivo, anillos, PIDs, releases ni IDs de rectificación. Se mantienen los números de los apartados principales y las rutas históricas. Las tablas muestran los números literalmente, sin renumeración automática de Markdown. Ordenar las ampliaciones junto a su apartado padre y enlazar los nuevos documentos en el índice temático, no solo en adendas cronológicas. No renombrar archivos ni cambiar identificadores técnicos para ajustar la lectura.

## Barras recomendadas

### Documentos en raíz

```md
> [🏠 Inicio](README.md)
```

### Documentos dentro de `docs/`

```md
> [🏠 Inicio](../README.md)
```

### Índices de sección dentro de `docs/<seccion>/`

```md
> [⬆ Subir a documentación](../README.md) · [🏠 Inicio](../../README.md)
```

### Documentos dentro de `docs/<seccion>/`

```md
> [⬆ Subir a sección](README.md) · [📚 Índice docs](../README.md) · [🏠 Inicio](../../README.md)
```

### Documentos dentro de `zalty/`

```md
> [🏠 Inicio](../README.md) · [📚 Documentación maGNUx](../docs/README.md)
```

### Prototipos dentro de `zalty/initramfs/<prototipo>/`

```md
> [⬆ Subir a initramfs](../README.md) · [🏠 Inicio](../../../README.md)
```

## Criterio de aceptación

Un documento se considera navegable si:

- sus enlaces relativos apuntan a archivos existentes;
- permite volver a `README.md`;
- si pertenece a una sección, permite volver a su `README.md` de sección;
- si pertenece a Zalty, no redefine el manifiesto, solo lo implementa o ensaya;
- si pertenece a `docs/`, no contiene scripts ni artefactos de build;
- si pertenece a `zalty/`, puede contener prototipos, scripts, ejemplos y pruebas.

## Regla conceptual

```text
maGNUx declara.
Zalty ensaya.
docs/ explica.
zalty/ ejecuta.
```

## Invariante de navegación integral (05-12-2026)

Todo Markdown versionado de la rama (incluidas las extensiones `.MD` y los `readme.md` en minúsculas) debe ser alcanzable desde [README raíz](../README.md), tener una entrada en su índice de sección más próximo y permitir retorno directo tanto al índice como a la raíz. Los directorios sin README propio se adscriben al índice ancestro más cercano; si coexisten `README.md` y `readme.md`, se prefiere el primero como índice y se enlaza el segundo como documento distinto. No se crean enlaces a rutas ficticias ni se usa una copia histórica como sustituto de la ruta vigente.

La única excepción material actual al retorno dentro del propio texto es la [sección invariante Funding Free Software](laboratorios/gentoo/aula-gcc/manual/originales/Funding-Free-Software.md): se preserva su hash y se enlaza desde la [traducción informativa](laboratorios/gentoo/aula-gcc/manual/financiacion-informativa.md), su índice de sección y el catálogo. El lector puede retornar mediante la ruta superior del visor GitHub. No se altera una sección invariante para cumplir una regla de interfaz.

[Árbol y catálogo clicable de todos los Markdown](../TREE.md). Los bloques delimitados por `magnux:navigation:start` y `magnux:navigation:end` se generan automáticamente, sin sustituir el contenido temático ni las relaciones editoriales previas. Antes de publicar nuevas rutas ejecutar `python3 scripts/document-graph.py --apply` y `python3 scripts/document-graph.py --check` con las dependencias del auditor. El flujo CI verifica el grafo y rechaza desactualización, documentos huérfanos y destinos internos rotos. Los enlaces externos se comprueban por separado: una restricción de acceso, autenticación o respuesta transitoria no se declara éxito ni se confunde con un enlace roto confirmado. No eliminar fuentes válidas para maquillar métricas.


### Resultado de la primera consolidación

La [ejecución de revisión 47556520675](https://github.com/DeRootty/maGNUx/actions/runs/47556520675) verificó 330 Markdown, 300 alcanzables antes y 330 después, cero huérfanos y 2940 relaciones dirigidas distintas. 329 documentos alcanzan la raíz en el grafo (incluida la propia raíz; el original invariante es la excepción). Se modificaron 238 archivos durante la generación; la comprobación inmediata no requirió modificaciones adicionales. La auditoría interna de destinos y anclas no registró roturas. Se corrigió asimismo la referencia a un artefacto histórico de Actions que devolvía 404. La comprobación de HTTP externo y sus incertidumbres se conserva como control independiente, sin certificar enlaces cuya accesibilidad no se pueda demostrar.


### Criterio de aceptación y regresión (06-12-2026)

El inventario literal de `TREE.md` debe renderizarse como un único bloque de código sin autoconvertir nombres de archivos en URLs; el catálogo debe enlazar a todos los Markdown vigentes. El generador comprueba ambos invariantes. Se distinguen resultados del grafo, auditoría interna de destinos y referencias, y auditoría externa HTTP. Las incertidumbres externas no invalidan por sí solas la prueba interna, ni autorizan a declarar verificado el enlace externo. Consultar el [informe de enlaces](../LINK_CHECK_REPORT.md) y la ejecución de la revisión correspondiente. La revisión de contenido y los ensayos de software son controles distintos.

## T-005 — Criterio de cierre documental y seguimiento HTTP independiente (26-12-2026)

La navegación interna y la disponibilidad de fuentes externas tienen competencias de comprobación distintas. El cierre documental de T-005 se refiere a **un corte identificado por commit y ejecución**, no a una garantía de que Internet permanezca accesible.

El acta de cierre requiere, conjuntamente:

1. Grafo completo y auditoría interna sin roturas, incertidumbres ni regeneración pendiente en el corte de referencia.
2. Inventario HTTP completo del corte, con recuento separado por URL exacta y por ocurrencia. Toda incertidumbre del corte debe contar con contraste documental fechado y trazable (objeto Git, archivo de la publicación, reintento HTTP o fuente oficial/metadatos con sus límites), o quedar explícitamente rectificada como literal no destinado a enlace. No se computa un literal rectificado como fuente válida.
3. Ninguna rotura confirmada pendiente de rectificación en el corte ni otra rotura conocida posterior sin tratamiento; un 404/410 observado se investiga antes de retirar o sustituir una referencia. Un error de acceso a una vista no demuestra por sí solo inexistencia de la fuente.
4. Seguimiento externo operativo, con registros completos, diferencial reproducible y cola explícita de revisión. Las nuevas incertidumbres posteriores al corte se gestionan como mantenimiento, sin extensión automática del alcance del acta ni certificación implícita de esos nuevos destinos. En el acta se declara el corte observado más reciente y su cola pendiente, separadamente del corte contrastado.

**Mecanismo:** [integridad interna](../.github/workflows/navigation-audit.yml) continúa en cada push a master, pull request y ejecución manual. El [seguimiento HTTP](../.github/workflows/http-monitor.yml) se ejecuta por separado los lunes a las 04:17 UTC, manualmente sobre master o al modificar su workflow/comparador. Se evita multiplicar peticiones por cada edición documental; cada ejecución mantiene el auditor existente y sus códigos de salida (0 correcto, 1 rotura observada, 2 incertidumbre), sin transformar los 403, 429, 5xx o tiempos de espera en éxitos. Las verificaciones de rangos de líneas mediante fuente raw conservan su naturaleza; no se equiparan a un HTTP 200 de la vista original. El workflow utiliza permisos de lectura, no publica correcciones automáticas y no se ejecuta simultáneamente con otra instancia propia.

El [comparador](../scripts/monitor-http.py) usa los informes completos del auditor, verifica su coherencia, coteja URLs literales sin normalizar entre cortes y preserva los recuentos por destino y por ocurrencia. Selecciona la última ejecución completada de master con artefacto disponible del nuevo flujo (incluidas las ejecuciones fallidas por HTTP); durante la transición usa el flujo anterior. Si no encuentra base conserva el corte actual sin atribuir recuperaciones; si el artefacto seleccionado es ilegible o incoherente el contraste falla explícitamente. Se conservan el JSON bruto `navigation-audit` y el JSON diferencial `http-monitor` como artefactos de Actions durante 90 días solicitados (sujetos a la política de retención del repositorio), con commits, IDs y hashes SHA-256 de los informes y archivos de evidencia. Los informes técnicos de contraste publicados en el repositorio permanecen independientes de la caducidad de los artefactos.

| Observación | Seguimiento |
|---|---|
| URL nueva o recurrente incierta con evidencia documental previa | Conservar estado incierto, citar evidencia fechada; no declarar un nuevo éxito. |
| URL nueva o recurrente incierta sin evidencia previa | Cola de contraste por URL exacta, con todas sus ocurrencias en el JSON bruto. |
| Rotura observada (incluido 404/410 o rango inválido) | Revisión prioritaria aunque tenga evidencia anterior: reintento razonado, identificación de fuente y rectificación si se confirma. |
| URL antes incierta que ahora es correcta | Recuperación observada por el auditor en ese corte, no garantía futura. |
| URL desaparecida del inventario | Baja del corpus, no recuperación HTTP; contrastar su cambio editorial cuando proceda. |
| Artefacto ausente, parcial o inconsistente | No presumir continuidad ni éxito; repetir control si falta evidencia utilizable. |

Los registros [NA-0084](notas/notas-del-asistente.md#na-0084--t-005-contraste-de-incertidumbres-externas) y [NA-0085](notas/notas-del-asistente.md#na-0085--t-005-contraste-diferencial-de-nuevas-incertidumbres) son la base documental inicial. Los futuros contrastes se incorporan como archivos `docs/notas/t005-diferencial-*.json` con fecha, corte verificable y registros por URL, tipo de evidencia y prueba correspondiente, precedidos de revisión humana o asistida; la mera aparición en la cola no constituye corroboración. El comparador localiza registros previos, no vuelve a autenticar su contenido, no genera evidencia de fuente y no emite el acta por sí mismo. La [nota NA-0086](notas/notas-del-asistente.md#na-0086--t-005-criterio-y-seguimiento-http-independiente) registra el cambio y sus límites.

<!-- magnux:navigation:start -->

> Navegación: [Índice de sección](README.md)

<!-- magnux:navigation:end -->
