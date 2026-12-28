# Linux 7.3.10 LTS — diferencial de la superficie dernelizable

> [Superficies expuestas](../README.md) · [Referencia histórica 6.18.66](../linux-6.18.66/README.md) · [Biblioteca española 6.20](../linux-6.18.66/interfaz-externa/syscalls/manual-es/README.md)

**Primer corte: 23-12-2026.** Comparación de dos revisiones exactas del kernel vanilla. El objetivo es actualizar la documentación sin rehacer las 501 traducciones ya cotejadas. No se sustituye la referencia de las pruebas de Zalackware ni se aprueba una migración.

**Aplicación de AX-05 (26-12-2026):** los 473 nombres del catálogo de destino frente a 470 del de base, el inventario de archivos y las fichas semánticas miden objetos diferentes. Una equivalencia numérica o de rutas no demuestra equivalencia contractual. Por cada operación, conservar las dos revisiones exactas, el contrato de argumentos, disponibilidad, autoridad, dependencias y límites; diferenciar lo contrastado estáticamente de lo que depende del perfil y de la ejecución. Si no puede determinarse la expectativa en una revisión, registrar el punto indeterminado sin ampliar por inferencia el alcance de la ficha. [Condición documental AX-05](../../../notas/metodologia-investigacion.md#condicion-documental-ax-05). No se declara cerrado el diferencial ni se inicia otro lote por esta precisión.

| Fuente | Base | Destino |
|---|---|---|
| Kernel vanilla | [v6.18.66](https://github.com/gregkh/linux/tree/2c7bb1d0212c23234a9f85123eb7a36eecc76776) | [v7.3.10](https://github.com/gregkh/linux/tree/ea5adf2e9e933a41805de530979d773340ee0cc0) |
| Commit | `2c7bb1d0212c23234a9f85123eb7a36eecc76776` | `ea5adf2e9e933a41805de530979d773340ee0cc0` |
| Linux man-pages (independiente) | 6.20 | 6.21 (20-12-2026) |

[Calendario oficial LTS](https://www.kernel.org/releases.html): las ramas 7.3 y 6.18 se mantienen a largo plazo. Se fija 7.3.10, publicada el 19-12-2026, en lugar de la punta móvil linux-7.3.y; objeto del tag `b91e0e378a9a4fe3738e381f1c0a64422ac64cd3`. La revisión 7.3 inicial es `c03c1a14507dfaf8b856c2608f9ac216021fc222`; este estudio no separa todavía las novedades de cada versión intermedia de los parches de mantenimiento.

## Resultado del primer corte

- [Diferencial de syscalls x86](syscalls.md): **473 nombres frente a 470**; tres nuevas denominaciones (seis filas), ningún cambio en los campos no comentados de las filas preexistentes.
- [Inventario diferencial ABI/UAPI](inventario.md) · [Manifiesto de cambios y blobs](inventario.json): comparación completa de los cinco subárboles delimitados, sin truncamiento. No equivale al inventario de todas las operaciones.
- [RSEQ, namespaces, credenciales y otras interfaces](syscalls.md#candidatos-de-cambio-en-operaciones-existentes): primeros cambios y candidatos con fuente fijada; pendiente contrastar implementación y configuración de cada contrato.
- [Diferencial del corpus man-pages 6.20 → 6.21](man-pages.md) · [Manifiesto SHA-256](man-pages.json): 501/501 originales base contrastados contra el tarball; 364 idénticos y 137 modificados. Cuatro nuevas entradas de sección 2, no necesariamente nuevas en Linux 7.3.

## Revisión semántica por lotes

- [Índice y estado de los lotes](revision-semantica/README.md).
- Lote 001: [Landlock ABI 7 → 11](revision-semantica/landlock.md) y [cabecera de capacidades](revision-semantica/capability.md).
- Lote 002: [creación de procesos](revision-semantica/procesos.md), [pidfd](revision-semantica/pidfd.md), [prctl](revision-semantica/prctl.md) y [cruce con man-pages](revision-semantica/man-pages-lote-002.md).

- Lote 003: [montajes y namespaces](revision-semantica/montajes.md), [raíz VFS](revision-semantica/raiz-vfs.md), [delegaciones](revision-semantica/delegaciones.md), [apertura](revision-semantica/apertura.md) y [cruce con man-pages](revision-semantica/man-pages-lote-003.md).

- Lote 004: [io_uring: nuevos formatos y operaciones](revision-semantica/io-uring.md), [restricciones y filtros BPF](revision-semantica/io-uring-restricciones.md), [recepción ZCRX y consultas](revision-semantica/io-uring-zcrx.md). Se identifica un cambio de alcance en las listas clásicas de restricciones y una laguna de cobertura nominal en las 501 fichas.

- Lote 005: [dispositivos de bloques](revision-semantica/almacenamiento-bloques.md), [atributos, cierre forzado y consultas Btrfs](revision-semantica/atributos-y-fs.md), [memoria y NUMA](revision-semantica/memoria.md) y [cruce con man-pages](revision-semantica/man-pages-lote-005.md). Se identifican diferencias de PAGE_IS_WRITTEN, get_mempolicy y dos aspectos de contrato/compatibilidad de bloque que requieren prueba.

- Lote 006: [FUSE 7.46](revision-semantica/fuse.md), [Btrfs REMAP_TREE](revision-semantica/btrfs-remap.md), [F2FS alias](revision-semantica/f2fs-alias.md), [XFS salud y medios](revision-semantica/xfs-salud.md) y [cruce con man-pages](revision-semantica/man-pages-lote-006.md). Se distingue incompatibilidad persistente condicional de la compatibilidad de syscall.

- Lote 007: [BPF: firma de tres a cinco argumentos y asociación STRUCT_OPS](revision-semantica/bpf-syscall.md), [mapas y ring buffer](revision-semantica/bpf-mapas.md), [seccomp](revision-semantica/seccomp.md) y [cruce con man-pages](revision-semantica/man-pages-lote-007.md). Cambio de firma sin renumeración, nuevos tamaños de transferencia y sobrescritura optativa confirmados estáticamente.

- Lote 008: [BPF tracing](revision-semantica/bpf-tracing.md), [helpers](revision-semantica/bpf-helpers.md), [perf_event_open](revision-semantica/perf-event.md), [audit](revision-semantica/audit.md), [ptrace](revision-semantica/ptrace.md) y [cruce con man-pages](revision-semantica/man-pages-lote-008.md). Nuevos contratos de observación, validación de máscara audit, formato de registro y cambios en el fundamento de autorización de ptrace.

- Lote 009: [credenciales y dumpability](revision-semantica/credenciales-dumpability.md), [acceso entre procesos](revision-semantica/acceso-entre-procesos.md), [namespaces y handles](revision-semantica/namespaces-visibilidad.md), [procfs](revision-semantica/procfs.md) y [cruce con man-pages](revision-semantica/man-pages-lote-009.md). Nueva condición de setns, vida activa de namespaces, buffer obligatorio de NEXT/PREV, y autoridad del montador en procfs restringido.

- Lote 010: [registro binfmt_misc](revision-semantica/binfmt-misc.md), [handlers BPF](revision-semantica/binfmt-misc-bpf.md), [exec e identidad](revision-semantica/exec-identidad.md), [ELF y coredump](revision-semantica/elf-coredump.md) y [cruce con man-pages](revision-semantica/man-pages-lote-010.md). Flags T/L/D, cuota de intérpretes y nueva selección B; identidad observable, precedencia de errores, auxv RSEQ y nota RISC-V.

- Lote 011: [recursos y buffers](revision-semantica/io-uring-recursos.md), [memoria, resize y fdinfo](revision-semantica/io-uring-memoria-colas.md), [operaciones de socket](revision-semantica/io-uring-operaciones-red.md), [cancelación e IOPOLL](revision-semantica/io-uring-cancelacion.md) y [cruce con man-pages](revision-semantica/man-pages-lote-011.md). Límites, admisión de flags, identidad de notificaciones, errores y efectos de finalización confirmados estáticamente.

- Lote 012: [espera, relojes y CQE](revision-semantica/io-uring-espera-tiempo.md), [task_work y ciclo de vida](revision-semantica/io-uring-task-work.md), [poll, NAPI y futex](revision-semantica/io-uring-poll-futex.md), [bucle BPF struct_ops](revision-semantica/io-uring-bucle-bpf.md) y [cruce con man-pages](revision-semantica/man-pages-lote-012.md). Conversión de plazos absolutos, espacio CQE32, cambios de ejecución/sondeo y condiciones de asociación BPF.

- Lote 013: [archivos fijos](revision-semantica/io-uring-archivos-fijos.md), [rutas, apertura y auditoría](revision-semantica/io-uring-rutas-vfs.md), [E/S y consejo](revision-semantica/io-uring-es-archivo.md), [epoll, pipes y atributos de socket](revision-semantica/io-uring-epoll-pipe-xattr.md) y [cruce con man-pages](revision-semantica/man-pages-lote-013.md). Restricciones de O_PATH y UNLINKAT, validación de iovec y offset FADVISE, nueva condición de despertar y habilitación user.* en sockets; pruebas pendientes.

- Lote 014: [URING_CMD y NVMe](revision-semantica/io-uring-cmd-nvme.md), [ublk control/descriptores](revision-semantica/ublk-control.md), [batch](revision-semantica/ublk-batch.md), [memoria e integridad](revision-semantica/ublk-datos.md), [otros consumidores](revision-semantica/io-uring-cmd-consumidores.md) y [cruce con man-pages](revision-semantica/man-pages-lote-014.md). Seis features y seis comandos nuevos ublk, stride negociado, entregas por lotes y discriminación de addr; NVMe mantiene UAPI pero cambia admisión/terminación en IOPOLL y expone diagnóstico.

- Lote 015: [validación MADVISE/process_madvise](revision-semantica/madvise-validacion.md), [guardas, folios y swap](revision-semantica/madvise-efectos.md), [FADVISE y writeback](revision-semantica/fadvise-vfs.md), [mapeos MM/VFS](revision-semantica/mapeos-mm-vfs.md) y [cruce con man-pages](revision-semantica/man-pages-lote-015.md). Cambios de dominio de argumentos, umbrales de VMA y recorrido; equivalencias acotadas y pruebas pendientes. [Evidencia](revision-semantica/lote-015.json).
- Lote 016: [ioctl](revision-semantica/ioctl-despacho.md), [control epoll](revision-semantica/epoll-control.md), [espera y entrega](revision-semantica/epoll-espera.md), [poll/select](revision-semantica/notificacion-poll.md), [descriptores de notificación](revision-semantica/notificacion-descriptores.md) y [cruce man-pages](revision-semantica/man-pages-lote-016.md). Control de referencias, validación de select, espera y vencimientos; pruebas pendientes. [Evidencia](revision-semantica/lote-016.json).
- Lote 017: [TTY y consolas](revision-semantica/tty-consolas.md), [UART](revision-semantica/tty-serie.md), [USB/HID/input](revision-semantica/ioctl-dispositivos.md), [ioctl FS/compat](revision-semantica/ioctl-fs-compat.md), [fscrypt](revision-semantica/fscrypt-politica.md), [fs-verity/cuota](revision-semantica/fsverity-integridad.md) y [cruce man-pages](revision-semantica/man-pages-lote-017.md). Cambios de validación, representación, compatibilidad y mecanismo de ejecución; pruebas pendientes. [Evidencia](revision-semantica/lote-017.json).

- Lote 018: [Sockets: despacho, opciones y descriptores](revision-semantica/sockets-despacho.md), [AF_UNIX: ruta, autoridad, SCM](revision-semantica/sockets-unix.md), [IPv4/IPv6: familias y opciones retiradas](revision-semantica/sockets-familias-ip.md), [TCP: información y recursos](revision-semantica/sockets-tcp-recursos.md), [Netlink: grupos, diagnóstico y validación](revision-semantica/sockets-netlink.md), [AF_PACKET y CAN RAW](revision-semantica/sockets-packet-can.md), [Cruce con man-pages](revision-semantica/man-pages-lote-018.md). Retirada de proveedores/operaciones, longitud mínima de SO_PEERPIDFD, representación TCP_INFO, controles de autoridad y cambios de disponibilidad; pruebas pendientes. [Evidencia](revision-semantica/lote-018.json).

- Lote 019: [Red: identidad de namespace, NSID y autoridad](revision-semantica/red-namespaces-nsid.md), [Rtnetlink: inventario de enlaces, consultas y eventos](revision-semantica/red-rtnetlink-enlaces.md), [Direccionamiento IPv4/IPv6, reglas y retirada de rutas](revision-semantica/red-rutas-direcciones.md), [Bridge: STP, VLAN y propagación de vecinos](revision-semantica/red-bridge-vecinos.md), [Dispositivos virtuales: TUN/TAP, netkit y Geneve](revision-semantica/red-dispositivos-virtuales.md), [Cruce con man-pages](revision-semantica/man-pages-lote-019.md). NSID, consultas reducidas, evidencia de retirada de rutas, bridge y dispositivos virtuales; pruebas pendientes. [Evidencia](revision-semantica/lote-019.json).

- Lote 020: [Ethtool](revision-semantica/red-ethtool.md), [Devlink](revision-semantica/red-devlink.md), [Netdev Generic Netlink](revision-semantica/red-netdev-genl.md), [Socket diagnostics](revision-semantica/red-sock-diag.md), [XFRM](revision-semantica/red-xfrm.md), [Cruce con man-pages](revision-semantica/man-pages-lote-020.md). Administración/diagnóstico de red, identidad, cesión, migración y observación; pruebas pendientes. [Evidencia](revision-semantica/lote-020.json).

- Lote 021: [Netfilter y nftables](revision-semantica/netfilter-nftables.md), [Conntrack](revision-semantica/netfilter-conntrack.md), [Helpers y objetos CT](revision-semantica/netfilter-helpers.md), [NFQUEUE y NFLOG](revision-semantica/netfilter-nfqueue-nflog.md), [Flowtable y connlimit](revision-semantica/netfilter-flowtable.md), [Cruce con man-pages](revision-semantica/man-pages-lote-021.md). Netfilter, validación, transacciones, límites, referencias, colas, evidencia y flowtable; pruebas pendientes. [Evidencia](revision-semantica/lote-021.json).

- Lote 022: [BTF](revision-semantica/bpf-btf-formato.md), [bpffs y autoridad](revision-semantica/bpf-bpffs-autoridad.md), [Programas, links y TEST_RUN](revision-semantica/bpf-programas-observacion.md), [Arena](revision-semantica/bpf-arena-memoria.md), [AF_XDP](revision-semantica/bpf-af-xdp.md), [Cruce con man-pages](revision-semantica/man-pages-lote-022.md). BTF, bpffs, programa y link, test_run, arena, AF_XDP; pruebas pendientes. [Evidencia](revision-semantica/lote-022.json).

- Lote 023: [Control RTNL y qdisc](revision-semantica/tc-qdisc-control.md), [Observación de qdisc](revision-semantica/tc-qdisc-observacion.md), [CAKE multicolas](revision-semantica/tc-cake-multicola.md), [Netem, FQ y DualPI2](revision-semantica/tc-netem-fq-temporizacion.md), [Acciones TC](revision-semantica/tc-acciones-clasificadores.md), [Cruce con man-pages](revision-semantica/man-pages-lote-023.md). RTNL qdisc, descartes, GSO, cake_mq, netem, FQ, DualPI2 y acciones TC; pruebas pendientes. [Evidencia](revision-semantica/lote-023.json).

- Lote 024: [ipset](revision-semantica/netfilter-ipset.md), [IPVS administración](revision-semantica/netfilter-ipvs-control.md), [IPVS tráfico y sincronización](revision-semantica/netfilter-ipvs-datapath.md), [Extensiones xtables](revision-semantica/netfilter-xtables-extensiones.md), [Extensiones NFNETLINK](revision-semantica/netfilter-nfnetlink-extensiones.md), [Cruce con man-pages](revision-semantica/man-pages-lote-024.md). ipset, IPVS, xtables y NFNETLINK complementario; L024-E/H y compat pendientes. [Evidencia](revision-semantica/lote-024.json).

- Lote 025: [AF_VSOCK identidad](revision-semantica/sockets-vsock-namespace.md), [AF_VSOCK transporte](revision-semantica/sockets-vsock-transporte.md), [TIPC sockets](revision-semantica/sockets-tipc.md), [TIPC proveedores](revision-semantica/sockets-tipc-proveedores.md), [Cruce con man-pages](revision-semantica/man-pages-lote-025.md). Nuevos modos AF_VSOCK y cambios de selección de transportes; TIPC validación, grupos y medios. L025-D/E/T y ensayos pendientes. [Evidencia](revision-semantica/lote-025.json) · [Protocolo de recuperación](revision-semantica/recuperacion-lotes.md).

- Lote 026: [AF_ALG política](revision-semantica/sockets-af-alg-politica.md), [AF_ALG operaciones](revision-semantica/sockets-af-alg-operaciones.md), [RDS control](revision-semantica/sockets-rds-control.md), [RDS multipath](revision-semantica/sockets-rds-multipath.md), [RDS RDMA y pruebas](revision-semantica/sockets-rds-rdma.md), [Cruce con man-pages](revision-semantica/man-pages-lote-026.md). AF_ALG incorpora restricción y filtros de proveedor; RDS cambia consulta de información, coordinación de rutas y extensiones internas. Pruebas y revisión integral pendientes.

- Lote 027: [SCTP autenticación](revision-semantica/sockets-sctp-auth.md), [SCTP ciclo de vida](revision-semantica/sockets-sctp-ciclo.md), [MPTCP gestión](revision-semantica/sockets-mptcp-gestion.md), [MPTCP datos](revision-semantica/sockets-mptcp-datos.md), [MPTCP ciclo de vida](revision-semantica/sockets-mptcp-ciclo.md), [Cruce con man-pages](revision-semantica/man-pages-lote-027.md). SCTP modifica validación y ciclo de asociación; MPTCP modifica límites, información, visibilidad diagnóstica, splice y tratamiento de datos. Pruebas y revisión integral pendientes.

- Lote 028: [AF_RXRPC: consultas, seguridad y transporte](revision-semantica/sockets-rxrpc.md), [AF_LLC: conexión y opciones](revision-semantica/sockets-llc.md), [IEEE 802.15.4: autoridad e identidad](revision-semantica/sockets-ieee802154.md), [Cruce con man-pages](revision-semantica/man-pages-lote-028.md). RXKAD/FIPS y proveedor criptográfico, cambios de retorno y copia, autoridad y namespace, seguridad y asociación WPAN. [Evidencia](revision-semantica/lote-028.json). L028-A–R/T, ejecución y revisión integral pendientes.

- Lote 029: [Bluetooth control y PHY](revision-semantica/sockets-bluetooth-control.md), [L2CAP](revision-semantica/sockets-bluetooth-l2cap.md), [ISO/SCO/RFCOMM y TTY](revision-semantica/sockets-bluetooth-iso-rfcomm.md), [NFC](revision-semantica/sockets-nfc.md), [Cruce con man-pages](revision-semantica/man-pages-lote-029.md). Retirada CMTP, opciones, señalización, identidad, rebind y vida útil; cambios localizados de NFC. [Evidencia](revision-semantica/lote-029.json). L029-A–R/T, HCI/Management y proveedores restantes, ejecución y revisión integral pendientes.

- Lote 030: [Management: contratos SCI y seguridad](revision-semantica/bluetooth-mgmt-contratos.md), [Management: configuración y colas](revision-semantica/bluetooth-mgmt-configuracion.md), [HCI: operaciones](revision-semantica/bluetooth-hci-operaciones.md), [SMP: seguridad](revision-semantica/bluetooth-smp-seguridad.md), [Cruce con man-pages](revision-semantica/man-pages-lote-030.md). Descubrimiento no exhaustivo de subrate, eventos, identidad y proveedores; rectificación no contabilizable de anchura x86 L029-B. [Evidencia](revision-semantica/lote-030.json). L030-A–T, ejecución y revisión integral pendientes.

- Lote 031: [BNEP/HIDP](revision-semantica/bluetooth-bnep-hidp.md), [Bluetooth 6LoWPAN](revision-semantica/bluetooth-6lowpan.md), [6LoWPAN común y IEEE802154](revision-semantica/red-6lowpan-proveedores.md), [NFC HCI/NCI](revision-semantica/nfc-proveedores-hci-nci.md) y [cruce man-pages](revision-semantica/man-pages-lote-031.md). Retirada coordinada HIDP, consumo y retorno L2CAP, identidad de interfaz y cotas de fragmentos; equivalencias acotadas BNEP/NFC. [Evidencia](revision-semantica/lote-031.json). L031-A–R/T, ejecución y revisión integral pendientes.

- Lote 032: [negociación SMC](revision-semantica/sockets-smc-negociacion.md), [recursos SMC](revision-semantica/sockets-smc-recursos.md), [control MCTP](revision-semantica/sockets-mctp-control.md), [rutas MCTP](revision-semantica/sockets-mctp-rutas.md) y [cruce man-pages](revision-semantica/man-pages-lote-032.md). Política de handshake, recursos QP frente a asignación, errores y longitud de opciones, identidad/rutas nulas y fragmentación. [Evidencia](revision-semantica/lote-032.json). L032-A–S/T, ejecución y revisión integral pendientes.

- Lote 033: [KCM](revision-semantica/sockets-kcm.md), [X25](revision-semantica/sockets-x25.md), [AX25/ROSE/NETROM](revision-semantica/sockets-radio-retirada.md), [radio: drivers e identificadores](revision-semantica/sockets-radio-identificadores.md) y [cruce man-pages](revision-semantica/man-pages-lote-033.md). Transporte TCP/ULP/TLS, liberación de ruta, hook LSM, retirada de proveedores y permanencia de identificadores. [Evidencia](revision-semantica/lote-033.json). L033-A–S/T, ejecución y revisión integral pendientes.

- Lote 034: [AppleTalk](revision-semantica/sockets-appletalk-retirada.md), [CAIF](revision-semantica/sockets-caif-retirada.md), [transportes CAIF](revision-semantica/sockets-caif-transportes.md), [HIPPI](revision-semantica/red-hippi-retirada.md) y [cruce man-pages](revision-semantica/man-pages-lote-034.md). Retirada de proveedores, transportes y controles; permanencia de identificadores frente a registro y disponibilidad. [Evidencia](revision-semantica/lote-034.json). L034-A–S/T, ejecución y revisión integral pendientes.

- Lote 035: [IUCV](revision-semantica/sockets-iucv.md), [Phonet](revision-semantica/sockets-phonet.md), [L2TP](revision-semantica/red-l2tp.md), [PPPoL2TP](revision-semantica/sockets-pppol2tp.md), [PPPoX/PPPoE/PPTP](revision-semantica/sockets-pppox-pppoe-pptp.md), [PPP genérico](revision-semantica/red-ppp-proveedor.md) y [cruce man-pages](revision-semantica/man-pages-lote-035.md). Copia de opciones, ámbito de notificación, límite IPv6, reserva, retirada relay PPPoE, offload, recepción y ciclo de canales. [Evidencia](revision-semantica/lote-035.json). L035-A–S/T, ejecución y revisión integral pendientes.

- Lote 036: [ATM PVC](revision-semantica/sockets-atm-pvc.md), [SVC retirado](revision-semantica/sockets-atm-svc-retirada.md), [proveedores ATM retirados](revision-semantica/red-atm-proveedores-retirada.md), [PPPoATM/BR2684](revision-semantica/red-atm-pppoatm-br2684.md), [ioctl y observación](revision-semantica/red-atm-ioctl-observacion.md) y [cruce man-pages](revision-semantica/man-pages-lote-036.md). Renegociación QoS, AAL3/4, copy-out, señalización, proveedores, orden de error y observación. [Evidencia](revision-semantica/lote-036.json). L036-A–S/T, ejecución y revisión integral pendientes.

## Método y criterio de cierre

1. Comparar primero rutas, tipos, modos y blobs de UAPI, documentación ABI, documentación userspace-api y tablas numéricas x86. Las rutas desaparecidas o nuevas son indicios, no pruebas de ruptura o incorporación operativa. Se excluyen APIs internas como superficie pública.
2. Contrastar las diferencias por operación: número, tipo, tamaño/alineación, flags, errores, permisos, capacidades, comportamiento, efectos laterales, compatibilidad/ABI y condiciones de disponibilidad. Consultar implementación y pruebas pertinentes incluso si el contenido de una cabecera no cambia.
3. Separar cambios del kernel de los del manual y de glibc. El original en castellano de 6.20 se conserva; cada actualización se documenta como adenda vinculada al original, no como una falsa traducción de 6.21. Revisar también los alias y las licencias, incluso si el cambio solo parece editorial.
4. Cruzar cada cambio efectivo con las familias KSE y las operaciones documentadas; registrar la evidencia de versiones, fuente, limitaciones y prueba pendiente. No adjudicar competencias ROOT/COMM/ADMIN/Trilobytes sin una evaluación posterior.
5. Cerrar solo cuando cada delta relevante tenga clasificación y verificación; registrar de manera independiente los cambios de semántica que no se reflejen en los archivos enumerados y la revisión humana.

**Estado:** inventario diferencial de rutas y tablas terminado en el alcance definido; revisión semántica por operación e incorporación diferencial del manual en curso. No se ha compilado, ejecutado ni comprobado firma criptográfica de los kernels; tampoco se ha comprobado en ejecución la ABI. Las demás arquitecturas no están cubiertas por el catálogo numérico x86.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

**Documentos de esta sección**

- [manual-es/F_CREATED_QUERY.md](manual-es/F_CREATED_QUERY.md)
- [manual-es/F_DUPFD_QUERY.md](manual-es/F_DUPFD_QUERY.md)
- [manual-es/file_getattr.md](manual-es/file_getattr.md)
- [manual-es/file_setattr.md](manual-es/file_setattr.md)

<!-- magnux:navigation:end -->
