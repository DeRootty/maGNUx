# Comparación preliminar GCC 16.1.0 → 16.2.0

15-12-2026. Evidencia obtenida mediante consulta de blobs Git en gcc-mirror/gcc, refs releases/gcc-16.1.0 y releases/gcc-16.2.0. [Publicaciones GNU](https://gcc.gnu.org/releases.html).

Se comparó gcc/doc/gcc.texi y sus 22 inclusiones directas. 21 blobs iguales, 2 diferentes. No equivale a porcentaje de palabras ni de traducción reutilizable acreditada. No se verificaron firmas de etiquetas, tarballs, dependencias transitivas, archivos generados ni índices HTML.

| Archivo (relativo a gcc/doc/) | Resultado |
|---|---|
| gcc.texi | Igual |
| include/gcc-common.texi | Igual |
| frontends.texi | Igual |
| standards.texi | Igual |
| invoke.texi | Diferente |
| implement-c.texi | Igual |
| implement-cxx.texi | Igual |
| extend.texi | Diferente |
| objc.texi | Igual |
| compat.texi | Igual |
| gcov.texi | Igual |
| gcov-tool.texi | Igual |
| gcov-dump.texi | Igual |
| lto-dump.texi | Igual |
| trouble.texi | Igual |
| bugreport.texi | Igual |
| service.texi | Igual |
| contribute.texi | Igual |
| include/funding.texi | Igual |
| gnu.texi | Igual |
| include/gpl_v3.texi | Igual |
| include/fdl.texi | Igual |
| contrib.texi | Igual |

## Blobs distintos

| Archivo | 16.1.0 | 16.2.0 |
|---|---|---|
| invoke.texi | 9207a021e64224b74d5019719c3d7e39a2663807 | 81213fca96fdfd71daa3f47dc86edf57b2d954fd |
| extend.texi | 47e0865c676c76377e411543cf44cea5270b6176 | 88159822fa111af9e972bac9f8045bcddd47f328 |

[Árbol 16.1.0](https://github.com/gcc-mirror/gcc/tree/releases/gcc-16.1.0/gcc/doc) · [Árbol 16.2.0](https://github.com/gcc-mirror/gcc/tree/releases/gcc-16.2.0/gcc/doc).

Siguiente fase: inventario transitivo y diff por sección, correspondencia con bloques españoles, revisión de índices y traducción diferencial. No se ha modificado la traducción ni cerrado GCC-R01. El acceso Git directo desde el entorno local falló por DNS; las consultas de blobs por conector sí funcionaron. [Política de continuidad](versiones-estables.md).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md) · [Índice de sección](../README.md)

<!-- magnux:navigation:end -->
