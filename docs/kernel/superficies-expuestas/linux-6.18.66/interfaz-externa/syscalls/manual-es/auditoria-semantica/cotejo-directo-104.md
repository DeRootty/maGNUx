# CD-20261222-104 — Disociación del contexto de ejecución

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-104.json) · [Base](https://github.com/DeRootty/maGNUx/commit/dd3768ea3911a8d43dd9a2a731e8b26a9025d5b0)

22-12-2026. Se incorpora una página de Linux man-pages 6.20. El acumulado alcanza 486 de 501 (97,01 %). Quedan 15 pendientes.

## CD-20261222-104-01 — [unshare(2)](../unshare.md) · [Original roff](../original/unshare.2)

El borrador traducía dejar de compartir como hacer inamovible o descomponer el contexto, confundía proceso hijo con niño, deformaba el requisito monohilo de CLONE_NEWUSER («no se enganche») y la asignación de identificadores efectivos al espacio de nombres padre. Era impreciso en los ajustes de semáforos System V, los límites de anidamiento, la configuración del núcleo y la descripción del ejemplo.

Se cotejaron los once indicadores principales, diferenciando los que invierten los efectos de clone(2) de los que crean espacios de nombres, los requisitos CAP_SYS_ADMIN, las implicaciones automáticas y las versiones de incorporación. Se precisó que CLONE_NEWPID y CLONE_NEWTIME no trasladan al llamante al nuevo espacio de nombres y que el primer hijo del nuevo espacio PID asume el identificador 1 y el papel de init. Se restituyeron las asignaciones UID/GID, el efecto de CLONE_SYSVSEM al desaparecer la última referencia a semadj, las condiciones de CLONE_THREAD, CLONE_VM y CLONE_SIGHAND, el caso flags=0, los retornos y las dieciséis entradas de error, los límites y sus versiones, la excepción de CAP_SYS_ADMIN en el espacio de nombres original al crear simultáneamente un espacio de usuario y otro tipo, la historia, el ejemplo y las referencias. Se conservó la sustancia de los dos pasajes corregidos en el cribado parcial.

El original denomina «UTS IPC namespace» al espacio UTS en una oración; se conserva esta formulación, registrando que el indicador CLONE_NEWUTS y el resto de la entrada se refieren a UTS, no a CLONE_NEWIPC. La tercera entrada ENOSPC dice expresamente «new user namespace»; se conserva sin generalizarla. La nota sitúa las limitaciones en Linux 3.8 y el roff contiene un FIXME que pide su revisión para núcleos actuales. Se conserva el programa, que llama a execvp sin crear un hijo, aunque incluye opciones PID y tiempo cuyo efecto sobre los hijos se explica en la descripción. No se modifican los comentarios históricos sobre PAM, montajes, implicaciones de indicadores o señales. No se ejecutó ni compiló el programa ni se verificaron los espacios de nombres del núcleo de destino.

Se cotejaron los once apartados del original (`NAME`, `LIBRARY`, `SYNOPSIS`, `DESCRIPTION`, `RETURN VALUE`, `ERRORS`, `STANDARDS`, `HISTORY`, `NOTES`, `EXAMPLES`, `SEE ALSO`), una subsección y cuatro bloques literales.

| Versión | Blob de Git | SHA-256 |
|---|---|---|
| Original | `5484dde97d395abb7df5f0fa63e0f57400226854` | `7521193342c844e3549779aad58045f31706775ca018672fff3ed763f6874781` |
| Traducción anterior | `65a7081506f42232aacfc64e913dc311b9db18e4` | `30267ce98c7eaad3d92b3df34a4da17cda502cc37a1c228aad3bdc2cf93e1929` |
| Traducción revisada | `4de42657fd03f56bd039deea50f5e22d0451b88e` | `eb81785b05021636ce64c56081991c4091f1b1b1c76040e190574f1999840474` |

Se contrastó el inventario de los 103 manifiestos anteriores: sus 485 entradas corresponden a páginas únicas y ninguna corresponde a unshare(2). Se conservaron el roff, la autoría, la licencia, los comentarios históricos y las evidencias del cribado parcial. Esta fase es documental. Quedan pendientes la revisión humana, la comprobación frente al código del núcleo y la validación en ejecución en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
