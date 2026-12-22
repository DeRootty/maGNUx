# Linux 6.18.66 — registro de fuentes dernelizables

> [Superficies del kernel](../README.md) · [Glosario](glosario.md) · [Registro editorial](registro.md)

**Verificación del 05-12-2026:** [tag v6.18.66](https://kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux-stable/+/refs/tags/v6.18.66), publicado 30-11-2026, objeto tag `d2199cda202ca66d86c51ae2b38f5c1d282669b1`, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776`. [Archivo de releases](https://www.kernel.org/pub/linux/kernel/v6.x/). No se ha descargado ni verificado criptográficamente el tarball o la firma; no se ha compilado.

Este registro reúne fuentes de Linux 6.18.66 que pueden estudiarse para la [dernelización](../../../manifesto/horizonte-dernelizacion.md). «Dernelizables» indica que son candidatas a estudio, no que ya estén integradas, que deban pasar todas por el Dernel o que el kernel vanilla aplique contratos semióticos. El [Dernel](../../../identidad/09-dernel.md#operativa-humana-y-ejecución-en-modo-estricto) describe cómo se plantea mediar las operaciones autorizadas sin asumir las competencias de ROOT ni de COMM.

## Documentación española incorporada

**[Biblioteca española de Linux man-pages 6.20 — 501 páginas cotejadas](interfaz-externa/syscalls/manual-es/README.md)** · [Catálogo de syscalls x86](interfaz-externa/syscalls/README.md) · [Interfaz externa](interfaz-externa/README.md).

Estos materiales se conservan en el repositorio. El cotejo directo del manual está completo (501/501), sin perjuicio de la revisión humana, la comprobación en ejecución y las demás superficies pendientes.

## Fuentes de orientación

| ID | Fuente oficial (HTML de rama, no traducción fijada al parche) | Trabajo |
|---|---|---|
| S01 | [ABI](https://docs.kernel.org/6.18/admin-guide/abi.html) | Clasificar estabilidad |
| S02 | [UAPI](https://docs.kernel.org/6.18/userspace-api/index.html) | Localizar operaciones |
| S03 | [Kconfig](https://docs.kernel.org/6.18/kbuild/kconfig-language.html) | Dependencias de construcción |
| S04 | [Initramfs](https://docs.kernel.org/6.18/filesystems/ramfs-rootfs-initramfs.html) | Arranque directo y temprano |
| S05 | [Sysfs](https://docs.kernel.org/6.18/filesystems/sysfs.html) | Atributos |
| S06 | [Procfs](https://docs.kernel.org/6.18/filesystems/proc.html) | Observación |
| S07 | [Configfs](https://docs.kernel.org/6.18/filesystems/configfs.html) | Objetos configurables |
| S08 | [Cgroups v2](https://docs.kernel.org/6.18/admin-guide/cgroup-v2.html) | Límites y delegación |
| S09 | [Netlink](https://docs.kernel.org/6.18/userspace-api/netlink/index.html) | Mensajes |
| S10 | [Man-pages](https://man7.org/linux/man-pages/) | Syscalls, señales, credenciales, sockets |
| S11 | [Parámetros de arranque](https://docs.kernel.org/6.18/admin-guide/kernel-parameters.html) | Condiciones iniciales |
| S12 | [Trazas](https://docs.kernel.org/6.18/trace/index.html) | Evidencia |

Se consultaron S01, S02 y S04 en este corte; restantes rutas son referencias de trabajo por comprobar al extraer cada unidad. El árbol Documentation completo en el tag no pudo inspeccionarse; no se anuncia una cifra de archivos. La selección final seguirá las dependencias demostradas de Slackware y xMETUpeD. Para versión de man-pages y bibliotecas se registrará la revisión exacta al abrir cada ficha.

## Revalidación de referencias durante la integración SEMIX — 05-12-2026

Se ha vuelto a abrir el [tag oficial](https://kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux-stable/+/refs/tags/v6.18.66) y se comprueba coincidencia exacta del objeto tag, commit y fecha antes registrados. También se consultaron las páginas S01, S02 y S04 de la documentación de rama 6.18. No se verifica firma criptográfica, tarball, contenido completo del árbol Documentation ni correspondencia de cada página HTML con el parche fijado. El trabajo de extracción sigue pendiente.

## Primera edición de la interfaz externa — 17-12-2026

[Interfaz externa del kernel — originales y traducción española](interfaz-externa/README.md). Ocho unidades: índices UAPI/ABI, estabilidad ABI, comentarios de las dos tablas de syscall x86, no_new_privs, seccomp BPF y comentarios de la cabecera UAPI seccomp. Los originales se extraen del commit fijado, con blobs, licencias y alcance registrados. No se altera el kernel ni se acredita exclusividad de acceso. El inventario general de interfaces y la revisión humana siguen pendientes.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
