# Árbol del repositorio maGNUx

> [Inicio](README.md) · [Documentación](docs/README.md) · [Manifiesto](docs/manifesto/README.md) · [Política de navegación](docs/NAVIGATION.md)

**Inventario generado de las rutas versionadas.** 2349 entradas: 2233 archivos, 116 directorios y 0 submódulos. 1412 documentos Markdown (sin distinguir mayúsculas). SHA-256 de rutas ordenadas: `f4ab27898b6e8c5b1ed101604ce80dc1e4088b028dd3d0c58f51a057e6acbe58`.

No incluye directorios vacíos, archivos sin versionar ni otras ramas. Se regenera con `python3 scripts/document-graph.py --apply`; la auditoría comprueba que el árbol y las relaciones no queden desactualizados.

[Explorador GitHub](https://github.com/DeRootty/maGNUx/tree/master) · [API Git recursiva](https://api.github.com/repos/DeRootty/maGNUx/git/trees/master?recursive=1)

## Inventario completo

```text
.
├── .github/
│   └── workflows/
│       ├── document-graph.yml
│       ├── gcc-corpus-audit.yml
│       ├── gcc-indices-html.yml
│       ├── gcc-translation.yml
│       ├── http-monitor.yml
│       └── navigation-audit.yml
├── AGENTS.md
├── arch/
│   ├── hostSoberano.md
│   ├── README.md
│   └── readme.md
├── CHECKLIST_REVISION_LOCAL.md
├── docs/
│   ├── about/
│   │   └── author.md
│   ├── arquitectura/
│   │   ├── 03-estratos.md
│   │   ├── 04-inicio-sistema.md
│   │   ├── 05-bus-arranque.md
│   │   ├── 06-capas-posix.md
│   │   ├── 07-dominio-alfa.md
│   │   ├── 08-anillos-anclajes-arranque.md
│   │   ├── 09-transversalidad-semiotica.md
│   │   ├── kernel-panic-shut.md
│   │   ├── README.md
│   │   └── resolucion-peer.md
│   ├── certificacion-ramas-alfa-rgba.md
│   ├── contractAdmin.md
│   ├── distro.md
│   ├── filosofia/
│   │   ├── 12-filosofia-unix-gnu.md
│   │   ├── 13-hormiguero.md
│   │   ├── 14-hardware.md
│   │   ├── 15-hoja-maduracion.md
│   │   └── README.md
│   ├── gcc/
│   │   ├── docs/
│   │   │   ├── 00-portada-y-licencia.md
│   │   │   ├── 01-lenguajes-soportados.md
│   │   │   ├── 02-estandares-lenguaje.md
│   │   │   ├── 03-opciones-linea-ordenes-intro.md
│   │   │   ├── 04-resumen-opciones-primera-parte.md
│   │   │   ├── 05-guia-practica-c23-gcc.md
│   │   │   ├── 06-diagnosticos-y-advertencias.md
│   │   │   ├── 07-analizador-estatico.md
│   │   │   ├── 08-depuracion-y-optimizacion.md
│   │   │   ├── 09-instrumentacion-cobertura-endurecimiento.md
│   │   │   ├── 10-preprocesador-y-dependencias.md
│   │   │   ├── 11-ensamblador-y-enlazador.md
│   │   │   ├── 12-directorios-sysroot-busqueda.md
│   │   │   ├── 13-convenciones-generacion-codigo.md
│   │   │   ├── 14-desarrollador-y-objetivos.md
│   │   │   ├── 15-fases-y-sufijos.md
│   │   │   ├── 16-seleccion-lenguaje-x.md
│   │   │   ├── 17-detener-cadena-c-s-e.md
│   │   │   ├── 18-salidas-dumpbase-dumpdir.md
│   │   │   ├── 19-verbose-help-wrapper-atfile.md
│   │   │   ├── 20-compilar-cpp.md
│   │   │   ├── 21-dialecto-c-ansi-std.md
│   │   │   ├── 22-estandares-c-gnu.md
│   │   │   ├── 23-keywords-builtins-hosted-freestanding.md
│   │   │   ├── 24-inline-extensiones-dependencias.md
│   │   │   ├── 25-signedness-flex-arrays-sso.md
│   │   │   ├── 90-glosario-tecnico.md
│   │   │   └── README.md
│   │   ├── entregas/
│   │   │   ├── entrega-02.md
│   │   │   ├── entrega-03.md
│   │   │   ├── entrega-04.md
│   │   │   ├── entrega-05.md
│   │   │   ├── entrega-06.md
│   │   │   ├── entrega-07.md
│   │   │   ├── entrega-08.md
│   │   │   ├── entrega-09.md
│   │   │   ├── entrega-10.md
│   │   │   ├── entrega-11.md
│   │   │   └── README.md
│   │   ├── meta/
│   │   │   ├── changelog.md
│   │   │   ├── comparacion-16.1.0-16.2.0.md
│   │   │   ├── informe-optimizacion.md
│   │   │   ├── manifiesto-continuidad.md
│   │   │   ├── protocolo-incorporacion.md
│   │   │   └── versiones-estables.md
│   │   ├── nuevos/
│   │   │   └── _pendientes/
│   │   │       └── readme.md
│   │   ├── README.md
│   │   └── scripts/
│   │       └── build_pdf.sh
│   ├── gestion-ramas.md
│   ├── glosario-introductorio.md
│   ├── GNUpeD.md
│   ├── Hurd.MD
│   ├── identidad/
│   │   ├── 07-xgnuped.md
│   │   ├── 08-trilobytes.md
│   │   ├── 09-dernel.md
│   │   ├── 10-host-guest.md
│   │   ├── 11-root-dominios.md
│   │   ├── 12-usuario-alfa.md
│   │   └── README.md
│   ├── init_pid1/
│   │   ├── initKernelDeps-dinit.md
│   │   ├── initKernelDeps-openrc.md
│   │   ├── initKernelDeps-runit.md
│   │   ├── initKernelDeps-systemd.md
│   │   ├── initKernelDeps-sysvinit.md
│   │   └── README.md
│   ├── intelASMx86_64.md
│   ├── intro.md
│   ├── ISOC23.md
│   ├── kernel/
│   │   ├── CONFIG-F.md
│   │   ├── CONFIG-G.md
│   │   ├── CONFIG-H.md
│   │   ├── CONFIG-I.md
│   │   ├── CONFIG-J.md
│   │   ├── CONFIG-K.md
│   │   ├── CONFIG-L.md
│   │   ├── CONFIG-M.md
│   │   ├── CONFIG-N.md
│   │   ├── CONFIG-O.md
│   │   ├── CONFIG-P.md
│   │   ├── CONFIG-Q.md
│   │   ├── CONFIG-R.md
│   │   ├── CONFIG-S.md
│   │   ├── CONFIG-T.md
│   │   ├── CONFIG-U.md
│   │   ├── CONFIG-V.md
│   │   ├── CONFIG-W.md
│   │   ├── CONFIG-X.md
│   │   ├── CONFIG-Y.md
│   │   ├── CONFIG-Z.md
│   │   ├── config_0-9.md
│   │   ├── config_a.md
│   │   ├── config_b.md
│   │   ├── config_c.md
│   │   ├── config_d.md
│   │   ├── config_e.md
│   │   ├── init-pid1-kernel-capabilities.md
│   │   ├── README.md
│   │   └── superficies-expuestas/
│   │       ├── linux-6.18.66/
│   │       │   ├── glosario.md
│   │       │   ├── interfaz-externa/
│   │       │   │   ├── es/
│   │       │   │   │   ├── abi-index.md
│   │       │   │   │   ├── abi-readme.md
│   │       │   │   │   ├── no_new_privs.md
│   │       │   │   │   ├── seccomp-uapi.md
│   │       │   │   │   ├── seccomp_filter.md
│   │       │   │   │   ├── syscall-32.md
│   │       │   │   │   ├── syscall-64.md
│   │       │   │   │   └── uapi-index.md
│   │       │   │   ├── inventarios/
│   │       │   │   │   ├── abi-obsolete.md
│   │       │   │   │   ├── abi-removed.md
│   │       │   │   │   ├── abi-stable.md
│   │       │   │   │   ├── abi-testing.md
│   │       │   │   │   ├── include-uapi.md
│   │       │   │   │   ├── README.md
│   │       │   │   │   ├── userspace-api.md
│   │       │   │   │   └── x86-uapi.md
│   │       │   │   ├── original/
│   │       │   │   │   ├── arch/
│   │       │   │   │   │   └── x86/
│   │       │   │   │   │       └── entry/
│   │       │   │   │   │           └── syscalls/
│   │       │   │   │   │               ├── syscall_32.tbl
│   │       │   │   │   │               └── syscall_64.tbl
│   │       │   │   │   ├── COPYING
│   │       │   │   │   ├── Documentation/
│   │       │   │   │   │   ├── ABI/
│   │       │   │   │   │   │   └── README
│   │       │   │   │   │   ├── admin-guide/
│   │       │   │   │   │   │   └── abi.rst
│   │       │   │   │   │   └── userspace-api/
│   │       │   │   │   │       ├── index.rst
│   │       │   │   │   │       ├── no_new_privs.rst
│   │       │   │   │   │       └── seccomp_filter.rst
│   │       │   │   │   ├── include/
│   │       │   │   │   │   └── uapi/
│   │       │   │   │   │       └── linux/
│   │       │   │   │   │           └── seccomp.h
│   │       │   │   │   └── LICENSES/
│   │       │   │   │       ├── exceptions/
│   │       │   │   │       │   └── Linux-syscall-note
│   │       │   │   │       └── preferred/
│   │       │   │   │           └── GPL-2.0
│   │       │   │   ├── README.md
│   │       │   │   └── syscalls/
│   │       │   │       ├── constantes-tipos.md
│   │       │   │       ├── fichas-iniciales.md
│   │       │   │       ├── fuentes-man-pages.md
│   │       │   │       ├── manual-es/
│   │       │   │       │   ├── _llseek.md
│   │       │   │       │   ├── accept.md
│   │       │   │       │   ├── access.md
│   │       │   │       │   ├── acct.md
│   │       │   │       │   ├── add_key.md
│   │       │   │       │   ├── adjtimex.md
│   │       │   │       │   ├── alarm.md
│   │       │   │       │   ├── arch_prctl.md
│   │       │   │       │   ├── auditoria-semantica/
│   │       │   │       │   │   ├── correcciones.json
│   │       │   │       │   │   ├── cotejo-directo-001.json
│   │       │   │       │   │   ├── cotejo-directo-001.md
│   │       │   │       │   │   ├── cotejo-directo-002.json
│   │       │   │       │   │   ├── cotejo-directo-002.md
│   │       │   │       │   │   ├── cotejo-directo-003.json
│   │       │   │       │   │   ├── cotejo-directo-003.md
│   │       │   │       │   │   ├── cotejo-directo-004.json
│   │       │   │       │   │   ├── cotejo-directo-004.md
│   │       │   │       │   │   ├── cotejo-directo-005.json
│   │       │   │       │   │   ├── cotejo-directo-005.md
│   │       │   │       │   │   ├── cotejo-directo-006.json
│   │       │   │       │   │   ├── cotejo-directo-006.md
│   │       │   │       │   │   ├── cotejo-directo-007.json
│   │       │   │       │   │   ├── cotejo-directo-007.md
│   │       │   │       │   │   ├── cotejo-directo-008.json
│   │       │   │       │   │   ├── cotejo-directo-008.md
│   │       │   │       │   │   ├── cotejo-directo-009.json
│   │       │   │       │   │   ├── cotejo-directo-009.md
│   │       │   │       │   │   ├── cotejo-directo-010.json
│   │       │   │       │   │   ├── cotejo-directo-010.md
│   │       │   │       │   │   ├── cotejo-directo-011.json
│   │       │   │       │   │   ├── cotejo-directo-011.md
│   │       │   │       │   │   ├── cotejo-directo-012.json
│   │       │   │       │   │   ├── cotejo-directo-012.md
│   │       │   │       │   │   ├── cotejo-directo-013.json
│   │       │   │       │   │   ├── cotejo-directo-013.md
│   │       │   │       │   │   ├── cotejo-directo-014.json
│   │       │   │       │   │   ├── cotejo-directo-014.md
│   │       │   │       │   │   ├── cotejo-directo-015.json
│   │       │   │       │   │   ├── cotejo-directo-015.md
│   │       │   │       │   │   ├── cotejo-directo-016.json
│   │       │   │       │   │   ├── cotejo-directo-016.md
│   │       │   │       │   │   ├── cotejo-directo-017.json
│   │       │   │       │   │   ├── cotejo-directo-017.md
│   │       │   │       │   │   ├── cotejo-directo-018.json
│   │       │   │       │   │   ├── cotejo-directo-018.md
│   │       │   │       │   │   ├── cotejo-directo-019.json
│   │       │   │       │   │   ├── cotejo-directo-019.md
│   │       │   │       │   │   ├── cotejo-directo-020.json
│   │       │   │       │   │   ├── cotejo-directo-020.md
│   │       │   │       │   │   ├── cotejo-directo-021.json
│   │       │   │       │   │   ├── cotejo-directo-021.md
│   │       │   │       │   │   ├── cotejo-directo-022.json
│   │       │   │       │   │   ├── cotejo-directo-022.md
│   │       │   │       │   │   ├── cotejo-directo-023.json
│   │       │   │       │   │   ├── cotejo-directo-023.md
│   │       │   │       │   │   ├── cotejo-directo-024.json
│   │       │   │       │   │   ├── cotejo-directo-024.md
│   │       │   │       │   │   ├── cotejo-directo-025.json
│   │       │   │       │   │   ├── cotejo-directo-025.md
│   │       │   │       │   │   ├── cotejo-directo-026.json
│   │       │   │       │   │   ├── cotejo-directo-026.md
│   │       │   │       │   │   ├── cotejo-directo-027.json
│   │       │   │       │   │   ├── cotejo-directo-027.md
│   │       │   │       │   │   ├── cotejo-directo-028.json
│   │       │   │       │   │   ├── cotejo-directo-028.md
│   │       │   │       │   │   ├── cotejo-directo-029.json
│   │       │   │       │   │   ├── cotejo-directo-029.md
│   │       │   │       │   │   ├── cotejo-directo-030.json
│   │       │   │       │   │   ├── cotejo-directo-030.md
│   │       │   │       │   │   ├── cotejo-directo-031.json
│   │       │   │       │   │   ├── cotejo-directo-031.md
│   │       │   │       │   │   ├── cotejo-directo-032.json
│   │       │   │       │   │   ├── cotejo-directo-032.md
│   │       │   │       │   │   ├── cotejo-directo-033.json
│   │       │   │       │   │   ├── cotejo-directo-033.md
│   │       │   │       │   │   ├── cotejo-directo-034.json
│   │       │   │       │   │   ├── cotejo-directo-034.md
│   │       │   │       │   │   ├── cotejo-directo-035.json
│   │       │   │       │   │   ├── cotejo-directo-035.md
│   │       │   │       │   │   ├── cotejo-directo-036.json
│   │       │   │       │   │   ├── cotejo-directo-036.md
│   │       │   │       │   │   ├── cotejo-directo-037.json
│   │       │   │       │   │   ├── cotejo-directo-037.md
│   │       │   │       │   │   ├── cotejo-directo-038.json
│   │       │   │       │   │   ├── cotejo-directo-038.md
│   │       │   │       │   │   ├── cotejo-directo-039.json
│   │       │   │       │   │   ├── cotejo-directo-039.md
│   │       │   │       │   │   ├── cotejo-directo-040.json
│   │       │   │       │   │   ├── cotejo-directo-040.md
│   │       │   │       │   │   ├── cotejo-directo-041.json
│   │       │   │       │   │   ├── cotejo-directo-041.md
│   │       │   │       │   │   ├── cotejo-directo-042.json
│   │       │   │       │   │   ├── cotejo-directo-042.md
│   │       │   │       │   │   ├── cotejo-directo-043.json
│   │       │   │       │   │   ├── cotejo-directo-043.md
│   │       │   │       │   │   ├── cotejo-directo-044.json
│   │       │   │       │   │   ├── cotejo-directo-044.md
│   │       │   │       │   │   ├── cotejo-directo-045.json
│   │       │   │       │   │   ├── cotejo-directo-045.md
│   │       │   │       │   │   ├── cotejo-directo-046.json
│   │       │   │       │   │   ├── cotejo-directo-046.md
│   │       │   │       │   │   ├── cotejo-directo-047.json
│   │       │   │       │   │   ├── cotejo-directo-047.md
│   │       │   │       │   │   ├── cotejo-directo-048.json
│   │       │   │       │   │   ├── cotejo-directo-048.md
│   │       │   │       │   │   ├── cotejo-directo-049.json
│   │       │   │       │   │   ├── cotejo-directo-049.md
│   │       │   │       │   │   ├── cotejo-directo-050.json
│   │       │   │       │   │   ├── cotejo-directo-050.md
│   │       │   │       │   │   ├── cotejo-directo-051.json
│   │       │   │       │   │   ├── cotejo-directo-051.md
│   │       │   │       │   │   ├── cotejo-directo-052.json
│   │       │   │       │   │   ├── cotejo-directo-052.md
│   │       │   │       │   │   ├── cotejo-directo-053.json
│   │       │   │       │   │   ├── cotejo-directo-053.md
│   │       │   │       │   │   ├── cotejo-directo-054.json
│   │       │   │       │   │   ├── cotejo-directo-054.md
│   │       │   │       │   │   ├── cotejo-directo-055.json
│   │       │   │       │   │   ├── cotejo-directo-055.md
│   │       │   │       │   │   ├── cotejo-directo-056.json
│   │       │   │       │   │   ├── cotejo-directo-056.md
│   │       │   │       │   │   ├── cotejo-directo-057.json
│   │       │   │       │   │   ├── cotejo-directo-057.md
│   │       │   │       │   │   ├── cotejo-directo-058.json
│   │       │   │       │   │   ├── cotejo-directo-058.md
│   │       │   │       │   │   ├── cotejo-directo-059.json
│   │       │   │       │   │   ├── cotejo-directo-059.md
│   │       │   │       │   │   ├── cotejo-directo-060.json
│   │       │   │       │   │   ├── cotejo-directo-060.md
│   │       │   │       │   │   ├── cotejo-directo-061.json
│   │       │   │       │   │   ├── cotejo-directo-061.md
│   │       │   │       │   │   ├── cotejo-directo-062.json
│   │       │   │       │   │   ├── cotejo-directo-062.md
│   │       │   │       │   │   ├── cotejo-directo-063.json
│   │       │   │       │   │   ├── cotejo-directo-063.md
│   │       │   │       │   │   ├── cotejo-directo-064.json
│   │       │   │       │   │   ├── cotejo-directo-064.md
│   │       │   │       │   │   ├── cotejo-directo-065.json
│   │       │   │       │   │   ├── cotejo-directo-065.md
│   │       │   │       │   │   ├── cotejo-directo-066.json
│   │       │   │       │   │   ├── cotejo-directo-066.md
│   │       │   │       │   │   ├── cotejo-directo-067.json
│   │       │   │       │   │   ├── cotejo-directo-067.md
│   │       │   │       │   │   ├── cotejo-directo-068.json
│   │       │   │       │   │   ├── cotejo-directo-068.md
│   │       │   │       │   │   ├── cotejo-directo-069.json
│   │       │   │       │   │   ├── cotejo-directo-069.md
│   │       │   │       │   │   ├── cotejo-directo-070.json
│   │       │   │       │   │   ├── cotejo-directo-070.md
│   │       │   │       │   │   ├── cotejo-directo-071.json
│   │       │   │       │   │   ├── cotejo-directo-071.md
│   │       │   │       │   │   ├── cotejo-directo-072.json
│   │       │   │       │   │   ├── cotejo-directo-072.md
│   │       │   │       │   │   ├── cotejo-directo-073.json
│   │       │   │       │   │   ├── cotejo-directo-073.md
│   │       │   │       │   │   ├── cotejo-directo-074.json
│   │       │   │       │   │   ├── cotejo-directo-074.md
│   │       │   │       │   │   ├── cotejo-directo-075.json
│   │       │   │       │   │   ├── cotejo-directo-075.md
│   │       │   │       │   │   ├── cotejo-directo-076.json
│   │       │   │       │   │   ├── cotejo-directo-076.md
│   │       │   │       │   │   ├── cotejo-directo-077.json
│   │       │   │       │   │   ├── cotejo-directo-077.md
│   │       │   │       │   │   ├── cotejo-directo-078.json
│   │       │   │       │   │   ├── cotejo-directo-078.md
│   │       │   │       │   │   ├── cotejo-directo-079.json
│   │       │   │       │   │   ├── cotejo-directo-079.md
│   │       │   │       │   │   ├── cotejo-directo-080.json
│   │       │   │       │   │   ├── cotejo-directo-080.md
│   │       │   │       │   │   ├── cotejo-directo-081.json
│   │       │   │       │   │   ├── cotejo-directo-081.md
│   │       │   │       │   │   ├── cotejo-directo-082.json
│   │       │   │       │   │   ├── cotejo-directo-082.md
│   │       │   │       │   │   ├── cotejo-directo-083.json
│   │       │   │       │   │   ├── cotejo-directo-083.md
│   │       │   │       │   │   ├── cotejo-directo-084.json
│   │       │   │       │   │   ├── cotejo-directo-084.md
│   │       │   │       │   │   ├── cotejo-directo-085.json
│   │       │   │       │   │   ├── cotejo-directo-085.md
│   │       │   │       │   │   ├── cotejo-directo-086.json
│   │       │   │       │   │   ├── cotejo-directo-086.md
│   │       │   │       │   │   ├── cotejo-directo-087.json
│   │       │   │       │   │   ├── cotejo-directo-087.md
│   │       │   │       │   │   ├── cotejo-directo-088.json
│   │       │   │       │   │   ├── cotejo-directo-088.md
│   │       │   │       │   │   ├── cotejo-directo-089.json
│   │       │   │       │   │   ├── cotejo-directo-089.md
│   │       │   │       │   │   ├── cotejo-directo-090.json
│   │       │   │       │   │   ├── cotejo-directo-090.md
│   │       │   │       │   │   ├── cotejo-directo-091.json
│   │       │   │       │   │   ├── cotejo-directo-091.md
│   │       │   │       │   │   ├── cotejo-directo-092.json
│   │       │   │       │   │   ├── cotejo-directo-092.md
│   │       │   │       │   │   ├── cotejo-directo-093.json
│   │       │   │       │   │   ├── cotejo-directo-093.md
│   │       │   │       │   │   ├── cotejo-directo-094.json
│   │       │   │       │   │   ├── cotejo-directo-094.md
│   │       │   │       │   │   ├── cotejo-directo-095.json
│   │       │   │       │   │   ├── cotejo-directo-095.md
│   │       │   │       │   │   ├── cotejo-directo-096.json
│   │       │   │       │   │   ├── cotejo-directo-096.md
│   │       │   │       │   │   ├── cotejo-directo-097.json
│   │       │   │       │   │   ├── cotejo-directo-097.md
│   │       │   │       │   │   ├── cotejo-directo-098.json
│   │       │   │       │   │   ├── cotejo-directo-098.md
│   │       │   │       │   │   ├── cotejo-directo-099.json
│   │       │   │       │   │   ├── cotejo-directo-099.md
│   │       │   │       │   │   ├── cotejo-directo-100.json
│   │       │   │       │   │   ├── cotejo-directo-100.md
│   │       │   │       │   │   ├── cotejo-directo-101.json
│   │       │   │       │   │   ├── cotejo-directo-101.md
│   │       │   │       │   │   ├── cotejo-directo-102.json
│   │       │   │       │   │   ├── cotejo-directo-102.md
│   │       │   │       │   │   ├── cotejo-directo-103.json
│   │       │   │       │   │   ├── cotejo-directo-103.md
│   │       │   │       │   │   ├── cotejo-directo-104.json
│   │       │   │       │   │   ├── cotejo-directo-104.md
│   │       │   │       │   │   ├── cotejo-directo-105.json
│   │       │   │       │   │   ├── cotejo-directo-105.md
│   │       │   │       │   │   ├── cotejo-directo-106.json
│   │       │   │       │   │   ├── cotejo-directo-106.md
│   │       │   │       │   │   ├── cotejo-directo-107.json
│   │       │   │       │   │   ├── cotejo-directo-107.md
│   │       │   │       │   │   ├── cotejo-directo-108.json
│   │       │   │       │   │   ├── cotejo-directo-108.md
│   │       │   │       │   │   ├── cotejo-directo-109.json
│   │       │   │       │   │   ├── cotejo-directo-109.md
│   │       │   │       │   │   ├── cotejo-directo-110.json
│   │       │   │       │   │   ├── cotejo-directo-110.md
│   │       │   │       │   │   ├── cotejo-directo-111.json
│   │       │   │       │   │   ├── cotejo-directo-111.md
│   │       │   │       │   │   ├── cotejo-directo-112.json
│   │       │   │       │   │   ├── cotejo-directo-112.md
│   │       │   │       │   │   ├── cotejo-directo-113.json
│   │       │   │       │   │   ├── cotejo-directo-113.md
│   │       │   │       │   │   ├── cotejo-directo-114.json
│   │       │   │       │   │   ├── cotejo-directo-114.md
│   │       │   │       │   │   ├── cotejo-directo-115.json
│   │       │   │       │   │   ├── cotejo-directo-115.md
│   │       │   │       │   │   ├── cotejo-directo-116.json
│   │       │   │       │   │   ├── cotejo-directo-116.md
│   │       │   │       │   │   ├── cotejo-directo-117.json
│   │       │   │       │   │   ├── cotejo-directo-117.md
│   │       │   │       │   │   ├── cotejo-directo-118.json
│   │       │   │       │   │   ├── cotejo-directo-118.md
│   │       │   │       │   │   ├── cotejo-directo-119.json
│   │       │   │       │   │   ├── cotejo-directo-119.md
│   │       │   │       │   │   ├── cotejo-directo.md
│   │       │   │       │   │   ├── perf_event_open-parcial.md
│   │       │   │       │   │   ├── README.md
│   │       │   │       │   │   ├── resultados-01.json
│   │       │   │       │   │   ├── resultados-02.json
│   │       │   │       │   │   ├── resultados-03.json
│   │       │   │       │   │   ├── resultados-04.json
│   │       │   │       │   │   ├── resultados-05.json
│   │       │   │       │   │   ├── resultados-06.json
│   │       │   │       │   │   ├── resultados-07.json
│   │       │   │       │   │   ├── resultados-08.json
│   │       │   │       │   │   ├── resultados-09.json
│   │       │   │       │   │   ├── resultados-10.json
│   │       │   │       │   │   ├── resultados-11.json
│   │       │   │       │   │   ├── resultados-12.json
│   │       │   │       │   │   ├── resultados-13.json
│   │       │   │       │   │   ├── resultados-indice.json
│   │       │   │       │   │   └── resultados-previas.json
│   │       │   │       │   ├── bdflush.md
│   │       │   │       │   ├── bind.md
│   │       │   │       │   ├── bpf.md
│   │       │   │       │   ├── brk.md
│   │       │   │       │   ├── cachestat.md
│   │       │   │       │   ├── capget.md
│   │       │   │       │   ├── chdir.md
│   │       │   │       │   ├── chmod.md
│   │       │   │       │   ├── chown.md
│   │       │   │       │   ├── chroot.md
│   │       │   │       │   ├── clock_getres.md
│   │       │   │       │   ├── clock_nanosleep.md
│   │       │   │       │   ├── clone.md
│   │       │   │       │   ├── close.md
│   │       │   │       │   ├── close_range.md
│   │       │   │       │   ├── connect.md
│   │       │   │       │   ├── copy_file_range.md
│   │       │   │       │   ├── create_module.md
│   │       │   │       │   ├── delete_module.md
│   │       │   │       │   ├── dqblk.md
│   │       │   │       │   ├── dqinfo.md
│   │       │   │       │   ├── dup.md
│   │       │   │       │   ├── epoll_create.md
│   │       │   │       │   ├── epoll_ctl.md
│   │       │   │       │   ├── epoll_wait.md
│   │       │   │       │   ├── eventfd.md
│   │       │   │       │   ├── execve.md
│   │       │   │       │   ├── execveat.md
│   │       │   │       │   ├── exit.md
│   │       │   │       │   ├── exit_group.md
│   │       │   │       │   ├── F_DUPFD.md
│   │       │   │       │   ├── F_GET_RW_HINT.md
│   │       │   │       │   ├── F_GET_SEALS.md
│   │       │   │       │   ├── F_GETDELEG.md
│   │       │   │       │   ├── F_GETFD.md
│   │       │   │       │   ├── F_GETFL.md
│   │       │   │       │   ├── F_GETLEASE.md
│   │       │   │       │   ├── F_GETPIPE_SZ.md
│   │       │   │       │   ├── F_GETSIG.md
│   │       │   │       │   ├── F_NOTIFY.md
│   │       │   │       │   ├── fallocate.md
│   │       │   │       │   ├── fanotify_init.md
│   │       │   │       │   ├── fanotify_mark.md
│   │       │   │       │   ├── FAT_IOCTL_GET_VOLUME_ID.md
│   │       │   │       │   ├── FAT_IOCTL_SET_ATTRIBUTES.md
│   │       │   │       │   ├── fcntl.md
│   │       │   │       │   ├── fcntl_locking.md
│   │       │   │       │   ├── FICLONE.md
│   │       │   │       │   ├── FIDEDUPERANGE.md
│   │       │   │       │   ├── file_attr.md
│   │       │   │       │   ├── FIONREAD.md
│   │       │   │       │   ├── flock.md
│   │       │   │       │   ├── fork.md
│   │       │   │       │   ├── fs_disk_quota.md
│   │       │   │       │   ├── FS_IOC_SETFLAGS.md
│   │       │   │       │   ├── FS_IOC_SETFSLABEL.md
│   │       │   │       │   ├── fsconfig.md
│   │       │   │       │   ├── fsmount.md
│   │       │   │       │   ├── fsopen.md
│   │       │   │       │   ├── fspick.md
│   │       │   │       │   ├── fsync.md
│   │       │   │       │   ├── futex.md
│   │       │   │       │   ├── FUTEX_CMP_REQUEUE.md
│   │       │   │       │   ├── FUTEX_CMP_REQUEUE_PI.md
│   │       │   │       │   ├── FUTEX_FD.md
│   │       │   │       │   ├── FUTEX_LOCK_PI.md
│   │       │   │       │   ├── FUTEX_LOCK_PI2.md
│   │       │   │       │   ├── FUTEX_REQUEUE.md
│   │       │   │       │   ├── FUTEX_TRYLOCK_PI.md
│   │       │   │       │   ├── FUTEX_UNLOCK_PI.md
│   │       │   │       │   ├── FUTEX_WAIT.md
│   │       │   │       │   ├── FUTEX_WAIT_BITSET.md
│   │       │   │       │   ├── FUTEX_WAIT_REQUEUE_PI.md
│   │       │   │       │   ├── futex_waitv.md
│   │       │   │       │   ├── FUTEX_WAKE.md
│   │       │   │       │   ├── FUTEX_WAKE_OP.md
│   │       │   │       │   ├── futimesat.md
│   │       │   │       │   ├── get_kernel_syms.md
│   │       │   │       │   ├── get_mempolicy.md
│   │       │   │       │   ├── get_robust_list.md
│   │       │   │       │   ├── getcpu.md
│   │       │   │       │   ├── getcwd.md
│   │       │   │       │   ├── getdents.md
│   │       │   │       │   ├── getdomainname.md
│   │       │   │       │   ├── getgid.md
│   │       │   │       │   ├── getgroups.md
│   │       │   │       │   ├── gethostname.md
│   │       │   │       │   ├── getitimer.md
│   │       │   │       │   ├── getpeername.md
│   │       │   │       │   ├── getpid.md
│   │       │   │       │   ├── getpriority.md
│   │       │   │       │   ├── getrandom.md
│   │       │   │       │   ├── getresuid.md
│   │       │   │       │   ├── getrlimit.md
│   │       │   │       │   ├── getrusage.md
│   │       │   │       │   ├── getsid.md
│   │       │   │       │   ├── getsockname.md
│   │       │   │       │   ├── getsockopt.md
│   │       │   │       │   ├── gettid.md
│   │       │   │       │   ├── gettimeofday.md
│   │       │   │       │   ├── getuid.md
│   │       │   │       │   ├── getxattr.md
│   │       │   │       │   ├── idle.md
│   │       │   │       │   ├── in_pktinfo.md
│   │       │   │       │   ├── init_module.md
│   │       │   │       │   ├── inotify_add_watch.md
│   │       │   │       │   ├── inotify_init.md
│   │       │   │       │   ├── inotify_rm_watch.md
│   │       │   │       │   ├── io_cancel.md
│   │       │   │       │   ├── io_destroy.md
│   │       │   │       │   ├── io_getevents.md
│   │       │   │       │   ├── io_setup.md
│   │       │   │       │   ├── io_submit.md
│   │       │   │       │   ├── ioctl.md
│   │       │   │       │   ├── ioctl_eventpoll.md
│   │       │   │       │   ├── ioctl_fsmap.md
│   │       │   │       │   ├── ioctl_kd.md
│   │       │   │       │   ├── ioctl_vt.md
│   │       │   │       │   ├── ioperm.md
│   │       │   │       │   ├── iopl.md
│   │       │   │       │   ├── ioprio_set.md
│   │       │   │       │   ├── IP_ADD_MEMBERSHIP.md
│   │       │   │       │   ├── IP_ADD_SOURCE_MEMBERSHIP.md
│   │       │   │       │   ├── IP_BIND_ADDRESS_NO_PORT.md
│   │       │   │       │   ├── IP_BLOCK_SOURCE.md
│   │       │   │       │   ├── IP_DROP_MEMBERSHIP.md
│   │       │   │       │   ├── IP_DROP_SOURCE_MEMBERSHIP.md
│   │       │   │       │   ├── IP_FREEBIND.md
│   │       │   │       │   ├── IP_HDRINCL.md
│   │       │   │       │   ├── IP_LOCAL_PORT_RANGE.md
│   │       │   │       │   ├── ip_mreq_source.md
│   │       │   │       │   ├── ip_mreqn.md
│   │       │   │       │   ├── IP_MSFILTER.md
│   │       │   │       │   ├── IP_MTU.md
│   │       │   │       │   ├── IP_MTU_DISCOVER.md
│   │       │   │       │   ├── IP_MULTICAST_ALL.md
│   │       │   │       │   ├── IP_MULTICAST_IF.md
│   │       │   │       │   ├── IP_MULTICAST_LOOP.md
│   │       │   │       │   ├── IP_MULTICAST_TTL.md
│   │       │   │       │   ├── IP_NODEFRAG.md
│   │       │   │       │   ├── IP_OPTIONS.md
│   │       │   │       │   ├── IP_PASSSEC.md
│   │       │   │       │   ├── IP_PKTINFO.md
│   │       │   │       │   ├── IP_RECVERR.md
│   │       │   │       │   ├── IP_RECVOPTS.md
│   │       │   │       │   ├── IP_RECVORIGDSTADDR.md
│   │       │   │       │   ├── IP_RECVTOS.md
│   │       │   │       │   ├── IP_RECVTTL.md
│   │       │   │       │   ├── IP_RETOPTS.md
│   │       │   │       │   ├── IP_ROUTER_ALERT.md
│   │       │   │       │   ├── IP_TOS.md
│   │       │   │       │   ├── IP_TRANSPARENT.md
│   │       │   │       │   ├── IP_TTL.md
│   │       │   │       │   ├── IP_UNBLOCK_SOURCE.md
│   │       │   │       │   ├── ipc.md
│   │       │   │       │   ├── IPPROTO_IP.md
│   │       │   │       │   ├── IPPROTO_IPV6.md
│   │       │   │       │   ├── IPV6_ADD_MEMBERSHIP.md
│   │       │   │       │   ├── IPV6_ADDRFORM.md
│   │       │   │       │   ├── IPV6_MTU.md
│   │       │   │       │   ├── IPV6_MTU_DISCOVER.md
│   │       │   │       │   ├── IPV6_MULTICAST_HOPS.md
│   │       │   │       │   ├── IPV6_MULTICAST_IF.md
│   │       │   │       │   ├── IPV6_MULTICAST_LOOP.md
│   │       │   │       │   ├── IPV6_RECVERR.md
│   │       │   │       │   ├── IPV6_RECVPKTINFO.md
│   │       │   │       │   ├── IPV6_ROUTER_ALERT.md
│   │       │   │       │   ├── IPV6_RTHDR.md
│   │       │   │       │   ├── IPV6_UNICAST_HOPS.md
│   │       │   │       │   ├── IPV6_V6ONLY.md
│   │       │   │       │   ├── kcmp.md
│   │       │   │       │   ├── kexec_load.md
│   │       │   │       │   ├── keyctl.md
│   │       │   │       │   ├── KEYCTL_ASSUME_AUTHORITY.md
│   │       │   │       │   ├── KEYCTL_CHOWN.md
│   │       │   │       │   ├── KEYCTL_CLEAR.md
│   │       │   │       │   ├── KEYCTL_DESCRIBE.md
│   │       │   │       │   ├── KEYCTL_DH_COMPUTE.md
│   │       │   │       │   ├── KEYCTL_GET_KEYRING_ID.md
│   │       │   │       │   ├── KEYCTL_GET_PERSISTENT.md
│   │       │   │       │   ├── KEYCTL_GET_SECURITY.md
│   │       │   │       │   ├── KEYCTL_INSTANTIATE.md
│   │       │   │       │   ├── KEYCTL_INVALIDATE.md
│   │       │   │       │   ├── KEYCTL_JOIN_SESSION_KEYRING.md
│   │       │   │       │   ├── KEYCTL_LINK.md
│   │       │   │       │   ├── KEYCTL_READ.md
│   │       │   │       │   ├── KEYCTL_RESTRICT_KEYRING.md
│   │       │   │       │   ├── KEYCTL_REVOKE.md
│   │       │   │       │   ├── KEYCTL_SEARCH.md
│   │       │   │       │   ├── KEYCTL_SESSION_TO_PARENT.md
│   │       │   │       │   ├── KEYCTL_SET_REQKEY_KEYRING.md
│   │       │   │       │   ├── KEYCTL_SET_TIMEOUT.md
│   │       │   │       │   ├── KEYCTL_SETPERM.md
│   │       │   │       │   ├── KEYCTL_UNLINK.md
│   │       │   │       │   ├── KEYCTL_UPDATE.md
│   │       │   │       │   ├── kill.md
│   │       │   │       │   ├── landlock_add_rule.md
│   │       │   │       │   ├── landlock_create_ruleset.md
│   │       │   │       │   ├── landlock_restrict_self.md
│   │       │   │       │   ├── licencias/
│   │       │   │       │   │   ├── BSD-4-Clause-UC.txt
│   │       │   │       │   │   ├── GPL-1.0-or-later.txt
│   │       │   │       │   │   ├── GPL-2.0-only.txt
│   │       │   │       │   │   ├── GPL-2.0-or-later.txt
│   │       │   │       │   │   ├── Linux-man-pages-1-para.txt
│   │       │   │       │   │   ├── Linux-man-pages-copyleft-2-para.txt
│   │       │   │       │   │   ├── Linux-man-pages-copyleft-var.txt
│   │       │   │       │   │   ├── Linux-man-pages-copyleft.txt
│   │       │   │       │   │   └── MIT.txt
│   │       │   │       │   ├── link.md
│   │       │   │       │   ├── listen.md
│   │       │   │       │   ├── listmount.md
│   │       │   │       │   ├── listxattr.md
│   │       │   │       │   ├── lookup_dcookie.md
│   │       │   │       │   ├── lseek.md
│   │       │   │       │   ├── madvise.md
│   │       │   │       │   ├── mbind.md
│   │       │   │       │   ├── membarrier.md
│   │       │   │       │   ├── memfd_create.md
│   │       │   │       │   ├── memfd_secret.md
│   │       │   │       │   ├── metadatos.json
│   │       │   │       │   ├── metodo.md
│   │       │   │       │   ├── migrate_pages.md
│   │       │   │       │   ├── mincore.md
│   │       │   │       │   ├── mkdir.md
│   │       │   │       │   ├── mknod.md
│   │       │   │       │   ├── mlock.md
│   │       │   │       │   ├── mmap.md
│   │       │   │       │   ├── mmap2.md
│   │       │   │       │   ├── modify_ldt.md
│   │       │   │       │   ├── mount.md
│   │       │   │       │   ├── mount_attr.md
│   │       │   │       │   ├── mount_setattr.md
│   │       │   │       │   ├── move_mount.md
│   │       │   │       │   ├── move_pages.md
│   │       │   │       │   ├── mprotect.md
│   │       │   │       │   ├── mq_getsetattr.md
│   │       │   │       │   ├── mq_notify.md
│   │       │   │       │   ├── mq_open.md
│   │       │   │       │   ├── mq_receive.md
│   │       │   │       │   ├── mq_send.md
│   │       │   │       │   ├── mq_unlink.md
│   │       │   │       │   ├── mremap.md
│   │       │   │       │   ├── msgctl.md
│   │       │   │       │   ├── msgget.md
│   │       │   │       │   ├── msgop.md
│   │       │   │       │   ├── msync.md
│   │       │   │       │   ├── nanosleep.md
│   │       │   │       │   ├── nfsservctl.md
│   │       │   │       │   ├── nice.md
│   │       │   │       │   ├── NS_GET_NSTYPE.md
│   │       │   │       │   ├── NS_GET_OWNER_UID.md
│   │       │   │       │   ├── NS_GET_USERNS.md
│   │       │   │       │   ├── open.md
│   │       │   │       │   ├── open_by_handle_at.md
│   │       │   │       │   ├── open_how.md
│   │       │   │       │   ├── open_tree.md
│   │       │   │       │   ├── openat2.md
│   │       │   │       │   ├── original/
│   │       │   │       │   │   ├── _llseek.2
│   │       │   │       │   │   ├── accept.2
│   │       │   │       │   │   ├── access.2
│   │       │   │       │   │   ├── acct.2
│   │       │   │       │   │   ├── add_key.2
│   │       │   │       │   │   ├── adjtimex.2
│   │       │   │       │   │   ├── alarm.2
│   │       │   │       │   │   ├── arch_prctl.2
│   │       │   │       │   │   ├── bdflush.2
│   │       │   │       │   │   ├── bind.2
│   │       │   │       │   │   ├── bpf.2
│   │       │   │       │   │   ├── brk.2
│   │       │   │       │   │   ├── cachestat.2
│   │       │   │       │   │   ├── capget.2
│   │       │   │       │   │   ├── chdir.2
│   │       │   │       │   │   ├── chmod.2
│   │       │   │       │   │   ├── chown.2
│   │       │   │       │   │   ├── chroot.2
│   │       │   │       │   │   ├── clock_getres.2
│   │       │   │       │   │   ├── clock_nanosleep.2
│   │       │   │       │   │   ├── clone.2
│   │       │   │       │   │   ├── close.2
│   │       │   │       │   │   ├── close_range.2
│   │       │   │       │   │   ├── connect.2
│   │       │   │       │   │   ├── copy_file_range.2
│   │       │   │       │   │   ├── create_module.2
│   │       │   │       │   │   ├── delete_module.2
│   │       │   │       │   │   ├── dqblk.2type
│   │       │   │       │   │   ├── dqinfo.2type
│   │       │   │       │   │   ├── dup.2
│   │       │   │       │   │   ├── epoll_create.2
│   │       │   │       │   │   ├── epoll_ctl.2
│   │       │   │       │   │   ├── epoll_wait.2
│   │       │   │       │   │   ├── eventfd.2
│   │       │   │       │   │   ├── execve.2
│   │       │   │       │   │   ├── execveat.2
│   │       │   │       │   │   ├── exit.2
│   │       │   │       │   │   ├── exit_group.2
│   │       │   │       │   │   ├── F_DUPFD.2const
│   │       │   │       │   │   ├── F_GET_RW_HINT.2const
│   │       │   │       │   │   ├── F_GET_SEALS.2const
│   │       │   │       │   │   ├── F_GETDELEG.2const
│   │       │   │       │   │   ├── F_GETFD.2const
│   │       │   │       │   │   ├── F_GETFL.2const
│   │       │   │       │   │   ├── F_GETLEASE.2const
│   │       │   │       │   │   ├── F_GETPIPE_SZ.2const
│   │       │   │       │   │   ├── F_GETSIG.2const
│   │       │   │       │   │   ├── F_NOTIFY.2const
│   │       │   │       │   │   ├── fallocate.2
│   │       │   │       │   │   ├── fanotify_init.2
│   │       │   │       │   │   ├── fanotify_mark.2
│   │       │   │       │   │   ├── FAT_IOCTL_GET_VOLUME_ID.2const
│   │       │   │       │   │   ├── FAT_IOCTL_SET_ATTRIBUTES.2const
│   │       │   │       │   │   ├── fcntl.2
│   │       │   │       │   │   ├── fcntl_locking.2
│   │       │   │       │   │   ├── FICLONE.2const
│   │       │   │       │   │   ├── FIDEDUPERANGE.2const
│   │       │   │       │   │   ├── file_attr.2type
│   │       │   │       │   │   ├── FIONREAD.2const
│   │       │   │       │   │   ├── flock.2
│   │       │   │       │   │   ├── fork.2
│   │       │   │       │   │   ├── fs_disk_quota.2type
│   │       │   │       │   │   ├── FS_IOC_SETFLAGS.2const
│   │       │   │       │   │   ├── FS_IOC_SETFSLABEL.2const
│   │       │   │       │   │   ├── fsconfig.2
│   │       │   │       │   │   ├── fsmount.2
│   │       │   │       │   │   ├── fsopen.2
│   │       │   │       │   │   ├── fspick.2
│   │       │   │       │   │   ├── fsync.2
│   │       │   │       │   │   ├── futex.2
│   │       │   │       │   │   ├── FUTEX_CMP_REQUEUE.2const
│   │       │   │       │   │   ├── FUTEX_CMP_REQUEUE_PI.2const
│   │       │   │       │   │   ├── FUTEX_FD.2const
│   │       │   │       │   │   ├── FUTEX_LOCK_PI.2const
│   │       │   │       │   │   ├── FUTEX_LOCK_PI2.2const
│   │       │   │       │   │   ├── FUTEX_REQUEUE.2const
│   │       │   │       │   │   ├── FUTEX_TRYLOCK_PI.2const
│   │       │   │       │   │   ├── FUTEX_UNLOCK_PI.2const
│   │       │   │       │   │   ├── FUTEX_WAIT.2const
│   │       │   │       │   │   ├── FUTEX_WAIT_BITSET.2const
│   │       │   │       │   │   ├── FUTEX_WAIT_REQUEUE_PI.2const
│   │       │   │       │   │   ├── futex_waitv.2
│   │       │   │       │   │   ├── FUTEX_WAKE.2const
│   │       │   │       │   │   ├── FUTEX_WAKE_OP.2const
│   │       │   │       │   │   ├── futimesat.2
│   │       │   │       │   │   ├── get_kernel_syms.2
│   │       │   │       │   │   ├── get_mempolicy.2
│   │       │   │       │   │   ├── get_robust_list.2
│   │       │   │       │   │   ├── getcpu.2
│   │       │   │       │   │   ├── getcwd.3
│   │       │   │       │   │   ├── getdents.2
│   │       │   │       │   │   ├── getdomainname.2
│   │       │   │       │   │   ├── getgid.2
│   │       │   │       │   │   ├── getgroups.2
│   │       │   │       │   │   ├── gethostname.2
│   │       │   │       │   │   ├── getitimer.2
│   │       │   │       │   │   ├── getpeername.2
│   │       │   │       │   │   ├── getpid.2
│   │       │   │       │   │   ├── getpriority.2
│   │       │   │       │   │   ├── getrandom.2
│   │       │   │       │   │   ├── getresuid.2
│   │       │   │       │   │   ├── getrlimit.2
│   │       │   │       │   │   ├── getrusage.2
│   │       │   │       │   │   ├── getsid.2
│   │       │   │       │   │   ├── getsockname.2
│   │       │   │       │   │   ├── getsockopt.2
│   │       │   │       │   │   ├── gettid.2
│   │       │   │       │   │   ├── gettimeofday.2
│   │       │   │       │   │   ├── getuid.2
│   │       │   │       │   │   ├── getxattr.2
│   │       │   │       │   │   ├── idle.2
│   │       │   │       │   │   ├── in_pktinfo.2type
│   │       │   │       │   │   ├── init_module.2
│   │       │   │       │   │   ├── inotify_add_watch.2
│   │       │   │       │   │   ├── inotify_init.2
│   │       │   │       │   │   ├── inotify_rm_watch.2
│   │       │   │       │   │   ├── io_cancel.2
│   │       │   │       │   │   ├── io_destroy.2
│   │       │   │       │   │   ├── io_getevents.2
│   │       │   │       │   │   ├── io_setup.2
│   │       │   │       │   │   ├── io_submit.2
│   │       │   │       │   │   ├── ioctl.2
│   │       │   │       │   │   ├── ioctl_eventpoll.2
│   │       │   │       │   │   ├── ioctl_fsmap.2
│   │       │   │       │   │   ├── ioctl_kd.2
│   │       │   │       │   │   ├── ioctl_vt.2
│   │       │   │       │   │   ├── ioperm.2
│   │       │   │       │   │   ├── iopl.2
│   │       │   │       │   │   ├── ioprio_set.2
│   │       │   │       │   │   ├── IP_ADD_MEMBERSHIP.2const
│   │       │   │       │   │   ├── IP_ADD_SOURCE_MEMBERSHIP.2const
│   │       │   │       │   │   ├── IP_BIND_ADDRESS_NO_PORT.2const
│   │       │   │       │   │   ├── IP_BLOCK_SOURCE.2const
│   │       │   │       │   │   ├── IP_DROP_MEMBERSHIP.2const
│   │       │   │       │   │   ├── IP_DROP_SOURCE_MEMBERSHIP.2const
│   │       │   │       │   │   ├── IP_FREEBIND.2const
│   │       │   │       │   │   ├── IP_HDRINCL.2const
│   │       │   │       │   │   ├── IP_LOCAL_PORT_RANGE.2const
│   │       │   │       │   │   ├── ip_mreq_source.2type
│   │       │   │       │   │   ├── ip_mreqn.2type
│   │       │   │       │   │   ├── IP_MSFILTER.2const
│   │       │   │       │   │   ├── IP_MTU.2const
│   │       │   │       │   │   ├── IP_MTU_DISCOVER.2const
│   │       │   │       │   │   ├── IP_MULTICAST_ALL.2const
│   │       │   │       │   │   ├── IP_MULTICAST_IF.2const
│   │       │   │       │   │   ├── IP_MULTICAST_LOOP.2const
│   │       │   │       │   │   ├── IP_MULTICAST_TTL.2const
│   │       │   │       │   │   ├── IP_NODEFRAG.2const
│   │       │   │       │   │   ├── IP_OPTIONS.2const
│   │       │   │       │   │   ├── IP_PASSSEC.2const
│   │       │   │       │   │   ├── IP_PKTINFO.2const
│   │       │   │       │   │   ├── IP_RECVERR.2const
│   │       │   │       │   │   ├── IP_RECVOPTS.2const
│   │       │   │       │   │   ├── IP_RECVORIGDSTADDR.2const
│   │       │   │       │   │   ├── IP_RECVTOS.2const
│   │       │   │       │   │   ├── IP_RECVTTL.2const
│   │       │   │       │   │   ├── IP_RETOPTS.2const
│   │       │   │       │   │   ├── IP_ROUTER_ALERT.2const
│   │       │   │       │   │   ├── IP_TOS.2const
│   │       │   │       │   │   ├── IP_TRANSPARENT.2const
│   │       │   │       │   │   ├── IP_TTL.2const
│   │       │   │       │   │   ├── IP_UNBLOCK_SOURCE.2const
│   │       │   │       │   │   ├── ipc.2
│   │       │   │       │   │   ├── IPPROTO_IP.2const
│   │       │   │       │   │   ├── IPPROTO_IPV6.2const
│   │       │   │       │   │   ├── IPV6_ADD_MEMBERSHIP.2const
│   │       │   │       │   │   ├── IPV6_ADDRFORM.2const
│   │       │   │       │   │   ├── IPV6_MTU.2const
│   │       │   │       │   │   ├── IPV6_MTU_DISCOVER.2const
│   │       │   │       │   │   ├── IPV6_MULTICAST_HOPS.2const
│   │       │   │       │   │   ├── IPV6_MULTICAST_IF.2const
│   │       │   │       │   │   ├── IPV6_MULTICAST_LOOP.2const
│   │       │   │       │   │   ├── IPV6_RECVERR.2const
│   │       │   │       │   │   ├── IPV6_RECVPKTINFO.2const
│   │       │   │       │   │   ├── IPV6_ROUTER_ALERT.2const
│   │       │   │       │   │   ├── IPV6_RTHDR.2const
│   │       │   │       │   │   ├── IPV6_UNICAST_HOPS.2const
│   │       │   │       │   │   ├── IPV6_V6ONLY.2const
│   │       │   │       │   │   ├── kcmp.2
│   │       │   │       │   │   ├── kexec_load.2
│   │       │   │       │   │   ├── keyctl.2
│   │       │   │       │   │   ├── KEYCTL_ASSUME_AUTHORITY.2const
│   │       │   │       │   │   ├── KEYCTL_CHOWN.2const
│   │       │   │       │   │   ├── KEYCTL_CLEAR.2const
│   │       │   │       │   │   ├── KEYCTL_DESCRIBE.2const
│   │       │   │       │   │   ├── KEYCTL_DH_COMPUTE.2const
│   │       │   │       │   │   ├── KEYCTL_GET_KEYRING_ID.2const
│   │       │   │       │   │   ├── KEYCTL_GET_PERSISTENT.2const
│   │       │   │       │   │   ├── KEYCTL_GET_SECURITY.2const
│   │       │   │       │   │   ├── KEYCTL_INSTANTIATE.2const
│   │       │   │       │   │   ├── KEYCTL_INVALIDATE.2const
│   │       │   │       │   │   ├── KEYCTL_JOIN_SESSION_KEYRING.2const
│   │       │   │       │   │   ├── KEYCTL_LINK.2const
│   │       │   │       │   │   ├── KEYCTL_READ.2const
│   │       │   │       │   │   ├── KEYCTL_RESTRICT_KEYRING.2const
│   │       │   │       │   │   ├── KEYCTL_REVOKE.2const
│   │       │   │       │   │   ├── KEYCTL_SEARCH.2const
│   │       │   │       │   │   ├── KEYCTL_SESSION_TO_PARENT.2const
│   │       │   │       │   │   ├── KEYCTL_SET_REQKEY_KEYRING.2const
│   │       │   │       │   │   ├── KEYCTL_SET_TIMEOUT.2const
│   │       │   │       │   │   ├── KEYCTL_SETPERM.2const
│   │       │   │       │   │   ├── KEYCTL_UNLINK.2const
│   │       │   │       │   │   ├── KEYCTL_UPDATE.2const
│   │       │   │       │   │   ├── kill.2
│   │       │   │       │   │   ├── landlock_add_rule.2
│   │       │   │       │   │   ├── landlock_create_ruleset.2
│   │       │   │       │   │   ├── landlock_restrict_self.2
│   │       │   │       │   │   ├── link.2
│   │       │   │       │   │   ├── listen.2
│   │       │   │       │   │   ├── listmount.2
│   │       │   │       │   │   ├── listxattr.2
│   │       │   │       │   │   ├── lookup_dcookie.2
│   │       │   │       │   │   ├── lseek.2
│   │       │   │       │   │   ├── madvise.2
│   │       │   │       │   │   ├── mbind.2
│   │       │   │       │   │   ├── membarrier.2
│   │       │   │       │   │   ├── memfd_create.2
│   │       │   │       │   │   ├── memfd_secret.2
│   │       │   │       │   │   ├── migrate_pages.2
│   │       │   │       │   │   ├── mincore.2
│   │       │   │       │   │   ├── mkdir.2
│   │       │   │       │   │   ├── mknod.2
│   │       │   │       │   │   ├── mlock.2
│   │       │   │       │   │   ├── mmap.2
│   │       │   │       │   │   ├── mmap2.2
│   │       │   │       │   │   ├── modify_ldt.2
│   │       │   │       │   │   ├── mount.2
│   │       │   │       │   │   ├── mount_attr.2type
│   │       │   │       │   │   ├── mount_setattr.2
│   │       │   │       │   │   ├── move_mount.2
│   │       │   │       │   │   ├── move_pages.2
│   │       │   │       │   │   ├── mprotect.2
│   │       │   │       │   │   ├── mq_getsetattr.2
│   │       │   │       │   │   ├── mq_notify.3
│   │       │   │       │   │   ├── mq_open.3
│   │       │   │       │   │   ├── mq_receive.3
│   │       │   │       │   │   ├── mq_send.3
│   │       │   │       │   │   ├── mq_unlink.3
│   │       │   │       │   │   ├── mremap.2
│   │       │   │       │   │   ├── msgctl.2
│   │       │   │       │   │   ├── msgget.2
│   │       │   │       │   │   ├── msgop.2
│   │       │   │       │   │   ├── msync.2
│   │       │   │       │   │   ├── nanosleep.2
│   │       │   │       │   │   ├── nfsservctl.2
│   │       │   │       │   │   ├── nice.2
│   │       │   │       │   │   ├── NS_GET_NSTYPE.2const
│   │       │   │       │   │   ├── NS_GET_OWNER_UID.2const
│   │       │   │       │   │   ├── NS_GET_USERNS.2const
│   │       │   │       │   │   ├── open.2
│   │       │   │       │   │   ├── open_by_handle_at.2
│   │       │   │       │   │   ├── open_how.2type
│   │       │   │       │   │   ├── open_tree.2
│   │       │   │       │   │   ├── openat2.2
│   │       │   │       │   │   ├── PAGEMAP_SCAN.2const
│   │       │   │       │   │   ├── pause.2
│   │       │   │       │   │   ├── perf_event_open.2
│   │       │   │       │   │   ├── personality.2
│   │       │   │       │   │   ├── pidfd_getfd.2
│   │       │   │       │   │   ├── pidfd_open.2
│   │       │   │       │   │   ├── pidfd_send_signal.2
│   │       │   │       │   │   ├── pipe.2
│   │       │   │       │   │   ├── pivot_root.2
│   │       │   │       │   │   ├── pkey_alloc.2
│   │       │   │       │   │   ├── poll.2
│   │       │   │       │   │   ├── posix_fadvise.2
│   │       │   │       │   │   ├── PR_CAP_AMBIENT.2const
│   │       │   │       │   │   ├── PR_CAP_AMBIENT_CLEAR_ALL.2const
│   │       │   │       │   │   ├── PR_CAP_AMBIENT_IS_SET.2const
│   │       │   │       │   │   ├── PR_CAP_AMBIENT_LOWER.2const
│   │       │   │       │   │   ├── PR_CAP_AMBIENT_RAISE.2const
│   │       │   │       │   │   ├── PR_CAPBSET_DROP.2const
│   │       │   │       │   │   ├── PR_CAPBSET_READ.2const
│   │       │   │       │   │   ├── PR_FUTEX_HASH.2const
│   │       │   │       │   │   ├── PR_FUTEX_HASH_GET_SLOTS.2const
│   │       │   │       │   │   ├── PR_FUTEX_HASH_SET_SLOTS.2const
│   │       │   │       │   │   ├── PR_GET_AUXV.2const
│   │       │   │       │   │   ├── PR_GET_CHILD_SUBREAPER.2const
│   │       │   │       │   │   ├── PR_GET_DUMPABLE.2const
│   │       │   │       │   │   ├── PR_GET_ENDIAN.2const
│   │       │   │       │   │   ├── PR_GET_FP_MODE.2const
│   │       │   │       │   │   ├── PR_GET_FPEMU.2const
│   │       │   │       │   │   ├── PR_GET_FPEXC.2const
│   │       │   │       │   │   ├── PR_GET_IO_FLUSHER.2const
│   │       │   │       │   │   ├── PR_GET_KEEPCAPS.2const
│   │       │   │       │   │   ├── PR_GET_MDWE.2const
│   │       │   │       │   │   ├── PR_GET_NO_NEW_PRIVS.2const
│   │       │   │       │   │   ├── PR_GET_PDEATHSIG.2const
│   │       │   │       │   │   ├── PR_GET_SECCOMP.2const
│   │       │   │       │   │   ├── PR_GET_SECUREBITS.2const
│   │       │   │       │   │   ├── PR_GET_SPECULATION_CTRL.2const
│   │       │   │       │   │   ├── PR_GET_TAGGED_ADDR_CTRL.2const
│   │       │   │       │   │   ├── PR_GET_THP_DISABLE.2const
│   │       │   │       │   │   ├── PR_GET_TID_ADDRESS.2const
│   │       │   │       │   │   ├── PR_GET_TIMERSLACK.2const
│   │       │   │       │   │   ├── PR_GET_TIMING.2const
│   │       │   │       │   │   ├── PR_GET_TSC.2const
│   │       │   │       │   │   ├── PR_GET_UNALIGN.2const
│   │       │   │       │   │   ├── PR_MCE_KILL.2const
│   │       │   │       │   │   ├── PR_MCE_KILL_CLEAR.2const
│   │       │   │       │   │   ├── PR_MCE_KILL_GET.2const
│   │       │   │       │   │   ├── PR_MCE_KILL_SET.2const
│   │       │   │       │   │   ├── PR_MPX_ENABLE_MANAGEMENT.2const
│   │       │   │       │   │   ├── PR_PAC_RESET_KEYS.2const
│   │       │   │       │   │   ├── PR_RISCV_SET_ICACHE_FLUSH_CTX.2const
│   │       │   │       │   │   ├── PR_SET_CHILD_SUBREAPER.2const
│   │       │   │       │   │   ├── PR_SET_DUMPABLE.2const
│   │       │   │       │   │   ├── PR_SET_ENDIAN.2const
│   │       │   │       │   │   ├── PR_SET_FP_MODE.2const
│   │       │   │       │   │   ├── PR_SET_FPEMU.2const
│   │       │   │       │   │   ├── PR_SET_FPEXC.2const
│   │       │   │       │   │   ├── PR_SET_IO_FLUSHER.2const
│   │       │   │       │   │   ├── PR_SET_KEEPCAPS.2const
│   │       │   │       │   │   ├── PR_SET_MDWE.2const
│   │       │   │       │   │   ├── PR_SET_MM.2const
│   │       │   │       │   │   ├── PR_SET_MM_ARG_START.2const
│   │       │   │       │   │   ├── PR_SET_MM_AUXV.2const
│   │       │   │       │   │   ├── PR_SET_MM_BRK.2const
│   │       │   │       │   │   ├── PR_SET_MM_EXE_FILE.2const
│   │       │   │       │   │   ├── PR_SET_MM_MAP.2const
│   │       │   │       │   │   ├── PR_SET_MM_START_BRK.2const
│   │       │   │       │   │   ├── PR_SET_MM_START_CODE.2const
│   │       │   │       │   │   ├── PR_SET_MM_START_DATA.2const
│   │       │   │       │   │   ├── PR_SET_MM_START_STACK.2const
│   │       │   │       │   │   ├── PR_SET_NAME.2const
│   │       │   │       │   │   ├── PR_SET_NO_NEW_PRIVS.2const
│   │       │   │       │   │   ├── PR_SET_PDEATHSIG.2const
│   │       │   │       │   │   ├── PR_SET_PTRACER.2const
│   │       │   │       │   │   ├── PR_SET_SECCOMP.2const
│   │       │   │       │   │   ├── PR_SET_SECUREBITS.2const
│   │       │   │       │   │   ├── PR_SET_SPECULATION_CTRL.2const
│   │       │   │       │   │   ├── PR_SET_SYSCALL_USER_DISPATCH.2const
│   │       │   │       │   │   ├── PR_SET_TAGGED_ADDR_CTRL.2const
│   │       │   │       │   │   ├── PR_SET_THP_DISABLE.2const
│   │       │   │       │   │   ├── PR_SET_TIMERSLACK.2const
│   │       │   │       │   │   ├── PR_SET_TIMING.2const
│   │       │   │       │   │   ├── PR_SET_TSC.2const
│   │       │   │       │   │   ├── PR_SET_UNALIGN.2const
│   │       │   │       │   │   ├── PR_SET_VMA.2const
│   │       │   │       │   │   ├── PR_SVE_GET_VL.2const
│   │       │   │       │   │   ├── PR_SVE_SET_VL.2const
│   │       │   │       │   │   ├── PR_TASK_PERF_EVENTS_DISABLE.2const
│   │       │   │       │   │   ├── prctl.2
│   │       │   │       │   │   ├── pread.2
│   │       │   │       │   │   ├── process_madvise.2
│   │       │   │       │   │   ├── process_vm_readv.2
│   │       │   │       │   │   ├── ptrace.2
│   │       │   │       │   │   ├── Q_GETFMT.2const
│   │       │   │       │   │   ├── Q_GETINFO.2const
│   │       │   │       │   │   ├── Q_GETNEXTQUOTA.2const
│   │       │   │       │   │   ├── Q_GETQUOTA.2const
│   │       │   │       │   │   ├── Q_GETSTATS.2const
│   │       │   │       │   │   ├── Q_QUOTAOFF.2const
│   │       │   │       │   │   ├── Q_QUOTAON.2const
│   │       │   │       │   │   ├── Q_SETINFO.2const
│   │       │   │       │   │   ├── Q_SETQUOTA.2const
│   │       │   │       │   │   ├── Q_SYNC.2const
│   │       │   │       │   │   ├── Q_XGETNEXTQUOTA.2const
│   │       │   │       │   │   ├── Q_XGETQSTAT.2const
│   │       │   │       │   │   ├── Q_XGETQSTATV.2const
│   │       │   │       │   │   ├── Q_XGETQUOTA.2const
│   │       │   │       │   │   ├── Q_XQUOTAOFF.2const
│   │       │   │       │   │   ├── Q_XQUOTAON.2const
│   │       │   │       │   │   ├── Q_XQUOTARM.2const
│   │       │   │       │   │   ├── Q_XQUOTASYNC.2const
│   │       │   │       │   │   ├── Q_XSETQLIM.2const
│   │       │   │       │   │   ├── query_module.2
│   │       │   │       │   │   ├── quotactl.2
│   │       │   │       │   │   ├── read.2
│   │       │   │       │   │   ├── readahead.2
│   │       │   │       │   │   ├── readdir.2
│   │       │   │       │   │   ├── readlink.2
│   │       │   │       │   │   ├── readv.2
│   │       │   │       │   │   ├── reboot.2
│   │       │   │       │   │   ├── recv.2
│   │       │   │       │   │   ├── recvmmsg.2
│   │       │   │       │   │   ├── remap_file_pages.2
│   │       │   │       │   │   ├── removexattr.2
│   │       │   │       │   │   ├── rename.2
│   │       │   │       │   │   ├── request_key.2
│   │       │   │       │   │   ├── restart_syscall.2
│   │       │   │       │   │   ├── rmdir.2
│   │       │   │       │   │   ├── rt_sigqueueinfo.2
│   │       │   │       │   │   ├── sched_get_priority_max.2
│   │       │   │       │   │   ├── sched_rr_get_interval.2
│   │       │   │       │   │   ├── sched_setaffinity.2
│   │       │   │       │   │   ├── sched_setattr.2
│   │       │   │       │   │   ├── sched_setparam.2
│   │       │   │       │   │   ├── sched_setscheduler.2
│   │       │   │       │   │   ├── sched_yield.2
│   │       │   │       │   │   ├── seccomp.2
│   │       │   │       │   │   ├── select.2
│   │       │   │       │   │   ├── semctl.2
│   │       │   │       │   │   ├── semget.2
│   │       │   │       │   │   ├── semop.2
│   │       │   │       │   │   ├── send.2
│   │       │   │       │   │   ├── sendfile.2
│   │       │   │       │   │   ├── sendmmsg.2
│   │       │   │       │   │   ├── set_mempolicy.2
│   │       │   │       │   │   ├── set_thread_area.2
│   │       │   │       │   │   ├── set_tid_address.2
│   │       │   │       │   │   ├── setfsgid.2
│   │       │   │       │   │   ├── setfsuid.2
│   │       │   │       │   │   ├── setgid.2
│   │       │   │       │   │   ├── setns.2
│   │       │   │       │   │   ├── setpgid.2
│   │       │   │       │   │   ├── setresuid.2
│   │       │   │       │   │   ├── setreuid.2
│   │       │   │       │   │   ├── setsid.2
│   │       │   │       │   │   ├── setuid.2
│   │       │   │       │   │   ├── setxattr.2
│   │       │   │       │   │   ├── sgetmask.2
│   │       │   │       │   │   ├── shmctl.2
│   │       │   │       │   │   ├── shmget.2
│   │       │   │       │   │   ├── shmop.2
│   │       │   │       │   │   ├── shutdown.2
│   │       │   │       │   │   ├── sigaction.2
│   │       │   │       │   │   ├── sigaltstack.2
│   │       │   │       │   │   ├── signal.2
│   │       │   │       │   │   ├── signalfd.2
│   │       │   │       │   │   ├── sigpending.2
│   │       │   │       │   │   ├── sigprocmask.2
│   │       │   │       │   │   ├── sigreturn.2
│   │       │   │       │   │   ├── sigsuspend.2
│   │       │   │       │   │   ├── sigwaitinfo.2
│   │       │   │       │   │   ├── SO_PEERSEC.2const
│   │       │   │       │   │   ├── socket.2
│   │       │   │       │   │   ├── socketcall.2
│   │       │   │       │   │   ├── socketpair.2
│   │       │   │       │   │   ├── splice.2
│   │       │   │       │   │   ├── stat.2
│   │       │   │       │   │   ├── statfs.2
│   │       │   │       │   │   ├── statmount.2
│   │       │   │       │   │   ├── statx.2
│   │       │   │       │   │   ├── stime.2
│   │       │   │       │   │   ├── swapon.2
│   │       │   │       │   │   ├── symlink.2
│   │       │   │       │   │   ├── sync.2
│   │       │   │       │   │   ├── sync_file_range.2
│   │       │   │       │   │   ├── sysctl.2
│   │       │   │       │   │   ├── sysfs.2
│   │       │   │       │   │   ├── sysinfo.2
│   │       │   │       │   │   ├── syslog.2
│   │       │   │       │   │   ├── TCSBRK.2const
│   │       │   │       │   │   ├── TCSETS.2const
│   │       │   │       │   │   ├── TCXONC.2const
│   │       │   │       │   │   ├── tee.2
│   │       │   │       │   │   ├── time.2
│   │       │   │       │   │   ├── timer_create.2
│   │       │   │       │   │   ├── timer_delete.2
│   │       │   │       │   │   ├── timer_getoverrun.2
│   │       │   │       │   │   ├── timer_settime.2
│   │       │   │       │   │   ├── timerfd_create.2
│   │       │   │       │   │   ├── times.2
│   │       │   │       │   │   ├── TIOCCONS.2const
│   │       │   │       │   │   ├── TIOCEXCL.2const
│   │       │   │       │   │   ├── TIOCLINUX.2const
│   │       │   │       │   │   ├── TIOCMSET.2const
│   │       │   │       │   │   ├── TIOCPKT.2const
│   │       │   │       │   │   ├── TIOCSCTTY.2const
│   │       │   │       │   │   ├── TIOCSETD.2const
│   │       │   │       │   │   ├── TIOCSLCKTRMIOS.2const
│   │       │   │       │   │   ├── TIOCSPGRP.2const
│   │       │   │       │   │   ├── TIOCSSOFTCAR.2const
│   │       │   │       │   │   ├── TIOCSTI.2const
│   │       │   │       │   │   ├── TIOCSWINSZ.2const
│   │       │   │       │   │   ├── TIOCTTYGSTRUCT.2const
│   │       │   │       │   │   ├── tkill.2
│   │       │   │       │   │   ├── truncate.2
│   │       │   │       │   │   ├── UFFDIO_API.2const
│   │       │   │       │   │   ├── UFFDIO_CONTINUE.2const
│   │       │   │       │   │   ├── UFFDIO_COPY.2const
│   │       │   │       │   │   ├── UFFDIO_MOVE.2const
│   │       │   │       │   │   ├── UFFDIO_POISON.2const
│   │       │   │       │   │   ├── UFFDIO_REGISTER.2const
│   │       │   │       │   │   ├── UFFDIO_RWPROTECT.2const
│   │       │   │       │   │   ├── UFFDIO_SET_MODE.2const
│   │       │   │       │   │   ├── UFFDIO_UNREGISTER.2const
│   │       │   │       │   │   ├── UFFDIO_WAKE.2const
│   │       │   │       │   │   ├── UFFDIO_WRITEPROTECT.2const
│   │       │   │       │   │   ├── UFFDIO_ZEROPAGE.2const
│   │       │   │       │   │   ├── umask.2
│   │       │   │       │   │   ├── umount.2
│   │       │   │       │   │   ├── uname.2
│   │       │   │       │   │   ├── unimplemented.2
│   │       │   │       │   │   ├── unlink.2
│   │       │   │       │   │   ├── unshare.2
│   │       │   │       │   │   ├── uretprobe.2
│   │       │   │       │   │   ├── uselib.2
│   │       │   │       │   │   ├── userfaultfd.2
│   │       │   │       │   │   ├── ustat.2
│   │       │   │       │   │   ├── utime.2
│   │       │   │       │   │   ├── utimensat.2
│   │       │   │       │   │   ├── VFAT_IOCTL_READDIR_BOTH.2const
│   │       │   │       │   │   ├── vfork.2
│   │       │   │       │   │   ├── vhangup.2
│   │       │   │       │   │   ├── vm86.2
│   │       │   │       │   │   ├── vmsplice.2
│   │       │   │       │   │   ├── wait.2
│   │       │   │       │   │   ├── wait4.2
│   │       │   │       │   │   ├── waitid.2
│   │       │   │       │   │   ├── waitpid.2
│   │       │   │       │   │   └── write.2
│   │       │   │       │   ├── PAGEMAP_SCAN.md
│   │       │   │       │   ├── pause.md
│   │       │   │       │   ├── perf_event_open.md
│   │       │   │       │   ├── personality.md
│   │       │   │       │   ├── pidfd_getfd.md
│   │       │   │       │   ├── pidfd_open.md
│   │       │   │       │   ├── pidfd_send_signal.md
│   │       │   │       │   ├── pipe.md
│   │       │   │       │   ├── pivot_root.md
│   │       │   │       │   ├── pkey_alloc.md
│   │       │   │       │   ├── poll.md
│   │       │   │       │   ├── posix_fadvise.md
│   │       │   │       │   ├── PR_CAP_AMBIENT.md
│   │       │   │       │   ├── PR_CAP_AMBIENT_CLEAR_ALL.md
│   │       │   │       │   ├── PR_CAP_AMBIENT_IS_SET.md
│   │       │   │       │   ├── PR_CAP_AMBIENT_LOWER.md
│   │       │   │       │   ├── PR_CAP_AMBIENT_RAISE.md
│   │       │   │       │   ├── PR_CAPBSET_DROP.md
│   │       │   │       │   ├── PR_CAPBSET_READ.md
│   │       │   │       │   ├── PR_FUTEX_HASH.md
│   │       │   │       │   ├── PR_FUTEX_HASH_GET_SLOTS.md
│   │       │   │       │   ├── PR_FUTEX_HASH_SET_SLOTS.md
│   │       │   │       │   ├── PR_GET_AUXV.md
│   │       │   │       │   ├── PR_GET_CHILD_SUBREAPER.md
│   │       │   │       │   ├── PR_GET_DUMPABLE.md
│   │       │   │       │   ├── PR_GET_ENDIAN.md
│   │       │   │       │   ├── PR_GET_FP_MODE.md
│   │       │   │       │   ├── PR_GET_FPEMU.md
│   │       │   │       │   ├── PR_GET_FPEXC.md
│   │       │   │       │   ├── PR_GET_IO_FLUSHER.md
│   │       │   │       │   ├── PR_GET_KEEPCAPS.md
│   │       │   │       │   ├── PR_GET_MDWE.md
│   │       │   │       │   ├── PR_GET_NO_NEW_PRIVS.md
│   │       │   │       │   ├── PR_GET_PDEATHSIG.md
│   │       │   │       │   ├── PR_GET_SECCOMP.md
│   │       │   │       │   ├── PR_GET_SECUREBITS.md
│   │       │   │       │   ├── PR_GET_SPECULATION_CTRL.md
│   │       │   │       │   ├── PR_GET_TAGGED_ADDR_CTRL.md
│   │       │   │       │   ├── PR_GET_THP_DISABLE.md
│   │       │   │       │   ├── PR_GET_TID_ADDRESS.md
│   │       │   │       │   ├── PR_GET_TIMERSLACK.md
│   │       │   │       │   ├── PR_GET_TIMING.md
│   │       │   │       │   ├── PR_GET_TSC.md
│   │       │   │       │   ├── PR_GET_UNALIGN.md
│   │       │   │       │   ├── PR_MCE_KILL.md
│   │       │   │       │   ├── PR_MCE_KILL_CLEAR.md
│   │       │   │       │   ├── PR_MCE_KILL_GET.md
│   │       │   │       │   ├── PR_MCE_KILL_SET.md
│   │       │   │       │   ├── PR_MPX_ENABLE_MANAGEMENT.md
│   │       │   │       │   ├── PR_PAC_RESET_KEYS.md
│   │       │   │       │   ├── PR_RISCV_SET_ICACHE_FLUSH_CTX.md
│   │       │   │       │   ├── PR_SET_CHILD_SUBREAPER.md
│   │       │   │       │   ├── PR_SET_DUMPABLE.md
│   │       │   │       │   ├── PR_SET_ENDIAN.md
│   │       │   │       │   ├── PR_SET_FP_MODE.md
│   │       │   │       │   ├── PR_SET_FPEMU.md
│   │       │   │       │   ├── PR_SET_FPEXC.md
│   │       │   │       │   ├── PR_SET_IO_FLUSHER.md
│   │       │   │       │   ├── PR_SET_KEEPCAPS.md
│   │       │   │       │   ├── PR_SET_MDWE.md
│   │       │   │       │   ├── PR_SET_MM.md
│   │       │   │       │   ├── PR_SET_MM_ARG_START.md
│   │       │   │       │   ├── PR_SET_MM_AUXV.md
│   │       │   │       │   ├── PR_SET_MM_BRK.md
│   │       │   │       │   ├── PR_SET_MM_EXE_FILE.md
│   │       │   │       │   ├── PR_SET_MM_MAP.md
│   │       │   │       │   ├── PR_SET_MM_START_BRK.md
│   │       │   │       │   ├── PR_SET_MM_START_CODE.md
│   │       │   │       │   ├── PR_SET_MM_START_DATA.md
│   │       │   │       │   ├── PR_SET_MM_START_STACK.md
│   │       │   │       │   ├── PR_SET_NAME.md
│   │       │   │       │   ├── PR_SET_NO_NEW_PRIVS.md
│   │       │   │       │   ├── PR_SET_PDEATHSIG.md
│   │       │   │       │   ├── PR_SET_PTRACER.md
│   │       │   │       │   ├── PR_SET_SECCOMP.md
│   │       │   │       │   ├── PR_SET_SECUREBITS.md
│   │       │   │       │   ├── PR_SET_SPECULATION_CTRL.md
│   │       │   │       │   ├── PR_SET_SYSCALL_USER_DISPATCH.md
│   │       │   │       │   ├── PR_SET_TAGGED_ADDR_CTRL.md
│   │       │   │       │   ├── PR_SET_THP_DISABLE.md
│   │       │   │       │   ├── PR_SET_TIMERSLACK.md
│   │       │   │       │   ├── PR_SET_TIMING.md
│   │       │   │       │   ├── PR_SET_TSC.md
│   │       │   │       │   ├── PR_SET_UNALIGN.md
│   │       │   │       │   ├── PR_SET_VMA.md
│   │       │   │       │   ├── PR_SVE_GET_VL.md
│   │       │   │       │   ├── PR_SVE_SET_VL.md
│   │       │   │       │   ├── PR_TASK_PERF_EVENTS_DISABLE.md
│   │       │   │       │   ├── prctl.md
│   │       │   │       │   ├── pread.md
│   │       │   │       │   ├── process_madvise.md
│   │       │   │       │   ├── process_vm_readv.md
│   │       │   │       │   ├── ptrace.md
│   │       │   │       │   ├── Q_GETFMT.md
│   │       │   │       │   ├── Q_GETINFO.md
│   │       │   │       │   ├── Q_GETNEXTQUOTA.md
│   │       │   │       │   ├── Q_GETQUOTA.md
│   │       │   │       │   ├── Q_GETSTATS.md
│   │       │   │       │   ├── Q_QUOTAOFF.md
│   │       │   │       │   ├── Q_QUOTAON.md
│   │       │   │       │   ├── Q_SETINFO.md
│   │       │   │       │   ├── Q_SETQUOTA.md
│   │       │   │       │   ├── Q_SYNC.md
│   │       │   │       │   ├── Q_XGETNEXTQUOTA.md
│   │       │   │       │   ├── Q_XGETQSTAT.md
│   │       │   │       │   ├── Q_XGETQSTATV.md
│   │       │   │       │   ├── Q_XGETQUOTA.md
│   │       │   │       │   ├── Q_XQUOTAOFF.md
│   │       │   │       │   ├── Q_XQUOTAON.md
│   │       │   │       │   ├── Q_XQUOTARM.md
│   │       │   │       │   ├── Q_XQUOTASYNC.md
│   │       │   │       │   ├── Q_XSETQLIM.md
│   │       │   │       │   ├── query_module.md
│   │       │   │       │   ├── quotactl.md
│   │       │   │       │   ├── read.md
│   │       │   │       │   ├── readahead.md
│   │       │   │       │   ├── readdir.md
│   │       │   │       │   ├── readlink.md
│   │       │   │       │   ├── README.md
│   │       │   │       │   ├── readv.md
│   │       │   │       │   ├── reboot.md
│   │       │   │       │   ├── recv.md
│   │       │   │       │   ├── recvmmsg.md
│   │       │   │       │   ├── remap_file_pages.md
│   │       │   │       │   ├── removexattr.md
│   │       │   │       │   ├── rename.md
│   │       │   │       │   ├── request_key.md
│   │       │   │       │   ├── restart_syscall.md
│   │       │   │       │   ├── rmdir.md
│   │       │   │       │   ├── rt_sigqueueinfo.md
│   │       │   │       │   ├── sched_get_priority_max.md
│   │       │   │       │   ├── sched_rr_get_interval.md
│   │       │   │       │   ├── sched_setaffinity.md
│   │       │   │       │   ├── sched_setattr.md
│   │       │   │       │   ├── sched_setparam.md
│   │       │   │       │   ├── sched_setscheduler.md
│   │       │   │       │   ├── sched_yield.md
│   │       │   │       │   ├── seccomp.md
│   │       │   │       │   ├── select.md
│   │       │   │       │   ├── semctl.md
│   │       │   │       │   ├── semget.md
│   │       │   │       │   ├── semop.md
│   │       │   │       │   ├── send.md
│   │       │   │       │   ├── sendfile.md
│   │       │   │       │   ├── sendmmsg.md
│   │       │   │       │   ├── set_mempolicy.md
│   │       │   │       │   ├── set_thread_area.md
│   │       │   │       │   ├── set_tid_address.md
│   │       │   │       │   ├── setfsgid.md
│   │       │   │       │   ├── setfsuid.md
│   │       │   │       │   ├── setgid.md
│   │       │   │       │   ├── setns.md
│   │       │   │       │   ├── setpgid.md
│   │       │   │       │   ├── setresuid.md
│   │       │   │       │   ├── setreuid.md
│   │       │   │       │   ├── setsid.md
│   │       │   │       │   ├── setuid.md
│   │       │   │       │   ├── setxattr.md
│   │       │   │       │   ├── sgetmask.md
│   │       │   │       │   ├── shmctl.md
│   │       │   │       │   ├── shmget.md
│   │       │   │       │   ├── shmop.md
│   │       │   │       │   ├── shutdown.md
│   │       │   │       │   ├── sigaction.md
│   │       │   │       │   ├── sigaltstack.md
│   │       │   │       │   ├── signal.md
│   │       │   │       │   ├── signalfd.md
│   │       │   │       │   ├── sigpending.md
│   │       │   │       │   ├── sigprocmask.md
│   │       │   │       │   ├── sigreturn.md
│   │       │   │       │   ├── sigsuspend.md
│   │       │   │       │   ├── sigwaitinfo.md
│   │       │   │       │   ├── SO_PEERSEC.md
│   │       │   │       │   ├── socket.md
│   │       │   │       │   ├── socketcall.md
│   │       │   │       │   ├── socketpair.md
│   │       │   │       │   ├── splice.md
│   │       │   │       │   ├── stat.md
│   │       │   │       │   ├── statfs.md
│   │       │   │       │   ├── statmount.md
│   │       │   │       │   ├── statx.md
│   │       │   │       │   ├── stime.md
│   │       │   │       │   ├── swapon.md
│   │       │   │       │   ├── symlink.md
│   │       │   │       │   ├── sync.md
│   │       │   │       │   ├── sync_file_range.md
│   │       │   │       │   ├── sysctl.md
│   │       │   │       │   ├── sysfs.md
│   │       │   │       │   ├── sysinfo.md
│   │       │   │       │   ├── syslog.md
│   │       │   │       │   ├── TCSBRK.md
│   │       │   │       │   ├── TCSETS.md
│   │       │   │       │   ├── TCXONC.md
│   │       │   │       │   ├── tee.md
│   │       │   │       │   ├── time.md
│   │       │   │       │   ├── timer_create.md
│   │       │   │       │   ├── timer_delete.md
│   │       │   │       │   ├── timer_getoverrun.md
│   │       │   │       │   ├── timer_settime.md
│   │       │   │       │   ├── timerfd_create.md
│   │       │   │       │   ├── times.md
│   │       │   │       │   ├── TIOCCONS.md
│   │       │   │       │   ├── TIOCEXCL.md
│   │       │   │       │   ├── TIOCLINUX.md
│   │       │   │       │   ├── TIOCMSET.md
│   │       │   │       │   ├── TIOCPKT.md
│   │       │   │       │   ├── TIOCSCTTY.md
│   │       │   │       │   ├── TIOCSETD.md
│   │       │   │       │   ├── TIOCSLCKTRMIOS.md
│   │       │   │       │   ├── TIOCSPGRP.md
│   │       │   │       │   ├── TIOCSSOFTCAR.md
│   │       │   │       │   ├── TIOCSTI.md
│   │       │   │       │   ├── TIOCSWINSZ.md
│   │       │   │       │   ├── TIOCTTYGSTRUCT.md
│   │       │   │       │   ├── tkill.md
│   │       │   │       │   ├── truncate.md
│   │       │   │       │   ├── UFFDIO_API.md
│   │       │   │       │   ├── UFFDIO_CONTINUE.md
│   │       │   │       │   ├── UFFDIO_COPY.md
│   │       │   │       │   ├── UFFDIO_MOVE.md
│   │       │   │       │   ├── UFFDIO_POISON.md
│   │       │   │       │   ├── UFFDIO_REGISTER.md
│   │       │   │       │   ├── UFFDIO_RWPROTECT.md
│   │       │   │       │   ├── UFFDIO_SET_MODE.md
│   │       │   │       │   ├── UFFDIO_UNREGISTER.md
│   │       │   │       │   ├── UFFDIO_WAKE.md
│   │       │   │       │   ├── UFFDIO_WRITEPROTECT.md
│   │       │   │       │   ├── UFFDIO_ZEROPAGE.md
│   │       │   │       │   ├── umask.md
│   │       │   │       │   ├── umount.md
│   │       │   │       │   ├── uname.md
│   │       │   │       │   ├── unimplemented.md
│   │       │   │       │   ├── unlink.md
│   │       │   │       │   ├── unshare.md
│   │       │   │       │   ├── uretprobe.md
│   │       │   │       │   ├── uselib.md
│   │       │   │       │   ├── userfaultfd.md
│   │       │   │       │   ├── ustat.md
│   │       │   │       │   ├── utime.md
│   │       │   │       │   ├── utimensat.md
│   │       │   │       │   ├── VFAT_IOCTL_READDIR_BOTH.md
│   │       │   │       │   ├── vfork.md
│   │       │   │       │   ├── vhangup.md
│   │       │   │       │   ├── vm86.md
│   │       │   │       │   ├── vmsplice.md
│   │       │   │       │   ├── wait.md
│   │       │   │       │   ├── wait4.md
│   │       │   │       │   └── write.md
│   │       │   │       ├── README.md
│   │       │   │       ├── referencia-01.md
│   │       │   │       ├── referencia-02.md
│   │       │   │       ├── referencia-03.md
│   │       │   │       ├── referencia-04.md
│   │       │   │       ├── referencia-05.md
│   │       │   │       ├── referencia-06.md
│   │       │   │       ├── referencia-07.md
│   │       │   │       ├── referencia-08.md
│   │       │   │       ├── referencia-09.md
│   │       │   │       ├── referencia-es.md
│   │       │   │       ├── tabla-i386.md
│   │       │   │       └── tabla-x86-64.md
│   │       │   ├── README.md
│   │       │   └── registro.md
│   │       ├── linux-7.3.10/
│   │       │   ├── inventario.json
│   │       │   ├── inventario.md
│   │       │   ├── man-pages.json
│   │       │   ├── man-pages.md
│   │       │   ├── manual-es/
│   │       │   │   ├── F_CREATED_QUERY.md
│   │       │   │   ├── F_DUPFD_QUERY.md
│   │       │   │   ├── file_getattr.md
│   │       │   │   ├── file_setattr.md
│   │       │   │   ├── LICENSES/
│   │       │   │   │   └── Linux-man-pages-copyleft.txt
│   │       │   │   └── original/
│   │       │   │       ├── F_CREATED_QUERY.2const
│   │       │   │       ├── F_DUPFD_QUERY.2const
│   │       │   │       ├── file_getattr.2
│   │       │   │       └── file_setattr.2
│   │       │   ├── original/
│   │       │   │   └── arch/
│   │       │   │       └── x86/
│   │       │   │           └── entry/
│   │       │   │               └── syscalls/
│   │       │   │                   ├── syscall_32.tbl
│   │       │   │                   └── syscall_64.tbl
│   │       │   ├── README.md
│   │       │   ├── revision-semantica/
│   │       │   │   ├── acceso-entre-procesos.md
│   │       │   │   ├── almacenamiento-bloques.md
│   │       │   │   ├── almacenamiento-cciss-ufs-opal.md
│   │       │   │   ├── alsa-control-seq-firewire.md
│   │       │   │   ├── amd-apml-hsmp.md
│   │       │   │   ├── amd-pmf-energy-model.md
│   │       │   │   ├── apertura.md
│   │       │   │   ├── arranque-reboot-fpdt.md
│   │       │   │   ├── atributos-y-fs.md
│   │       │   │   ├── audioreach-flujo-dsp.md
│   │       │   │   ├── audioreach-topologia-qaif.md
│   │       │   │   ├── audit.md
│   │       │   │   ├── auditoria-referencial-001-059.json
│   │       │   │   ├── auditoria-referencial-001-059.md
│   │       │   │   ├── baycom-retirada.md
│   │       │   │   ├── binfmt-misc-bpf.md
│   │       │   │   ├── binfmt-misc.md
│   │       │   │   ├── block-queue-bcache-zram.md
│   │       │   │   ├── bluetooth-6lowpan.md
│   │       │   │   ├── bluetooth-bnep-hidp.md
│   │       │   │   ├── bluetooth-hci-operaciones.md
│   │       │   │   ├── bluetooth-mgmt-configuracion.md
│   │       │   │   ├── bluetooth-mgmt-contratos.md
│   │       │   │   ├── bluetooth-smp-seguridad.md
│   │       │   │   ├── bpf-af-xdp.md
│   │       │   │   ├── bpf-arena-memoria.md
│   │       │   │   ├── bpf-bpffs-autoridad.md
│   │       │   │   ├── bpf-btf-formato.md
│   │       │   │   ├── bpf-helpers.md
│   │       │   │   ├── bpf-mapas.md
│   │       │   │   ├── bpf-programas-observacion.md
│   │       │   │   ├── bpf-syscall.md
│   │       │   │   ├── bpf-tracing.md
│   │       │   │   ├── bsg-pr-ioctl.md
│   │       │   │   ├── btrfs-remap.md
│   │       │   │   ├── cachefiles-ondemand-retirada.md
│   │       │   │   ├── capability.md
│   │       │   │   ├── capi-retirada.md
│   │       │   │   ├── cec-direcciones-eventos-latencia.md
│   │       │   │   ├── char-retiradas-legacy.md
│   │       │   │   ├── configfs-identidad-atributos.md
│   │       │   │   ├── control-referencial-060.json
│   │       │   │   ├── control-referencial-061.json
│   │       │   │   ├── control-referencial-062.json
│   │       │   │   ├── control-referencial-063.json
│   │       │   │   ├── control-referencial-064.json
│   │       │   │   ├── control-referencial-065.json
│   │       │   │   ├── control-referencial-066.json
│   │       │   │   ├── control-referencial-067.json
│   │       │   │   ├── control-referencial-068.json
│   │       │   │   ├── control-referencial-069.json
│   │       │   │   ├── control-referencial-070.json
│   │       │   │   ├── control-referencial-071.json
│   │       │   │   ├── control-referencial-072.json
│   │       │   │   ├── control-referencial-073.json
│   │       │   │   ├── control-referencial-074.json
│   │       │   │   ├── control-referencial-075.json
│   │       │   │   ├── control-referencial-076.json
│   │       │   │   ├── cpu-hibernacion.md
│   │       │   │   ├── credenciales-dumpability.md
│   │       │   │   ├── dax-cxl-control-regiones.md
│   │       │   │   ├── delegaciones.md
│   │       │   │   ├── dmabuf-descriptores-sincronizacion.md
│   │       │   │   ├── dmabuf-estadisticas-observabilidad.md
│   │       │   │   ├── dmabuf-heaps-proveedores.md
│   │       │   │   ├── drbd-uapi-genetlink.md
│   │       │   │   ├── dvb-documentacion-demux-frontend.md
│   │       │   │   ├── efs-retirada.md
│   │       │   │   ├── elf-coredump.md
│   │       │   │   ├── epoll-control.md
│   │       │   │   ├── epoll-espera.md
│   │       │   │   ├── exec-identidad.md
│   │       │   │   ├── f2fs-alias.md
│   │       │   │   ├── f2fs-sysfs-estado-y-control.md
│   │       │   │   ├── fadvise-vfs.md
│   │       │   │   ├── firmware-rsu-soc.md
│   │       │   │   ├── fscrypt-politica.md
│   │       │   │   ├── fsverity-integridad.md
│   │       │   │   ├── fuse.md
│   │       │   │   ├── fwctl-bnxt-integracion-rust-proveedores.md
│   │       │   │   ├── fwctl-bnxt-rpc-dma.md
│   │       │   │   ├── fwctl-documentacion-indices.md
│   │       │   │   ├── fwctl-interfaz-generica-autoridad.md
│   │       │   │   ├── gpib-admision-vida.md
│   │       │   │   ├── gpib-promocion-uapi.md
│   │       │   │   ├── gpib-proveedores-bus.md
│   │       │   │   ├── gpib-proveedores-usb.md
│   │       │   │   ├── gpib-transferencias-estado.md
│   │       │   │   ├── gpio-admision-proxy.md
│   │       │   │   ├── gpio-cdev-vida.md
│   │       │   │   ├── guest-memfd-identidad-vistas.md
│   │       │   │   ├── i2c-identidad-recuperacion.md
│   │       │   │   ├── iio-buffer-vida.md
│   │       │   │   ├── iio-proveedores.md
│   │       │   │   ├── iio-tipos-formatos.md
│   │       │   │   ├── intel-audio-proveedores.md
│   │       │   │   ├── io-uring-archivos-fijos.md
│   │       │   │   ├── io-uring-bucle-bpf.md
│   │       │   │   ├── io-uring-cancelacion.md
│   │       │   │   ├── io-uring-cmd-consumidores.md
│   │       │   │   ├── io-uring-cmd-nvme.md
│   │       │   │   ├── io-uring-epoll-pipe-xattr.md
│   │       │   │   ├── io-uring-es-archivo.md
│   │       │   │   ├── io-uring-espera-tiempo.md
│   │       │   │   ├── io-uring-memoria-colas.md
│   │       │   │   ├── io-uring-operaciones-red.md
│   │       │   │   ├── io-uring-poll-futex.md
│   │       │   │   ├── io-uring-recursos.md
│   │       │   │   ├── io-uring-restricciones.md
│   │       │   │   ├── io-uring-rutas-vfs.md
│   │       │   │   ├── io-uring-task-work.md
│   │       │   │   ├── io-uring-zcrx.md
│   │       │   │   ├── io-uring.md
│   │       │   │   ├── ioctl-despacho.md
│   │       │   │   ├── ioctl-dispositivos.md
│   │       │   │   ├── ioctl-fs-compat.md
│   │       │   │   ├── kho-liveupdate-transicion.md
│   │       │   │   ├── landlock.md
│   │       │   │   ├── liveupdate-sesiones-ioctl.md
│   │       │   │   ├── lote-001.json
│   │       │   │   ├── lote-002.json
│   │       │   │   ├── lote-003.json
│   │       │   │   ├── lote-004.json
│   │       │   │   ├── lote-005.json
│   │       │   │   ├── lote-006.json
│   │       │   │   ├── lote-007.json
│   │       │   │   ├── lote-008.json
│   │       │   │   ├── lote-009.json
│   │       │   │   ├── lote-010.json
│   │       │   │   ├── lote-011.json
│   │       │   │   ├── lote-012.json
│   │       │   │   ├── lote-013.json
│   │       │   │   ├── lote-014.json
│   │       │   │   ├── lote-015.json
│   │       │   │   ├── lote-016.json
│   │       │   │   ├── lote-017.json
│   │       │   │   ├── lote-018.json
│   │       │   │   ├── lote-019.json
│   │       │   │   ├── lote-020.json
│   │       │   │   ├── lote-021.json
│   │       │   │   ├── lote-022.json
│   │       │   │   ├── lote-023.json
│   │       │   │   ├── lote-024.json
│   │       │   │   ├── lote-025.json
│   │       │   │   ├── lote-026.json
│   │       │   │   ├── lote-027.json
│   │       │   │   ├── lote-028.json
│   │       │   │   ├── lote-029.json
│   │       │   │   ├── lote-030.json
│   │       │   │   ├── lote-031.json
│   │       │   │   ├── lote-032.json
│   │       │   │   ├── lote-033.json
│   │       │   │   ├── lote-034.json
│   │       │   │   ├── lote-035.json
│   │       │   │   ├── lote-036.json
│   │       │   │   ├── lote-037.json
│   │       │   │   ├── lote-038.json
│   │       │   │   ├── lote-039.json
│   │       │   │   ├── lote-040.json
│   │       │   │   ├── lote-041.json
│   │       │   │   ├── lote-042.json
│   │       │   │   ├── lote-043.json
│   │       │   │   ├── lote-044.json
│   │       │   │   ├── lote-045.json
│   │       │   │   ├── lote-046.json
│   │       │   │   ├── lote-047.json
│   │       │   │   ├── lote-048.json
│   │       │   │   ├── lote-049.json
│   │       │   │   ├── lote-050.json
│   │       │   │   ├── lote-051.json
│   │       │   │   ├── lote-052.json
│   │       │   │   ├── lote-053.json
│   │       │   │   ├── lote-054.json
│   │       │   │   ├── lote-055.json
│   │       │   │   ├── lote-056.json
│   │       │   │   ├── lote-057.json
│   │       │   │   ├── lote-058.json
│   │       │   │   ├── lote-059.json
│   │       │   │   ├── lote-060.json
│   │       │   │   ├── lote-061.json
│   │       │   │   ├── lote-062.json
│   │       │   │   ├── lote-063.json
│   │       │   │   ├── lote-064.json
│   │       │   │   ├── lote-065.json
│   │       │   │   ├── lote-066.json
│   │       │   │   ├── lote-067.json
│   │       │   │   ├── lote-068.json
│   │       │   │   ├── lote-069.json
│   │       │   │   ├── lote-070.json
│   │       │   │   ├── lote-071.json
│   │       │   │   ├── lote-072.json
│   │       │   │   ├── lote-073.json
│   │       │   │   ├── lote-074.json
│   │       │   │   ├── lote-075.json
│   │       │   │   ├── lote-076.json
│   │       │   │   ├── madvise-efectos.md
│   │       │   │   ├── madvise-validacion.md
│   │       │   │   ├── mali-c55-control-capacidades.md
│   │       │   │   ├── mali-c55-metadatos.md
│   │       │   │   ├── man-pages-lote-002.md
│   │       │   │   ├── man-pages-lote-003.md
│   │       │   │   ├── man-pages-lote-005.md
│   │       │   │   ├── man-pages-lote-006.md
│   │       │   │   ├── man-pages-lote-007.md
│   │       │   │   ├── man-pages-lote-008.md
│   │       │   │   ├── man-pages-lote-009.md
│   │       │   │   ├── man-pages-lote-010.md
│   │       │   │   ├── man-pages-lote-011.md
│   │       │   │   ├── man-pages-lote-012.md
│   │       │   │   ├── man-pages-lote-013.md
│   │       │   │   ├── man-pages-lote-014.md
│   │       │   │   ├── man-pages-lote-015.md
│   │       │   │   ├── man-pages-lote-016.md
│   │       │   │   ├── man-pages-lote-017.md
│   │       │   │   ├── man-pages-lote-018.md
│   │       │   │   ├── man-pages-lote-019.md
│   │       │   │   ├── man-pages-lote-020.md
│   │       │   │   ├── man-pages-lote-021.md
│   │       │   │   ├── man-pages-lote-022.md
│   │       │   │   ├── man-pages-lote-023.md
│   │       │   │   ├── man-pages-lote-024.md
│   │       │   │   ├── man-pages-lote-025.md
│   │       │   │   ├── man-pages-lote-026.md
│   │       │   │   ├── man-pages-lote-027.md
│   │       │   │   ├── man-pages-lote-028.md
│   │       │   │   ├── man-pages-lote-029.md
│   │       │   │   ├── man-pages-lote-030.md
│   │       │   │   ├── man-pages-lote-031.md
│   │       │   │   ├── man-pages-lote-032.md
│   │       │   │   ├── man-pages-lote-033.md
│   │       │   │   ├── man-pages-lote-034.md
│   │       │   │   ├── man-pages-lote-035.md
│   │       │   │   ├── man-pages-lote-036.md
│   │       │   │   ├── man-pages-lote-037.md
│   │       │   │   ├── man-pages-lote-038.md
│   │       │   │   ├── man-pages-lote-039.md
│   │       │   │   ├── man-pages-lote-040.md
│   │       │   │   ├── man-pages-lote-041.md
│   │       │   │   ├── man-pages-lote-042.md
│   │       │   │   ├── man-pages-lote-043.md
│   │       │   │   ├── man-pages-lote-044.md
│   │       │   │   ├── man-pages-lote-045.md
│   │       │   │   ├── man-pages-lote-046.md
│   │       │   │   ├── man-pages-lote-047.md
│   │       │   │   ├── man-pages-lote-048.md
│   │       │   │   ├── man-pages-lote-049.md
│   │       │   │   ├── man-pages-lote-050.md
│   │       │   │   ├── man-pages-lote-051.md
│   │       │   │   ├── man-pages-lote-052.md
│   │       │   │   ├── man-pages-lote-053.md
│   │       │   │   ├── man-pages-lote-054.md
│   │       │   │   ├── man-pages-lote-055.md
│   │       │   │   ├── man-pages-lote-056.md
│   │       │   │   ├── man-pages-lote-057.md
│   │       │   │   ├── man-pages-lote-058.md
│   │       │   │   ├── man-pages-lote-059.md
│   │       │   │   ├── man-pages-lote-060.md
│   │       │   │   ├── man-pages-lote-061.md
│   │       │   │   ├── man-pages-lote-062.md
│   │       │   │   ├── man-pages-lote-063.md
│   │       │   │   ├── man-pages-lote-064.md
│   │       │   │   ├── man-pages-lote-065.md
│   │       │   │   ├── man-pages-lote-066.md
│   │       │   │   ├── man-pages-lote-067.md
│   │       │   │   ├── man-pages-lote-068.md
│   │       │   │   ├── man-pages-lote-069.md
│   │       │   │   ├── man-pages-lote-070.md
│   │       │   │   ├── man-pages-lote-071.md
│   │       │   │   ├── man-pages-lote-072.md
│   │       │   │   ├── man-pages-lote-073.md
│   │       │   │   ├── man-pages-lote-074.md
│   │       │   │   ├── man-pages-lote-075.md
│   │       │   │   ├── man-pages-lote-076.md
│   │       │   │   ├── mapeos-mm-vfs.md
│   │       │   │   ├── media-controller-requests-finalizacion.md
│   │       │   │   ├── memfd-liveupdate-preservacion.md
│   │       │   │   ├── memoria.md
│   │       │   │   ├── misdn-retirada.md
│   │       │   │   ├── mm-allocinfo-ioctl.md
│   │       │   │   ├── montajes.md
│   │       │   │   ├── namespaces-visibilidad.md
│   │       │   │   ├── netfilter-conntrack.md
│   │       │   │   ├── netfilter-flowtable.md
│   │       │   │   ├── netfilter-helpers.md
│   │       │   │   ├── netfilter-ipset.md
│   │       │   │   ├── netfilter-ipvs-control.md
│   │       │   │   ├── netfilter-ipvs-datapath.md
│   │       │   │   ├── netfilter-nfnetlink-extensiones.md
│   │       │   │   ├── netfilter-nfqueue-nflog.md
│   │       │   │   ├── netfilter-nftables.md
│   │       │   │   ├── netfilter-xtables-extensiones.md
│   │       │   │   ├── netlink-buffer-validacion-multicast.md
│   │       │   │   ├── nfc-proveedores-hci-nci.md
│   │       │   │   ├── nfs-constantes-y-filehandles.md
│   │       │   │   ├── nfsd-lockd-estadisticas.md
│   │       │   │   ├── nfsd-netlink-exportaciones-estado.md
│   │       │   │   ├── nilfs2-abi-disco-y-ioctl.md
│   │       │   │   ├── notificacion-descriptores.md
│   │       │   │   ├── notificacion-poll.md
│   │       │   │   ├── ntsync-documentacion-y-tiempo.md
│   │       │   │   ├── nullfs-failfs-identidades.md
│   │       │   │   ├── nvme-configfs-sysfs.md
│   │       │   │   ├── perf-event.md
│   │       │   │   ├── perfil-potencia-y-carga.md
│   │       │   │   ├── pidfd.md
│   │       │   │   ├── prctl.md
│   │       │   │   ├── procesos.md
│   │       │   │   ├── procfs.md
│   │       │   │   ├── ptrace.md
│   │       │   │   ├── raid-md-ubi.md
│   │       │   │   ├── raiz-vfs.md
│   │       │   │   ├── rc-lirc-duracion-vida.md
│   │       │   │   ├── README.md
│   │       │   │   ├── recuperacion-lotes.md
│   │       │   │   ├── red-6lowpan-proveedores.md
│   │       │   │   ├── red-atm-documentacion-qdisc.md
│   │       │   │   ├── red-atm-ioctl-observacion.md
│   │       │   │   ├── red-atm-pppoatm-br2684.md
│   │       │   │   ├── red-atm-proveedores-retirada.md
│   │       │   │   ├── red-atm-usb-nucleo.md
│   │       │   │   ├── red-atm-usb-proveedores.md
│   │       │   │   ├── red-bareudp.md
│   │       │   │   ├── red-bonding-control.md
│   │       │   │   ├── red-bonding-datos.md
│   │       │   │   ├── red-bridge-vecinos.md
│   │       │   │   ├── red-devlink.md
│   │       │   │   ├── red-dispositivos-virtuales.md
│   │       │   │   ├── red-ethtool.md
│   │       │   │   ├── red-gtp.md
│   │       │   │   ├── red-hippi-retirada.md
│   │       │   │   ├── red-hsr-prp-control.md
│   │       │   │   ├── red-hsr-prp-duplicados.md
│   │       │   │   ├── red-ipvlan-ipvtap.md
│   │       │   │   ├── red-l2tp.md
│   │       │   │   ├── red-macsec.md
│   │       │   │   ├── red-macvlan-macvtap.md
│   │       │   │   ├── red-namespaces-nsid.md
│   │       │   │   ├── red-netdev-genl.md
│   │       │   │   ├── red-netdevsim-control.md
│   │       │   │   ├── red-netdevsim-datos.md
│   │       │   │   ├── red-ovs-acciones-ip.md
│   │       │   │   ├── red-ovs-clientes-control.md
│   │       │   │   ├── red-ovs-ct-meter.md
│   │       │   │   ├── red-ovs-datapath-flows.md
│   │       │   │   ├── red-ovs-psample.md
│   │       │   │   ├── red-ovs-vports-legacy.md
│   │       │   │   ├── red-ppp-compresores.md
│   │       │   │   ├── red-ppp-proveedor.md
│   │       │   │   ├── red-ppp-tty.md
│   │       │   │   ├── red-rtnetlink-enlaces.md
│   │       │   │   ├── red-rutas-direcciones.md
│   │       │   │   ├── red-sock-diag.md
│   │       │   │   ├── red-team-control-datos.md
│   │       │   │   ├── red-tuneles-fou-pruebas.md
│   │       │   │   ├── red-tuneles-ipv4-gre.md
│   │       │   │   ├── red-tuneles-ipv6-sit.md
│   │       │   │   ├── red-vdpa-control.md
│   │       │   │   ├── red-vhost-net-iotlb.md
│   │       │   │   ├── red-virtio-net-control.md
│   │       │   │   ├── red-virtio-net-memoria.md
│   │       │   │   ├── red-virtuales-pruebas.md
│   │       │   │   ├── red-vlan-control.md
│   │       │   │   ├── red-vlan-datos.md
│   │       │   │   ├── red-vlan-macsec-hsr-pruebas.md
│   │       │   │   ├── red-vrf-recursos.md
│   │       │   │   ├── red-vxlan-mdb-vni.md
│   │       │   │   ├── red-vxlan-ovs-pruebas.md
│   │       │   │   ├── red-vxlan-socket-datos.md
│   │       │   │   ├── red-wireguard-datos.md
│   │       │   │   ├── red-wireguard-netlink.md
│   │       │   │   ├── red-xfrm.md
│   │       │   │   ├── rkvdec-hevc-proveedores.md
│   │       │   │   ├── rng-fisicos-admision.md
│   │       │   │   ├── rng-traslados.md
│   │       │   │   ├── rng-xilinx-semantica.md
│   │       │   │   ├── rppx1-renesas-metadatos.md
│   │       │   │   ├── rseq-doc-abi-y-registro.md
│   │       │   │   ├── rseq-extensiones-cesion.md
│   │       │   │   ├── scc-serie-identificadores.md
│   │       │   │   ├── seccomp.md
│   │       │   │   ├── serie-proveedores-moxa-bus.md
│   │       │   │   ├── skylake-uapi-retirada.md
│   │       │   │   ├── sockets-af-alg-operaciones.md
│   │       │   │   ├── sockets-af-alg-politica.md
│   │       │   │   ├── sockets-appletalk-retirada.md
│   │       │   │   ├── sockets-atm-pvc.md
│   │       │   │   ├── sockets-atm-svc-retirada.md
│   │       │   │   ├── sockets-bluetooth-control.md
│   │       │   │   ├── sockets-bluetooth-iso-rfcomm.md
│   │       │   │   ├── sockets-bluetooth-l2cap.md
│   │       │   │   ├── sockets-caif-retirada.md
│   │       │   │   ├── sockets-caif-transportes.md
│   │       │   │   ├── sockets-despacho.md
│   │       │   │   ├── sockets-familias-ip.md
│   │       │   │   ├── sockets-ieee802154.md
│   │       │   │   ├── sockets-iucv.md
│   │       │   │   ├── sockets-kcm.md
│   │       │   │   ├── sockets-llc.md
│   │       │   │   ├── sockets-mctp-control.md
│   │       │   │   ├── sockets-mctp-rutas.md
│   │       │   │   ├── sockets-mptcp-ciclo.md
│   │       │   │   ├── sockets-mptcp-datos.md
│   │       │   │   ├── sockets-mptcp-gestion.md
│   │       │   │   ├── sockets-netlink.md
│   │       │   │   ├── sockets-nfc.md
│   │       │   │   ├── sockets-packet-can.md
│   │       │   │   ├── sockets-phonet.md
│   │       │   │   ├── sockets-pppol2tp.md
│   │       │   │   ├── sockets-pppox-pppoe-pptp.md
│   │       │   │   ├── sockets-radio-identificadores.md
│   │       │   │   ├── sockets-radio-retirada.md
│   │       │   │   ├── sockets-rds-control.md
│   │       │   │   ├── sockets-rds-multipath.md
│   │       │   │   ├── sockets-rds-rdma.md
│   │       │   │   ├── sockets-rxrpc.md
│   │       │   │   ├── sockets-sctp-auth.md
│   │       │   │   ├── sockets-sctp-ciclo.md
│   │       │   │   ├── sockets-smc-negociacion.md
│   │       │   │   ├── sockets-smc-recursos.md
│   │       │   │   ├── sockets-tcp-recursos.md
│   │       │   │   ├── sockets-tipc-proveedores.md
│   │       │   │   ├── sockets-tipc.md
│   │       │   │   ├── sockets-unix.md
│   │       │   │   ├── sockets-vsock-namespace.md
│   │       │   │   ├── sockets-vsock-transporte.md
│   │       │   │   ├── sockets-x25.md
│   │       │   │   ├── sof-tokens-topologia.md
│   │       │   │   ├── spec-ctrl-aclaraciones-x86.md
│   │       │   │   ├── sunrpc-netlink-caches.md
│   │       │   │   ├── synclink-retirada.md
│   │       │   │   ├── tc-acciones-clasificadores.md
│   │       │   │   ├── tc-cake-multicola.md
│   │       │   │   ├── tc-netem-fq-temporizacion.md
│   │       │   │   ├── tc-qdisc-control.md
│   │       │   │   ├── tc-qdisc-observacion.md
│   │       │   │   ├── tty-consolas.md
│   │       │   │   ├── tty-serie.md
│   │       │   │   ├── ublk-batch.md
│   │       │   │   ├── ublk-control.md
│   │       │   │   ├── ublk-datos.md
│   │       │   │   ├── ufs-qos.md
│   │       │   │   ├── usb-typec-pd.md
│   │       │   │   ├── usb-uapi-functionfs.md
│   │       │   │   ├── v4l2-av1-stateful-iris.md
│   │       │   │   ├── v4l2-bus-capacidades-seleccion.md
│   │       │   │   ├── v4l2-c3-isp-compatibilidad-validacion.md
│   │       │   │   ├── v4l2-catalogo-alineacion-formatos.md
│   │       │   │   ├── v4l2-controles-consulta-validacion.md
│   │       │   │   ├── v4l2-controles-error-recursos.md
│   │       │   │   ├── v4l2-dispositivos-controles-editoriales.md
│   │       │   │   ├── v4l2-flash-ov9282.md
│   │       │   │   ├── v4l2-formatos-editorial-seleccion.md
│   │       │   │   ├── v4l2-formatos-especificos-editoriales.md
│   │       │   │   ├── v4l2-frecuencia-imx219-tiempos.md
│   │       │   │   ├── v4l2-hevc-rps-controles.md
│   │       │   │   ├── v4l2-isp-formato-comun.md
│   │       │   │   ├── v4l2-manual-namespace-referencias.md
│   │       │   │   ├── v4l2-media-bus-identificadores.md
│   │       │   │   ├── v4l2-subdev-rutas-descriptores.md
│   │       │   │   ├── v4l2-uvc-controles-proveedores.md
│   │       │   │   ├── v4l2-uvc-formatos-colas-metadatos.md
│   │       │   │   ├── v4l2-vb2-dmabuf-espera.md
│   │       │   │   ├── v4l2-vb2-publicacion-retirada.md
│   │       │   │   ├── v4l2-vivid-sdr-touch-proveedores.md
│   │       │   │   ├── v4l2-wave5-deteccion-fondo.md
│   │       │   │   ├── virt-balloon-reporting.md
│   │       │   │   ├── virt-consola-vida.md
│   │       │   │   ├── virt-crypto-finalizacion.md
│   │       │   │   ├── virt-entropia-pm.md
│   │       │   │   ├── virt-fs-colas-vida.md
│   │       │   │   ├── virt-gpu-blob.md
│   │       │   │   ├── virt-gpu-observacion.md
│   │       │   │   ├── virt-gpu-restauracion.md
│   │       │   │   ├── virt-mem-input-rtc.md
│   │       │   │   ├── virt-pmem-flush.md
│   │       │   │   ├── virt-sonido-alcance.md
│   │       │   │   ├── virt-transporte-rings.md
│   │       │   │   ├── virt-transporte-vida.md
│   │       │   │   ├── virt-vdpa-mlx5.md
│   │       │   │   ├── virt-vdpa-octep.md
│   │       │   │   ├── virt-vdpa-proveedores.md
│   │       │   │   ├── virt-vduse-iotlb.md
│   │       │   │   ├── virt-vduse-reaccion.md
│   │       │   │   ├── virt-vduse-version-control.md
│   │       │   │   ├── virt-vhost-scsi-test.md
│   │       │   │   ├── wave5-cierre-flush-recursos.md
│   │       │   │   ├── wave5-decodificador-alimentacion.md
│   │       │   │   ├── wave5-decodificador-eos-concurrencia.md
│   │       │   │   ├── wave5-encoder-formatos-documentacion.md
│   │       │   │   ├── xattr-sockets-y-abi.md
│   │       │   │   └── xfs-salud.md
│   │       │   └── syscalls.md
│   │       └── README.md
│   ├── kernelConfigCaps.md
│   ├── laboratorios/
│   │   ├── arch/
│   │   │   └── README.md
│   │   ├── aula-estudios/
│   │   │   ├── ram-semiotica.md
│   │   │   ├── README.md
│   │   │   └── sysxinit.md
│   │   ├── gentoo/
│   │   │   ├── 01-traza-gcc.md
│   │   │   ├── 02-traza-kbuild.md
│   │   │   ├── 03-traza-portage.md
│   │   │   ├── 04-registro-evidencia.md
│   │   │   ├── aula-gcc/
│   │   │   │   ├── integracion-gentoo.md
│   │   │   │   ├── manual/
│   │   │   │   │   ├── 00-edicion-y-licencia.md
│   │   │   │   │   ├── 01-lenguajes.md
│   │   │   │   │   ├── 02-estandares.md
│   │   │   │   │   ├── 03-01-resumen-opciones.md
│   │   │   │   │   ├── 03-02-tipo-salida.md
│   │   │   │   │   ├── 03-03-compilar-cpp.md
│   │   │   │   │   ├── 03-04-dialecto-c.md
│   │   │   │   │   ├── 03-05-dialecto-cpp.md
│   │   │   │   │   ├── 03-06-dialectos-objc.md
│   │   │   │   │   ├── 03-07-openmp-openacc.md
│   │   │   │   │   ├── 03-08-formato-diagnosticos.md
│   │   │   │   │   ├── 03-09-advertencias.md
│   │   │   │   │   ├── 03-10-analisis-estatico.md
│   │   │   │   │   ├── 03-11-depuracion.md
│   │   │   │   │   ├── 03-12-optimizacion.md
│   │   │   │   │   ├── 03-13-instrumentacion.md
│   │   │   │   │   ├── 03-14-preprocesador.md
│   │   │   │   │   ├── 03-15-ensamblador.md
│   │   │   │   │   ├── 03-16-enlace.md
│   │   │   │   │   ├── 03-17-directorios.md
│   │   │   │   │   ├── 03-18-generacion-codigo.md
│   │   │   │   │   ├── 03-19-desarrolladores.md
│   │   │   │   │   ├── 03-20-objetivos.md
│   │   │   │   │   ├── 03-21-entorno.md
│   │   │   │   │   ├── 03-22-cabeceras-precompiladas.md
│   │   │   │   │   ├── 03-23-modulos-cpp.md
│   │   │   │   │   ├── 03-introduccion.md
│   │   │   │   │   ├── 04-comportamiento-c.md
│   │   │   │   │   ├── 05-comportamiento-cpp.md
│   │   │   │   │   ├── 06-extensiones-c.md
│   │   │   │   │   ├── 07-funciones-integradas.md
│   │   │   │   │   ├── 08-extensiones-cpp.md
│   │   │   │   │   ├── 09-caracteristicas-objc.md
│   │   │   │   │   ├── 10-compatibilidad-binaria.md
│   │   │   │   │   ├── 11-gcov.md
│   │   │   │   │   ├── 12-gcov-tool.md
│   │   │   │   │   ├── 13-gcov-dump.md
│   │   │   │   │   ├── 14-lto-dump.md
│   │   │   │   │   ├── 15-problemas-gcc.md
│   │   │   │   │   ├── 16-comunicacion-errores.md
│   │   │   │   │   ├── 17-obtener-ayuda.md
│   │   │   │   │   ├── 18-contribuir-gcc.md
│   │   │   │   │   ├── auditoria-gfdl.md
│   │   │   │   │   ├── colaboradores-0377.md
│   │   │   │   │   ├── colaboradores-0378.md
│   │   │   │   │   ├── colaboradores-0379.md
│   │   │   │   │   ├── colaboradores-0380-0381.md
│   │   │   │   │   ├── colaboradores.md
│   │   │   │   │   ├── financiacion-informativa.md
│   │   │   │   │   ├── gfdl-informativa.md
│   │   │   │   │   ├── gpl-informativa.md
│   │   │   │   │   ├── gpl-traduccion-0370.md
│   │   │   │   │   ├── gpl-traduccion-0371.md
│   │   │   │   │   ├── gpl-traduccion-0372.md
│   │   │   │   │   ├── gpl-traduccion-0373.md
│   │   │   │   │   ├── indice-atributos.md
│   │   │   │   │   ├── indice-conceptos-simbolos.md
│   │   │   │   │   ├── indice-opciones-1.md
│   │   │   │   │   ├── indice-opciones-2.md
│   │   │   │   │   ├── indice-opciones-3.md
│   │   │   │   │   ├── indice-opciones-4.md
│   │   │   │   │   ├── indice-opciones-5.md
│   │   │   │   │   ├── indice-opciones-6.md
│   │   │   │   │   ├── indice-opciones.md
│   │   │   │   │   ├── indices-html/
│   │   │   │   │   │   ├── atributos-01.md
│   │   │   │   │   │   ├── atributos.md
│   │   │   │   │   │   ├── conceptos-01.md
│   │   │   │   │   │   ├── conceptos-02.md
│   │   │   │   │   │   ├── conceptos-03.md
│   │   │   │   │   │   ├── conceptos.md
│   │   │   │   │   │   ├── concordancia.json
│   │   │   │   │   │   ├── opciones-01.md
│   │   │   │   │   │   ├── opciones-02.md
│   │   │   │   │   │   ├── opciones-03.md
│   │   │   │   │   │   ├── opciones-04.md
│   │   │   │   │   │   ├── opciones-05.md
│   │   │   │   │   │   ├── opciones-06.md
│   │   │   │   │   │   ├── opciones.md
│   │   │   │   │   │   ├── README.md
│   │   │   │   │   │   └── verificacion.json
│   │   │   │   │   ├── indices-suplemento.md
│   │   │   │   │   ├── indices.md
│   │   │   │   │   ├── introduccion-general.md
│   │   │   │   │   ├── originales/
│   │   │   │   │   │   ├── 0382-24-indices-gcc.texi
│   │   │   │   │   │   ├── 0383-25-introduccion-general-revisar-gcc.texi
│   │   │   │   │   │   ├── contrib.texi
│   │   │   │   │   │   ├── fdl.texi
│   │   │   │   │   │   ├── Funding-Free-Software.md
│   │   │   │   │   │   ├── funding.texi
│   │   │   │   │   │   └── gpl_v3.texi
│   │   │   │   │   ├── proyecto-gnu.md
│   │   │   │   │   ├── README.md
│   │   │   │   │   └── registro-bloques.md
│   │   │   │   ├── protocolo-historico.md
│   │   │   │   ├── protocolo.md
│   │   │   │   ├── README.md
│   │   │   │   └── rectificaciones-r01.md
│   │   │   ├── aula-general/
│   │   │   │   └── README.md
│   │   │   ├── g01/
│   │   │   │   ├── config.h
│   │   │   │   ├── demo.c
│   │   │   │   ├── feature.h
│   │   │   │   └── trace.sh
│   │   │   └── README.md
│   │   ├── lfs/
│   │   │   └── README.md
│   │   ├── README.md
│   │   └── slackware/
│   │       └── README.md
│   ├── legacy/
│   │   └── README.md
│   ├── lenguajes/
│   │   ├── README.md
│   │   └── semix/
│   │       ├── antecedentes.md
│   │       ├── compatibilidad.md
│   │       ├── maquina-semiotica.md
│   │       ├── programa-experimental.md
│   │       └── README.md
│   ├── lookingfor.md
│   ├── manifesto/
│   │   ├── 01-manifiesto.md
│   │   ├── 02-hipotesis-central.md
│   │   ├── 03-reciprocidad-economica-computacional.md
│   │   ├── 04-helice-alfa-continuidad.md
│   │   ├── 04-modelo-ecologico-rgba.md
│   │   ├── 05-horizonte-identidad-temporal.md
│   │   ├── base-axiomatica-idoneidad-instrumental.md
│   │   ├── EPILOGO.md
│   │   ├── horizonte-alfabeth-hal9000.md
│   │   ├── horizonte-arquetipado.md
│   │   ├── horizonte-constitucion-soberana.md
│   │   ├── horizonte-dernelizacion.md
│   │   ├── horizonte-factorizacion-ingenierias.md
│   │   ├── horizonte-oscuro.md
│   │   ├── horizonte-soberania-intercomputacional.md
│   │   ├── horizonte-testigos-semix.md
│   │   ├── nota-autor-critica-y-trato.md
│   │   ├── README.md
│   │   ├── volumen-i-britania-roma-commonwealth.md
│   │   └── volumen-ii-commonwealth-del-silicio.md
│   ├── NAVIGATION.md
│   ├── notas/
│   │   ├── continuidad-upstream-zalbyte.md
│   │   ├── contraste-externo-ia-20261215.md
│   │   ├── gcc/
│   │   │   ├── arch.md
│   │   │   ├── catalogo-fichas.md
│   │   │   ├── gentoo.md
│   │   │   ├── indice-aplicabilidad.md
│   │   │   ├── lfs.md
│   │   │   ├── README.md
│   │   │   └── slackware.md
│   │   ├── horizonte-hardware-zalty.md
│   │   ├── kernel-fundamento-magnux.md
│   │   ├── load-compatibilidad-xgnuped.md
│   │   ├── metaconfiguracion-xgnuped.md
│   │   ├── metodologia-investigacion.md
│   │   ├── notas-del-asistente.md
│   │   ├── PENDIENTES.md
│   │   ├── README.md
│   │   ├── registro-rectificaciones-rrpac.md
│   │   ├── t005-diferencial-20261226-seguimiento-linux-lineas-1.json
│   │   ├── t005-diferencial-20261226-seguimiento-linux-lineas-2.json
│   │   ├── t005-diferencial-20261226-seguimiento-linux-rutas.json
│   │   ├── t005-diferencial-20261226-seguimiento-resto.json
│   │   ├── t005-diferencial-20261226.json
│   │   ├── t005-linux-6.18.66-20261226.json
│   │   ├── t005-linux-7.3.10-20261226.json
│   │   ├── t005-man-pages-6.20-20261226.json
│   │   └── t005-resto-20261226.json
│   ├── propuesta-tecnica/
│   │   ├── 00-resumen-ejecutivo.md
│   │   ├── 01-xgnuped-spec.md
│   │   ├── 02-dernel-spec.md
│   │   ├── 03-trilobytes-mediacion-spec.md
│   │   ├── 04-alfa-observabilidad-spec.md
│   │   ├── 04-sesion-rgba-spec.md
│   │   ├── adr-0001-composicion-rgba.md
│   │   ├── matriz-refundicion-rgba.md
│   │   └── README.md
│   ├── README.md
│   ├── relaciones/
│   │   ├── derivacion-contractual.md
│   │   ├── ficha.md
│   │   └── README.md
│   ├── riscv.md
│   ├── sovereignBoot.md
│   ├── sysEntity.md
│   └── sysKing.md
├── LICENSE
├── LICENSING-AI.md
├── LINK_CHECK_REPORT.md
├── README.md
├── scripts/
│   ├── add-kernel-config-navigation.sh
│   ├── audit-gcc-corpus.py
│   ├── audit-navigation.py
│   ├── check-t002-references.py
│   ├── consolidate-gcc-indices.py
│   ├── document-graph.py
│   ├── monitor-http.py
│   └── README.md
├── tools/
│   └── traduccion-gcc/
│       ├── README.md
│       ├── requirements.txt
│       └── translate.py
├── TREE.md
└── zalty/
    ├── capacitacion_sistemica.md
    ├── components/
    │   ├── Dernel/
    │   │   ├── README.md
    │   │   ├── superficies/
    │   │   │   └── README.md
    │   │   └── zamework/
    │   │       ├── ambitos-ingenieria.md
    │   │       └── README.md
    │   ├── README.md
    │   ├── servicios-02/
    │   │   ├── README.md
    │   │   └── registro.md
    │   ├── Trilobytes/
    │   │   ├── ide/
    │   │   │   └── README.md
    │   │   ├── README.md
    │   │   └── superficies/
    │   │       └── README.md
    │   ├── xGNUpeD/
    │   │   ├── distribucion.md
    │   │   ├── README.md
    │   │   ├── superficies/
    │   │   │   └── README.md
    │   │   └── zryptage/
    │   │       └── README.md
    │   └── xMETUpeD/
    │       ├── README.md
    │       ├── superficies/
    │       │   └── README.md
    │       └── zortage/
    │           ├── README.md
    │           └── repositorios.md
    ├── dev/
    │   └── dracut/
    │       ├── 00-check-dracut-env.sh
    │       ├── 10-install-zalty-dracut-module.sh
    │       ├── 20-build-zalty-initramfs.sh
    │       ├── 30-install-grub-test-entry.sh
    │       ├── 40-verify-zalty-initramfs.sh
    │       ├── 90-uninstall-zalty-dracut-module.sh
    │       └── readme.md
    ├── develop/
    │   └── readme.md
    ├── ECOSISTEMA-Z.md
    ├── fases/
    │   └── readme.md
    ├── identidades_zalty.md
    ├── initramfs/
    │   ├── examples/
    │   │   └── boot-metal/
    │   │       ├── contracts/
    │   │       │   ├── dev.toml
    │   │       │   └── readme.md
    │   │       ├── nodes/
    │   │       │   ├── dev/
    │   │       │   │   ├── authority.toml
    │   │       │   │   ├── essential.toml
    │   │       │   │   ├── readme.md
    │   │       │   │   └── storage.toml
    │   │       │   └── readme.md
    │   │       ├── policies/
    │   │       │   └── readme.md
    │   │       └── readme.md
    │   ├── modules.d/
    │   │   └── 90zalty-metal/
    │   │       ├── metal-inventory
    │   │       └── readme.md
    │   ├── prototipo-hostid-v0.1/
    │   │   ├── README.md
    │   │   ├── scripts/
    │   │   │   ├── build-initramfs.sh
    │   │   │   ├── init
    │   │   │   └── policy.conf
    │   │   ├── src/
    │   │   │   ├── boot/
    │   │   │   │   ├── boot_validator.c
    │   │   │   │   └── boot_validator.h
    │   │   │   ├── comm/
    │   │   │   │   ├── early_comm.c
    │   │   │   │   └── early_comm.h
    │   │   │   └── identity/
    │   │   │       ├── host_identity.c
    │   │   │       └── host_identity.h
    │   │   └── tests/
    │   │       └── run-qemu.sh
    │   ├── README.md
    │   └── readme.md
    ├── MANIFESTO.md
    ├── objetivos_zalty.md
    ├── presentacion.md
    ├── readme.md
    ├── reingenieria/
    │   ├── constitucion-userland/
    │   │   ├── 01-hito-root.md
    │   │   ├── 02-protocolo-semilla.md
    │   │   ├── 03-registro-evidencia.md
    │   │   ├── practicas/
    │   │   │   ├── 01-lenovo-vanilla-sysvinit.md
    │   │   │   ├── 02-sysvinit-a-xmetuped.md
    │   │   │   ├── alumnos/
    │   │   │   │   ├── DeRootty/
    │   │   │   │   │   ├── hardware-lenovo.md
    │   │   │   │   │   └── README.md
    │   │   │   │   └── PLANTILLA.md
    │   │   │   └── README.md
    │   │   └── README.md
    │   └── README.md
    └── zalackware/
        ├── acreditacion.md
        ├── encapsulaciones-testigo.md
        └── README.md
```

## Catálogo navegable de todos los documentos Markdown

Cada entrada lleva al archivo vigente de esta revisión. La agrupación es por ruta física, no por autoridad conceptual. Los documentos históricos, experimentales y originales conservan su propio régimen y alcance.

### Raíz

- [AGENTS.md](AGENTS.md)
- [CHECKLIST_REVISION_LOCAL.md](CHECKLIST_REVISION_LOCAL.md)
- [LICENSING-AI.md](LICENSING-AI.md)
- [LINK_CHECK_REPORT.md](LINK_CHECK_REPORT.md)
- [README.md](README.md)
- `TREE.md` — este documento.

### arch/

- [hostSoberano.md](arch/hostSoberano.md)
- [README.md](arch/README.md)
- [readme.md](arch/readme.md)

### docs/

- [certificacion-ramas-alfa-rgba.md](docs/certificacion-ramas-alfa-rgba.md)
- [contractAdmin.md](docs/contractAdmin.md)
- [distro.md](docs/distro.md)
- [gestion-ramas.md](docs/gestion-ramas.md)
- [glosario-introductorio.md](docs/glosario-introductorio.md)
- [GNUpeD.md](docs/GNUpeD.md)
- [Hurd.MD](docs/Hurd.MD)
- [intelASMx86_64.md](docs/intelASMx86_64.md)
- [intro.md](docs/intro.md)
- [ISOC23.md](docs/ISOC23.md)
- [kernelConfigCaps.md](docs/kernelConfigCaps.md)
- [lookingfor.md](docs/lookingfor.md)
- [NAVIGATION.md](docs/NAVIGATION.md)
- [README.md](docs/README.md)
- [riscv.md](docs/riscv.md)
- [sovereignBoot.md](docs/sovereignBoot.md)
- [sysEntity.md](docs/sysEntity.md)
- [sysKing.md](docs/sysKing.md)

### docs/about/

- [author.md](docs/about/author.md)

### docs/arquitectura/

- [03-estratos.md](docs/arquitectura/03-estratos.md)
- [04-inicio-sistema.md](docs/arquitectura/04-inicio-sistema.md)
- [05-bus-arranque.md](docs/arquitectura/05-bus-arranque.md)
- [06-capas-posix.md](docs/arquitectura/06-capas-posix.md)
- [07-dominio-alfa.md](docs/arquitectura/07-dominio-alfa.md)
- [08-anillos-anclajes-arranque.md](docs/arquitectura/08-anillos-anclajes-arranque.md)
- [09-transversalidad-semiotica.md](docs/arquitectura/09-transversalidad-semiotica.md)
- [kernel-panic-shut.md](docs/arquitectura/kernel-panic-shut.md)
- [README.md](docs/arquitectura/README.md)
- [resolucion-peer.md](docs/arquitectura/resolucion-peer.md)

### docs/filosofia/

- [12-filosofia-unix-gnu.md](docs/filosofia/12-filosofia-unix-gnu.md)
- [13-hormiguero.md](docs/filosofia/13-hormiguero.md)
- [14-hardware.md](docs/filosofia/14-hardware.md)
- [15-hoja-maduracion.md](docs/filosofia/15-hoja-maduracion.md)
- [README.md](docs/filosofia/README.md)

### docs/gcc/

- [README.md](docs/gcc/README.md)

### docs/gcc/docs/

- [00-portada-y-licencia.md](docs/gcc/docs/00-portada-y-licencia.md)
- [01-lenguajes-soportados.md](docs/gcc/docs/01-lenguajes-soportados.md)
- [02-estandares-lenguaje.md](docs/gcc/docs/02-estandares-lenguaje.md)
- [03-opciones-linea-ordenes-intro.md](docs/gcc/docs/03-opciones-linea-ordenes-intro.md)
- [04-resumen-opciones-primera-parte.md](docs/gcc/docs/04-resumen-opciones-primera-parte.md)
- [05-guia-practica-c23-gcc.md](docs/gcc/docs/05-guia-practica-c23-gcc.md)
- [06-diagnosticos-y-advertencias.md](docs/gcc/docs/06-diagnosticos-y-advertencias.md)
- [07-analizador-estatico.md](docs/gcc/docs/07-analizador-estatico.md)
- [08-depuracion-y-optimizacion.md](docs/gcc/docs/08-depuracion-y-optimizacion.md)
- [09-instrumentacion-cobertura-endurecimiento.md](docs/gcc/docs/09-instrumentacion-cobertura-endurecimiento.md)
- [10-preprocesador-y-dependencias.md](docs/gcc/docs/10-preprocesador-y-dependencias.md)
- [11-ensamblador-y-enlazador.md](docs/gcc/docs/11-ensamblador-y-enlazador.md)
- [12-directorios-sysroot-busqueda.md](docs/gcc/docs/12-directorios-sysroot-busqueda.md)
- [13-convenciones-generacion-codigo.md](docs/gcc/docs/13-convenciones-generacion-codigo.md)
- [14-desarrollador-y-objetivos.md](docs/gcc/docs/14-desarrollador-y-objetivos.md)
- [15-fases-y-sufijos.md](docs/gcc/docs/15-fases-y-sufijos.md)
- [16-seleccion-lenguaje-x.md](docs/gcc/docs/16-seleccion-lenguaje-x.md)
- [17-detener-cadena-c-s-e.md](docs/gcc/docs/17-detener-cadena-c-s-e.md)
- [18-salidas-dumpbase-dumpdir.md](docs/gcc/docs/18-salidas-dumpbase-dumpdir.md)
- [19-verbose-help-wrapper-atfile.md](docs/gcc/docs/19-verbose-help-wrapper-atfile.md)
- [20-compilar-cpp.md](docs/gcc/docs/20-compilar-cpp.md)
- [21-dialecto-c-ansi-std.md](docs/gcc/docs/21-dialecto-c-ansi-std.md)
- [22-estandares-c-gnu.md](docs/gcc/docs/22-estandares-c-gnu.md)
- [23-keywords-builtins-hosted-freestanding.md](docs/gcc/docs/23-keywords-builtins-hosted-freestanding.md)
- [24-inline-extensiones-dependencias.md](docs/gcc/docs/24-inline-extensiones-dependencias.md)
- [25-signedness-flex-arrays-sso.md](docs/gcc/docs/25-signedness-flex-arrays-sso.md)
- [90-glosario-tecnico.md](docs/gcc/docs/90-glosario-tecnico.md)
- [README.md](docs/gcc/docs/README.md)

### docs/gcc/entregas/

- [entrega-02.md](docs/gcc/entregas/entrega-02.md)
- [entrega-03.md](docs/gcc/entregas/entrega-03.md)
- [entrega-04.md](docs/gcc/entregas/entrega-04.md)
- [entrega-05.md](docs/gcc/entregas/entrega-05.md)
- [entrega-06.md](docs/gcc/entregas/entrega-06.md)
- [entrega-07.md](docs/gcc/entregas/entrega-07.md)
- [entrega-08.md](docs/gcc/entregas/entrega-08.md)
- [entrega-09.md](docs/gcc/entregas/entrega-09.md)
- [entrega-10.md](docs/gcc/entregas/entrega-10.md)
- [entrega-11.md](docs/gcc/entregas/entrega-11.md)
- [README.md](docs/gcc/entregas/README.md)

### docs/gcc/meta/

- [changelog.md](docs/gcc/meta/changelog.md)
- [comparacion-16.1.0-16.2.0.md](docs/gcc/meta/comparacion-16.1.0-16.2.0.md)
- [informe-optimizacion.md](docs/gcc/meta/informe-optimizacion.md)
- [manifiesto-continuidad.md](docs/gcc/meta/manifiesto-continuidad.md)
- [protocolo-incorporacion.md](docs/gcc/meta/protocolo-incorporacion.md)
- [versiones-estables.md](docs/gcc/meta/versiones-estables.md)

### docs/gcc/nuevos/_pendientes/

- [readme.md](docs/gcc/nuevos/_pendientes/readme.md)

### docs/identidad/

- [07-xgnuped.md](docs/identidad/07-xgnuped.md)
- [08-trilobytes.md](docs/identidad/08-trilobytes.md)
- [09-dernel.md](docs/identidad/09-dernel.md)
- [10-host-guest.md](docs/identidad/10-host-guest.md)
- [11-root-dominios.md](docs/identidad/11-root-dominios.md)
- [12-usuario-alfa.md](docs/identidad/12-usuario-alfa.md)
- [README.md](docs/identidad/README.md)

### docs/init_pid1/

- [initKernelDeps-dinit.md](docs/init_pid1/initKernelDeps-dinit.md)
- [initKernelDeps-openrc.md](docs/init_pid1/initKernelDeps-openrc.md)
- [initKernelDeps-runit.md](docs/init_pid1/initKernelDeps-runit.md)
- [initKernelDeps-systemd.md](docs/init_pid1/initKernelDeps-systemd.md)
- [initKernelDeps-sysvinit.md](docs/init_pid1/initKernelDeps-sysvinit.md)
- [README.md](docs/init_pid1/README.md)

### docs/kernel/

- [CONFIG-F.md](docs/kernel/CONFIG-F.md)
- [CONFIG-G.md](docs/kernel/CONFIG-G.md)
- [CONFIG-H.md](docs/kernel/CONFIG-H.md)
- [CONFIG-I.md](docs/kernel/CONFIG-I.md)
- [CONFIG-J.md](docs/kernel/CONFIG-J.md)
- [CONFIG-K.md](docs/kernel/CONFIG-K.md)
- [CONFIG-L.md](docs/kernel/CONFIG-L.md)
- [CONFIG-M.md](docs/kernel/CONFIG-M.md)
- [CONFIG-N.md](docs/kernel/CONFIG-N.md)
- [CONFIG-O.md](docs/kernel/CONFIG-O.md)
- [CONFIG-P.md](docs/kernel/CONFIG-P.md)
- [CONFIG-Q.md](docs/kernel/CONFIG-Q.md)
- [CONFIG-R.md](docs/kernel/CONFIG-R.md)
- [CONFIG-S.md](docs/kernel/CONFIG-S.md)
- [CONFIG-T.md](docs/kernel/CONFIG-T.md)
- [CONFIG-U.md](docs/kernel/CONFIG-U.md)
- [CONFIG-V.md](docs/kernel/CONFIG-V.md)
- [CONFIG-W.md](docs/kernel/CONFIG-W.md)
- [CONFIG-X.md](docs/kernel/CONFIG-X.md)
- [CONFIG-Y.md](docs/kernel/CONFIG-Y.md)
- [CONFIG-Z.md](docs/kernel/CONFIG-Z.md)
- [config_0-9.md](docs/kernel/config_0-9.md)
- [config_a.md](docs/kernel/config_a.md)
- [config_b.md](docs/kernel/config_b.md)
- [config_c.md](docs/kernel/config_c.md)
- [config_d.md](docs/kernel/config_d.md)
- [config_e.md](docs/kernel/config_e.md)
- [init-pid1-kernel-capabilities.md](docs/kernel/init-pid1-kernel-capabilities.md)
- [README.md](docs/kernel/README.md)

### docs/kernel/superficies-expuestas/

- [README.md](docs/kernel/superficies-expuestas/README.md)

### docs/kernel/superficies-expuestas/linux-6.18.66/

- [glosario.md](docs/kernel/superficies-expuestas/linux-6.18.66/glosario.md)
- [README.md](docs/kernel/superficies-expuestas/linux-6.18.66/README.md)
- [registro.md](docs/kernel/superficies-expuestas/linux-6.18.66/registro.md)

### docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/

- [README.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/README.md)

### docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/

- [abi-index.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/abi-index.md)
- [abi-readme.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/abi-readme.md)
- [no_new_privs.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/no_new_privs.md)
- [seccomp-uapi.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/seccomp-uapi.md)
- [seccomp_filter.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/seccomp_filter.md)
- [syscall-32.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/syscall-32.md)
- [syscall-64.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/syscall-64.md)
- [uapi-index.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/es/uapi-index.md)

### docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/

- [abi-obsolete.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/abi-obsolete.md)
- [abi-removed.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/abi-removed.md)
- [abi-stable.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/abi-stable.md)
- [abi-testing.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/abi-testing.md)
- [include-uapi.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/include-uapi.md)
- [README.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/README.md)
- [userspace-api.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/userspace-api.md)
- [x86-uapi.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/inventarios/x86-uapi.md)

### docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/

- [constantes-tipos.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/constantes-tipos.md)
- [fichas-iniciales.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/fichas-iniciales.md)
- [fuentes-man-pages.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/fuentes-man-pages.md)
- [README.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/README.md)
- [referencia-01.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-01.md)
- [referencia-02.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-02.md)
- [referencia-03.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-03.md)
- [referencia-04.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-04.md)
- [referencia-05.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-05.md)
- [referencia-06.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-06.md)
- [referencia-07.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-07.md)
- [referencia-08.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-08.md)
- [referencia-09.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-09.md)
- [referencia-es.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/referencia-es.md)
- [tabla-i386.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/tabla-i386.md)
- [tabla-x86-64.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/tabla-x86-64.md)

### docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/

- [_llseek.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/_llseek.md)
- [accept.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/accept.md)
- [access.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/access.md)
- [acct.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/acct.md)
- [add_key.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/add_key.md)
- [adjtimex.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/adjtimex.md)
- [alarm.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/alarm.md)
- [arch_prctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/arch_prctl.md)
- [bdflush.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/bdflush.md)
- [bind.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/bind.md)
- [bpf.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/bpf.md)
- [brk.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/brk.md)
- [cachestat.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/cachestat.md)
- [capget.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/capget.md)
- [chdir.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/chdir.md)
- [chmod.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/chmod.md)
- [chown.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/chown.md)
- [chroot.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/chroot.md)
- [clock_getres.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/clock_getres.md)
- [clock_nanosleep.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/clock_nanosleep.md)
- [clone.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/clone.md)
- [close.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/close.md)
- [close_range.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/close_range.md)
- [connect.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/connect.md)
- [copy_file_range.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/copy_file_range.md)
- [create_module.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/create_module.md)
- [delete_module.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/delete_module.md)
- [dqblk.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/dqblk.md)
- [dqinfo.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/dqinfo.md)
- [dup.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/dup.md)
- [epoll_create.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_create.md)
- [epoll_ctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_ctl.md)
- [epoll_wait.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/epoll_wait.md)
- [eventfd.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/eventfd.md)
- [execve.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/execve.md)
- [execveat.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/execveat.md)
- [exit.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/exit.md)
- [exit_group.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/exit_group.md)
- [F_DUPFD.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_DUPFD.md)
- [F_GET_RW_HINT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_GET_RW_HINT.md)
- [F_GET_SEALS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_GET_SEALS.md)
- [F_GETDELEG.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_GETDELEG.md)
- [F_GETFD.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_GETFD.md)
- [F_GETFL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_GETFL.md)
- [F_GETLEASE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_GETLEASE.md)
- [F_GETPIPE_SZ.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_GETPIPE_SZ.md)
- [F_GETSIG.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_GETSIG.md)
- [F_NOTIFY.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/F_NOTIFY.md)
- [fallocate.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fallocate.md)
- [fanotify_init.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fanotify_init.md)
- [fanotify_mark.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fanotify_mark.md)
- [FAT_IOCTL_GET_VOLUME_ID.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FAT_IOCTL_GET_VOLUME_ID.md)
- [FAT_IOCTL_SET_ATTRIBUTES.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FAT_IOCTL_SET_ATTRIBUTES.md)
- [fcntl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl.md)
- [fcntl_locking.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fcntl_locking.md)
- [FICLONE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FICLONE.md)
- [FIDEDUPERANGE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FIDEDUPERANGE.md)
- [file_attr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/file_attr.md)
- [FIONREAD.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FIONREAD.md)
- [flock.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/flock.md)
- [fork.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fork.md)
- [fs_disk_quota.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fs_disk_quota.md)
- [FS_IOC_SETFLAGS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FS_IOC_SETFLAGS.md)
- [FS_IOC_SETFSLABEL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FS_IOC_SETFSLABEL.md)
- [fsconfig.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fsconfig.md)
- [fsmount.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fsmount.md)
- [fsopen.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fsopen.md)
- [fspick.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fspick.md)
- [fsync.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/fsync.md)
- [futex.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/futex.md)
- [FUTEX_CMP_REQUEUE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_CMP_REQUEUE.md)
- [FUTEX_CMP_REQUEUE_PI.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_CMP_REQUEUE_PI.md)
- [FUTEX_FD.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_FD.md)
- [FUTEX_LOCK_PI.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_LOCK_PI.md)
- [FUTEX_LOCK_PI2.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_LOCK_PI2.md)
- [FUTEX_REQUEUE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_REQUEUE.md)
- [FUTEX_TRYLOCK_PI.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_TRYLOCK_PI.md)
- [FUTEX_UNLOCK_PI.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_UNLOCK_PI.md)
- [FUTEX_WAIT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_WAIT.md)
- [FUTEX_WAIT_BITSET.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_WAIT_BITSET.md)
- [FUTEX_WAIT_REQUEUE_PI.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_WAIT_REQUEUE_PI.md)
- [futex_waitv.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/futex_waitv.md)
- [FUTEX_WAKE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_WAKE.md)
- [FUTEX_WAKE_OP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/FUTEX_WAKE_OP.md)
- [futimesat.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/futimesat.md)
- [get_kernel_syms.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/get_kernel_syms.md)
- [get_mempolicy.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/get_mempolicy.md)
- [get_robust_list.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/get_robust_list.md)
- [getcpu.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getcpu.md)
- [getcwd.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getcwd.md)
- [getdents.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getdents.md)
- [getdomainname.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getdomainname.md)
- [getgid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getgid.md)
- [getgroups.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getgroups.md)
- [gethostname.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/gethostname.md)
- [getitimer.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getitimer.md)
- [getpeername.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getpeername.md)
- [getpid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getpid.md)
- [getpriority.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getpriority.md)
- [getrandom.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getrandom.md)
- [getresuid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getresuid.md)
- [getrlimit.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getrlimit.md)
- [getrusage.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getrusage.md)
- [getsid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getsid.md)
- [getsockname.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockname.md)
- [getsockopt.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getsockopt.md)
- [gettid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/gettid.md)
- [gettimeofday.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/gettimeofday.md)
- [getuid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getuid.md)
- [getxattr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/getxattr.md)
- [idle.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/idle.md)
- [in_pktinfo.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/in_pktinfo.md)
- [init_module.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/init_module.md)
- [inotify_add_watch.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/inotify_add_watch.md)
- [inotify_init.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/inotify_init.md)
- [inotify_rm_watch.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/inotify_rm_watch.md)
- [io_cancel.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/io_cancel.md)
- [io_destroy.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/io_destroy.md)
- [io_getevents.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/io_getevents.md)
- [io_setup.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/io_setup.md)
- [io_submit.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/io_submit.md)
- [ioctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl.md)
- [ioctl_eventpoll.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_eventpoll.md)
- [ioctl_fsmap.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_fsmap.md)
- [ioctl_kd.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_kd.md)
- [ioctl_vt.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ioctl_vt.md)
- [ioperm.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ioperm.md)
- [iopl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/iopl.md)
- [ioprio_set.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ioprio_set.md)
- [IP_ADD_MEMBERSHIP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_ADD_MEMBERSHIP.md)
- [IP_ADD_SOURCE_MEMBERSHIP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_ADD_SOURCE_MEMBERSHIP.md)
- [IP_BIND_ADDRESS_NO_PORT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_BIND_ADDRESS_NO_PORT.md)
- [IP_BLOCK_SOURCE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_BLOCK_SOURCE.md)
- [IP_DROP_MEMBERSHIP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_DROP_MEMBERSHIP.md)
- [IP_DROP_SOURCE_MEMBERSHIP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_DROP_SOURCE_MEMBERSHIP.md)
- [IP_FREEBIND.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_FREEBIND.md)
- [IP_HDRINCL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_HDRINCL.md)
- [IP_LOCAL_PORT_RANGE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_LOCAL_PORT_RANGE.md)
- [ip_mreq_source.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ip_mreq_source.md)
- [ip_mreqn.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ip_mreqn.md)
- [IP_MSFILTER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_MSFILTER.md)
- [IP_MTU.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_MTU.md)
- [IP_MTU_DISCOVER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_MTU_DISCOVER.md)
- [IP_MULTICAST_ALL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_MULTICAST_ALL.md)
- [IP_MULTICAST_IF.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_MULTICAST_IF.md)
- [IP_MULTICAST_LOOP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_MULTICAST_LOOP.md)
- [IP_MULTICAST_TTL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_MULTICAST_TTL.md)
- [IP_NODEFRAG.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_NODEFRAG.md)
- [IP_OPTIONS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_OPTIONS.md)
- [IP_PASSSEC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_PASSSEC.md)
- [IP_PKTINFO.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_PKTINFO.md)
- [IP_RECVERR.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_RECVERR.md)
- [IP_RECVOPTS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_RECVOPTS.md)
- [IP_RECVORIGDSTADDR.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_RECVORIGDSTADDR.md)
- [IP_RECVTOS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_RECVTOS.md)
- [IP_RECVTTL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_RECVTTL.md)
- [IP_RETOPTS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_RETOPTS.md)
- [IP_ROUTER_ALERT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_ROUTER_ALERT.md)
- [IP_TOS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_TOS.md)
- [IP_TRANSPARENT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_TRANSPARENT.md)
- [IP_TTL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_TTL.md)
- [IP_UNBLOCK_SOURCE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IP_UNBLOCK_SOURCE.md)
- [ipc.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ipc.md)
- [IPPROTO_IP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPPROTO_IP.md)
- [IPPROTO_IPV6.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPPROTO_IPV6.md)
- [IPV6_ADD_MEMBERSHIP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_ADD_MEMBERSHIP.md)
- [IPV6_ADDRFORM.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_ADDRFORM.md)
- [IPV6_MTU.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_MTU.md)
- [IPV6_MTU_DISCOVER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_MTU_DISCOVER.md)
- [IPV6_MULTICAST_HOPS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_MULTICAST_HOPS.md)
- [IPV6_MULTICAST_IF.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_MULTICAST_IF.md)
- [IPV6_MULTICAST_LOOP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_MULTICAST_LOOP.md)
- [IPV6_RECVERR.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_RECVERR.md)
- [IPV6_RECVPKTINFO.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_RECVPKTINFO.md)
- [IPV6_ROUTER_ALERT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_ROUTER_ALERT.md)
- [IPV6_RTHDR.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_RTHDR.md)
- [IPV6_UNICAST_HOPS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_UNICAST_HOPS.md)
- [IPV6_V6ONLY.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/IPV6_V6ONLY.md)
- [kcmp.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/kcmp.md)
- [kexec_load.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/kexec_load.md)
- [keyctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/keyctl.md)
- [KEYCTL_ASSUME_AUTHORITY.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_ASSUME_AUTHORITY.md)
- [KEYCTL_CHOWN.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_CHOWN.md)
- [KEYCTL_CLEAR.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_CLEAR.md)
- [KEYCTL_DESCRIBE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_DESCRIBE.md)
- [KEYCTL_DH_COMPUTE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_DH_COMPUTE.md)
- [KEYCTL_GET_KEYRING_ID.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_GET_KEYRING_ID.md)
- [KEYCTL_GET_PERSISTENT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_GET_PERSISTENT.md)
- [KEYCTL_GET_SECURITY.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_GET_SECURITY.md)
- [KEYCTL_INSTANTIATE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_INSTANTIATE.md)
- [KEYCTL_INVALIDATE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_INVALIDATE.md)
- [KEYCTL_JOIN_SESSION_KEYRING.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_JOIN_SESSION_KEYRING.md)
- [KEYCTL_LINK.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_LINK.md)
- [KEYCTL_READ.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_READ.md)
- [KEYCTL_RESTRICT_KEYRING.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_RESTRICT_KEYRING.md)
- [KEYCTL_REVOKE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_REVOKE.md)
- [KEYCTL_SEARCH.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_SEARCH.md)
- [KEYCTL_SESSION_TO_PARENT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_SESSION_TO_PARENT.md)
- [KEYCTL_SET_REQKEY_KEYRING.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_SET_REQKEY_KEYRING.md)
- [KEYCTL_SET_TIMEOUT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_SET_TIMEOUT.md)
- [KEYCTL_SETPERM.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_SETPERM.md)
- [KEYCTL_UNLINK.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_UNLINK.md)
- [KEYCTL_UPDATE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/KEYCTL_UPDATE.md)
- [kill.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/kill.md)
- [landlock_add_rule.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/landlock_add_rule.md)
- [landlock_create_ruleset.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/landlock_create_ruleset.md)
- [landlock_restrict_self.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/landlock_restrict_self.md)
- [link.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/link.md)
- [listen.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/listen.md)
- [listmount.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/listmount.md)
- [listxattr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/listxattr.md)
- [lookup_dcookie.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/lookup_dcookie.md)
- [lseek.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/lseek.md)
- [madvise.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/madvise.md)
- [mbind.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mbind.md)
- [membarrier.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/membarrier.md)
- [memfd_create.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/memfd_create.md)
- [memfd_secret.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/memfd_secret.md)
- [metodo.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/metodo.md)
- [migrate_pages.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/migrate_pages.md)
- [mincore.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mincore.md)
- [mkdir.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mkdir.md)
- [mknod.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mknod.md)
- [mlock.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mlock.md)
- [mmap.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap.md)
- [mmap2.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mmap2.md)
- [modify_ldt.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/modify_ldt.md)
- [mount.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mount.md)
- [mount_attr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mount_attr.md)
- [mount_setattr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mount_setattr.md)
- [move_mount.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/move_mount.md)
- [move_pages.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/move_pages.md)
- [mprotect.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mprotect.md)
- [mq_getsetattr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mq_getsetattr.md)
- [mq_notify.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mq_notify.md)
- [mq_open.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mq_open.md)
- [mq_receive.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mq_receive.md)
- [mq_send.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mq_send.md)
- [mq_unlink.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mq_unlink.md)
- [mremap.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/mremap.md)
- [msgctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/msgctl.md)
- [msgget.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/msgget.md)
- [msgop.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/msgop.md)
- [msync.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/msync.md)
- [nanosleep.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/nanosleep.md)
- [nfsservctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/nfsservctl.md)
- [nice.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/nice.md)
- [NS_GET_NSTYPE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/NS_GET_NSTYPE.md)
- [NS_GET_OWNER_UID.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/NS_GET_OWNER_UID.md)
- [NS_GET_USERNS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/NS_GET_USERNS.md)
- [open.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/open.md)
- [open_by_handle_at.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/open_by_handle_at.md)
- [open_how.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/open_how.md)
- [open_tree.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/open_tree.md)
- [openat2.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/openat2.md)
- [PAGEMAP_SCAN.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PAGEMAP_SCAN.md)
- [pause.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/pause.md)
- [perf_event_open.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/perf_event_open.md)
- [personality.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/personality.md)
- [pidfd_getfd.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/pidfd_getfd.md)
- [pidfd_open.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/pidfd_open.md)
- [pidfd_send_signal.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/pidfd_send_signal.md)
- [pipe.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/pipe.md)
- [pivot_root.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/pivot_root.md)
- [pkey_alloc.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/pkey_alloc.md)
- [poll.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/poll.md)
- [posix_fadvise.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/posix_fadvise.md)
- [PR_CAP_AMBIENT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_CAP_AMBIENT.md)
- [PR_CAP_AMBIENT_CLEAR_ALL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_CAP_AMBIENT_CLEAR_ALL.md)
- [PR_CAP_AMBIENT_IS_SET.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_CAP_AMBIENT_IS_SET.md)
- [PR_CAP_AMBIENT_LOWER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_CAP_AMBIENT_LOWER.md)
- [PR_CAP_AMBIENT_RAISE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_CAP_AMBIENT_RAISE.md)
- [PR_CAPBSET_DROP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_CAPBSET_DROP.md)
- [PR_CAPBSET_READ.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_CAPBSET_READ.md)
- [PR_FUTEX_HASH.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_FUTEX_HASH.md)
- [PR_FUTEX_HASH_GET_SLOTS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_FUTEX_HASH_GET_SLOTS.md)
- [PR_FUTEX_HASH_SET_SLOTS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_FUTEX_HASH_SET_SLOTS.md)
- [PR_GET_AUXV.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_AUXV.md)
- [PR_GET_CHILD_SUBREAPER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_CHILD_SUBREAPER.md)
- [PR_GET_DUMPABLE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_DUMPABLE.md)
- [PR_GET_ENDIAN.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_ENDIAN.md)
- [PR_GET_FP_MODE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_FP_MODE.md)
- [PR_GET_FPEMU.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_FPEMU.md)
- [PR_GET_FPEXC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_FPEXC.md)
- [PR_GET_IO_FLUSHER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_IO_FLUSHER.md)
- [PR_GET_KEEPCAPS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_KEEPCAPS.md)
- [PR_GET_MDWE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_MDWE.md)
- [PR_GET_NO_NEW_PRIVS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_NO_NEW_PRIVS.md)
- [PR_GET_PDEATHSIG.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_PDEATHSIG.md)
- [PR_GET_SECCOMP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_SECCOMP.md)
- [PR_GET_SECUREBITS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_SECUREBITS.md)
- [PR_GET_SPECULATION_CTRL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_SPECULATION_CTRL.md)
- [PR_GET_TAGGED_ADDR_CTRL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_TAGGED_ADDR_CTRL.md)
- [PR_GET_THP_DISABLE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_THP_DISABLE.md)
- [PR_GET_TID_ADDRESS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_TID_ADDRESS.md)
- [PR_GET_TIMERSLACK.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_TIMERSLACK.md)
- [PR_GET_TIMING.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_TIMING.md)
- [PR_GET_TSC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_TSC.md)
- [PR_GET_UNALIGN.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_GET_UNALIGN.md)
- [PR_MCE_KILL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_MCE_KILL.md)
- [PR_MCE_KILL_CLEAR.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_MCE_KILL_CLEAR.md)
- [PR_MCE_KILL_GET.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_MCE_KILL_GET.md)
- [PR_MCE_KILL_SET.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_MCE_KILL_SET.md)
- [PR_MPX_ENABLE_MANAGEMENT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_MPX_ENABLE_MANAGEMENT.md)
- [PR_PAC_RESET_KEYS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_PAC_RESET_KEYS.md)
- [PR_RISCV_SET_ICACHE_FLUSH_CTX.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_RISCV_SET_ICACHE_FLUSH_CTX.md)
- [PR_SET_CHILD_SUBREAPER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_CHILD_SUBREAPER.md)
- [PR_SET_DUMPABLE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_DUMPABLE.md)
- [PR_SET_ENDIAN.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_ENDIAN.md)
- [PR_SET_FP_MODE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_FP_MODE.md)
- [PR_SET_FPEMU.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_FPEMU.md)
- [PR_SET_FPEXC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_FPEXC.md)
- [PR_SET_IO_FLUSHER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_IO_FLUSHER.md)
- [PR_SET_KEEPCAPS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_KEEPCAPS.md)
- [PR_SET_MDWE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MDWE.md)
- [PR_SET_MM.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM.md)
- [PR_SET_MM_ARG_START.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_ARG_START.md)
- [PR_SET_MM_AUXV.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_AUXV.md)
- [PR_SET_MM_BRK.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_BRK.md)
- [PR_SET_MM_EXE_FILE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_EXE_FILE.md)
- [PR_SET_MM_MAP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_MAP.md)
- [PR_SET_MM_START_BRK.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_START_BRK.md)
- [PR_SET_MM_START_CODE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_START_CODE.md)
- [PR_SET_MM_START_DATA.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_START_DATA.md)
- [PR_SET_MM_START_STACK.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_MM_START_STACK.md)
- [PR_SET_NAME.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_NAME.md)
- [PR_SET_NO_NEW_PRIVS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_NO_NEW_PRIVS.md)
- [PR_SET_PDEATHSIG.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_PDEATHSIG.md)
- [PR_SET_PTRACER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_PTRACER.md)
- [PR_SET_SECCOMP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_SECCOMP.md)
- [PR_SET_SECUREBITS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_SECUREBITS.md)
- [PR_SET_SPECULATION_CTRL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_SPECULATION_CTRL.md)
- [PR_SET_SYSCALL_USER_DISPATCH.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_SYSCALL_USER_DISPATCH.md)
- [PR_SET_TAGGED_ADDR_CTRL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_TAGGED_ADDR_CTRL.md)
- [PR_SET_THP_DISABLE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_THP_DISABLE.md)
- [PR_SET_TIMERSLACK.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_TIMERSLACK.md)
- [PR_SET_TIMING.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_TIMING.md)
- [PR_SET_TSC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_TSC.md)
- [PR_SET_UNALIGN.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_UNALIGN.md)
- [PR_SET_VMA.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SET_VMA.md)
- [PR_SVE_GET_VL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SVE_GET_VL.md)
- [PR_SVE_SET_VL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_SVE_SET_VL.md)
- [PR_TASK_PERF_EVENTS_DISABLE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/PR_TASK_PERF_EVENTS_DISABLE.md)
- [prctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/prctl.md)
- [pread.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/pread.md)
- [process_madvise.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/process_madvise.md)
- [process_vm_readv.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/process_vm_readv.md)
- [ptrace.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ptrace.md)
- [Q_GETFMT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_GETFMT.md)
- [Q_GETINFO.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_GETINFO.md)
- [Q_GETNEXTQUOTA.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_GETNEXTQUOTA.md)
- [Q_GETQUOTA.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_GETQUOTA.md)
- [Q_GETSTATS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_GETSTATS.md)
- [Q_QUOTAOFF.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_QUOTAOFF.md)
- [Q_QUOTAON.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_QUOTAON.md)
- [Q_SETINFO.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_SETINFO.md)
- [Q_SETQUOTA.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_SETQUOTA.md)
- [Q_SYNC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_SYNC.md)
- [Q_XGETNEXTQUOTA.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XGETNEXTQUOTA.md)
- [Q_XGETQSTAT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XGETQSTAT.md)
- [Q_XGETQSTATV.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XGETQSTATV.md)
- [Q_XGETQUOTA.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XGETQUOTA.md)
- [Q_XQUOTAOFF.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XQUOTAOFF.md)
- [Q_XQUOTAON.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XQUOTAON.md)
- [Q_XQUOTARM.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XQUOTARM.md)
- [Q_XQUOTASYNC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XQUOTASYNC.md)
- [Q_XSETQLIM.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/Q_XSETQLIM.md)
- [query_module.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/query_module.md)
- [quotactl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/quotactl.md)
- [read.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/read.md)
- [readahead.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/readahead.md)
- [readdir.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/readdir.md)
- [readlink.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/readlink.md)
- [README.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md)
- [readv.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/readv.md)
- [reboot.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/reboot.md)
- [recv.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/recv.md)
- [recvmmsg.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/recvmmsg.md)
- [remap_file_pages.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/remap_file_pages.md)
- [removexattr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/removexattr.md)
- [rename.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/rename.md)
- [request_key.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/request_key.md)
- [restart_syscall.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/restart_syscall.md)
- [rmdir.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/rmdir.md)
- [rt_sigqueueinfo.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/rt_sigqueueinfo.md)
- [sched_get_priority_max.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_get_priority_max.md)
- [sched_rr_get_interval.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_rr_get_interval.md)
- [sched_setaffinity.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_setaffinity.md)
- [sched_setattr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_setattr.md)
- [sched_setparam.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_setparam.md)
- [sched_setscheduler.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_setscheduler.md)
- [sched_yield.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sched_yield.md)
- [seccomp.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/seccomp.md)
- [select.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/select.md)
- [semctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/semctl.md)
- [semget.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/semget.md)
- [semop.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/semop.md)
- [send.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/send.md)
- [sendfile.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sendfile.md)
- [sendmmsg.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sendmmsg.md)
- [set_mempolicy.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/set_mempolicy.md)
- [set_thread_area.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/set_thread_area.md)
- [set_tid_address.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/set_tid_address.md)
- [setfsgid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setfsgid.md)
- [setfsuid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setfsuid.md)
- [setgid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setgid.md)
- [setns.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setns.md)
- [setpgid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setpgid.md)
- [setresuid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setresuid.md)
- [setreuid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setreuid.md)
- [setsid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setsid.md)
- [setuid.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setuid.md)
- [setxattr.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/setxattr.md)
- [sgetmask.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sgetmask.md)
- [shmctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/shmctl.md)
- [shmget.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/shmget.md)
- [shmop.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/shmop.md)
- [shutdown.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/shutdown.md)
- [sigaction.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sigaction.md)
- [sigaltstack.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sigaltstack.md)
- [signal.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/signal.md)
- [signalfd.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/signalfd.md)
- [sigpending.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sigpending.md)
- [sigprocmask.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sigprocmask.md)
- [sigreturn.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sigreturn.md)
- [sigsuspend.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sigsuspend.md)
- [sigwaitinfo.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sigwaitinfo.md)
- [SO_PEERSEC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/SO_PEERSEC.md)
- [socket.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/socket.md)
- [socketcall.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/socketcall.md)
- [socketpair.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/socketpair.md)
- [splice.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/splice.md)
- [stat.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/stat.md)
- [statfs.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/statfs.md)
- [statmount.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/statmount.md)
- [statx.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/statx.md)
- [stime.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/stime.md)
- [swapon.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/swapon.md)
- [symlink.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/symlink.md)
- [sync.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sync.md)
- [sync_file_range.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sync_file_range.md)
- [sysctl.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sysctl.md)
- [sysfs.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sysfs.md)
- [sysinfo.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/sysinfo.md)
- [syslog.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/syslog.md)
- [TCSBRK.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TCSBRK.md)
- [TCSETS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TCSETS.md)
- [TCXONC.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TCXONC.md)
- [tee.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/tee.md)
- [time.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/time.md)
- [timer_create.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/timer_create.md)
- [timer_delete.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/timer_delete.md)
- [timer_getoverrun.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/timer_getoverrun.md)
- [timer_settime.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/timer_settime.md)
- [timerfd_create.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/timerfd_create.md)
- [times.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/times.md)
- [TIOCCONS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCCONS.md)
- [TIOCEXCL.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCEXCL.md)
- [TIOCLINUX.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCLINUX.md)
- [TIOCMSET.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCMSET.md)
- [TIOCPKT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCPKT.md)
- [TIOCSCTTY.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCSCTTY.md)
- [TIOCSETD.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCSETD.md)
- [TIOCSLCKTRMIOS.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCSLCKTRMIOS.md)
- [TIOCSPGRP.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCSPGRP.md)
- [TIOCSSOFTCAR.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCSSOFTCAR.md)
- [TIOCSTI.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCSTI.md)
- [TIOCSWINSZ.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCSWINSZ.md)
- [TIOCTTYGSTRUCT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/TIOCTTYGSTRUCT.md)
- [tkill.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/tkill.md)
- [truncate.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/truncate.md)
- [UFFDIO_API.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_API.md)
- [UFFDIO_CONTINUE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_CONTINUE.md)
- [UFFDIO_COPY.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_COPY.md)
- [UFFDIO_MOVE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_MOVE.md)
- [UFFDIO_POISON.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_POISON.md)
- [UFFDIO_REGISTER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_REGISTER.md)
- [UFFDIO_RWPROTECT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_RWPROTECT.md)
- [UFFDIO_SET_MODE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_SET_MODE.md)
- [UFFDIO_UNREGISTER.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_UNREGISTER.md)
- [UFFDIO_WAKE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_WAKE.md)
- [UFFDIO_WRITEPROTECT.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_WRITEPROTECT.md)
- [UFFDIO_ZEROPAGE.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/UFFDIO_ZEROPAGE.md)
- [umask.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/umask.md)
- [umount.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/umount.md)
- [uname.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/uname.md)
- [unimplemented.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/unimplemented.md)
- [unlink.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/unlink.md)
- [unshare.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/unshare.md)
- [uretprobe.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/uretprobe.md)
- [uselib.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/uselib.md)
- [userfaultfd.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/userfaultfd.md)
- [ustat.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/ustat.md)
- [utime.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/utime.md)
- [utimensat.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/utimensat.md)
- [VFAT_IOCTL_READDIR_BOTH.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/VFAT_IOCTL_READDIR_BOTH.md)
- [vfork.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/vfork.md)
- [vhangup.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/vhangup.md)
- [vm86.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/vm86.md)
- [vmsplice.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/vmsplice.md)
- [wait.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/wait.md)
- [wait4.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/wait4.md)
- [write.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/write.md)

### docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/

- [cotejo-directo-001.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-001.md)
- [cotejo-directo-002.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-002.md)
- [cotejo-directo-003.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-003.md)
- [cotejo-directo-004.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-004.md)
- [cotejo-directo-005.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-005.md)
- [cotejo-directo-006.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-006.md)
- [cotejo-directo-007.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-007.md)
- [cotejo-directo-008.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-008.md)
- [cotejo-directo-009.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-009.md)
- [cotejo-directo-010.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-010.md)
- [cotejo-directo-011.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-011.md)
- [cotejo-directo-012.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-012.md)
- [cotejo-directo-013.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-013.md)
- [cotejo-directo-014.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-014.md)
- [cotejo-directo-015.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-015.md)
- [cotejo-directo-016.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-016.md)
- [cotejo-directo-017.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-017.md)
- [cotejo-directo-018.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-018.md)
- [cotejo-directo-019.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-019.md)
- [cotejo-directo-020.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-020.md)
- [cotejo-directo-021.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-021.md)
- [cotejo-directo-022.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-022.md)
- [cotejo-directo-023.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-023.md)
- [cotejo-directo-024.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-024.md)
- [cotejo-directo-025.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-025.md)
- [cotejo-directo-026.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-026.md)
- [cotejo-directo-027.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-027.md)
- [cotejo-directo-028.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-028.md)
- [cotejo-directo-029.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-029.md)
- [cotejo-directo-030.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-030.md)
- [cotejo-directo-031.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-031.md)
- [cotejo-directo-032.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-032.md)
- [cotejo-directo-033.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-033.md)
- [cotejo-directo-034.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-034.md)
- [cotejo-directo-035.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-035.md)
- [cotejo-directo-036.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-036.md)
- [cotejo-directo-037.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-037.md)
- [cotejo-directo-038.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-038.md)
- [cotejo-directo-039.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-039.md)
- [cotejo-directo-040.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-040.md)
- [cotejo-directo-041.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-041.md)
- [cotejo-directo-042.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-042.md)
- [cotejo-directo-043.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-043.md)
- [cotejo-directo-044.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-044.md)
- [cotejo-directo-045.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-045.md)
- [cotejo-directo-046.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-046.md)
- [cotejo-directo-047.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-047.md)
- [cotejo-directo-048.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-048.md)
- [cotejo-directo-049.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-049.md)
- [cotejo-directo-050.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-050.md)
- [cotejo-directo-051.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-051.md)
- [cotejo-directo-052.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-052.md)
- [cotejo-directo-053.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-053.md)
- [cotejo-directo-054.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-054.md)
- [cotejo-directo-055.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-055.md)
- [cotejo-directo-056.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-056.md)
- [cotejo-directo-057.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-057.md)
- [cotejo-directo-058.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-058.md)
- [cotejo-directo-059.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-059.md)
- [cotejo-directo-060.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-060.md)
- [cotejo-directo-061.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-061.md)
- [cotejo-directo-062.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-062.md)
- [cotejo-directo-063.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-063.md)
- [cotejo-directo-064.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-064.md)
- [cotejo-directo-065.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-065.md)
- [cotejo-directo-066.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-066.md)
- [cotejo-directo-067.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-067.md)
- [cotejo-directo-068.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-068.md)
- [cotejo-directo-069.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-069.md)
- [cotejo-directo-070.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-070.md)
- [cotejo-directo-071.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-071.md)
- [cotejo-directo-072.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-072.md)
- [cotejo-directo-073.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-073.md)
- [cotejo-directo-074.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-074.md)
- [cotejo-directo-075.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-075.md)
- [cotejo-directo-076.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-076.md)
- [cotejo-directo-077.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-077.md)
- [cotejo-directo-078.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-078.md)
- [cotejo-directo-079.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-079.md)
- [cotejo-directo-080.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-080.md)
- [cotejo-directo-081.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-081.md)
- [cotejo-directo-082.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-082.md)
- [cotejo-directo-083.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-083.md)
- [cotejo-directo-084.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-084.md)
- [cotejo-directo-085.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-085.md)
- [cotejo-directo-086.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-086.md)
- [cotejo-directo-087.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-087.md)
- [cotejo-directo-088.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-088.md)
- [cotejo-directo-089.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-089.md)
- [cotejo-directo-090.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-090.md)
- [cotejo-directo-091.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-091.md)
- [cotejo-directo-092.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-092.md)
- [cotejo-directo-093.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-093.md)
- [cotejo-directo-094.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-094.md)
- [cotejo-directo-095.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-095.md)
- [cotejo-directo-096.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-096.md)
- [cotejo-directo-097.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-097.md)
- [cotejo-directo-098.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-098.md)
- [cotejo-directo-099.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-099.md)
- [cotejo-directo-100.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-100.md)
- [cotejo-directo-101.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-101.md)
- [cotejo-directo-102.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-102.md)
- [cotejo-directo-103.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-103.md)
- [cotejo-directo-104.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-104.md)
- [cotejo-directo-105.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-105.md)
- [cotejo-directo-106.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-106.md)
- [cotejo-directo-107.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-107.md)
- [cotejo-directo-108.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-108.md)
- [cotejo-directo-109.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-109.md)
- [cotejo-directo-110.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-110.md)
- [cotejo-directo-111.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-111.md)
- [cotejo-directo-112.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-112.md)
- [cotejo-directo-113.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-113.md)
- [cotejo-directo-114.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-114.md)
- [cotejo-directo-115.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-115.md)
- [cotejo-directo-116.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-116.md)
- [cotejo-directo-117.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-117.md)
- [cotejo-directo-118.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-118.md)
- [cotejo-directo-119.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo-119.md)
- [cotejo-directo.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/cotejo-directo.md)
- [perf_event_open-parcial.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/perf_event_open-parcial.md)
- [README.md](docs/kernel/superficies-expuestas/linux-6.18.66/interfaz-externa/syscalls/manual-es/auditoria-semantica/README.md)

### docs/kernel/superficies-expuestas/linux-7.3.10/

- [inventario.md](docs/kernel/superficies-expuestas/linux-7.3.10/inventario.md)
- [man-pages.md](docs/kernel/superficies-expuestas/linux-7.3.10/man-pages.md)
- [README.md](docs/kernel/superficies-expuestas/linux-7.3.10/README.md)
- [syscalls.md](docs/kernel/superficies-expuestas/linux-7.3.10/syscalls.md)

### docs/kernel/superficies-expuestas/linux-7.3.10/manual-es/

- [F_CREATED_QUERY.md](docs/kernel/superficies-expuestas/linux-7.3.10/manual-es/F_CREATED_QUERY.md)
- [F_DUPFD_QUERY.md](docs/kernel/superficies-expuestas/linux-7.3.10/manual-es/F_DUPFD_QUERY.md)
- [file_getattr.md](docs/kernel/superficies-expuestas/linux-7.3.10/manual-es/file_getattr.md)
- [file_setattr.md](docs/kernel/superficies-expuestas/linux-7.3.10/manual-es/file_setattr.md)

### docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/

- [acceso-entre-procesos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/acceso-entre-procesos.md)
- [almacenamiento-bloques.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/almacenamiento-bloques.md)
- [almacenamiento-cciss-ufs-opal.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/almacenamiento-cciss-ufs-opal.md)
- [alsa-control-seq-firewire.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/alsa-control-seq-firewire.md)
- [amd-apml-hsmp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/amd-apml-hsmp.md)
- [amd-pmf-energy-model.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/amd-pmf-energy-model.md)
- [apertura.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/apertura.md)
- [arranque-reboot-fpdt.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/arranque-reboot-fpdt.md)
- [atributos-y-fs.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/atributos-y-fs.md)
- [audioreach-flujo-dsp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/audioreach-flujo-dsp.md)
- [audioreach-topologia-qaif.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/audioreach-topologia-qaif.md)
- [audit.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/audit.md)
- [auditoria-referencial-001-059.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/auditoria-referencial-001-059.md)
- [baycom-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/baycom-retirada.md)
- [binfmt-misc-bpf.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/binfmt-misc-bpf.md)
- [binfmt-misc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/binfmt-misc.md)
- [block-queue-bcache-zram.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/block-queue-bcache-zram.md)
- [bluetooth-6lowpan.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bluetooth-6lowpan.md)
- [bluetooth-bnep-hidp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bluetooth-bnep-hidp.md)
- [bluetooth-hci-operaciones.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bluetooth-hci-operaciones.md)
- [bluetooth-mgmt-configuracion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bluetooth-mgmt-configuracion.md)
- [bluetooth-mgmt-contratos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bluetooth-mgmt-contratos.md)
- [bluetooth-smp-seguridad.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bluetooth-smp-seguridad.md)
- [bpf-af-xdp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-af-xdp.md)
- [bpf-arena-memoria.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-arena-memoria.md)
- [bpf-bpffs-autoridad.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-bpffs-autoridad.md)
- [bpf-btf-formato.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-btf-formato.md)
- [bpf-helpers.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-helpers.md)
- [bpf-mapas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-mapas.md)
- [bpf-programas-observacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-programas-observacion.md)
- [bpf-syscall.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-syscall.md)
- [bpf-tracing.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bpf-tracing.md)
- [bsg-pr-ioctl.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/bsg-pr-ioctl.md)
- [btrfs-remap.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/btrfs-remap.md)
- [cachefiles-ondemand-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/cachefiles-ondemand-retirada.md)
- [capability.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/capability.md)
- [capi-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/capi-retirada.md)
- [cec-direcciones-eventos-latencia.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/cec-direcciones-eventos-latencia.md)
- [char-retiradas-legacy.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/char-retiradas-legacy.md)
- [configfs-identidad-atributos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/configfs-identidad-atributos.md)
- [cpu-hibernacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/cpu-hibernacion.md)
- [credenciales-dumpability.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/credenciales-dumpability.md)
- [dax-cxl-control-regiones.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/dax-cxl-control-regiones.md)
- [delegaciones.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/delegaciones.md)
- [dmabuf-descriptores-sincronizacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/dmabuf-descriptores-sincronizacion.md)
- [dmabuf-estadisticas-observabilidad.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/dmabuf-estadisticas-observabilidad.md)
- [dmabuf-heaps-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/dmabuf-heaps-proveedores.md)
- [drbd-uapi-genetlink.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/drbd-uapi-genetlink.md)
- [dvb-documentacion-demux-frontend.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/dvb-documentacion-demux-frontend.md)
- [efs-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/efs-retirada.md)
- [elf-coredump.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/elf-coredump.md)
- [epoll-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/epoll-control.md)
- [epoll-espera.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/epoll-espera.md)
- [exec-identidad.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/exec-identidad.md)
- [f2fs-alias.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/f2fs-alias.md)
- [f2fs-sysfs-estado-y-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/f2fs-sysfs-estado-y-control.md)
- [fadvise-vfs.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/fadvise-vfs.md)
- [firmware-rsu-soc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/firmware-rsu-soc.md)
- [fscrypt-politica.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/fscrypt-politica.md)
- [fsverity-integridad.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/fsverity-integridad.md)
- [fuse.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/fuse.md)
- [fwctl-bnxt-integracion-rust-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/fwctl-bnxt-integracion-rust-proveedores.md)
- [fwctl-bnxt-rpc-dma.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/fwctl-bnxt-rpc-dma.md)
- [fwctl-documentacion-indices.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/fwctl-documentacion-indices.md)
- [fwctl-interfaz-generica-autoridad.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/fwctl-interfaz-generica-autoridad.md)
- [gpib-admision-vida.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/gpib-admision-vida.md)
- [gpib-promocion-uapi.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/gpib-promocion-uapi.md)
- [gpib-proveedores-bus.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/gpib-proveedores-bus.md)
- [gpib-proveedores-usb.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/gpib-proveedores-usb.md)
- [gpib-transferencias-estado.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/gpib-transferencias-estado.md)
- [gpio-admision-proxy.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/gpio-admision-proxy.md)
- [gpio-cdev-vida.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/gpio-cdev-vida.md)
- [guest-memfd-identidad-vistas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/guest-memfd-identidad-vistas.md)
- [i2c-identidad-recuperacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/i2c-identidad-recuperacion.md)
- [iio-buffer-vida.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/iio-buffer-vida.md)
- [iio-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/iio-proveedores.md)
- [iio-tipos-formatos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/iio-tipos-formatos.md)
- [intel-audio-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/intel-audio-proveedores.md)
- [io-uring-archivos-fijos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-archivos-fijos.md)
- [io-uring-bucle-bpf.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-bucle-bpf.md)
- [io-uring-cancelacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-cancelacion.md)
- [io-uring-cmd-consumidores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-cmd-consumidores.md)
- [io-uring-cmd-nvme.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-cmd-nvme.md)
- [io-uring-epoll-pipe-xattr.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-epoll-pipe-xattr.md)
- [io-uring-es-archivo.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-es-archivo.md)
- [io-uring-espera-tiempo.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-espera-tiempo.md)
- [io-uring-memoria-colas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-memoria-colas.md)
- [io-uring-operaciones-red.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-operaciones-red.md)
- [io-uring-poll-futex.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-poll-futex.md)
- [io-uring-recursos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-recursos.md)
- [io-uring-restricciones.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-restricciones.md)
- [io-uring-rutas-vfs.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-rutas-vfs.md)
- [io-uring-task-work.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-task-work.md)
- [io-uring-zcrx.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring-zcrx.md)
- [io-uring.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/io-uring.md)
- [ioctl-despacho.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ioctl-despacho.md)
- [ioctl-dispositivos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ioctl-dispositivos.md)
- [ioctl-fs-compat.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ioctl-fs-compat.md)
- [kho-liveupdate-transicion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/kho-liveupdate-transicion.md)
- [landlock.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/landlock.md)
- [liveupdate-sesiones-ioctl.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/liveupdate-sesiones-ioctl.md)
- [madvise-efectos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/madvise-efectos.md)
- [madvise-validacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/madvise-validacion.md)
- [mali-c55-control-capacidades.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/mali-c55-control-capacidades.md)
- [mali-c55-metadatos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/mali-c55-metadatos.md)
- [man-pages-lote-002.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-002.md)
- [man-pages-lote-003.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-003.md)
- [man-pages-lote-005.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-005.md)
- [man-pages-lote-006.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-006.md)
- [man-pages-lote-007.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-007.md)
- [man-pages-lote-008.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-008.md)
- [man-pages-lote-009.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-009.md)
- [man-pages-lote-010.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-010.md)
- [man-pages-lote-011.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-011.md)
- [man-pages-lote-012.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-012.md)
- [man-pages-lote-013.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-013.md)
- [man-pages-lote-014.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-014.md)
- [man-pages-lote-015.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-015.md)
- [man-pages-lote-016.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-016.md)
- [man-pages-lote-017.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-017.md)
- [man-pages-lote-018.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-018.md)
- [man-pages-lote-019.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-019.md)
- [man-pages-lote-020.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-020.md)
- [man-pages-lote-021.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-021.md)
- [man-pages-lote-022.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-022.md)
- [man-pages-lote-023.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-023.md)
- [man-pages-lote-024.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-024.md)
- [man-pages-lote-025.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-025.md)
- [man-pages-lote-026.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-026.md)
- [man-pages-lote-027.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-027.md)
- [man-pages-lote-028.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-028.md)
- [man-pages-lote-029.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-029.md)
- [man-pages-lote-030.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-030.md)
- [man-pages-lote-031.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-031.md)
- [man-pages-lote-032.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-032.md)
- [man-pages-lote-033.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-033.md)
- [man-pages-lote-034.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-034.md)
- [man-pages-lote-035.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-035.md)
- [man-pages-lote-036.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-036.md)
- [man-pages-lote-037.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-037.md)
- [man-pages-lote-038.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-038.md)
- [man-pages-lote-039.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-039.md)
- [man-pages-lote-040.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-040.md)
- [man-pages-lote-041.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-041.md)
- [man-pages-lote-042.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-042.md)
- [man-pages-lote-043.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-043.md)
- [man-pages-lote-044.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-044.md)
- [man-pages-lote-045.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-045.md)
- [man-pages-lote-046.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-046.md)
- [man-pages-lote-047.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-047.md)
- [man-pages-lote-048.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-048.md)
- [man-pages-lote-049.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-049.md)
- [man-pages-lote-050.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-050.md)
- [man-pages-lote-051.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-051.md)
- [man-pages-lote-052.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-052.md)
- [man-pages-lote-053.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-053.md)
- [man-pages-lote-054.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-054.md)
- [man-pages-lote-055.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-055.md)
- [man-pages-lote-056.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-056.md)
- [man-pages-lote-057.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-057.md)
- [man-pages-lote-058.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-058.md)
- [man-pages-lote-059.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-059.md)
- [man-pages-lote-060.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-060.md)
- [man-pages-lote-061.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-061.md)
- [man-pages-lote-062.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-062.md)
- [man-pages-lote-063.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-063.md)
- [man-pages-lote-064.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-064.md)
- [man-pages-lote-065.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-065.md)
- [man-pages-lote-066.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-066.md)
- [man-pages-lote-067.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-067.md)
- [man-pages-lote-068.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-068.md)
- [man-pages-lote-069.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-069.md)
- [man-pages-lote-070.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-070.md)
- [man-pages-lote-071.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-071.md)
- [man-pages-lote-072.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-072.md)
- [man-pages-lote-073.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-073.md)
- [man-pages-lote-074.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-074.md)
- [man-pages-lote-075.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-075.md)
- [man-pages-lote-076.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/man-pages-lote-076.md)
- [mapeos-mm-vfs.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/mapeos-mm-vfs.md)
- [media-controller-requests-finalizacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/media-controller-requests-finalizacion.md)
- [memfd-liveupdate-preservacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/memfd-liveupdate-preservacion.md)
- [memoria.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/memoria.md)
- [misdn-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/misdn-retirada.md)
- [mm-allocinfo-ioctl.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/mm-allocinfo-ioctl.md)
- [montajes.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/montajes.md)
- [namespaces-visibilidad.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/namespaces-visibilidad.md)
- [netfilter-conntrack.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-conntrack.md)
- [netfilter-flowtable.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-flowtable.md)
- [netfilter-helpers.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-helpers.md)
- [netfilter-ipset.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-ipset.md)
- [netfilter-ipvs-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-ipvs-control.md)
- [netfilter-ipvs-datapath.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-ipvs-datapath.md)
- [netfilter-nfnetlink-extensiones.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-nfnetlink-extensiones.md)
- [netfilter-nfqueue-nflog.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-nfqueue-nflog.md)
- [netfilter-nftables.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-nftables.md)
- [netfilter-xtables-extensiones.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netfilter-xtables-extensiones.md)
- [netlink-buffer-validacion-multicast.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/netlink-buffer-validacion-multicast.md)
- [nfc-proveedores-hci-nci.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/nfc-proveedores-hci-nci.md)
- [nfs-constantes-y-filehandles.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/nfs-constantes-y-filehandles.md)
- [nfsd-lockd-estadisticas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/nfsd-lockd-estadisticas.md)
- [nfsd-netlink-exportaciones-estado.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/nfsd-netlink-exportaciones-estado.md)
- [nilfs2-abi-disco-y-ioctl.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/nilfs2-abi-disco-y-ioctl.md)
- [notificacion-descriptores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/notificacion-descriptores.md)
- [notificacion-poll.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/notificacion-poll.md)
- [ntsync-documentacion-y-tiempo.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ntsync-documentacion-y-tiempo.md)
- [nullfs-failfs-identidades.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/nullfs-failfs-identidades.md)
- [nvme-configfs-sysfs.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/nvme-configfs-sysfs.md)
- [perf-event.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/perf-event.md)
- [perfil-potencia-y-carga.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/perfil-potencia-y-carga.md)
- [pidfd.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/pidfd.md)
- [prctl.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/prctl.md)
- [procesos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/procesos.md)
- [procfs.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/procfs.md)
- [ptrace.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ptrace.md)
- [raid-md-ubi.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/raid-md-ubi.md)
- [raiz-vfs.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/raiz-vfs.md)
- [rc-lirc-duracion-vida.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/rc-lirc-duracion-vida.md)
- [README.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/README.md)
- [recuperacion-lotes.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/recuperacion-lotes.md)
- [red-6lowpan-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-6lowpan-proveedores.md)
- [red-atm-documentacion-qdisc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-atm-documentacion-qdisc.md)
- [red-atm-ioctl-observacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-atm-ioctl-observacion.md)
- [red-atm-pppoatm-br2684.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-atm-pppoatm-br2684.md)
- [red-atm-proveedores-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-atm-proveedores-retirada.md)
- [red-atm-usb-nucleo.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-atm-usb-nucleo.md)
- [red-atm-usb-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-atm-usb-proveedores.md)
- [red-bareudp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-bareudp.md)
- [red-bonding-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-bonding-control.md)
- [red-bonding-datos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-bonding-datos.md)
- [red-bridge-vecinos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-bridge-vecinos.md)
- [red-devlink.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-devlink.md)
- [red-dispositivos-virtuales.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-dispositivos-virtuales.md)
- [red-ethtool.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ethtool.md)
- [red-gtp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-gtp.md)
- [red-hippi-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-hippi-retirada.md)
- [red-hsr-prp-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-hsr-prp-control.md)
- [red-hsr-prp-duplicados.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-hsr-prp-duplicados.md)
- [red-ipvlan-ipvtap.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ipvlan-ipvtap.md)
- [red-l2tp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-l2tp.md)
- [red-macsec.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-macsec.md)
- [red-macvlan-macvtap.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-macvlan-macvtap.md)
- [red-namespaces-nsid.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-namespaces-nsid.md)
- [red-netdev-genl.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-netdev-genl.md)
- [red-netdevsim-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-netdevsim-control.md)
- [red-netdevsim-datos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-netdevsim-datos.md)
- [red-ovs-acciones-ip.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ovs-acciones-ip.md)
- [red-ovs-clientes-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ovs-clientes-control.md)
- [red-ovs-ct-meter.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ovs-ct-meter.md)
- [red-ovs-datapath-flows.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ovs-datapath-flows.md)
- [red-ovs-psample.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ovs-psample.md)
- [red-ovs-vports-legacy.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ovs-vports-legacy.md)
- [red-ppp-compresores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ppp-compresores.md)
- [red-ppp-proveedor.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ppp-proveedor.md)
- [red-ppp-tty.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-ppp-tty.md)
- [red-rtnetlink-enlaces.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-rtnetlink-enlaces.md)
- [red-rutas-direcciones.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-rutas-direcciones.md)
- [red-sock-diag.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-sock-diag.md)
- [red-team-control-datos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-team-control-datos.md)
- [red-tuneles-fou-pruebas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-tuneles-fou-pruebas.md)
- [red-tuneles-ipv4-gre.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-tuneles-ipv4-gre.md)
- [red-tuneles-ipv6-sit.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-tuneles-ipv6-sit.md)
- [red-vdpa-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vdpa-control.md)
- [red-vhost-net-iotlb.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vhost-net-iotlb.md)
- [red-virtio-net-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-virtio-net-control.md)
- [red-virtio-net-memoria.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-virtio-net-memoria.md)
- [red-virtuales-pruebas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-virtuales-pruebas.md)
- [red-vlan-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vlan-control.md)
- [red-vlan-datos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vlan-datos.md)
- [red-vlan-macsec-hsr-pruebas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vlan-macsec-hsr-pruebas.md)
- [red-vrf-recursos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vrf-recursos.md)
- [red-vxlan-mdb-vni.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vxlan-mdb-vni.md)
- [red-vxlan-ovs-pruebas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vxlan-ovs-pruebas.md)
- [red-vxlan-socket-datos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-vxlan-socket-datos.md)
- [red-wireguard-datos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-wireguard-datos.md)
- [red-wireguard-netlink.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-wireguard-netlink.md)
- [red-xfrm.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/red-xfrm.md)
- [rkvdec-hevc-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/rkvdec-hevc-proveedores.md)
- [rng-fisicos-admision.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/rng-fisicos-admision.md)
- [rng-traslados.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/rng-traslados.md)
- [rng-xilinx-semantica.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/rng-xilinx-semantica.md)
- [rppx1-renesas-metadatos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/rppx1-renesas-metadatos.md)
- [rseq-doc-abi-y-registro.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/rseq-doc-abi-y-registro.md)
- [rseq-extensiones-cesion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/rseq-extensiones-cesion.md)
- [scc-serie-identificadores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/scc-serie-identificadores.md)
- [seccomp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/seccomp.md)
- [serie-proveedores-moxa-bus.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/serie-proveedores-moxa-bus.md)
- [skylake-uapi-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/skylake-uapi-retirada.md)
- [sockets-af-alg-operaciones.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-af-alg-operaciones.md)
- [sockets-af-alg-politica.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-af-alg-politica.md)
- [sockets-appletalk-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-appletalk-retirada.md)
- [sockets-atm-pvc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-atm-pvc.md)
- [sockets-atm-svc-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-atm-svc-retirada.md)
- [sockets-bluetooth-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-bluetooth-control.md)
- [sockets-bluetooth-iso-rfcomm.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-bluetooth-iso-rfcomm.md)
- [sockets-bluetooth-l2cap.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-bluetooth-l2cap.md)
- [sockets-caif-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-caif-retirada.md)
- [sockets-caif-transportes.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-caif-transportes.md)
- [sockets-despacho.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-despacho.md)
- [sockets-familias-ip.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-familias-ip.md)
- [sockets-ieee802154.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-ieee802154.md)
- [sockets-iucv.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-iucv.md)
- [sockets-kcm.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-kcm.md)
- [sockets-llc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-llc.md)
- [sockets-mctp-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-mctp-control.md)
- [sockets-mctp-rutas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-mctp-rutas.md)
- [sockets-mptcp-ciclo.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-mptcp-ciclo.md)
- [sockets-mptcp-datos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-mptcp-datos.md)
- [sockets-mptcp-gestion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-mptcp-gestion.md)
- [sockets-netlink.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-netlink.md)
- [sockets-nfc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-nfc.md)
- [sockets-packet-can.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-packet-can.md)
- [sockets-phonet.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-phonet.md)
- [sockets-pppol2tp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-pppol2tp.md)
- [sockets-pppox-pppoe-pptp.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-pppox-pppoe-pptp.md)
- [sockets-radio-identificadores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-radio-identificadores.md)
- [sockets-radio-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-radio-retirada.md)
- [sockets-rds-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-rds-control.md)
- [sockets-rds-multipath.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-rds-multipath.md)
- [sockets-rds-rdma.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-rds-rdma.md)
- [sockets-rxrpc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-rxrpc.md)
- [sockets-sctp-auth.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-sctp-auth.md)
- [sockets-sctp-ciclo.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-sctp-ciclo.md)
- [sockets-smc-negociacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-smc-negociacion.md)
- [sockets-smc-recursos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-smc-recursos.md)
- [sockets-tcp-recursos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-tcp-recursos.md)
- [sockets-tipc-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-tipc-proveedores.md)
- [sockets-tipc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-tipc.md)
- [sockets-unix.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-unix.md)
- [sockets-vsock-namespace.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-vsock-namespace.md)
- [sockets-vsock-transporte.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-vsock-transporte.md)
- [sockets-x25.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sockets-x25.md)
- [sof-tokens-topologia.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sof-tokens-topologia.md)
- [spec-ctrl-aclaraciones-x86.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/spec-ctrl-aclaraciones-x86.md)
- [sunrpc-netlink-caches.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/sunrpc-netlink-caches.md)
- [synclink-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/synclink-retirada.md)
- [tc-acciones-clasificadores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/tc-acciones-clasificadores.md)
- [tc-cake-multicola.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/tc-cake-multicola.md)
- [tc-netem-fq-temporizacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/tc-netem-fq-temporizacion.md)
- [tc-qdisc-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/tc-qdisc-control.md)
- [tc-qdisc-observacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/tc-qdisc-observacion.md)
- [tty-consolas.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/tty-consolas.md)
- [tty-serie.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/tty-serie.md)
- [ublk-batch.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ublk-batch.md)
- [ublk-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ublk-control.md)
- [ublk-datos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ublk-datos.md)
- [ufs-qos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/ufs-qos.md)
- [usb-typec-pd.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/usb-typec-pd.md)
- [usb-uapi-functionfs.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/usb-uapi-functionfs.md)
- [v4l2-av1-stateful-iris.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-av1-stateful-iris.md)
- [v4l2-bus-capacidades-seleccion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-bus-capacidades-seleccion.md)
- [v4l2-c3-isp-compatibilidad-validacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-c3-isp-compatibilidad-validacion.md)
- [v4l2-catalogo-alineacion-formatos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-catalogo-alineacion-formatos.md)
- [v4l2-controles-consulta-validacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-controles-consulta-validacion.md)
- [v4l2-controles-error-recursos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-controles-error-recursos.md)
- [v4l2-dispositivos-controles-editoriales.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-dispositivos-controles-editoriales.md)
- [v4l2-flash-ov9282.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-flash-ov9282.md)
- [v4l2-formatos-editorial-seleccion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-formatos-editorial-seleccion.md)
- [v4l2-formatos-especificos-editoriales.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-formatos-especificos-editoriales.md)
- [v4l2-frecuencia-imx219-tiempos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-frecuencia-imx219-tiempos.md)
- [v4l2-hevc-rps-controles.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-hevc-rps-controles.md)
- [v4l2-isp-formato-comun.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-isp-formato-comun.md)
- [v4l2-manual-namespace-referencias.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-manual-namespace-referencias.md)
- [v4l2-media-bus-identificadores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-media-bus-identificadores.md)
- [v4l2-subdev-rutas-descriptores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-subdev-rutas-descriptores.md)
- [v4l2-uvc-controles-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-uvc-controles-proveedores.md)
- [v4l2-uvc-formatos-colas-metadatos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-uvc-formatos-colas-metadatos.md)
- [v4l2-vb2-dmabuf-espera.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-vb2-dmabuf-espera.md)
- [v4l2-vb2-publicacion-retirada.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-vb2-publicacion-retirada.md)
- [v4l2-vivid-sdr-touch-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-vivid-sdr-touch-proveedores.md)
- [v4l2-wave5-deteccion-fondo.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/v4l2-wave5-deteccion-fondo.md)
- [virt-balloon-reporting.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-balloon-reporting.md)
- [virt-consola-vida.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-consola-vida.md)
- [virt-crypto-finalizacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-crypto-finalizacion.md)
- [virt-entropia-pm.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-entropia-pm.md)
- [virt-fs-colas-vida.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-fs-colas-vida.md)
- [virt-gpu-blob.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-gpu-blob.md)
- [virt-gpu-observacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-gpu-observacion.md)
- [virt-gpu-restauracion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-gpu-restauracion.md)
- [virt-mem-input-rtc.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-mem-input-rtc.md)
- [virt-pmem-flush.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-pmem-flush.md)
- [virt-sonido-alcance.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-sonido-alcance.md)
- [virt-transporte-rings.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-transporte-rings.md)
- [virt-transporte-vida.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-transporte-vida.md)
- [virt-vdpa-mlx5.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vdpa-mlx5.md)
- [virt-vdpa-octep.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vdpa-octep.md)
- [virt-vdpa-proveedores.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vdpa-proveedores.md)
- [virt-vduse-iotlb.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vduse-iotlb.md)
- [virt-vduse-reaccion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vduse-reaccion.md)
- [virt-vduse-version-control.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vduse-version-control.md)
- [virt-vhost-scsi-test.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/virt-vhost-scsi-test.md)
- [wave5-cierre-flush-recursos.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/wave5-cierre-flush-recursos.md)
- [wave5-decodificador-alimentacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/wave5-decodificador-alimentacion.md)
- [wave5-decodificador-eos-concurrencia.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/wave5-decodificador-eos-concurrencia.md)
- [wave5-encoder-formatos-documentacion.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/wave5-encoder-formatos-documentacion.md)
- [xattr-sockets-y-abi.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/xattr-sockets-y-abi.md)
- [xfs-salud.md](docs/kernel/superficies-expuestas/linux-7.3.10/revision-semantica/xfs-salud.md)

### docs/laboratorios/

- [README.md](docs/laboratorios/README.md)

### docs/laboratorios/arch/

- [README.md](docs/laboratorios/arch/README.md)

### docs/laboratorios/aula-estudios/

- [ram-semiotica.md](docs/laboratorios/aula-estudios/ram-semiotica.md)
- [README.md](docs/laboratorios/aula-estudios/README.md)
- [sysxinit.md](docs/laboratorios/aula-estudios/sysxinit.md)

### docs/laboratorios/gentoo/

- [01-traza-gcc.md](docs/laboratorios/gentoo/01-traza-gcc.md)
- [02-traza-kbuild.md](docs/laboratorios/gentoo/02-traza-kbuild.md)
- [03-traza-portage.md](docs/laboratorios/gentoo/03-traza-portage.md)
- [04-registro-evidencia.md](docs/laboratorios/gentoo/04-registro-evidencia.md)
- [README.md](docs/laboratorios/gentoo/README.md)

### docs/laboratorios/gentoo/aula-gcc/

- [integracion-gentoo.md](docs/laboratorios/gentoo/aula-gcc/integracion-gentoo.md)
- [protocolo-historico.md](docs/laboratorios/gentoo/aula-gcc/protocolo-historico.md)
- [protocolo.md](docs/laboratorios/gentoo/aula-gcc/protocolo.md)
- [README.md](docs/laboratorios/gentoo/aula-gcc/README.md)
- [rectificaciones-r01.md](docs/laboratorios/gentoo/aula-gcc/rectificaciones-r01.md)

### docs/laboratorios/gentoo/aula-gcc/manual/

- [00-edicion-y-licencia.md](docs/laboratorios/gentoo/aula-gcc/manual/00-edicion-y-licencia.md)
- [01-lenguajes.md](docs/laboratorios/gentoo/aula-gcc/manual/01-lenguajes.md)
- [02-estandares.md](docs/laboratorios/gentoo/aula-gcc/manual/02-estandares.md)
- [03-01-resumen-opciones.md](docs/laboratorios/gentoo/aula-gcc/manual/03-01-resumen-opciones.md)
- [03-02-tipo-salida.md](docs/laboratorios/gentoo/aula-gcc/manual/03-02-tipo-salida.md)
- [03-03-compilar-cpp.md](docs/laboratorios/gentoo/aula-gcc/manual/03-03-compilar-cpp.md)
- [03-04-dialecto-c.md](docs/laboratorios/gentoo/aula-gcc/manual/03-04-dialecto-c.md)
- [03-05-dialecto-cpp.md](docs/laboratorios/gentoo/aula-gcc/manual/03-05-dialecto-cpp.md)
- [03-06-dialectos-objc.md](docs/laboratorios/gentoo/aula-gcc/manual/03-06-dialectos-objc.md)
- [03-07-openmp-openacc.md](docs/laboratorios/gentoo/aula-gcc/manual/03-07-openmp-openacc.md)
- [03-08-formato-diagnosticos.md](docs/laboratorios/gentoo/aula-gcc/manual/03-08-formato-diagnosticos.md)
- [03-09-advertencias.md](docs/laboratorios/gentoo/aula-gcc/manual/03-09-advertencias.md)
- [03-10-analisis-estatico.md](docs/laboratorios/gentoo/aula-gcc/manual/03-10-analisis-estatico.md)
- [03-11-depuracion.md](docs/laboratorios/gentoo/aula-gcc/manual/03-11-depuracion.md)
- [03-12-optimizacion.md](docs/laboratorios/gentoo/aula-gcc/manual/03-12-optimizacion.md)
- [03-13-instrumentacion.md](docs/laboratorios/gentoo/aula-gcc/manual/03-13-instrumentacion.md)
- [03-14-preprocesador.md](docs/laboratorios/gentoo/aula-gcc/manual/03-14-preprocesador.md)
- [03-15-ensamblador.md](docs/laboratorios/gentoo/aula-gcc/manual/03-15-ensamblador.md)
- [03-16-enlace.md](docs/laboratorios/gentoo/aula-gcc/manual/03-16-enlace.md)
- [03-17-directorios.md](docs/laboratorios/gentoo/aula-gcc/manual/03-17-directorios.md)
- [03-18-generacion-codigo.md](docs/laboratorios/gentoo/aula-gcc/manual/03-18-generacion-codigo.md)
- [03-19-desarrolladores.md](docs/laboratorios/gentoo/aula-gcc/manual/03-19-desarrolladores.md)
- [03-20-objetivos.md](docs/laboratorios/gentoo/aula-gcc/manual/03-20-objetivos.md)
- [03-21-entorno.md](docs/laboratorios/gentoo/aula-gcc/manual/03-21-entorno.md)
- [03-22-cabeceras-precompiladas.md](docs/laboratorios/gentoo/aula-gcc/manual/03-22-cabeceras-precompiladas.md)
- [03-23-modulos-cpp.md](docs/laboratorios/gentoo/aula-gcc/manual/03-23-modulos-cpp.md)
- [03-introduccion.md](docs/laboratorios/gentoo/aula-gcc/manual/03-introduccion.md)
- [04-comportamiento-c.md](docs/laboratorios/gentoo/aula-gcc/manual/04-comportamiento-c.md)
- [05-comportamiento-cpp.md](docs/laboratorios/gentoo/aula-gcc/manual/05-comportamiento-cpp.md)
- [06-extensiones-c.md](docs/laboratorios/gentoo/aula-gcc/manual/06-extensiones-c.md)
- [07-funciones-integradas.md](docs/laboratorios/gentoo/aula-gcc/manual/07-funciones-integradas.md)
- [08-extensiones-cpp.md](docs/laboratorios/gentoo/aula-gcc/manual/08-extensiones-cpp.md)
- [09-caracteristicas-objc.md](docs/laboratorios/gentoo/aula-gcc/manual/09-caracteristicas-objc.md)
- [10-compatibilidad-binaria.md](docs/laboratorios/gentoo/aula-gcc/manual/10-compatibilidad-binaria.md)
- [11-gcov.md](docs/laboratorios/gentoo/aula-gcc/manual/11-gcov.md)
- [12-gcov-tool.md](docs/laboratorios/gentoo/aula-gcc/manual/12-gcov-tool.md)
- [13-gcov-dump.md](docs/laboratorios/gentoo/aula-gcc/manual/13-gcov-dump.md)
- [14-lto-dump.md](docs/laboratorios/gentoo/aula-gcc/manual/14-lto-dump.md)
- [15-problemas-gcc.md](docs/laboratorios/gentoo/aula-gcc/manual/15-problemas-gcc.md)
- [16-comunicacion-errores.md](docs/laboratorios/gentoo/aula-gcc/manual/16-comunicacion-errores.md)
- [17-obtener-ayuda.md](docs/laboratorios/gentoo/aula-gcc/manual/17-obtener-ayuda.md)
- [18-contribuir-gcc.md](docs/laboratorios/gentoo/aula-gcc/manual/18-contribuir-gcc.md)
- [auditoria-gfdl.md](docs/laboratorios/gentoo/aula-gcc/manual/auditoria-gfdl.md)
- [colaboradores-0377.md](docs/laboratorios/gentoo/aula-gcc/manual/colaboradores-0377.md)
- [colaboradores-0378.md](docs/laboratorios/gentoo/aula-gcc/manual/colaboradores-0378.md)
- [colaboradores-0379.md](docs/laboratorios/gentoo/aula-gcc/manual/colaboradores-0379.md)
- [colaboradores-0380-0381.md](docs/laboratorios/gentoo/aula-gcc/manual/colaboradores-0380-0381.md)
- [colaboradores.md](docs/laboratorios/gentoo/aula-gcc/manual/colaboradores.md)
- [financiacion-informativa.md](docs/laboratorios/gentoo/aula-gcc/manual/financiacion-informativa.md)
- [gfdl-informativa.md](docs/laboratorios/gentoo/aula-gcc/manual/gfdl-informativa.md)
- [gpl-informativa.md](docs/laboratorios/gentoo/aula-gcc/manual/gpl-informativa.md)
- [gpl-traduccion-0370.md](docs/laboratorios/gentoo/aula-gcc/manual/gpl-traduccion-0370.md)
- [gpl-traduccion-0371.md](docs/laboratorios/gentoo/aula-gcc/manual/gpl-traduccion-0371.md)
- [gpl-traduccion-0372.md](docs/laboratorios/gentoo/aula-gcc/manual/gpl-traduccion-0372.md)
- [gpl-traduccion-0373.md](docs/laboratorios/gentoo/aula-gcc/manual/gpl-traduccion-0373.md)
- [indice-atributos.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-atributos.md)
- [indice-conceptos-simbolos.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-conceptos-simbolos.md)
- [indice-opciones-1.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-opciones-1.md)
- [indice-opciones-2.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-opciones-2.md)
- [indice-opciones-3.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-opciones-3.md)
- [indice-opciones-4.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-opciones-4.md)
- [indice-opciones-5.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-opciones-5.md)
- [indice-opciones-6.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-opciones-6.md)
- [indice-opciones.md](docs/laboratorios/gentoo/aula-gcc/manual/indice-opciones.md)
- [indices-suplemento.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-suplemento.md)
- [indices.md](docs/laboratorios/gentoo/aula-gcc/manual/indices.md)
- [introduccion-general.md](docs/laboratorios/gentoo/aula-gcc/manual/introduccion-general.md)
- [proyecto-gnu.md](docs/laboratorios/gentoo/aula-gcc/manual/proyecto-gnu.md)
- [README.md](docs/laboratorios/gentoo/aula-gcc/manual/README.md)
- [registro-bloques.md](docs/laboratorios/gentoo/aula-gcc/manual/registro-bloques.md)

### docs/laboratorios/gentoo/aula-gcc/manual/indices-html/

- [atributos-01.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/atributos-01.md)
- [atributos.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/atributos.md)
- [conceptos-01.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos-01.md)
- [conceptos-02.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos-02.md)
- [conceptos-03.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos-03.md)
- [conceptos.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/conceptos.md)
- [opciones-01.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-01.md)
- [opciones-02.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-02.md)
- [opciones-03.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-03.md)
- [opciones-04.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-04.md)
- [opciones-05.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-05.md)
- [opciones-06.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/opciones-06.md)
- [opciones.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/opciones.md)
- [README.md](docs/laboratorios/gentoo/aula-gcc/manual/indices-html/README.md)

### docs/laboratorios/gentoo/aula-gcc/manual/originales/

- [Funding-Free-Software.md](docs/laboratorios/gentoo/aula-gcc/manual/originales/Funding-Free-Software.md) — original invariante, sin modificación; retorno mediante ruta de GitHub.

### docs/laboratorios/gentoo/aula-general/

- [README.md](docs/laboratorios/gentoo/aula-general/README.md)

### docs/laboratorios/lfs/

- [README.md](docs/laboratorios/lfs/README.md)

### docs/laboratorios/slackware/

- [README.md](docs/laboratorios/slackware/README.md)

### docs/legacy/

- [README.md](docs/legacy/README.md)

### docs/lenguajes/

- [README.md](docs/lenguajes/README.md)

### docs/lenguajes/semix/

- [antecedentes.md](docs/lenguajes/semix/antecedentes.md)
- [compatibilidad.md](docs/lenguajes/semix/compatibilidad.md)
- [maquina-semiotica.md](docs/lenguajes/semix/maquina-semiotica.md)
- [programa-experimental.md](docs/lenguajes/semix/programa-experimental.md)
- [README.md](docs/lenguajes/semix/README.md)

### docs/manifesto/

- [01-manifiesto.md](docs/manifesto/01-manifiesto.md)
- [02-hipotesis-central.md](docs/manifesto/02-hipotesis-central.md)
- [03-reciprocidad-economica-computacional.md](docs/manifesto/03-reciprocidad-economica-computacional.md)
- [04-helice-alfa-continuidad.md](docs/manifesto/04-helice-alfa-continuidad.md)
- [04-modelo-ecologico-rgba.md](docs/manifesto/04-modelo-ecologico-rgba.md)
- [05-horizonte-identidad-temporal.md](docs/manifesto/05-horizonte-identidad-temporal.md)
- [base-axiomatica-idoneidad-instrumental.md](docs/manifesto/base-axiomatica-idoneidad-instrumental.md)
- [EPILOGO.md](docs/manifesto/EPILOGO.md)
- [horizonte-alfabeth-hal9000.md](docs/manifesto/horizonte-alfabeth-hal9000.md)
- [horizonte-arquetipado.md](docs/manifesto/horizonte-arquetipado.md)
- [horizonte-constitucion-soberana.md](docs/manifesto/horizonte-constitucion-soberana.md)
- [horizonte-dernelizacion.md](docs/manifesto/horizonte-dernelizacion.md)
- [horizonte-factorizacion-ingenierias.md](docs/manifesto/horizonte-factorizacion-ingenierias.md)
- [horizonte-oscuro.md](docs/manifesto/horizonte-oscuro.md)
- [horizonte-soberania-intercomputacional.md](docs/manifesto/horizonte-soberania-intercomputacional.md)
- [horizonte-testigos-semix.md](docs/manifesto/horizonte-testigos-semix.md)
- [nota-autor-critica-y-trato.md](docs/manifesto/nota-autor-critica-y-trato.md)
- [README.md](docs/manifesto/README.md)
- [volumen-i-britania-roma-commonwealth.md](docs/manifesto/volumen-i-britania-roma-commonwealth.md)
- [volumen-ii-commonwealth-del-silicio.md](docs/manifesto/volumen-ii-commonwealth-del-silicio.md)

### docs/notas/

- [continuidad-upstream-zalbyte.md](docs/notas/continuidad-upstream-zalbyte.md)
- [contraste-externo-ia-20261215.md](docs/notas/contraste-externo-ia-20261215.md)
- [horizonte-hardware-zalty.md](docs/notas/horizonte-hardware-zalty.md)
- [kernel-fundamento-magnux.md](docs/notas/kernel-fundamento-magnux.md)
- [load-compatibilidad-xgnuped.md](docs/notas/load-compatibilidad-xgnuped.md)
- [metaconfiguracion-xgnuped.md](docs/notas/metaconfiguracion-xgnuped.md)
- [metodologia-investigacion.md](docs/notas/metodologia-investigacion.md)
- [notas-del-asistente.md](docs/notas/notas-del-asistente.md)
- [PENDIENTES.md](docs/notas/PENDIENTES.md)
- [README.md](docs/notas/README.md)
- [registro-rectificaciones-rrpac.md](docs/notas/registro-rectificaciones-rrpac.md)

### docs/notas/gcc/

- [arch.md](docs/notas/gcc/arch.md)
- [catalogo-fichas.md](docs/notas/gcc/catalogo-fichas.md)
- [gentoo.md](docs/notas/gcc/gentoo.md)
- [indice-aplicabilidad.md](docs/notas/gcc/indice-aplicabilidad.md)
- [lfs.md](docs/notas/gcc/lfs.md)
- [README.md](docs/notas/gcc/README.md)
- [slackware.md](docs/notas/gcc/slackware.md)

### docs/propuesta-tecnica/

- [00-resumen-ejecutivo.md](docs/propuesta-tecnica/00-resumen-ejecutivo.md)
- [01-xgnuped-spec.md](docs/propuesta-tecnica/01-xgnuped-spec.md)
- [02-dernel-spec.md](docs/propuesta-tecnica/02-dernel-spec.md)
- [03-trilobytes-mediacion-spec.md](docs/propuesta-tecnica/03-trilobytes-mediacion-spec.md)
- [04-alfa-observabilidad-spec.md](docs/propuesta-tecnica/04-alfa-observabilidad-spec.md)
- [04-sesion-rgba-spec.md](docs/propuesta-tecnica/04-sesion-rgba-spec.md)
- [adr-0001-composicion-rgba.md](docs/propuesta-tecnica/adr-0001-composicion-rgba.md)
- [matriz-refundicion-rgba.md](docs/propuesta-tecnica/matriz-refundicion-rgba.md)
- [README.md](docs/propuesta-tecnica/README.md)

### docs/relaciones/

- [derivacion-contractual.md](docs/relaciones/derivacion-contractual.md)
- [ficha.md](docs/relaciones/ficha.md)
- [README.md](docs/relaciones/README.md)

### scripts/

- [README.md](scripts/README.md)

### tools/traduccion-gcc/

- [README.md](tools/traduccion-gcc/README.md)

### zalty/

- [capacitacion_sistemica.md](zalty/capacitacion_sistemica.md)
- [ECOSISTEMA-Z.md](zalty/ECOSISTEMA-Z.md)
- [identidades_zalty.md](zalty/identidades_zalty.md)
- [MANIFESTO.md](zalty/MANIFESTO.md)
- [objetivos_zalty.md](zalty/objetivos_zalty.md)
- [presentacion.md](zalty/presentacion.md)
- [readme.md](zalty/readme.md)

### zalty/components/

- [README.md](zalty/components/README.md)

### zalty/components/Dernel/

- [README.md](zalty/components/Dernel/README.md)

### zalty/components/Dernel/superficies/

- [README.md](zalty/components/Dernel/superficies/README.md)

### zalty/components/Dernel/zamework/

- [ambitos-ingenieria.md](zalty/components/Dernel/zamework/ambitos-ingenieria.md)
- [README.md](zalty/components/Dernel/zamework/README.md)

### zalty/components/servicios-02/

- [README.md](zalty/components/servicios-02/README.md)
- [registro.md](zalty/components/servicios-02/registro.md)

### zalty/components/Trilobytes/

- [README.md](zalty/components/Trilobytes/README.md)

### zalty/components/Trilobytes/ide/

- [README.md](zalty/components/Trilobytes/ide/README.md)

### zalty/components/Trilobytes/superficies/

- [README.md](zalty/components/Trilobytes/superficies/README.md)

### zalty/components/xGNUpeD/

- [distribucion.md](zalty/components/xGNUpeD/distribucion.md)
- [README.md](zalty/components/xGNUpeD/README.md)

### zalty/components/xGNUpeD/superficies/

- [README.md](zalty/components/xGNUpeD/superficies/README.md)

### zalty/components/xGNUpeD/zryptage/

- [README.md](zalty/components/xGNUpeD/zryptage/README.md)

### zalty/components/xMETUpeD/

- [README.md](zalty/components/xMETUpeD/README.md)

### zalty/components/xMETUpeD/superficies/

- [README.md](zalty/components/xMETUpeD/superficies/README.md)

### zalty/components/xMETUpeD/zortage/

- [README.md](zalty/components/xMETUpeD/zortage/README.md)
- [repositorios.md](zalty/components/xMETUpeD/zortage/repositorios.md)

### zalty/dev/dracut/

- [readme.md](zalty/dev/dracut/readme.md)

### zalty/develop/

- [readme.md](zalty/develop/readme.md)

### zalty/fases/

- [readme.md](zalty/fases/readme.md)

### zalty/initramfs/

- [README.md](zalty/initramfs/README.md)
- [readme.md](zalty/initramfs/readme.md)

### zalty/initramfs/examples/boot-metal/

- [readme.md](zalty/initramfs/examples/boot-metal/readme.md)

### zalty/initramfs/examples/boot-metal/contracts/

- [readme.md](zalty/initramfs/examples/boot-metal/contracts/readme.md)

### zalty/initramfs/examples/boot-metal/nodes/

- [readme.md](zalty/initramfs/examples/boot-metal/nodes/readme.md)

### zalty/initramfs/examples/boot-metal/nodes/dev/

- [readme.md](zalty/initramfs/examples/boot-metal/nodes/dev/readme.md)

### zalty/initramfs/examples/boot-metal/policies/

- [readme.md](zalty/initramfs/examples/boot-metal/policies/readme.md)

### zalty/initramfs/modules.d/90zalty-metal/

- [readme.md](zalty/initramfs/modules.d/90zalty-metal/readme.md)

### zalty/initramfs/prototipo-hostid-v0.1/

- [README.md](zalty/initramfs/prototipo-hostid-v0.1/README.md)

### zalty/reingenieria/

- [README.md](zalty/reingenieria/README.md)

### zalty/reingenieria/constitucion-userland/

- [01-hito-root.md](zalty/reingenieria/constitucion-userland/01-hito-root.md)
- [02-protocolo-semilla.md](zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md)
- [03-registro-evidencia.md](zalty/reingenieria/constitucion-userland/03-registro-evidencia.md)
- [README.md](zalty/reingenieria/constitucion-userland/README.md)

### zalty/reingenieria/constitucion-userland/practicas/

- [01-lenovo-vanilla-sysvinit.md](zalty/reingenieria/constitucion-userland/practicas/01-lenovo-vanilla-sysvinit.md)
- [02-sysvinit-a-xmetuped.md](zalty/reingenieria/constitucion-userland/practicas/02-sysvinit-a-xmetuped.md)
- [README.md](zalty/reingenieria/constitucion-userland/practicas/README.md)

### zalty/reingenieria/constitucion-userland/practicas/alumnos/

- [PLANTILLA.md](zalty/reingenieria/constitucion-userland/practicas/alumnos/PLANTILLA.md)

### zalty/reingenieria/constitucion-userland/practicas/alumnos/DeRootty/

- [hardware-lenovo.md](zalty/reingenieria/constitucion-userland/practicas/alumnos/DeRootty/hardware-lenovo.md)
- [README.md](zalty/reingenieria/constitucion-userland/practicas/alumnos/DeRootty/README.md)

### zalty/zalackware/

- [acreditacion.md](zalty/zalackware/acreditacion.md)
- [encapsulaciones-testigo.md](zalty/zalackware/encapsulaciones-testigo.md)
- [README.md](zalty/zalackware/README.md)
