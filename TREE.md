# Árbol del repositorio maGNUx

> [Inicio](README.md) · [Documentación](docs/README.md) · [Manifiesto](docs/manifesto/README.md) · [Política de navegación](docs/NAVIGATION.md)

**Inventario generado de las rutas versionadas.** 466 entradas: 384 archivos, 82 directorios y 0 submódulos. 337 documentos Markdown (sin distinguir mayúsculas). SHA-256 de rutas ordenadas: `a58a84f2d38ec3f15a7106ebb8d874dbbeff3b657cc176ab4a49a1bc03b29c9a`.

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
│   │   │   ├── informe-optimizacion.md
│   │   │   ├── manifiesto-continuidad.md
│   │   │   └── protocolo-incorporacion.md
│   │   ├── nuevos/
│   │   │   └── _pendientes/
│   │   │       └── readme.md
│   │   ├── README.md
│   │   └── scripts/
│   │       └── build_pdf.sh
│   ├── gestion-ramas.md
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
│   │       │   ├── README.md
│   │       │   └── registro.md
│   │       └── README.md
│   ├── kernelConfigCaps.md
│   ├── laboratorios/
│   │   ├── arch/
│   │   │   └── README.md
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
│   │   ├── EPILOGO.md
│   │   ├── horizonte-alfabeth-hal9000.md
│   │   ├── horizonte-arquetipado.md
│   │   ├── horizonte-factorizacion-ingenierias.md
│   │   ├── horizonte-soberania-intercomputacional.md
│   │   ├── horizonte-testigos-semix.md
│   │   ├── nota-autor-critica-y-trato.md
│   │   ├── README.md
│   │   ├── volumen-i-britania-roma-commonwealth.md
│   │   └── volumen-ii-commonwealth-del-silicio.md
│   ├── NAVIGATION.md
│   ├── notas/
│   │   ├── continuidad-upstream-zalbyte.md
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
│   │   └── registro-rectificaciones-rrpac.md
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
│   ├── consolidate-gcc-indices.py
│   ├── document-graph.py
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
- [informe-optimizacion.md](docs/gcc/meta/informe-optimizacion.md)
- [manifiesto-continuidad.md](docs/gcc/meta/manifiesto-continuidad.md)
- [protocolo-incorporacion.md](docs/gcc/meta/protocolo-incorporacion.md)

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

### docs/laboratorios/

- [README.md](docs/laboratorios/README.md)

### docs/laboratorios/arch/

- [README.md](docs/laboratorios/arch/README.md)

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
- [EPILOGO.md](docs/manifesto/EPILOGO.md)
- [horizonte-alfabeth-hal9000.md](docs/manifesto/horizonte-alfabeth-hal9000.md)
- [horizonte-arquetipado.md](docs/manifesto/horizonte-arquetipado.md)
- [horizonte-factorizacion-ingenierias.md](docs/manifesto/horizonte-factorizacion-ingenierias.md)
- [horizonte-soberania-intercomputacional.md](docs/manifesto/horizonte-soberania-intercomputacional.md)
- [horizonte-testigos-semix.md](docs/manifesto/horizonte-testigos-semix.md)
- [nota-autor-critica-y-trato.md](docs/manifesto/nota-autor-critica-y-trato.md)
- [README.md](docs/manifesto/README.md)
- [volumen-i-britania-roma-commonwealth.md](docs/manifesto/volumen-i-britania-roma-commonwealth.md)
- [volumen-ii-commonwealth-del-silicio.md](docs/manifesto/volumen-ii-commonwealth-del-silicio.md)

### docs/notas/

- [continuidad-upstream-zalbyte.md](docs/notas/continuidad-upstream-zalbyte.md)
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
