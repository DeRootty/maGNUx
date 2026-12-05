# Árbol del repositorio maGNUx — master

> [🏠 Inicio](README.md) · [Auditoría de publicación](docs/gestion-ramas.md) · [Certificación Alfa/RGBA](docs/certificacion-ramas-alfa-rgba.md)

**Instantánea:** 5 de diciembre de 2026, traducción GCC hasta 0361 sobre [master anterior](https://github.com/DeRootty/maGNUx/commit/dd25c42a51c14442a188f6a3b24237e8d61adc92). Inventario: 390 entradas, 312 archivos y 78 directorios. No constituye prueba de contenido o ejecución. El historial conserva los inventarios anteriores.

```text
.
├── .github/
│   └── workflows/
│       ├── gcc-translation.yml
│       └── navigation-audit.yml
├── AGENTS.md
├── CHECKLIST_REVISION_LOCAL.md
├── LICENSE
├── LICENSING-AI.md
├── LINK_CHECK_REPORT.md
├── README.md
├── TREE.md
├── arch/
│   ├── README.md
│   ├── hostSoberano.md
│   └── readme.md
├── docs/
│   ├── GNUpeD.md
│   ├── Hurd.MD
│   ├── ISOC23.md
│   ├── NAVIGATION.md
│   ├── README.md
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
│   │   └── README.md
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
│   │   ├── README.md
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
│   │   │   ├── README.md
│   │   │   ├── entrega-02.md
│   │   │   ├── entrega-03.md
│   │   │   ├── entrega-04.md
│   │   │   ├── entrega-05.md
│   │   │   ├── entrega-06.md
│   │   │   ├── entrega-07.md
│   │   │   ├── entrega-08.md
│   │   │   ├── entrega-09.md
│   │   │   ├── entrega-10.md
│   │   │   └── entrega-11.md
│   │   ├── meta/
│   │   │   ├── changelog.md
│   │   │   ├── informe-optimizacion.md
│   │   │   ├── manifiesto-continuidad.md
│   │   │   └── protocolo-incorporacion.md
│   │   ├── nuevos/
│   │   │   └── _pendientes/
│   │   │       └── readme.md
│   │   └── scripts/
│   │       └── build_pdf.sh
│   ├── gestion-ramas.md
│   ├── identidad/
│   │   ├── 07-xgnuped.md
│   │   ├── 08-trilobytes.md
│   │   ├── 09-dernel.md
│   │   ├── 10-host-guest.md
│   │   ├── 11-root-dominios.md
│   │   ├── 12-usuario-alfa.md
│   │   └── README.md
│   ├── init_pid1/
│   │   ├── README.md
│   │   ├── initKernelDeps-dinit.md
│   │   ├── initKernelDeps-openrc.md
│   │   ├── initKernelDeps-runit.md
│   │   ├── initKernelDeps-systemd.md
│   │   └── initKernelDeps-sysvinit.md
│   ├── intelASMx86_64.md
│   ├── intro.md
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
│   │   ├── README.md
│   │   ├── config_0-9.md
│   │   ├── config_a.md
│   │   ├── config_b.md
│   │   ├── config_c.md
│   │   ├── config_d.md
│   │   ├── config_e.md
│   │   ├── init-pid1-kernel-capabilities.md
│   │   └── superficies-expuestas/
│   │       ├── README.md
│   │       └── linux-6.18.66/
│   │           ├── README.md
│   │           ├── glosario.md
│   │           └── registro.md
│   ├── kernelConfigCaps.md
│   ├── laboratorios/
│   │   ├── README.md
│   │   ├── arch/
│   │   │   └── README.md
│   │   ├── gentoo/
│   │   │   ├── 01-traza-gcc.md
│   │   │   ├── 02-traza-kbuild.md
│   │   │   ├── 03-traza-portage.md
│   │   │   ├── 04-registro-evidencia.md
│   │   │   ├── README.md
│   │   │   ├── aula-gcc/
│   │   │   │   ├── README.md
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
│   │   │   │   │   ├── README.md
│   │   │   │   │   ├── originales/
│   │   │   │   │   │   ├── Funding-Free-Software.md
│   │   │   │   │   │   ├── fdl.texi
│   │   │   │   │   │   └── funding.texi
│   │   │   │   │   └── registro-bloques.md
│   │   │   │   └── protocolo.md
│   │   │   ├── aula-general/
│   │   │   │   └── README.md
│   │   │   └── g01/
│   │   │       ├── config.h
│   │   │       ├── demo.c
│   │   │       ├── feature.h
│   │   │       └── trace.sh
│   │   ├── lfs/
│   │   │   └── README.md
│   │   └── slackware/
│   │       └── README.md
│   ├── legacy/
│   │   └── README.md
│   ├── lenguajes/
│   │   ├── README.md
│   │   └── semix/
│   │       ├── README.md
│   │       ├── antecedentes.md
│   │       ├── compatibilidad.md
│   │       ├── maquina-semiotica.md
│   │       └── programa-experimental.md
│   ├── lookingfor.md
│   ├── manifesto/
│   │   ├── 01-manifiesto.md
│   │   ├── 02-hipotesis-central.md
│   │   ├── 03-reciprocidad-economica-computacional.md
│   │   ├── 04-helice-alfa-continuidad.md
│   │   ├── 04-modelo-ecologico-rgba.md
│   │   ├── 05-horizonte-identidad-temporal.md
│   │   ├── EPILOGO.md
│   │   ├── README.md
│   │   ├── horizonte-alfabeth-hal9000.md
│   │   ├── horizonte-arquetipado.md
│   │   ├── volumen-i-britania-roma-commonwealth.md
│   │   └── volumen-ii-commonwealth-del-silicio.md
│   ├── notas/
│   │   ├── PENDIENTES.md
│   │   ├── README.md
│   │   ├── continuidad-upstream-zalbyte.md
│   │   ├── gcc/
│   │   │   ├── README.md
│   │   │   ├── arch.md
│   │   │   ├── gentoo.md
│   │   │   ├── lfs.md
│   │   │   └── slackware.md
│   │   ├── horizonte-hardware-zalty.md
│   │   ├── kernel-fundamento-magnux.md
│   │   ├── load-compatibilidad-xgnuped.md
│   │   ├── metaconfiguracion-xgnuped.md
│   │   ├── metodologia-investigacion.md
│   │   └── registro-rectificaciones-rrpac.md
│   ├── propuesta-tecnica/
│   │   ├── 00-resumen-ejecutivo.md
│   │   ├── 01-xgnuped-spec.md
│   │   ├── 02-dernel-spec.md
│   │   ├── 03-trilobytes-mediacion-spec.md
│   │   ├── 04-alfa-observabilidad-spec.md
│   │   ├── 04-sesion-rgba-spec.md
│   │   ├── README.md
│   │   ├── adr-0001-composicion-rgba.md
│   │   └── matriz-refundicion-rgba.md
│   ├── relaciones/
│   │   ├── README.md
│   │   ├── derivacion-contractual.md
│   │   └── ficha.md
│   ├── riscv.md
│   ├── sovereignBoot.md
│   ├── sysEntity.md
│   └── sysKing.md
├── scripts/
│   ├── README.md
│   ├── add-kernel-config-navigation.sh
│   └── audit-navigation.py
├── tools/
│   └── traduccion-gcc/
│       ├── README.md
│       ├── requirements.txt
│       └── translate.py
└── zalty/
    ├── ECOSISTEMA-Z.md
    ├── MANIFESTO.md
    ├── capacitacion_sistemica.md
    ├── components/
    │   ├── Dernel/
    │   │   ├── README.md
    │   │   ├── superficies/
    │   │   │   └── README.md
    │   │   └── zamework/
    │   │       ├── README.md
    │   │       └── ambitos-ingenieria.md
    │   ├── README.md
    │   ├── Trilobytes/
    │   │   ├── README.md
    │   │   ├── ide/
    │   │   │   └── README.md
    │   │   └── superficies/
    │   │       └── README.md
    │   ├── servicios-02/
    │   │   ├── README.md
    │   │   └── registro.md
    │   ├── xGNUpeD/
    │   │   ├── README.md
    │   │   ├── distribucion.md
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
    ├── fases/
    │   └── readme.md
    ├── identidades_zalty.md
    ├── initramfs/
    │   ├── README.md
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
    │   └── readme.md
    ├── objetivos_zalty.md
    ├── presentacion.md
    ├── readme.md
    ├── reingenieria/
    │   ├── README.md
    │   └── constitucion-userland/
    │       ├── 01-hito-root.md
    │       ├── 02-protocolo-semilla.md
    │       ├── 03-registro-evidencia.md
    │       └── README.md
    └── zalackware/
        ├── README.md
        └── acreditacion.md
```
