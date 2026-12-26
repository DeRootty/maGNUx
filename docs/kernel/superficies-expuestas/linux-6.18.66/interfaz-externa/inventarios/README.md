# Inventarios documentales de interfaces visibles

> [Interfaz externa](../README.md) · [Repertorio de syscalls](../syscalls/referencia-es.md)

Fecha: 17-12-2026. Fuente: Linux vanilla 6.18.66, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776`. El inventario fija rutas y blobs, no presupone permisos ni implementación. Los directorios de ABI contienen registros documentales de interfaces que el kernel expone; cada archivo puede contener muchos registros. La traducción y el inventario de sus operaciones individuales no se consideran cerrados.

**T-005 (26-12-2026):** las 1220 rutas de esta revisión que recibieron HTTP 429 en el último control fueron verificadas por objeto Git (revisión, árbol padre, tipo blob y SHA). [Evidencia por ruta](../../../../../notas/t005-linux-6.18.66-20261226.json). Si la vista web está temporalmente limitada, se conserva la referencia al objeto exacto; esa verificación no certifica disponibilidad HTTP permanente ni contenido traducido.

| Directorio | Archivos | Alcance |
|---|---:|---|
| [ABI/stable](abi-stable.md) | 49 | Interfaces documentadas estables |
| [ABI/testing](abi-testing.md) | 569 | Interfaces en prueba |
| [ABI/obsolete](abi-obsolete.md) | 24 | Interfaces obsoletas |
| [ABI/removed](abi-removed.md) | 17 | Interfaces retiradas |
| [Documentation/userspace-api](userspace-api.md) | 479 | Archivos de documentación UAPI, inventario recursivo |
| [include/uapi](include-uapi.md) | 963 | Cabeceras públicas y archivos de construcción, inventario recursivo |
| [arch/x86/include/uapi](x86-uapi.md) | 50 | Archivos UAPI específicos de x86 |

## Límites

- Las cuatro listas ABI suman 659 archivos, no 659 llamadas ni operaciones. No se han extraído todos los registros What/Description.
- Las listas UAPI contienen rutas fijadas y hashes de objeto, no un análisis de contenidos ni su traducción. Hay documentación adicional de subsistemas fuera de estos directorios; se mantiene abierta su extracción.
- ioctl, Netlink, sysfs, procfs, io_uring y otros mecanismos amplían el repertorio de operaciones más allá de las syscalls. No basta con enumerar sus números de syscall para acreditar cobertura.
- No se modifica la ingeniería del kernel ni se documenta glibc o ensamblador en esta fase.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
