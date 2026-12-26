# Continuidad de versiones estables de GCC ES Técnico

Decisión del autor — 15-12-2026. Mantener el manual en español siguiendo las publicaciones estables oficiales de GCC, desde la edición 16.1.0, sin sustituir ni perder las ediciones anteriores.

## Registro inicial

| Versión | Publicación oficial | Estado español |
|---|---|---|
| 16.1.0 | 30-04-2026 | 383 bloques atendidos; certificación GCC-R01 pendiente |
| 16.2.0 | 07-08-2026 | Inventario directo preliminar realizado; cotejo transitivo y traducción pendientes |

Fuente: [registro oficial de publicaciones](https://gcc.gnu.org/releases.html). Las nuevas versiones principales y de mantenimiento se incorporarán al registro tras publicación oficial. Las ramas estables paralelas se registrarán cuando publiquen nuevas ediciones; no se presume traducción retrospectiva de ramas anteriores a la base 16.1.0. No se incluyen snapshots ni candidatos.

## Protocolo diferencial

1. Fijar etiquetas oficiales, fuentes Texinfo, dependencias de inclusión y hashes de ambas ediciones. Fuentes: [GCC Git](https://gcc.gnu.org/git.html), [manual 16.1.0](https://gcc.gnu.org/onlinedocs/gcc-16.1.0/gcc/), [manual 16.2.0](https://gcc.gnu.org/onlinedocs/gcc-16.2.0/gcc/).
2. Inventariar diferencias por archivo y sección, incluyendo cambios de macros, opciones, referencias, índices y licencias. No confundir cambios del compilador con cambios documentales.
3. Reutilizar texto español no afectado conservando su estado de revisión; traducir altas y modificaciones, registrar bajas sin borrar la edición anterior.
4. Reconstruir índices por versión, verificar enlaces, correspondencia semántica y atribución/licencia GFDL; preservar textos invariantes.
5. Publicar edición identificada por versión, con registro de fuentes, hashes, cambios, cobertura y revisión humana pendiente cuando corresponda. Actualizar índices de relevancia maGNUx separadamente del manual.

[Comparación preliminar 16.1.0 → 16.2.0](comparacion-16.1.0-16.2.0.md): 23 archivos directos comparados, 21 iguales y 2 distintos. Inventario transitivo y traducción pendientes; no se certifica ninguna traducción nueva. GCC-R01 sigue vigente para la base: [rectificaciones](../../laboratorios/gentoo/aula-gcc/rectificaciones-r01.md). [Portal GCC](../README.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
