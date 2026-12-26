# CD-20261221-089 — Reasociación de hilos con espacios de nombres

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-089.json) · [Base](https://github.com/DeRootty/maGNUx/commit/8839ec9e6ef11ba25fd4ffaf4c432d3cd0823c3f)

21-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 471 de 501 (94,01 %). Quedan 30 pendientes.

## CD-20261221-089-01 — [setns(2)](../setns.md) · [Original roff](../original/setns.2)

El borrador deformaba los espacios de nombres cgroup como grupos genéricos, la máscara de bits y la atomicidad de la variante pidfd, la prohibición del reingreso al espacio de usuario actual para recuperar capacidades, el efecto sobre procesos hijos en espacios PID, las restricciones multihilo y el significado de wait y shell.

Se restituyeron las dos modalidades de fd, los nueve valores alternativos de nstype en la modalidad de enlace y la máscara combinable en la modalidad pidfd; se distinguieron el espacio de usuario propio y el propietario de cada espacio de destino, las condiciones CAP_SYS_ADMIN y CAP_SYS_CHROOT, las restricciones CLONE_FS y multihilo, la pertenencia a cgroups y el efecto diferido sobre los hijos en espacios PID. Se cotejaron los retornos, las once entradas de error, las versiones, los dos ejemplos de sesión, el fragmento pidfd y el programa completo. Se conservaron los seis bloques literales.

La lista de CLONE_NEWPID indica que el espacio de destino debe ser descendiente, mientras que los detalles de PID aclaran que también puede ser el espacio PID actual; se conservan ambas formulaciones. La subsección de red, IPC y UTS incluye tiempo en su descripción a pesar de que tiempo tiene un apartado independiente; se conserva esta enumeración. No se resuelven unilateralmente estas particularidades de la fuente ni se infiere su comportamiento efectivo sin contrastar el código del núcleo.

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `VERSIONS`, `NOTES`, `EXAMPLES`, `SEE ALSO`), cuatro subsecciones y seis bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `13d6194ca8587c9f231e7dfec53a1493d59d161f` | `34777281034954bfe461ed3a8a7197ac8252426a3bd497100765049bf4083ab5` |
| Traducción anterior | `26db39e7a9dca0dc6f644bd661aa740590f4279e` | `61a01726392dc37d5745e74c643ba5198ffb77e4795abc96a1c6067858a2f81f` |
| Traducción revisada | `d7ac9acaeaa9b588f3c87052037c7d59bcd9265e` | `54b442c4e7299b504720e25782bce8219956840c6df14039f4db8cab3a6e5e48` |

Se contrastaron los 88 manifiestos anteriores: sus 470 entradas corresponden a páginas únicas y ninguna corresponde a setns(2). Se conservaron el original roff, la autoría, la licencia y los comentarios históricos. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
