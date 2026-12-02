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
