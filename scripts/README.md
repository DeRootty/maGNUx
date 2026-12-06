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

## Generar y comprobar el árbol navegable

[Generador del grafo](document-graph.py) · [Política de navegación](../docs/NAVIGATION.md) · [Inventario](../TREE.md).

Después de añadir al índice Git los archivos nuevos o eliminados, ejecutar:

```sh
python3 scripts/document-graph.py --apply
python3 scripts/document-graph.py --check
python3 scripts/audit-navigation.py --output navigation-internal.json
```

Revisar el diff generado antes de confirmar el commit. El modo `--check` no modifica documentos; el flujo de CI verifica el inventario, la cobertura de catálogo, el bloque literal del árbol y los retornos de navegación. La auditoría interna omite solicitudes externas; HTTP se comprueba por separado, con incertidumbres explícitas. Ninguno de estos controles sustituye revisión de contenido, compilación ni pruebas de ejecución.
