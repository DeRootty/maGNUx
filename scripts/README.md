# Scripts auxiliares

> [🏠 Inicio](../README.md)

Espacio reservado para herramientas auxiliares del repositorio.

Los scripts propios de un prototipo deben vivir junto al prototipo correspondiente, por ejemplo en `zalty/initramfs/prototipo-hostid-v0.1/scripts/`.

## Auditoría de navegación

[Verificador](audit-navigation.py) · [Informe](../LINK_CHECK_REPORT.md) · [Workflow](../.github/workflows/navigation-audit.yml).

Ejecutar desde un clon del repositorio:

```sh
python3 -m pip install markdown-it-py==4.0.0 linkify-it-py==2.0.3
python3 scripts/audit-navigation.py --selftest
python3 scripts/audit-navigation.py --external --output navigation-audit.json
```

El analizador comprueba Markdown, referencias, enlaces HTML, destinos Git y anclas según una aproximación de la normalización GitHub; comprueba HTTP externo si se solicita. Salida 0: ningún fallo ni incertidumbre detectados; 1: destino roto o ancla no localizada por el analizador; 2: resultados inciertos. El JSON conserva todas las ocurrencias, no sólo los fallos. El workflow usa permisos de lectura, no modifica archivos ni corrige enlaces automáticamente. HTTP puede depender de autenticación, región o contenido dinámico; no equivale a una prueba visual de todos los navegadores.

## Seguimiento independiente de HTTP (T-005)

[Comparador](monitor-http.py) · [Workflow HTTP](../.github/workflows/http-monitor.yml) · [Criterio y procedimiento](../docs/NAVIGATION.md#t-005--criterio-de-cierre-documental-y-seguimiento-http-independiente-26-12-2026).

El control interno queda en el workflow de navegación. El externo ejecuta el mismo auditor y conserva su resultado; el diferencial se produce incluso con código 1 o 2, sin cambiarlo. Se conservan los dos artefactos separados. El comparador no hace peticiones HTTP ni modifica archivos de referencia. Para reproducirlo, descargar los informes `navigation-audit.json` de los cortes correspondientes, conservar sus IDs y el SHA de cada commit y ejecutar:

```sh
python3 scripts/monitor-http.py --selftest
python3 scripts/monitor-http.py --validate-report navigation-audit.json
python3 scripts/monitor-http.py --current navigation-audit.json \
  --current-commit "$SHA_ACTUAL" --current-run "$RUN_ACTUAL" \
  --previous navigation-audit-anterior.json --previous-commit "$SHA_ANTERIOR" \
  --previous-run "$RUN_ANTERIOR" --output http-monitor.json
```

Si no existe base, omitir las tres opciones `--previous*`; el informe distingue este supuesto. El índice de evidencias incluye los cinco archivos iniciales de T-005 y futuros registros diferenciales publicados con el mismo formato. Los JSON de seguimiento son artefactos de trabajo, no se incorporan automáticamente al repositorio.

## Generar y comprobar el árbol navegable

[Generador del grafo](document-graph.py) · [Política de navegación](../docs/NAVIGATION.md) · [Inventario](../TREE.md).

Después de añadir al índice Git los archivos nuevos o eliminados, ejecutar:

```sh
python3 scripts/document-graph.py --apply
python3 scripts/document-graph.py --check
python3 scripts/audit-navigation.py --output navigation-internal.json
```

Revisar el diff generado antes de confirmar el commit. El modo `--check` no modifica documentos; el flujo de CI verifica el inventario, la cobertura de catálogo, el bloque literal del árbol y los retornos de navegación. La auditoría interna omite solicitudes externas; HTTP se comprueba por separado, con incertidumbres explícitas. Ninguno de estos controles sustituye revisión de contenido, compilación ni pruebas de ejecución.
