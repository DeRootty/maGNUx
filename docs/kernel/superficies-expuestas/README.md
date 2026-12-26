# Superficies expuestas de Linux

> [Dernelización](../../manifesto/horizonte-dernelizacion.md) · [Dernel || Kernel](../../identidad/09-dernel.md) · [Kernel y CONFIG_*](../README.md) · [Relaciones](../../relaciones/README.md) · [Zalackware](../../../zalty/zalackware/README.md)

**Estado:** programa documental aprobado, inventario selectivo inicial; primer corte de traducción de interfaz externa incorporado el 17-12-2026; inspección exhaustiva pendiente. Referencia Zalackware: Linux 6.18.66, tag oficial confirmado el 05-12-2026.

La superficie es el conjunto de interfaces y condiciones que permiten construir, observar y operar un sistema sobre Linux. No toda superficie es negociable ni toda función interna es exportada. Distinguimos construcción (Kconfig/Kbuild), arranque, UAPI/ABI operativa, diagnóstico y límites. No se adjudica al espacio de usuario la competencia del kernel.

## Superficie dernelizable — documentación técnica

- **[Biblioteca española de Linux man-pages 6.20](linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md):** 501 páginas con traducción íntegra y cotejo directo documental completo por asistente (22-12-2026). 260 vinculadas al catálogo de syscalls x86 y 241 complementarias. Los originales y las traducciones se conservan dentro del repositorio. Revisión humana y validación en ejecución pendientes.
- [Catálogo de syscalls x86 de Linux 6.18.66](linux-6.18.66/interfaz-externa/syscalls/README.md): inventario de 470 denominaciones y sus referencias funcionales.
- [Interfaz externa: edición española](linux-6.18.66/interfaz-externa/README.md): documentos UAPI/ABI, inventarios y límites de cobertura.
- [Registro de cotejo de las 501 páginas](linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo.md): 119 lotes, evidencias y límites de la revisión.
- [Registro versionado de fuentes](linux-6.18.66/README.md) · [Glosario semilla](linux-6.18.66/glosario.md) · [Método de traducción](linux-6.18.66/registro.md).

El cierre de las 501 páginas no equivale al inventario exhaustivo de toda la superficie externa ni a una clasificación de competencias ROOT, COMM, ADMIN y Userland. Las demás familias de superficies siguen su propio proceso de investigación.

**Aplicación de AX-05:** no utilizar el porcentaje de cobertura editorial como medida de suficiencia instrumental. Las 501 páginas son unidades canónicas de man-pages 6.20 (260 relacionadas con syscalls y 241 complementarias); los 470 nombres son denominaciones de las tablas x86 de Linux 6.18.66 (419 filas x86-64/x32 y 459 i386, 878 en total). De esos nombres, 447 remiten a alguna página canónica y 23 no tienen página localizada en la edición: la ausencia de esa página no demuestra ausencia de la llamada, ni la presencia de una página asegura disponibilidad efectiva. Véase [repertorio funcional y correspondencias](linux-6.18.66/interfaz-externa/syscalls/referencia-es.md).

Para establecer una expectativa sobre una operación concreta, identificar ABI y números, fuente y revisión, cabeceras públicas, implementación y documentación pertinentes, configuración, dependencias, credenciales, estado, precondiciones, efectos y límites. No confundir la API de la biblioteca de usuario con la entrada ABI del kernel; determinar qué frontera se estudia. No deducir de un símbolo Kconfig, una fila de tabla o un nombre estable que la implementación esté habilitada, sea accesible o conserve su semántica. Si el contrato aplicable no está suficientemente identificado, declarar qué falta o es indeterminado conforme al [criterio documental](../../notas/metodologia-investigacion.md#condicion-documental-ax-05); continuar el estudio sin acreditar ejecución.

## Continuidad diferencial — Linux 7.3 LTS

- **[Linux 7.3.10 — diferencial de la superficie dernelizable](linux-7.3.10/README.md)** (23-12-2026): comparación con 6.18.66, tres nuevas syscalls x86, manifiesto de rutas ABI/UAPI, primeras fichas de semántica y diferencial man-pages 6.20 → 6.21 (364 originales idénticos, 137 modificados).
- La base 6.18.66 y las 501 páginas de man-pages 6.20 se conservan; no se cambia todavía la referencia aprobada para pruebas de Zalackware. La revisión de todas las operaciones modificadas permanece abierta.

## Familias de superficies

| Familia | Tema | Prioridad |
|---|---|---|
| KSE-01 | ABI/UAPI, estabilidad y cabeceras públicas | R1 inicial |
| KSE-02 | Kconfig/Kbuild y artefactos | Semilla |
| KSE-03 | Parámetros de arranque | Semilla |
| KSE-04 | initramfs/rootfs, VFS | Semilla |
| KSE-05 | sysfs | R1 inicial |
| KSE-06 | procfs | R1 inicial |
| KSE-07 | sysctl | R1 selectivo |
| KSE-08 | configfs | Según subsistema |
| KSE-09 | Procesos, señales, PID 1, exec | Semilla/R1 |
| KSE-10 | Memoria y swap | R1 |
| KSE-11 | cgroups | R1/R2 según necesidad |
| KSE-12 | Dispositivos, devtmpfs, TTY, ioctl | Semilla/R1 |
| KSE-13 | Netlink | R1/R2 |
| KSE-14 | IPC, AF_UNIX | R1/R2 |
| KSE-15 | Credenciales, capacidades, seguridad | R1 |
| KSE-16 | Módulos y firmware | Semilla/R1 |
| KSE-17 | Energía, hotplug | Según hardware |
| KSE-18 | Diagnóstico, logs y trazas | Semilla/R1 |

Linux clasifica sus ABI documentadas en stable, testing, obsolete y removed. No se deduce estabilidad de una ruta por el mero hecho de existir. Kconfig y los símbolos internos no son ABI estable de usuario. Para cada interfaz se localizará el registro ABI particular o la fuente UAPI y man-page correspondiente, conservando su alcance. Fuente: [descripción de ABI 6.18](https://docs.kernel.org/6.18/admin-guide/abi.html), [UAPI 6.18](https://docs.kernel.org/6.18/userspace-api/index.html).

La documentación de la rama HTML 6.18 sirve para orientación; la traducción deberá partir de archivos fijados al commit 6.18.66. No se sobrescribe el inventario CONFIG_* 6.18.25 ni se cambia el perfil de investigación Gentoo 6.18.65.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
