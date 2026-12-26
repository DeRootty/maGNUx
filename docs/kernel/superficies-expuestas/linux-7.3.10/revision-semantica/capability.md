# Capacidades — cambio editorial de la cabecera UAPI

Comparación de `include/uapi/linux/capability.h` ([6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/capability.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/capability.h)).

- Blob base: `ea5a0899ecf02ce39fb4d7f02f453e2bb021d72f`.
- Blob destino: `06f206faee0415bdc3c575d39f6d6da915b52f13`.
- El diferencial textual modifica comentarios; la comparación eliminando comentarios y espacios coincide. No se identifican variaciones de valores, tipos, estructuras ni macros por este cambio de cabecera.

**Clasificación:** editorial para esta ruta únicamente. No se extiende esa conclusión a la lógica de comprobación de capacidades, credenciales, namespaces ni a las syscalls que las utilizan. Landlock demuestra precisamente que puede modificarse una condición de autorización sin crear una capacidad nueva.

[Registro del lote](lote-001.json) · [Revisión de Landlock](landlock.md).

**Adenda lote 009:** [credenciales](credenciales-dumpability.md), [setns](namespaces-visibilidad.md#1-setns-nueva-condición-de-autorización) y [procfs](procfs.md) contrastan nuevas condiciones de autorización con números CAP_* preexistentes; no se generaliza la equivalencia del encabezado a la implementación.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
