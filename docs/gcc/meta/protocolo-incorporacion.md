# Protocolo de incorporación documental — edición técnica comentada

> [Portada GCC](../README.md) · [Índice de unidades](../docs/README.md) · [Inicio del repositorio](../../../README.md)

Este documento define cómo añadir ampliaciones de la edición técnica comentada sin duplicar entregas. **Alcance actualizado (05-12-2026):** las rectificaciones del manual directo GCC 16.1.0 se rigen exclusivamente por el [protocolo vigente del Aula GCC](../../laboratorios/gentoo/aula-gcc/protocolo.md) y [GCC-R01](../../laboratorios/gentoo/aula-gcc/rectificaciones-r01.md); las notas de investigación se mantienen en sus [cuadernos](../../notas/gcc/README.md). No se vuelcan esos contenidos en la edición comentada.

## Entrada inicial

Toda nueva ampliación Markdown destinada a esta edición comentada debe colocarse primero en:

```text
nuevos/_pendientes/
```

## Clasificación

Cada archivo pendiente debe clasificarse como una de estas opciones:

```text
capítulo nuevo
ampliación de capítulo existente
corrección editorial
entrada de glosario
nota meta
material descartado o histórico
```

## Integración

- Si es capítulo nuevo, se mueve a `docs/` con numeración coherente.
- Si amplía un capítulo existente, se fusiona con el `.md` correspondiente.
- Si es glosario, se integra en `docs/90-glosario-tecnico.md`.
- Si es una nota editorial, se coloca en `meta/`.
- Si forma parte de una nueva entrega, se registra en `entregas/entrega-XX.md`.

## Navegación

Al consolidar contenido en `docs/`, se debe revisar:

```text
README.md principal
docs/README.md
navegación anterior / índice / siguiente
meta/changelog.md
entregas/entrega-XX.md
```

Antes de publicar una incorporación, comprobar que cada destino Markdown existe con la misma capitalización y que los enlaces anterior/siguiente apuntan a las unidades contiguas disponibles. Las unidades históricas ausentes no deben tener enlaces a archivos ficticios; remitir a la sección correspondiente del [manual directo en español](../../laboratorios/gentoo/aula-gcc/manual/README.md) o al original oficial cuando proceda. Mantener el acceso a la portada y al índice desde los documentos editoriales.

## Regla principal

No se debe crear una nueva carpeta que copie toda la documentación anterior. Las entregas futuras deben funcionar como registro histórico de cambios, no como duplicación completa del árbol.
