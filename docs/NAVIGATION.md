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

<!-- magnux:navigation:start -->

> Navegación: [Índice de sección](README.md)

<!-- magnux:navigation:end -->
