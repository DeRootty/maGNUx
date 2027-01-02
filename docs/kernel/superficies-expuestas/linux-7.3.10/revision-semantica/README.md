# Revisión semántica diferencial: Linux 6.18.66 → 7.3.10

> [Diferencial general](../README.md) · [Inventario de rutas](../inventario.md) · [Manual diferencial](../man-pages.md)

Los lotes fijan evidencia de las dos revisiones exactas del kernel. Se mantienen independientes el inventario de archivos, la revisión por contrato y las pruebas de ejecución. Una modificación meramente editorial de una cabecera no demuestra que la implementación sea semánticamente idéntica.

**Auditoría referencial 001–059 (01-01-2027):** [acta de cierre y evidencia](auditoria-referencial-001-059.md). Rectificación no contabilizable como lote; 129/514 rutas referenciadas, residual 385. En el corte auditado el 060 era el siguiente lote natural, no iniciado por dicha auditoría. El cierre 060 se registra más abajo.

| Lote | Contrato | Estado |
|---|---|---|
| 001 | [Landlock: ABI 7 → 11, derechos, auditoría y credenciales](landlock.md) | Revisión estática focalizada; cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 001 | [Cabecera UAPI de capacidades](capability.md) | Diferencia editorial comprobada; implementación pendiente |
| 002 | [Creación de procesos, autoreap, NNP y unshare](procesos.md) | Cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 002 | [pidfd: liberación e información](pidfd.md) | Cambios confirmados; pruebas pendientes |
| 002 | [prctl 79–81: RSEQ y CFI](prctl.md) | Contratos confirmados; disponibilidad y pruebas pendientes |
| 002 | [Cruce con man-pages](man-pages-lote-002.md) | Cribado contrastado con fuente kernel; revisión textual pendiente |
| 003 | [Montajes y namespaces](montajes.md) | Cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 003 | [Raíz VFS: nullfs, failfs, pivot_root](raiz-vfs.md) | Cambios confirmados; validación en arranque pendiente |
| 003 | [fcntl y delegaciones](delegaciones.md) | Cambios confirmados; matriz por FS y pruebas pendientes |
| 003 | [Apertura: O_EMPTYPATH y OPENAT2_REGULAR](apertura.md) | Cambios confirmados; pruebas pendientes |
| 003 | [Cruce con man-pages](man-pages-lote-003.md) | Cribado contrastado con fuente kernel; revisión textual pendiente |
| 004 | [io_uring: formatos SQE, rewind, timeout, socket y bucle BPF](io-uring.md) | Cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 004 | [io_uring: restricciones de anillo/tarea y filtros BPF](io-uring-restricciones.md) | Cambio semántico de lista clásica confirmado; pruebas pendientes |
| 004 | [ZCRX: cabecera, registro, control, eventos y consultas](io-uring-zcrx.md) | Cambios confirmados; pruebas por hardware y ABI pendientes |
| 005 | [Dispositivos de bloques: zonas, trazas, uring_cmd](almacenamiento-bloques.md) | Cambios confirmados; dos diferencias de contrato/compat pendientes de prueba |
| 005 | [Atributos, cierre forzado y consultas Btrfs](atributos-y-fs.md) | Cambios confirmados; matriz por FS y pruebas pendientes |
| 005 | [Memoria: userfaultfd, PAGEMAP_SCAN, NUMA y mseal](memoria.md) | Cambios semánticos confirmados; pruebas y cobertura exhaustiva pendientes |
| 005 | [Cruce con man-pages](man-pages-lote-005.md) | Cribado por hash; revisión textual pendiente |
| 006 | [FUSE 7.46: buffer pools y zero-copy](fuse.md) | Cambios confirmados; pruebas de protocolo y compatibilidad pendientes |
| 006 | [Btrfs REMAP_TREE](btrfs-remap.md) | Incompatibilidad persistente condicional confirmada; pruebas de montaje pendientes |
| 006 | [F2FS alias](f2fs-alias.md) | Cambios de ioctl y nombres confirmados; pruebas pendientes |
| 006 | [XFS monitor de salud, medios y geometría](xfs-salud.md) | Cambios confirmados; pruebas pendientes |
| 006 | [Cruce con man-pages](man-pages-lote-006.md) | Cribado por hash; revisión textual pendiente |
| 007 | [BPF: firma, atributo común y asociación STRUCT_OPS](bpf-syscall.md) | Firma ampliada con compatibilidad condicionada; pruebas pendientes |
| 007 | [BPF: mapas, per-CPU y ring buffer](bpf-mapas.md) | Nuevos tipos y cambios semánticos confirmados; pruebas pendientes |
| 007 | [seccomp: convención interna y parámetros BPF](seccomp.md) | Equivalencia localizada y efecto indirecto; pruebas pendientes |
| 007 | [Cruce con man-pages](man-pages-lote-007.md) | Cribado por hash; revisión textual pendiente |
| 008 | [BPF tracing: sesiones, enlaces múltiples y cgroups](bpf-tracing.md) | Cambios confirmados; pruebas y cobertura exhaustiva pendientes |
| 008 | [BPF helpers: dynptr y red](bpf-helpers.md) | Cambios de tamaños, flags y efectos confirmados; pruebas pendientes |
| 008 | [perf: callchain diferida, data_src y fdinfo](perf-event.md) | Cambios confirmados; PMU, pruebas y revisión exhaustiva pendientes |
| 008 | [audit: máscara y formato de registro](audit.md) | Cambios semánticos confirmados; pruebas pendientes |
| 008 | [ptrace: dumpability, autoreap y macros x86](ptrace.md) | Cambios confirmados; matriz de autoridad y pruebas pendientes |
| 008 | [Cruce con man-pages](man-pages-lote-008.md) | Cribado por hash; revisión textual pendiente |
| 009 | [Credenciales, dumpability y coredump](credenciales-dumpability.md) | Cambios confirmados; matriz de ejecución pendiente |
| 009 | [Acceso entre procesos](acceso-entre-procesos.md) | Controles locales y dependencia indirecta; pruebas pendientes |
| 009 | [Namespaces, listns y handles](namespaces-visibilidad.md) | Cambios confirmados y discrepancia de buffer; pruebas pendientes |
| 009 | [procfs: subset, red y propiedad](procfs.md) | Cambios semánticos confirmados; pruebas pendientes |
| 009 | [Cruce con man-pages](man-pages-lote-009.md) | Cribado por hash; revisión textual pendiente |
| 010 | [binfmt_misc: registro, activación y cuota](binfmt-misc.md) | Cambios confirmados; discrepancias preexistentes y pruebas pendientes |
| 010 | [binfmt_misc BPF](binfmt-misc-bpf.md) | Nuevo tipo B, struct_ops y kfuncs; pruebas pendientes |
| 010 | [Exec: identidad y sustitución de loader](exec-identidad.md) | Cambios semánticos confirmados; casos combinados y pruebas pendientes |
| 010 | [ELF, auxv, regset y coredump](elf-coredump.md) | Cambios confirmados; hardware y pruebas pendientes |
| 010 | [Cruce con man-pages](man-pages-lote-010.md) | Cribado por hash; revisión textual pendiente |
| 011 | [io_uring: recursos registrados y buffers proporcionados](io-uring-recursos.md) | Cambios confirmados; contabilidad combinada y pruebas pendientes |
| 011 | [io_uring: regiones, resize y fdinfo](io-uring-memoria-colas.md) | Cambios confirmados; MMU/NOMMU, resize y observabilidad pendientes de prueba |
| 011 | [io_uring: SEND, RECV, SEND_ZC y RECVMSG](io-uring-operaciones-red.md) | Ampliación de buffers fijos e identidad de notificación confirmadas; pruebas pendientes |
| 011 | [io_uring: cancelación, MSG_RING e IOPOLL](io-uring-cancelacion.md) | Cambios confirmados; concurrencia, drivers y pruebas pendientes |
| 011 | [Cruce con man-pages](man-pages-lote-011.md) | Cribado por hash; revisión textual pendiente |
| 012 | [io_uring: espera, tiempo y CQE](io-uring-espera-tiempo.md) | Conversión de tiempos y espacio CQE32 confirmados; pruebas pendientes |
| 012 | [io_uring: task_work y ciclo de vida](io-uring-task-work.md) | Colas y notificaciones contrastadas; efectos concurrentes pendientes |
| 012 | [io_uring: poll, NAPI, futex y waitid](io-uring-poll-futex.md) | Ciclo NAPI y sincronización; pruebas pendientes; WAITID sin delta localizado |
| 012 | [io_uring: bucle BPF struct_ops](io-uring-bucle-bpf.md) | Ruta alternativa de enter, autoridad de carga e interfaz BTF; pruebas pendientes |
| 012 | [Cruce con man-pages](man-pages-lote-012.md) | Cribado por hash; revisión textual pendiente |
| 013 | [io_uring: archivos fijos y exportación](io-uring-archivos-fijos.md) | Rechazo O_PATH confirmado; orden recepción y concurrencia pendientes de prueba |
| 013 | [io_uring: rutas, apertura y audit](io-uring-rutas-vfs.md) | Flags, captura y validaciones contrastadas; pruebas pendientes |
| 013 | [io_uring: E/S archivo y consejo](io-uring-es-archivo.md) | Comprobación iovec y FADVISE; equivalencia localizada FTRUNCATE; pruebas pendientes |
| 013 | [io_uring: epoll, pipe y xattr de socket](io-uring-epoll-pipe-xattr.md) | Cambios de despertar, permiso y límites confirmados; pruebas pendientes |
| 013 | [Cruce con man-pages](man-pages-lote-013.md) | Cribado por hash; revisión textual pendiente |
| 014 | [URING_CMD y NVMe](io-uring-cmd-nvme.md) | Admisión admin no sondeada, terminación local y diagnóstico; pruebas pendientes |
| 014 | [ublk control y descriptores](ublk-control.md) | Flags, stride y parada condicionada; salvedad de autoridad y pruebas pendientes |
| 014 | [ublk batch](ublk-batch.md) | PREP/COMMIT/FETCH multishot y retornos; concurrencia pendiente |
| 014 | [ublk datos](ublk-datos.md) | SHMEM_ZC e integridad, codificación condicional y permisos; pruebas pendientes |
| 014 | [Otros consumidores URING_CMD](io-uring-cmd-consumidores.md) | Cruce de socket, mock y bloque; cobertura restante pendiente |
| 014 | [Cruce con man-pages](man-pages-lote-014.md) | Cribado por hash; revisión textual pendiente |
| 015 | [MADVISE y process_madvise: validación, alcance y resultados](madvise-validacion.md) | Cambios de validación y admisión confirmados; pruebas pendientes |
| 015 | [MADVISE: guardas, descarte, swap y folios](madvise-efectos.md) | Cambios de elegibilidad/concurrencia; pruebas pendientes |
| 015 | [FADVISE: offsets y writeback VFS](fadvise-vfs.md) | Rechazo genérico confirmado; equivalencia localizada y pruebas pendientes |
| 015 | [Mapeos MM/VFS: mremap, mincore y protección](mapeos-mm-vfs.md) | Cambios de admisión y recorrido; pruebas pendientes |
| 015 | [Cruce con man-pages](man-pages-lote-015.md) | Cribado por hash; revisión textual pendiente |
| 016 | [ioctl: despacho, ABI y autoridad](ioctl-despacho.md) | Equivalencia localizada del despachador; comandos particulares pendientes |
| 016 | [epoll: creación, control y referencias](epoll-control.md) | Cambios de referencias y anidamiento; concurrencia pendiente |
| 016 | [epoll: espera, entrega y observabilidad](epoll-espera.md) | Recálculo de slack, copia de eventos y fdinfo; pruebas pendientes |
| 016 | [poll/select e io_uring](notificacion-poll.md) | Rechazo localizado de timeval negativo; sincronización pendiente de ensayo |
| 016 | [eventfd, signalfd y timerfd](notificacion-descriptores.md) | Gestión de descriptores y vencimientos; pruebas pendientes |
| 016 | [Cruce con man-pages](man-pages-lote-016.md) | Cribado por hash; revisión textual pendiente |
| 017 | [TTY, PTY y consolas](tty-consolas.md) | Validación de VT, reapertura y colas; pruebas pendientes |
| 017 | [UART y puerto serie](tty-serie.md) | Estado de puerto, espera y SERIAL_IO_BUS; pruebas pendientes |
| 017 | [USB, HID y entrada](ioctl-dispositivos.md) | Validación USB y equivalencia localizada de despacho; pruebas pendientes |
| 017 | [ioctl FS y compatibilidad](ioctl-fs-compat.md) | Btrfs compat, copia ext4, F2FS y XFS; pruebas pendientes |
| 017 | [fscrypt](fscrypt-politica.md) | Política, implementación y ciclo de claves; pruebas pendientes |
| 017 | [fs-verity y cuota](fsverity-integridad.md) | Publicación, medida, avisos TTY; pruebas pendientes |
| 017 | [Cruce con man-pages](man-pages-lote-017.md) | Cribado por hash; revisión textual pendiente |
| 018 | [Sockets: despacho, opciones y descriptores](sockets-despacho.md) | SO_PEERPIDFD, iteradores y copias; pruebas pendientes |
| 018 | [AF_UNIX: ruta, autoridad, SCM](sockets-unix.md) | Permisos, Landlock y contabilidad; pruebas pendientes |
| 018 | [IPv4/IPv6: familias y opciones retiradas](sockets-familias-ip.md) | UDP-Lite, IPV6_ADDRFORM y disponibilidad; pruebas pendientes |
| 018 | [TCP: información y recursos](sockets-tcp-recursos.md) | Layout TCP_INFO, buffers, memoria; compat y pruebas pendientes |
| 018 | [Netlink: grupos, diagnóstico y validación](sockets-netlink.md) | Admisión, publicación y políticas; pruebas pendientes |
| 018 | [AF_PACKET y CAN RAW](sockets-packet-can.md) | Entrega, opciones y capacidades de dispositivos; pruebas pendientes |
| 018 | [Cruce con man-pages](man-pages-lote-018.md) | Bytes verificados, discrepancia IPV6_ADDRFORM y EACCES cotejado; revisión textual integral pendiente |
| 019 | [Red: identidad de namespace, NSID y autoridad](red-namespaces-nsid.md) | Asignación, baja y autorización del namespace destino |
| 019 | [Rtnetlink: inventario de enlaces, consultas y eventos](red-rtnetlink-enlaces.md) | NAME_ONLY, VF, uevent, timestamping y selección TX |
| 019 | [Direccionamiento IPv4/IPv6, reglas y retirada de rutas](red-rutas-direcciones.md) | Nuevos atributos, validación, notificación causal y nexthop |
| 019 | [Bridge: STP, VLAN y propagación de vecinos](red-bridge-vecinos.md) | Proveedor STP, reenvíos y validación NS/NA |
| 019 | [Dispositivos virtuales: TUN/TAP, netkit y Geneve](red-dispositivos-virtuales.md) | Backpressure, filtros y topologías; pruebas pendientes |
| 019 | [Cruce con man-pages](man-pages-lote-019.md) | Bytes verificados, delta unshare y omisión complementaria RTNL; revisión integral pendiente |
| 020 | [Ethtool](red-ethtool.md) | MSE, coalescencia, RSS, canales, timestamping, legado y eventos |
| 020 | [Devlink](red-devlink.md) | Identidad, default, arrays, recursos, tasas; discrepancia de representación por ensayar |
| 020 | [Netdev Generic Netlink](red-netdev-genl.md) | Cesión RX, DMA-BUF, NAPI, page-pool |
| 020 | [Socket diagnostics](red-sock-diag.md) | DELACK, proveedor retirado y corrección documental UNIX |
| 020 | [XFRM](red-xfrm.md) | Identidad MARK, migración, evidencia y estadísticas |
| 020 | [Cruce con man-pages](man-pages-lote-020.md) | Bytes verificados; dos cotejos localizados en sock_diag.7; revisión integral pendiente |
| 021 | [Netfilter y nftables](netfilter-nftables.md) | Autoridad, políticas de atributos, commit, compat y evaluación |
| 021 | [Conntrack](netfilter-conntrack.md) | Límites, profundidad, expectativas, eventos y UDP |
| 021 | [Helpers y objetos CT](netfilter-helpers.md) | Identidad, alta/baja, referencias y NAT |
| 021 | [NFQUEUE y NFLOG](netfilter-nfqueue-nflog.md) | Flags, credenciales, seguridad, cabeceras, reinyección |
| 021 | [Flowtable y connlimit](netfilter-flowtable.md) | Túneles, encapsulación, conteo y offload |
| 021 | [Cruce con man-pages](man-pages-lote-021.md) | Bytes verificados; falta de detalle en netlink.7; revisión integral pendiente |
| 022 | [BTF](bpf-btf-formato.md) | Cabecera, layout, anchura de campos, etiquetas de tipo |
| 022 | [bpffs y autoridad](bpf-bpffs-autoridad.md) | xattrs, lectura de mapas, token y visibilidad de helpers |
| 022 | [Programas, links y TEST_RUN](bpf-programas-observacion.md) | Información, autorización, adjunto y salida parcial |
| 022 | [Arena](bpf-arena-memoria.md) | mmap, efectos de fault y reserva/liberación |
| 022 | [AF_XDP](bpf-af-xdp.md) | Identidad lógica/física, UMEM, completions y checksums |
| 022 | [Cruce con man-pages](man-pages-lote-022.md) | Bytes verificados; delta localizado bpf.2 y cobertura parcial |
| 023 | [Control RTNL y qdisc](tc-qdisc-control.md) | Filtros, serialización, diagnóstico y activación |
| 023 | [Observación de qdisc](tc-qdisc-observacion.md) | Tracepoint, motivos, GSO, ráfagas y resultados |
| 023 | [CAKE multicolas](tc-cake-multicola.md) | Nueva modalidad, límites de configuración y estadísticas agregadas |
| 023 | [Netem, FQ y DualPI2](tc-netem-fq-temporizacion.md) | Nuevas estadísticas, reloj, temporización y descarte |
| 023 | [Acciones TC](tc-acciones-clasificadores.md) | Mirred, gate, csum y coherencia de CT |
| 023 | [Cruce con man-pages](man-pages-lote-023.md) | Bytes verificados; cobertura parcial de rtnetlink.7 sin cambio de texto |
| 024 | [ipset](netfilter-ipset.md) | Revisión, vida útil, concurrencia y contabilidad de prefijos |
| 024 | [IPVS administración](netfilter-ipvs-control.md) | Límites por netns, carga, tamaño publicado y nuevos diagnósticos |
| 024 | [IPVS tráfico y sincronización](netfilter-ipvs-datapath.md) | Hash NAT, puertos, FTP, backup y ruta de destino |
| 024 | [Extensiones xtables](netfilter-xtables-extensiones.md) | Compat, ARP, validación, fragmentación, IDLETIMER y propietario |
| 024 | [Extensiones NFNETLINK](netfilter-nfnetlink-extensiones.md) | Políticas de atributos, errores y proveedor de timeout |
| 024 | [Cruce con man-pages](man-pages-lote-024.md) | Bytes verificados; cobertura IPVS parcial y discrepancia de defaults en documentación kernel |
| 025 | [AF_VSOCK identidad](sockets-vsock-namespace.md) | Namespaces, CID, sysctl, transportes y observación |
| 025 | [AF_VSOCK transporte](sockets-vsock-transporte.md) | Conexiones, envío, opciones y pruebas de regresión |
| 025 | [TIPC sockets](sockets-tipc.md) | Validación de direcciones, filtro SYN, grupos y opciones de socket |
| 025 | [TIPC proveedores](sockets-tipc-proveedores.md) | UDP/IPv6, failover, monitor y rotación de claves |
| 025 | [Cruce con man-pages](man-pages-lote-025.md) | Originales 6.20 comprobados; resultados de 6.21 recuperados del manifiesto previo, nuevo contraste textual L025-T pendiente |
| 026 | [AF_ALG política](sockets-af-alg-politica.md) | Nuevo sysctl, listas de admisión, proveedor y errores |
| 026 | [AF_ALG operaciones](sockets-af-alg-operaciones.md) | Vía síncrona, deprecación y límites de continuidad |
| 026 | [RDS control](sockets-rds-control.md) | getsockopt, RDS_INFO, registro de proveedores y vida útil |
| 026 | [RDS multipath](sockets-rds-multipath.md) | Negociación, identificación de rutas, colas y drenado |
| 026 | [RDS RDMA y pruebas](sockets-rds-rdma.md) | Validación CMSG, extensiones de protocolo y pruebas upstream |
| 026 | [Cruce con man-pages](man-pages-lote-026.md) | 17 originales de 6.20 revalidados; destino del cribado previo, contraste textual L026-T pendiente |
| 027 | [SCTP autenticación](sockets-sctp-auth.md) | Validación, retorno interno y límites de recepción |
| 027 | [SCTP ciclo de vida](sockets-sctp-ciclo.md) | Persistencia de vinculación, clonación y migración de asociación |
| 027 | [MPTCP gestión](sockets-mptcp-gestion.md) | Límites de endpoints y subflujos, nuevo observable y autoridad |
| 027 | [MPTCP datos](sockets-mptcp-datos.md) | Lectura a pipe, recepción, métricas y envío |
| 027 | [MPTCP ciclo de vida](sockets-mptcp-ciclo.md) | Fallback, referencias, contabilidad y criterios de aceptación |
| 027 | [Cruce con man-pages](man-pages-lote-027.md) | 19 originales de 6.20 revalidados; destino del cribado previo, contraste textual L027-T pendiente |
| 028 | [AF_RXRPC: consultas, seguridad y transporte](sockets-rxrpc.md) | RXKAD/FIPS, proveedor criptográfico, opciones, MTU y KUnit |
| 028 | [AF_LLC: conexión y opciones](sockets-llc.md) | Retorno EINPROGRESS, longitud y copia; equivalencia localizada de ventana |
| 028 | [IEEE 802.15.4: sockets y proveedores](sockets-ieee802154.md) | Autoridad, identidad y rollback netns, opciones, seguridad, recepción y asociaciones |
| 028 | [Cruce con man-pages](man-pages-lote-028.md) | Tres originales de claves revalidados, nueve páginas reutilizadas; contraste textual L028-T pendiente |
| 029 | [AF_BLUETOOTH: disponibilidad, opciones y PHY](sockets-bluetooth-control.md) | Retirada CMTP, consultas acotadas, escritura BT_PHY |
| 029 | [L2CAP: recepción, créditos y concurrencia](sockets-bluetooth-l2cap.md) | Setup diferido, memoria y créditos, identificadores, cierre |
| 029 | [ISO/SCO/RFCOMM: identidad, consulta y ciclo de vida](sockets-bluetooth-iso-rfcomm.md) | Rebind PAST, resolución RPA, QoS/BASE, codec, sesión y TTY |
| 029 | [AF_NFC: UAPI, sockets y envío digital](sockets-nfc.md) | Cribado localizado de UAPI, RAW/LLCP/netlink, propiedad de skb |
| 029 | [Cruce con man-pages](man-pages-lote-029.md) | 14 originales y dos complementarias reutilizados; contraste textual L029-T pendiente |
| 030 | [Management: admisión, SCI y observación de seguridad](bluetooth-mgmt-contratos.md) | LOAD_CONN_SUBRATE, descubrimiento, éxito parcial, eventos y reset |
| 030 | [Management: configuración y colas](bluetooth-mgmt-configuracion.md) | TLV, flags, identidad de publicidad y Mesh |
| 030 | [HCI: operaciones y debugfs](bluetooth-hci-operaciones.md) | PHY/PAST downstream, características LE, modo DUT; rectificación L029-B no contabilizable |
| 030 | [SMP: proveedor y seguridad](bluetooth-smp-seguridad.md) | CMAC, tamaño de clave, OOB, RCU, registro BR/EDR |
| 030 | [Cruce con man-pages](man-pages-lote-030.md) | Diez originales y dos complementarias reutilizados; contraste textual L030-T pendiente |
| 031 | [BNEP/HIDP: control y retirada de sesión](bluetooth-bnep-hidp.md) | Equivalencia localizada BNEP, retirada coordinada de L2CAP HIDP, análisis de compilación |
| 031 | [Bluetooth 6LoWPAN: recepción y cierre](bluetooth-6lowpan.md) | Consumo de skb, retorno callback, orden de locks, listener y debugfs |
| 031 | [6LoWPAN común e IEEE 802.15.4](red-6lowpan-proveedores.md) | Identidad, longitud UDP corta, cota de fragmento |
| 031 | [NFC HCI/NCI y proveedores](nfc-proveedores-hci-nci.md) | Asignación localizada, ldisc y admisión UART, LLCP y SE |
| 031 | [Cruce con man-pages](man-pages-lote-031.md) | 13 originales y dos complementarias reutilizados; contraste textual L031-T pendiente |

| 032 | [SMC: negociación y error](sockets-smc-negociacion.md) | Perfil BPF hs_ctrl, herencia, opciones SYN/SYN-ACK, sk_err |
| 032 | [SMC: recursos y proveedores](sockets-smc-recursos.md) | WR/QP, ENOMEM, buffers contiguos, PNET e ISM |
| 032 | [MCTP: control del socket](sockets-mctp-control.md) | Dirección, ADDR_EXT, despacho y límites de entrega |
| 032 | [MCTP: rutas](sockets-mctp-rutas.md) | Origen nulo, referencia viva, destino nulo y MTU |
| 032 | [Cruce con man-pages](man-pages-lote-032.md) | 13 originales y dos complementarias reutilizados; contraste textual L032-T pendiente |

| 033 | [KCM: multiplexación y transporte](sockets-kcm.md) | Admisión TCP stream, ULP/TLS, callbacks, clone, longitud |
| 033 | [X.25: ciclo y control](sockets-x25.md) | Ruta en EINPROGRESS, clonado LSM, get, proc inode |
| 033 | [AX.25, ROSE y NET/ROM: retirada](sockets-radio-retirada.md) | Construcción, registro, controles y proc retirados |
| 033 | [Radio: drivers e identificadores](sockets-radio-identificadores.md) | Hamradio/TTY, UAPI y números conservados frente a proveedor |
| 033 | [Cruce con man-pages](man-pages-lote-033.md) | 13 originales y dos complementarias reutilizados; contraste textual L033-T pendiente |

| 034 | [AppleTalk: retirada](sockets-appletalk-retirada.md) | DDP/AARP, registro, controles, SNAP e identificadores |
| 034 | [CAIF: retirada](sockets-caif-retirada.md) | Socket, apilado, flujo, rtnl y cabeceras públicas |
| 034 | [CAIF: transportes](sockets-caif-transportes.md) | Serial/TTY, virtio, USB; identificadores supervivientes |
| 034 | [HIPPI: retirada](red-hippi-retirada.md) | RoadRunner, firmware, ioctl y tipo de enlace |
| 034 | [Cruce con man-pages](man-pages-lote-034.md) | 13 originales y dos complementarias reutilizados; contraste textual L034-T pendiente |

| 035 | [AF_IUCV: identidad, opciones y proveedor](sockets-iucv.md) | S390, z/VM/HiperSockets, getsockopt y CP |
| 035 | [AF_PHONET: sockets, pipe y proc](sockets-phonet.md) | Control de respuesta, PNPIPE, inode, autoridad |
| 035 | [L2TP](red-l2tp.md) | Multicast netns, política IPv6, flowlabel y UDP |
| 035 | [PPPoL2TP](sockets-pppol2tp.md) | Reserva de cabecera y copia de opciones |
| 035 | [PPPoX, PPPoE y PPTP](sockets-pppox-pppoe-pptp.md) | Construcción, retirada relay, GRO/GSO y recepción PPTP |
| 035 | [PPP genérico](red-ppp-proveedor.md) | Canal, refs, locks y error de entrada |
| 035 | [Cruce con man-pages](man-pages-lote-035.md) | 13 originales y dos complementarias reutilizados; contraste textual L035-T pendiente |

| 036 | [ATM PVC](sockets-atm-pvc.md) | Admisión, QoS/AAL, anchura SO_SETCLP, estado y copia |
| 036 | [ATM SVC: retirada](sockets-atm-svc-retirada.md) | Señalización, sesión, dirección y controles retirados |
| 036 | [ATM: proveedores retirados](red-atm-proveedores-retirada.md) | CLIP/LANE/MPOA, dummy/ATMTCP, drivers y Solos |
| 036 | [PPPoATM y BR2684](red-atm-pppoatm-br2684.md) | Canal, asociación, filtros, estado y autoridad |
| 036 | [ATM: ioctl y observación](red-atm-ioctl-observacion.md) | Precedencia de errores, SONET, proc/sysfs y UAPI |
| 036 | [Cruce con man-pages](man-pages-lote-036.md) | 17 originales y dos complementarias reutilizados; contraste textual L036-T pendiente |

| 037 | [USB ATM: núcleo](red-atm-usb-nucleo.md) | AAL5, VCC, ioctl, URB y desconexión |
| 037 | [USB ATM: proveedores](red-atm-usb-proveedores.md) | CXACRU, SpeedTouch, UEagle y XUSBATM |
| 037 | [ATM documentación y sch_atm](red-atm-documentacion-qdisc.md) | Dos documentos retirados; ausencia bilateral de qdisc |
| 037 | [PPP sobre TTY](red-ppp-tty.md) | Disciplinas, ioctl, framing y error de canal |
| 037 | [PPP compresores](red-ppp-compresores.md) | BSD, Deflate, MPPE y política FIPS |
| 037 | [Cruce con man-pages](man-pages-lote-037.md) | Diez originales y una complementaria reutilizados; contraste textual L037-T pendiente |

| 038 | [WireGuard: control Netlink/YNL](red-wireguard-netlink.md) | Política por comando, validación anidada, autoridad y efectos |
| 038 | [WireGuard: datos y recursos](red-wireguard-datos.md) | RCU, BLAKE2s, sockets, longitud y pruebas |
| 038 | [IPIP, GRE IPv4 y OVS](red-tuneles-ipv4-gre.md) | MTU, estadísticas, inicialización de cabecera, retirada OVS legacy |
| 038 | [SIT, ip6tnl y GRE IPv6](red-tuneles-ipv6-sit.md) | PRL, TLV, PMTU, cabeceras, sincronización |
| 038 | [FOU/GUE y pruebas de túneles](red-tuneles-fou-pruebas.md) | Control, skb, UDP, multicast y nuevas pruebas |
| 038 | [Cruce con man-pages](man-pages-lote-038.md) | 15 originales y dos complementarias reutilizados; contraste textual L038-T pendiente |

| 039 | [VXLAN: sockets y datos](red-vxlan-socket-datos.md) | RCU, vecinos IPv6, GSO, doble encapsulación |
| 039 | [VXLAN: MDB y VNI](red-vxlan-mdb-vni.md) | Asignación, estadísticas, notificaciones |
| 039 | [BareUDP](red-bareudp.md) | Mutex por red, vida de socket y protocolo real de metadatos |
| 039 | [GTP](red-gtp.md) | Vida de socket, Contexto PDP, recepción Echo |
| 039 | [OVS: vports legacy](red-ovs-vports-legacy.md) | Retirada VXLAN/Geneve, esquema/dispatch y migración, upcall |
| 039 | [VXLAN y OVS: pruebas](red-vxlan-ovs-pruebas.md) | Cobertura estática ampliada, ejecución pendiente |
| 039 | [Cruce con man-pages](man-pages-lote-039.md) | 15 originales y dos complementarias reutilizados; contraste textual L039-T pendiente |

| 040 | [OVS: UAPI, datapath y flows](red-ovs-datapath-flows.md) | Identidad, despacho, recursos y tabla hash |
| 040 | [OVS: acciones IP](red-ovs-acciones-ip.md) | Offset de transporte, escrituras, checksum y fragmentación |
| 040 | [OVS: conntrack y meter](red-ovs-ct-meter.md) | Referencias, RCU, límites y arrays flexibles |
| 040 | [OVS y psample](red-ovs-psample.md) | Grupos, muestras, multicast y autoridad |
| 040 | [OVS: clientes y control](red-ovs-clientes-control.md) | SET, VLAN/TTL, claves y precisión de pruebas |
| 040 | [Cruce con man-pages](man-pages-lote-040.md) | 15 originales y dos complementarias reutilizados; contraste textual L040-T pendiente |

| 041 | [MACVLAN/MACVTAP](red-macvlan-macvtap.md) | Autoridad de lowerdev, difusión y observación RCU |
| 041 | [IPVLAN/IPVTAP y TAP](red-ipvlan-ipvtap.md) | Dirección, multicast, refs, retirada y colas |
| 041 | [Bonding: control](red-bonding-control.md) | Admisión, LACP y observación |
| 041 | [Bonding: datos](red-bonding-datos.md) | Monitor ARP, netpoll, XDP, reservas |
| 041 | [Team: RX/TX](red-team-control-datos.md) | Opciones nominales, despacho y validación |
| 041 | [VRF](red-vrf-recursos.md) | Redirección y vida de dst IPv4/IPv6 |
| 041 | [Pruebas de dispositivos virtuales](red-virtuales-pruebas.md) | Cobertura y dependencias ampliadas, sin ejecución |
| 041 | [Cruce con man-pages](man-pages-lote-041.md) | 15 originales y dos complementarias reutilizados; contraste textual L041-T pendiente |

| 042 | [VLAN 802.1Q: propagación, QoS y ciclo de vida](red-vlan-control.md) | Propagación diferida de estado, MTU y características, Mapas de prioridad de egreso: ausencia, borrado y lectura RCU, Liberación de promisc/allmulti y descarga del dispositivo |
| 042 | [VLAN 802.1Q: integridad de metadatos y lectura protocolaria](red-vlan-datos.md) | Inserción y retirada de etiquetas con metadatos de skb, Lectura de EtherType y profundidad con proveedor externo al encabezado |
| 042 | [MACsec: configuración, referencias, efectos y observación](red-macsec.md) | Retirada diferida de asociaciones seguras TX/RX, Ventana de replay XPN y publicación parcial de configuración, Observación de configuración, offload y contadores |
| 042 | [HSR/PRP: RedBox, admisión y observación](red-hsr-prp-control.md) | Admisión PRP con interlink y tratamiento de índice inválido, Proxy-announce, clasificación y aislamiento de segmentos PRP, Dump de atributos, estado de nodo y restauración MAC |
| 042 | [HSR/PRP: descarte de duplicados y continuidad de nodos](red-hsr-prp-duplicados.md) | Nuevo seguimiento de secuencia por bitmap disperso, Fusión, caducidad y vida del registro de nodos |
| 042 | [VLAN, MACsec y HSR/PRP: evidencia de pruebas sin ejecución](red-vlan-macsec-hsr-pruebas.md) | Selftests y KUnit: ampliación comprobada, resultado pendiente |
| 042 | [Cruce con man-pages](man-pages-lote-042.md) | 15 originales y dos complementarias reutilizados; contraste textual L042-T pendiente |
| 043 | [netdevsim: recursos, configuración y ciclo de vida](red-netdevsim-control.md) | Retirada del límite VF configurable y recursos de puerto, Parámetro de runtime y valores por defecto, Publicación y retirada de interfaces debugfs FIB y ethtool |
| 043 | [netdevsim: trayecto de datos, offload simulado y PSP](red-netdevsim-datos.md) | Loopback, GRO y significado del contador RX, Aceptación TC simulada y representación de filtros VLAN, PSP: agotamiento SPI, cambio de fase y publicación RCU, Autopruebas: peers, defaults, dos retiradas locales |
| 043 | [virtio-net: memoria, DMA y ciclo de vida de buffers](red-virtio-net-memoria.md) | Page pool, propiedad de DMA y sincronización acotada, Contabilidad del buffer y reversión de ciclo de vida |
| 043 | [virtio-net y failover: progreso, observación y reconocimiento de capacidades](red-virtio-net-control.md) | Refill sin delayed work y notificación AF_XDP bidireccional, Observabilidad TX y negociación previa de GRO HW, Failover: operador no nulo y registro notificadores |
| 043 | [vDPA: asignación de espacio de direcciones y vida del proveedor](red-vdpa-control.md) | VHOST_VDPA_SET_GROUP_ASID: admisión por estado, Reset del simulador y parent de gestión vDPA |
| 043 | [vhost-net/vhost: flujo, IOTLB y límites de rings](red-vhost-net-iotlb.md) | Observación de disponibilidad y despertar de backend TUN, IOTLB: mensaje pendiente único por virtqueue y retirada, Used ring: límites de entradas y acceso a memoria de usuario, Representación de feature bits y compatibilidad de cabeceras |
| 043 | [Cruce con man-pages](man-pages-lote-043.md) | 15 originales y dos complementarias reutilizados; contraste textual L043-T pendiente |
| 044 | [VDUSE: negociación de versión, capacidades y admisión de colas](virt-vduse-version-control.md) | Negociación de versión explícita y compatibilidad por omisión, GET/SET_FEATURES: capacidades y modalidades optativas del proveedor, Configuración de grupos de cola y traslado de ASID confirmado por userspace |
| 044 | [VDUSE: espacios de direcciones, memoria registrada y descriptores de fichero](virt-vduse-iotlb.md) | IOTLB_GET_FD2 y distinción entre rango, espacio y descriptor transferido, Dominios y UMEM por ASID: recursos, referencias y liberación, Compat de estructuras y discrepancia de documentación técnica |
| 044 | [VDUSE: mensajes confirmados, suspensión y continuidad](virt-vduse-reaccion.md) | Reconocimiento de ready y fallo del proveedor, SUSPEND optativo, barreras de actividad y reinicio |
| 044 | [vDPA mlx5: configuración, restitución y memoria](virt-vdpa-mlx5.md) | Cambio MAC management condicionado por estado y efectos parciales, MTT: representación de reserva y alineación de memoria |
| 044 | [vDPA OCTEON: notificación del dispositivo y ciclo de vida](virt-vdpa-octep.md) | Eventos ADD/DEL de firmware y reconocimiento de estado, IRQ de gestión y datos, cambios de estado y limpieza |
| 044 | [vDPA: proveedores Alibaba, PDS, IFCVF, SolidRun y PCI](virt-vdpa-proveedores.md) | Admisión por IRQ de Alibaba y mapeo de notificación PDS, Cambios localizados sin nueva semántica externa demostrada |
| 044 | [Transporte virtio: orden de colas, observación y DMA](virt-transporte-rings.md) | Negociación IN_ORDER y cuatro disposiciones de cola, Observación concurrente y reconocimiento de progreso, Atributo DMA de entrada y garantías del llamante |
| 044 | [Transporte virtio: vida, versión y herramientas](virt-transporte-vida.md) | Vida del nodo, número de VF y reset de MMIO, PCI, identificación, herramientas y límites del ensayo |
| 044 | [Cruce con man-pages](man-pages-lote-044.md) | 16 originales y dos complementarias reutilizados; contraste textual L044-T pendiente |
| 045 | [Virtio balloon: capacidad, contabilidad y observación](virt-balloon-reporting.md) | Capacidad de reportar páginas negociada por proveedor, Orden y demora de page reporting, Contabilidad balloon y migración delegadas, Estadísticas del host y fallo de publicación, Fallo de configuración y retirada de actividad |
| 045 | [Virtio mem, input y RTC: estado y observación](virt-mem-input-rtc.md) | Admisión de virtio-mem en kernel de volcado, Buffer de entrada DMA de virtio-input, Referencia temporal elegida para cross timestamp PTP |
| 045 | [Virtio pmem: admisión, finalización y retirada](virt-pmem-flush.md) | Cola rota y rechazo de flush, ACK, visibilidad y finalización de solicitud, Freeze/remove: drenaje antes de eliminar colas |
| 045 | [Vhost SCSI y test: límites de recursos y finalización](virt-vhost-scsi-test.md) | max_io_vqs: normalización en la escritura, Reserva de matrices y alcance de memoria, Finalización de SCSI y capacidad declarada del fabric, Backend test y representación local de features |
| 045 | [Cruce con man-pages](man-pages-lote-045.md) | Nueve originales del manifiesto general reutilizados; contraste textual L045-T pendiente |
| 046 | [Virtio-fs: identidad, colas, datos y canal](virt-fs-colas-vida.md) | Vida del identificador de montaje y del dispositivo, ENOSPC: inserción en cola bajo el mismo lock, Reserva atómica fallida y continuidad de FORGET, Respuesta no escrita y frontera de evidencia, Canal FUSE y referencias del proveedor |
| 046 | [Virtio-GPU: negociación, tamaño y mapeo de blobs](virt-gpu-blob.md) | Feature BLOB_ALIGNMENT y consulta de requisito, Crecimiento del argumento DRM y adaptación por tamaño, Mapeo diferido: creación frente a disponibilidad |
| 046 | [Virtio-GPU: hibernación, colas y restauración](virt-gpu-restauracion.md) | Admisión condicionada al perfil VIRGL, Espera delimitada de colas y restitución, Objeto conservado y recurso reconstruido, DMA-BUF importado y resubmission |
| 046 | [Virtio-GPU: eventos de pantalla y admisión de salida](virt-gpu-observacion.md) | Vblank por temporizador frente a efecto físico, Admisión de salida y timeout de display info |
| 046 | [Cruce con man-pages](man-pages-lote-046.md) | Diez originales del manifiesto general reutilizados; contraste textual L046-T pendiente |
| 047 | [Consola: cotejo focalizado](virt-consola-vida.md) | Consola: admisión de TX y descarte durante freeze; Consola: propiedad y liberación de buffer TX; Consola: orden de freeze y restauración multiport; Consola: hot-unplug y sondeo HVC diferido; Consola: representación diagnóstica y UAPI |
| 047 | [Crypto: cotejo focalizado](virt-crypto-finalizacion.md) | Crypto: finalización de cola en workqueue BH; Crypto: selección por nodo NUMA; Crypto: representación del identificador y estabilidad UAPI |
| 047 | [Entropía: cotejo focalizado](virt-entropia-pm.md) | Entropía: aislamiento de grupo DMA; Entropía: pausa del alimentador HWRNG y sysfs |
| 047 | [Sonido: cotejo focalizado](virt-sonido-alcance.md) | Sonido: asignaciones y estabilidad de protocolo |
| 047 | [Cruce con man-pages](man-pages-lote-047.md) | Nueve originales reutilizados; L047-T pendiente |
| 048 | [Dispositivos char: retirada de proveedores históricos](char-retiradas-legacy.md) | DoubleTalk PC: retirada del proveedor de síntesis; Applicom: retiro operacional y residuo nominal; Mwave: retiro de control DSP y puerto serie asociado |
| 048 | [HWRNG: admisión, restitución y servicio observado](rng-fisicos-admision.md) | OMAP HWRNG: ampliación de admisión por arquitectura; OMAP HWRNG: restitución de clocks y referencia de PM; HiSilicon TRNG V2: proveedor incorporado y selección; HiSilicon TRNG V2: lectura, timeout y contador parcial; HWRNG: frontera de servicio, calidad y evidencia |
| 048 | [RNG físico y Crypto API: traslados y retirada Exynos](rng-traslados.md) | Qualcomm RNG: traslado y configuración; Qualcomm: dispositivo enlazado sin servicio de entropía; Xilinx Versal TRNG: traslado y dependencia de hash; Exynos PRNG: retirada de proveedor Crypto API y dependencia HASH |
| 048 | [Xilinx TRNG: semilla y contador de lectura](rng-xilinx-semantica.md) | Xilinx: extracción de semilla y saneamiento; Xilinx: devolución de longitud acumulada |
| 048 | [Cruce con man-pages](man-pages-lote-048.md) | Diez originales reutilizados; L048-T pendiente |
| 049 | [GPIB: promoción de subsistema y continuidad de UAPI](gpib-promocion-uapi.md) | Promoción de integración y configuración; Identificadores ioctl, estructuras y cabeceras públicas |
| 049 | [GPIB: apertura, autoridad y ciclo de vida](gpib-admision-vida.md) | Apertura sin solicitud automática gpibN; Registro de clase y nodos; Separación de autoridad de configuración y control de placa; Identidad de descriptor, referencias y restitución |
| 049 | [GPIB: transferencias, espera y observabilidad](gpib-transferencias-estado.md) | Longitud solicitada y material comunicado; Espera, estado y cola de eventos |
| 049 | [GPIB: proveedores USB y frontera de enlace](gpib-proveedores-usb.md) | Vida de dispositivos USB NI y Agilent; Agilent 82357a: coincidencia de identidad; LPVO USB: retiro de coincidencia estática y ruta raw |
| 049 | [GPIB: selección de variante Ines y otros proveedores](gpib-proveedores-bus.md) | Ines PCI XL: nuevo proveedor seleccionable; Ines: restitución de registros fallida; Reservas de recursos y propagación de error en proveedores; Bibliotecas 7210/9914 y continuidad de compilación |
| 049 | [Cruce con man-pages](man-pages-lote-049.md) | Nueve originales reutilizados; L049-T pendiente |
| 050 | [IIO: tipos, representación y precisión de atributos](iio-tipos-formatos.md) | Magnitudes, modificadores y atributos de evento; Formato de muestra en punto flotante; Decimal fijo de 64 bits en sysfs |
| 050 | [IIO: layout de muestras, estado y restitución](iio-buffer-vida.md) | Tamaño de registro, padding y posición de timestamp; Modo directo/buffer, disparador y DMA-BUF |
| 050 | [IIO: caudal, calibración y frecuencia](iio-proveedores.md) | Proveedor SLF3S: admisión, identidad y medición; Medio de calibración y recuperación parcial; Cros EC: entrada/salida de calibración y escala; Frecuencia, preferencia diferencial y texto AD7192 |
| 050 | [GPIO: UAPI estable, desregistro y evidencia de eventos](gpio-cdev-vida.md) | Declaraciones y disponibilidad de nodo GPIO; Lectura bloqueada, despertar y retirada del chip; IRQ, notificación y referencias al desregistrar; Clasificación de flanco, bits y observabilidad |
| 050 | [GPIO: descriptores, reservas de firmware y proxies](gpio-admision-proxy.md) | Preparación y publicación del descriptor de archivo; Reservas hog por firmware y resolución de nombres; GPIO compartido: admisión por proxy y restitución de alta; Arbitraje de dirección, voto y efecto material; Multiplexor GPIO de solo lectura y perfiles; Comedi: cribado de integración y denominación |
| 050 | [Cruce con man-pages](man-pages-lote-050.md) | Diez originales reutilizados; L050-T pendiente |
| 051 | [Allocinfo: interfaz binaria, observación y cursor](mm-allocinfo-ioctl.md) | Admisión y transición de allocinfo textual a interfaz binaria; Identidad de composición frente a consistencia de contadores; Posicionamiento filtrado y lectura siguiente; Representación de etiqueta, filtro y exactitud |
| 051 | [Live Update: UAPI, sesiones y ciclo de recursos](liveupdate-sesiones-ioctl.md) | Admisión de Live Update y exclusividad del dispositivo; Formato extensible, separación de comandos y compatibilidad; Registro y restitución de sesión por nombre; Preservación por token y selección del proveedor; Restitución por token, repetición y publicación del descriptor; Finalización, abandono y efecto de copia fallida |
| 051 | [KHO y Live Update: transición, compatibilidad y recuperación](kho-liveupdate-transicion.md) | KHO: retirada del control manual de finalización y cambio de carga; Transición kexec y serialización: admisión, reacción y rollback parcial; Contrato entre kernels, dependencias FLB y fallo de restitución |
| 051 | [Memfd: conservación selectiva y restitución](memfd-liveupdate-preservacion.md) | Admisión concreta de memfd y delimitación del proveedor; Congelación del mapeo, fijación de folios y coste del recurso; Reconstrucción del recurso y liberación tras restitución parcial; Propiedades no preservadas y discrepancias de autoridad y estado |
| 051 | [Cruce con man-pages](man-pages-lote-051.md) | Trece originales reutilizados; L051-T pendiente |
| 052 | [SyncLink GT/AC: retirada específica TTY/HDLC](synclink-retirada.md) | Retirada del proveedor, ABI nativa y compat, eventos/GPIO y personalidad HDLC |
| 052 | [SCC de radio e identificadores serie](scc-serie-identificadores.md) | Retirada específica de SCC, estado/autoridad ioctl y cambio declarativo serial; proveedores restantes pendientes |
| 052 | [Cruce con man-pages](man-pages-lote-052.md) | Ocho originales reutilizados; L052-T pendiente |
| 053 | [Proveedores de la interfaz serie: Moxa MUEx50 y UART sobre bus](serie-proveedores-moxa-bus.md) | Admisión, identidad, ciclo de vida, modos RS, umbral y TTY, UPIO_BUS concreto |
| 053 | [I2C: cambio editorial de UAPI, identidad del adaptador y recuperación](i2c-identidad-recuperacion.md) | Delta editorial, compat, registro/retirada, firmware y recuperación GPIO, SMBus |
| 053 | [Cruce con man-pages](man-pages-lote-053.md) | Siete originales reutilizados; L053-T pendiente |
| 054 | [Baycom: retirada de proveedores de radio y de la interfaz privada de depuración](baycom-retirada.md) | Admisión, SIOCDEVPRIVATE, diagnóstico, recursos y efectos antes de copia |
| 054 | [CAPI 2.0: retirada de dispositivo, mensajes, controladores y middleware](capi-retirada.md) | Descriptor, registro, controladores, mensajes, colas, NCCI/TTY, y CMTP |
| 054 | [mISDN: retirada de proveedor de socket y temporizador específico](misdn-retirada.md) | AF_ISDN persistente; admisión, bind, autoridad y temporizador |
| 054 | [Cruce con man-pages](man-pages-lote-054.md) | Diez originales reutilizados; L054-T pendiente |
| 055 | [CacheFiles: retirada del modo on-demand y continuidad de la caché ordinaria](cachefiles-ondemand-retirada.md) | Admisión, modalidad, protocolo, fd delegado, recuperación y observabilidad; caché ordinaria persistente |
| 055 | [EFS: retirada del proveedor nativo de lectura y persistencia de identificadores](efs-retirada.md) | Registro, selección, formato, montaje, lectura, exportación y statfs |
| 055 | [Cruce con man-pages](man-pages-lote-055.md) | Diecisiete originales reutilizados; L055-T pendiente |
| 056 | [Configfs: identidad y atributos](configfs-identidad-atributos.md) | Identidad, ciclo de vida, atributos textuales/binarios y discrepancia de close |
| 056 | [guest_memfd: identidad y vistas](guest-memfd-identidad-vistas.md) | Superblock, ioctl, mmap, NUMA, vinculación, fallocate y vida del inode |
| 056 | [nullfs/failfs: confirmaciones de identidad](nullfs-failfs-identidades.md) | Dos entradas contextuales del lote 003, no nuevos contratos |
| 056 | [Cruce man-pages](man-pages-lote-056.md) | Veinte originales reutilizados; L056-T pendiente |
| 057 | [DMA-BUF: retirada de estadísticas y observabilidad](dmabuf-estadisticas-observabilidad.md) | Sysfs retirado, vida del objeto, fdinfo, debugfs y tracepoints |
| 057 | [DMA-BUF: descriptores y sincronización](dmabuf-descriptores-sincronizacion.md) | Identidad, mmap, seek, poll, fences, nombre, revocación y udmabuf |
| 057 | [DMA-BUF heaps: proveedores](dmabuf-heaps-proveedores.md) | Asignación, alias CMA, DT, contabilidad, CoCo y mapeo de segmentos |
| 057 | [Cruce man-pages](man-pages-lote-057.md) | Veintiún originales reutilizados; L057-T pendiente |
| 058 | [Retirada UAPI Skylake](skylake-uapi-retirada.md) | Cronología, formato, tokens y AVS |
| 058 | [Proveedores audio Intel](intel-audio-proveedores.md) | Selección, AVS, SOF, HDA, SST Atom y registro PCM |
| 058 | [Tokens de topología SOF](sof-tokens-topologia.md) | Scheduling, discrepancia 211/212, memoria IPC4, formato AMD IPC3 |
| 058 | [Cruce man-pages](man-pages-lote-058.md) | Catorce originales reutilizados; L058-T pendiente |
| 059 | [AudioReach: QAIF](audioreach-topologia-qaif.md) | Quince tokens, parser y materialización IPC, TDM |
| 059 | [AudioReach: flujo DSP](audioreach-flujo-dsp.md) | Trigger y clocks, push/pull, mapeo y watermark |
| 059 | [ALSA control, secuenciador y FireWire](alsa-control-seq-firewire.md) | CARD_BYTES, tipos y estado PCM, bounce, comentarios |
| 059 | [Cruce man-pages](man-pages-lote-059.md) | Catorce originales reutilizados; L059-T pendiente |
| 060 | [V4L2 ISP: formato común](v4l2-isp-formato-comun.md) | Serialización, validación, estadísticas extensibles, cuatro fourcc |
| 060 | [ARM Mali-C55: metadatos](mali-c55-metadatos.md) | Admisión, parámetros y copia, entrega diferida, estadísticas fijas |
| 060 | [Dreamchip RPPX1 y Renesas R-Car](rppx1-renesas-metadatos.md) | Biblioteca y consumidor, tipos parciales, traducción de configuración, estadísticas, colas, ejemplos |
| 060 | [Cruce man-pages](man-pages-lote-060.md) | Diez originales reutilizados; L060-T pendiente |
| 061 | [AV1 con estado, Qualcomm Iris](v4l2-av1-stateful-iris.md) | AV01, catálogos, firmware, cambio de color |
| 061 | [HEVC SPS extendidos](v4l2-hevc-rps-controles.md) | UAPI, arrays, validación y dimensiones |
| 061 | [Rockchip rkvdec: proveedores HEVC](rkvdec-hevc-proveedores.md) | RPS, caché, VDPU381/VDPU383 |
| 061 | [Cruce man-pages](man-pages-lote-061.md) | Diez originales reutilizados; L061-T pendiente |
| 062 | [V4L2 Wave5: detección de fondo](v4l2-wave5-deteccion-fondo.md) | CID y configuración de la secuencia |
| 062 | [V4L2 flash y OV9282](v4l2-flash-ov9282.md) | Fuente externa, temporización, rango y PM |
| 062 | [Mali-C55: control de capacidades](mali-c55-control-capacidades.md) | Máscara, admisión y publicación de solo lectura |
| 062 | [V4L2 errores y asignadores](v4l2-controles-error-recursos.md) | Error fwnode y recursos internos |
| 062 | [Cruce man-pages](man-pages-lote-062.md) | Diez originales reutilizados; L062-T pendiente |
| 063 | [Wave5: alimentación del decodificador](wave5-decodificador-alimentacion.md) | Lista auxiliar, contadores y reintentos |
| 063 | [Wave5: EOS y concurrencia](wave5-decodificador-eos-concurrencia.md) | Drenaje, eventos, estados e instancias |
| 063 | [Wave5: cierre, flush y recursos](wave5-cierre-flush-recursos.md) | Errores, vida y liberación |
| 063 | [Wave5: formatos del encoder y documentos](wave5-encoder-formatos-documentacion.md) | Formatos raw 4:2:2 y cambios editoriales |
| 063 | [Cruce man-pages](man-pages-lote-063.md) | Diez originales reutilizados; L063-T pendiente |
| 064 | [VB2: publicación y retirada](v4l2-vb2-publicacion-retirada.md) | Visibilidad, cancelación y liberación |
| 064 | [VB2: DMA-BUF y espera](v4l2-vb2-dmabuf-espera.md) | Referencias, tamaños y mutex obligatorio |
| 064 | [V4L2: consultas y validación de controles](v4l2-controles-consulta-validacion.md) | TRY, SET y nombres documentales |
| 064 | [V4L2: rutas y descriptores](v4l2-subdev-rutas-descriptores.md) | Admisión, errores y passthrough |
| 064 | [Cruce man-pages](man-pages-lote-064.md) | Diez originales reutilizados; L064-T pendiente |
| 065 | [V4L2: documentos de formato, selección y colorimetría](v4l2-formatos-editorial-seleccion.md) | 27 cambios exclusivamente editoriales comprobados |
| 065 | [V4L2: catálogo y alineación](v4l2-catalogo-alineacion-formatos.md) | Catálogo RGB interno y cálculo de dimensiones |
| 065 | [V4L2: identificadores media-bus](v4l2-media-bus-identificadores.md) | Cinco códigos UAPI nuevos y discrepancias documentales |
| 065 | [V4L2: capacidades, bus y selección](v4l2-bus-capacidades-seleccion.md) | Negociación, límites y proveedores |
| 065 | [Cruce man-pages](man-pages-lote-065.md) | Diez originales reutilizados; L065-T pendiente |
| 066 | [V4L2: documentos de formatos específicos](v4l2-formatos-especificos-editoriales.md) | 54 cambios exclusivamente editoriales comprobados |
| 066 | [V4L2: Amlogic C3 ISP](v4l2-c3-isp-compatibilidad-validacion.md) | Validación genérica, alineación y discrepancia de alcance |
| 066 | [V4L2: UVC, formatos y colas](v4l2-uvc-formatos-colas-metadatos.md) | Tamaño metadata, P010, reloj y recursos |
| 066 | [V4L2: vivid y proveedores](v4l2-vivid-sdr-touch-proveedores.md) | Salida metadata, SDR y touch |
| 066 | [Cruce man-pages](man-pages-lote-066.md) | Diez originales reutilizados; L066-T pendiente |
| 067 | [V4L2: dispositivos, controles y estándares](v4l2-dispositivos-controles-editoriales.md) | 26 cambios de namespace, VBI y proveedores DV/tuner |
| 067 | [V4L2: namespace y referencias](v4l2-manual-namespace-referencias.md) | Excepciones, generador, índice y avisos |
| 067 | [V4L2: frecuencia de enlace e IMX219](v4l2-frecuencia-imx219-tiempos.md) | Definición, patrones de prueba, binning, HBLANK |
| 067 | [V4L2: UVC, controles y proveedores](v4l2-uvc-controles-proveedores.md) | Deprecación, política, mapeos, velocidades y dispositivos |
| 067 | [Cruce man-pages](man-pages-lote-067.md) | Diez originales reutilizados; L067-T pendiente |
| 068 | [CEC: direcciones, eventos y LIP](cec-direcciones-eventos-latencia.md) | Flag, intentos, colas, catálogo, dos diagnósticos UBSan de helpers |
| 068 | [Media Controller: requests y grafo](media-controller-requests-finalizacion.md) | Finalización manual, descriptor, contadores y diagnóstico |
| 068 | [DVB: documentación, demux y frontend](dvb-documentacion-demux-frontend.md) | Excepciones, VB2, doble mutex y apertura compartida |
| 068 | [RC/LIRC: duración y ciclo de vida](rc-lirc-duracion-vida.md) | Límite acumulado 500→1000 ms, preparación raw |
| 068 | [Cruce man-pages](man-pages-lote-068.md) | Diez originales reutilizados; L068-T pendiente |
| 069 | [FWCTL: interfaz genérica y autoridad](fwctl-interfaz-generica-autoridad.md) | Identidad core, layout e ioctl, scopes y ciclo de vida |
| 069 | [BNXT: RPC, DMA y respuesta](fwctl-bnxt-rpc-dma.md) | Proveedor nuevo, capacidades, mediación DMA y error de firmware |
| 069 | [BNXT, Rust y proveedores existentes](fwctl-bnxt-integracion-rust-proveedores.md) | ULP, registro, HWRM, abstracciones Rust y reservas |
| 069 | [FWCTL: documentación e índices](fwctl-documentacion-indices.md) | Referencias kernel-doc, incorporación BNXT y cambios editoriales |
| 069 | [Cruce man-pages](man-pages-lote-069.md) | Diez originales reutilizados; L069-T pendiente |
| 070 | [RSEQ: documentación, ABI y registro](rseq-doc-abi-y-registro.md) | Documento nuevo, layout, modos, registro e IDs |
| 070 | [RSEQ: extensión de turno y cesión](rseq-extensiones-cesion.md) | Contexto L002/L016, concesión, revocación y discrepancia de texto |
| 070 | [NTSYNC: documentación y tiempo](ntsync-documentacion-y-tiempo.md) | Correcciones de layout, nombres, time namespace y FD |
| 070 | [Control de especulación](spec-ctrl-aclaraciones-x86.md) | Polaridad L1D, códigos de error y discrepancias residuales |
| 070 | [Cruce man-pages](man-pages-lote-070.md) | Diez originales reutilizados; L070-T pendiente |
| 071 | [Netlink: tamaño, validación y multicast](netlink-buffer-validacion-multicast.md) | Rectificación, políticas y vínculo multicast |
| 071 | [SUNRPC: cachés](sunrpc-netlink-caches.md) | Nueva familia, solicitudes, mapeos y flush |
| 071 | [NFSD: exportaciones y configuración](nfsd-netlink-exportaciones-estado.md) | Nuevos comandos, export, expkey y servidor |
| 071 | [NFSD y LOCKD: desbloqueos y estadísticas](nfsd-lockd-estadisticas.md) | Alcance de efectos, DRC y regeneración LOCKD |
| 071 | [Cruce man-pages](man-pages-lote-071.md) | Diez originales reutilizados; L071-T pendiente |
| 072 | [NFS: constantes y filehandles](nfs-constantes-y-filehandles.md) | Retirada de macros; bandera de integridad, clave y alcance |
| 072 | [Atributos extendidos: sockets y ABI](xattr-sockets-y-abi.md) | Layout, autoridad, almacenamiento y listado |
| 072 | [NILFS2: ABI, formato y ioctl](nilfs2-abi-disco-y-ioctl.md) | Comentarios, layout muestreado y cambios internos |
| 072 | [F2FS: estado y control sysfs](f2fs-sysfs-estado-y-control.md) | Métricas, diagnóstico, prioridades y límites |
| 072 | [Cruce man-pages](man-pages-lote-072.md) | Diez originales reutilizados; L072-T pendiente |
| 073 | [Bloques: cola, bcache y zram](block-queue-bcache-zram.md) | Profundidad, zoned, retirada discard, writeback |
| 073 | [NVMe: configfs, sysfs y diagnóstico](nvme-configfs-sysfs.md) | Documentación histórica, estado, límites y contadores |
| 073 | [BSG y reservas persistentes: UAPI e ioctl](bsg-pr-ioctl.md) | Layout, finalización, restricciones y proveedores |
| 073 | [Almacenamiento: CCISS, UFS y OPAL](almacenamiento-cciss-ufs-opal.md) | Detección, discrepancia documental, administración |
| 073 | [Cruce man-pages](man-pages-lote-073.md) | Diez originales reutilizados; L073-T pendiente |
| 074 | [DRBD: UAPI y Generic Netlink](drbd-uapi-genetlink.md) | Cabeceras, identificadores, políticas y autoridad |
| 074 | [RAID MD y UBI: metadatos y políticas de bloques](raid-md-ubi.md) | Padding, LBS, compatibilidad y desgaste |
| 074 | [UFS: notificación de QoS DME](ufs-qos.md) | Estado de evento, limpieza y evidencia |
| 074 | [DAX y CXL: control de regiones y memoria](dax-cxl-control-regiones.md) | Transiciones, rollback, caché y región bloqueada |
| 074 | [Cruce man-pages](man-pages-lote-074.md) | Diez originales reutilizados; L074-T pendiente |
| 075 | [AMD PMF y Energy Model](amd-pmf-energy-model.md) | Telemetría, versionado, macros, modelo y eventos |
| 075 | [Perfiles de plataforma y suministro eléctrico](perfil-potencia-y-carga.md) | Perfil, tipos y control de carga |
| 075 | [CPU: diagnóstico, housekeeping e hibernación](cpu-hibernacion.md) | Máscaras, diagnóstico y límite de hilos |
| 075 | [AMD APML y HSMP: interfaces de plataforma](amd-apml-hsmp.md) | Acceso TSI, mensajes, telemetría y compatibilidad |
| 075 | [Cruce man-pages](man-pages-lote-075.md) | Diez originales reutilizados; L075-T pendiente |
| 076 | [USB Type-C y Power Delivery](usb-typec-pd.md) | Prioridad, selección, PDO, documentos |
| 076 | [USB UAPI y FunctionFS](usb-uapi-functionfs.md) | Capítulo 9, CDC, stddef, proxy y ZLP |
| 076 | [Arranque: reboot-mode y ACPI FPDT](arranque-reboot-fpdt.md) | Listado, longitud, vida y binarios |
| 076 | [Firmware: RSU, clase de carga, GSMI y SoC](firmware-rsu-soc.md) | Geometría, errores, identidad y rutas |
| 076 | [Cruce man-pages](man-pages-lote-076.md) | Diez originales reutilizados; L076-T pendiente |

[Manifiesto de evidencia del lote 076](lote-076.json) · [Manifiesto de evidencia del lote 075](lote-075.json) · [Manifiesto de evidencia del lote 074](lote-074.json) · [Manifiesto de evidencia del lote 073](lote-073.json) · [Manifiesto de evidencia del lote 072](lote-072.json) · [Manifiesto de evidencia del lote 071](lote-071.json) · [Manifiesto de evidencia del lote 070](lote-070.json) · [Manifiesto de evidencia del lote 069](lote-069.json) · [Manifiesto de evidencia del lote 068](lote-068.json) · [Manifiesto de evidencia del lote 067](lote-067.json) · [Manifiesto de evidencia del lote 066](lote-066.json) · [Manifiesto de evidencia del lote 065](lote-065.json) · [Manifiesto de evidencia del lote 064](lote-064.json) · [Manifiesto de evidencia del lote 063](lote-063.json) · [Manifiesto de evidencia del lote 062](lote-062.json) · [Manifiesto de evidencia del lote 061](lote-061.json) · [Manifiesto de evidencia del lote 060](lote-060.json) · [Manifiesto de evidencia del lote 059](lote-059.json) · [Manifiesto de evidencia del lote 058](lote-058.json) · [Manifiesto de evidencia del lote 057](lote-057.json) · [Manifiesto de evidencia del lote 056](lote-056.json) · [Manifiesto de evidencia del lote 055](lote-055.json) · [Manifiesto de evidencia del lote 054](lote-054.json) · [Manifiesto de evidencia del lote 053](lote-053.json) · [Manifiesto de evidencia del lote 052](lote-052.json) · [Manifiesto de evidencia del lote 051](lote-051.json) · [Manifiesto de evidencia del lote 050](lote-050.json) · [Manifiesto de evidencia del lote 049](lote-049.json) · [Manifiesto de evidencia del lote 048](lote-048.json) · [Manifiesto de evidencia del lote 047](lote-047.json) · [Manifiesto de evidencia del lote 046](lote-046.json) · [Manifiesto de evidencia del lote 045](lote-045.json) · [Manifiesto de evidencia del lote 044](lote-044.json) · [Manifiesto de evidencia del lote 043](lote-043.json) · [Manifiesto de evidencia del lote 042](lote-042.json) · [Manifiesto de evidencia del lote 041](lote-041.json) · [Manifiesto de evidencia del lote 040](lote-040.json) · [Manifiesto de evidencia del lote 039](lote-039.json) · [Manifiesto de evidencia del lote 038](lote-038.json) · [Manifiesto de evidencia del lote 037](lote-037.json) · [Manifiesto de evidencia del lote 036](lote-036.json) · [Manifiesto de evidencia del lote 035](lote-035.json) · [Manifiesto de evidencia del lote 034](lote-034.json) · [Manifiesto de evidencia del lote 033](lote-033.json) · [Manifiesto de evidencia del lote 032](lote-032.json) · [Manifiesto de evidencia del lote 031](lote-031.json) · [Manifiesto de evidencia del lote 030](lote-030.json) · [Manifiesto de evidencia del lote 029](lote-029.json) · [Manifiesto de evidencia del lote 028](lote-028.json) · [Manifiesto de evidencia del lote 027](lote-027.json) · [Manifiesto de evidencia del lote 026](lote-026.json) · [Manifiesto de evidencia del lote 025](lote-025.json) · [Manifiesto de evidencia del lote 024](lote-024.json) · [Manifiesto de evidencia del lote 023](lote-023.json) · [Manifiesto de evidencia del lote 022](lote-022.json) · [Manifiesto de evidencia del lote 021](lote-021.json) · [Manifiesto de evidencia del lote 020](lote-020.json) · [Manifiesto de evidencia del lote 019](lote-019.json) · [Manifiesto de evidencia del lote 018](lote-018.json) · [Manifiesto de evidencia del lote 017](lote-017.json) · [Manifiesto de evidencia del lote 016](lote-016.json) · [Manifiesto de evidencia del lote 015](lote-015.json) · [Manifiesto de evidencia del lote 014](lote-014.json) · [Manifiesto de evidencia del lote 013](lote-013.json) · [Manifiesto de evidencia del lote 012](lote-012.json) · [Manifiesto de evidencia del lote 011](lote-011.json) · [Manifiesto de evidencia del lote 010](lote-010.json) · [Manifiesto de evidencia del lote 009](lote-009.json) · [Manifiesto de evidencia del lote 008](lote-008.json) · [Manifiesto de evidencia del lote 007](lote-007.json) · [Manifiesto de evidencia del lote 006](lote-006.json) · [Manifiesto de evidencia del lote 005](lote-005.json) · [Manifiesto de evidencia del lote 004](lote-004.json) · [Manifiesto de evidencia del lote 003](lote-003.json) · [Manifiesto de evidencia del lote 002](lote-002.json) · [Manifiesto de evidencia del lote 001](lote-001.json).

Siguiente: lote 077: grupo de interfaces de seguridad, integridad y firmware pendientes (TEE, TSM, EVM, IMA, secvar y proveedores pertinentes según alcance verificado). Conservar L076-A–P/T, energía/plataforma, almacenamiento/memoria, VFS, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, multimedia y todos los pendientes históricos. Inventario literal userspace-api agotado, no equivale a cierre semántico. No cerrar T-002 por proyección. Lote 076 documentado estáticamente con microensayos C; conservar L076-A–P/T, 489 incertidumbres previas intactas y diecisiete adiciones. 353/514 rutas literales, residual 161, 15 lotes adicionales a ritmo móvil (horizonte 91), no previsión de cierre semántico. Alcance previo del 076 (preservado como histórico): continuar interfaces de administración de plataforma y firmware (USB Type-C/Power Delivery, reboot mode, firmware ACPI y otros según inventario y proveedores), sin doble cómputo. Mantener proveedores de energía/PMF/EM, almacenamiento/DAX/CXL, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, multimedia, L075-A–O/T, incertidumbres históricas, revisión humana/textual y pruebas. Inventario literal userspace-api agotado, no equivale a cierre semántico. No cerrar T-002 por proyección. Lote 075 documentado estáticamente con microensayos C; conservar L075-A–O/T, 473 incertidumbres previas intactas y dieciséis adiciones. 339/514 rutas literales, residual 175, 12 lotes adicionales a ritmo móvil (horizonte 87), no previsión de cierre semántico. Alcance previo del 075 (preservado como histórico): seleccionar grupo coherente de energía y administración de plataforma (AMD PMF, energy model, perfiles/power y proveedores según inventario), sin doble cómputo. Mantener proveedores de almacenamiento/DAX/CXL y pendientes anteriores, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, multimedia, L074-A–N/T, incertidumbres históricas, revisión humana/textual y pruebas. Inventario literal userspace-api agotado, no equivale a cierre semántico. No cerrar T-002 por proyección. Lote 074 documentado estáticamente con comparación de IDs y microensayo C; conservar L074-A–N/T, 458 incertidumbres previas intactas y quince adiciones. 328/514 rutas literales, residual 186, 12 lotes adicionales a ritmo móvil (horizonte 86), no previsión de cierre semántico. Alcance previo del 074 (preservado como histórico): seleccionar grupo coherente de almacenamiento residual (DRBD, RAID y otros según inventario y proveedores), sin doble cómputo. Mantener proveedores pendientes, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, multimedia, L073-A–P/T, incertidumbres históricas, revisión humana/textual y pruebas. Inventario literal userspace-api agotado, no equivale a cierre semántico. No cerrar T-002 por proyección. Lote 073 documentado estáticamente con microensayo C; conservar L073-A–P/T, 441 incertidumbres previas intactas y diecisiete adiciones. 320/514 rutas literales, residual 194, 12 lotes adicionales a ritmo móvil (horizonte 85), no previsión de cierre semántico. Alcance previo del 073 (preservado como histórico): seleccionar grupo coherente de ABI/UAPI residual de almacenamiento y dispositivos de bloques (block/NVMe, BSG y otros según alcance) y contrastar proveedores sin doble cómputo. Mantener proveedores pendientes, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, multimedia, L072-A–N/T, incertidumbres históricas, revisión humana/textual y pruebas. Inventario literal userspace-api agotado, no equivale a cierre semántico. No cerrar T-002 por proyección. Lote 072 documentado estáticamente con microensayo C; conservar L072-A–N/T, 426 incertidumbres previas intactas y quince adiciones. 310/514 rutas literales, residual 204, 13 lotes adicionales a ritmo móvil (horizonte 85), no previsión de cierre semántico. Alcance previo del 072 (preservado como histórico): seleccionar grupo coherente de ABI/UAPI residual según inventario, priorizando continuidad NFS o interfaces afines; revisar sus proveedores sin doble cómputo. Mantener proveedores pendientes, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, multimedia, L071-A–N/T, incertidumbres históricas, revisión humana/textual y pruebas. Inventario literal userspace-api agotado, no equivale a cierre semántico. No cerrar T-002 por proyección. Lote 071 documentado estáticamente; conservar L071-A–N/T, 411 incertidumbres previas intactas y quince adiciones. 304/514 rutas literales, residual 210, 14 lotes adicionales a ritmo móvil (horizonte 85), no previsión de cierre semántico. Alcance previo del 071 (preservado como histórico): contrastar la ruta residual de documentación userspace-api netlink/intro.rst frente a evidencias netlink previas sin doble cómputo; seleccionar grupo coherente de ABI/UAPI residual según inventario. Mantener proveedores pendientes, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, multimedia, L070-A–L/T, incertidumbres históricas, revisión humana/textual y pruebas. No cerrar T-002 por proyección. Lote 070 documentado estáticamente con microensayo C de layout RSEQ/NTSYNC; conservar L070-A–L/T, 398 incertidumbres previas intactas y trece adiciones. 299/514 rutas literales, residual 215, 14 lotes adicionales a ritmo móvil (horizonte 84), no previsión de cierre semántico. Alcance previo del 070 (preservado como histórico): priorizar rseq y las rutas de documentación restantes ntsync/spec_ctrl, con sus cabeceras públicas e implementación focalizada según inventario y dependencias; separar netlink/liveupdate y otros ámbitos si exceden el alcance. Mantener VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, proveedores media, L069-A–M/T, incertidumbres históricas, revisión humana/textual y pruebas. Sin repetir 060–069; no cerrar T-002 por proyección. Lote 069 documentado estáticamente con microensayo C de layout FWCTL; conservar L069-A–M/T, 384 incertidumbres previas intactas y catorce adiciones. 296/514 rutas literales, residual 218, 14 lotes adicionales a ritmo móvil (horizonte 83), no previsión de cierre semántico. Alcance previo del 069 (preservado como histórico): priorizar las tres rutas de documentación FWCTL (introducción, índice, bnxt_fwctl) y sus cabeceras públicas, core y proveedor focalizado, además del índice de userspace-api si corresponde. Mantener las otras rutas de documentación (rseq, netlink, ntsync, spec_ctrl) y restantes ABI/UAPI, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, audio, proveedores media, L068-A–Q/T, incertidumbres históricas, revisión humana/textual y pruebas. Sin repetir 060–068; no cerrar T-002 por proyección. Lote 068 documentado estáticamente con microensayos C de espacio de usuario CEC; conservar L068-A–Q/T, 366 incertidumbres previas intactas y dieciocho adiciones. 290/514 rutas literales, residual 224, 14 lotes adicionales a ritmo móvil (horizonte 82), no previsión de cierre semántico. Alcance previo del 068 (preservado como histórico): abordar documentación media restante CEC, DVB, media controller y RC: doce rutas del inventario de documentación media fuera del V4L cerrado literalmente; priorizar CEC y media controller/RC, contrastar UAPI y proveedores focalizados, recuperar DVB restante si el alcance lo permite. Sin repetir 060–067. Mantener L067-A–O/T, incertidumbres históricas, otros proveedores media/audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por proyección. Lote 067 documentado estáticamente; conservar L067-A–O/T, 350 incertidumbres previas intactas y dieciséis adiciones. 276/514 rutas literales, residual 238, 16 lotes adicionales a ritmo móvil (horizonte 83), aceleración editorial; no previsión de cierre semántico. Alcance previo del 067 (preservado como histórico): completar documentación V4L2 pendiente de dispositivos, controles específicos, estándares/temporización, ejemplos y encabezados/excepciones de documentación; priorizar diferencias sustantivas y contrastar proveedores focalizados (incluida UVC si aparece en inventario). Agrupar igualdad editorial sólo tras comprobación de bytes. No repetir 060–066 (ISP, AV1/HEVC, flash, Wave5, VB2, routing/controles, selección y catálogos, C3/UVC/vivid focal). Mantener L066-A–P/T, incertidumbres históricas, otros proveedores media/audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por proyección. Lote 066 documentado estáticamente; conservar L066-A–P/T, 333 incertidumbres previas intactas y diecisiete adiciones. 243/514 rutas literales, residual 271, 23 lotes adicionales a ritmo móvil (horizonte 89), proyección acelerada por 54 referencias exclusivamente editoriales; no previsión de cierre semántico. Alcance previo del 066 (preservado como histórico): continuar V4L2 con formatos de píxel de imagen específicos, Bayer crudo, SDR/HDR/metadatos y otros formatos documentados aún sin primera referencia literal; priorizar diferencias sustantivas y agrupar por igualdad editorial efectivamente comprobada. Contrastar proveedores pertinentes; no repetir 060–065 (ISP, AV1/HEVC, flash, Wave5, VB2, routing/controles, selección y catálogo). Mantener L065-A–N/T, incertidumbres históricas, otros proveedores media/audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por proyección. Lote 065 documentado estáticamente; conservar L065-A–N/T, 318 incertidumbres previas intactas y quince adiciones. 188/514 rutas literales, residual 326, 48 lotes adicionales a ritmo móvil (horizonte 113), proyección acelerada por 27 referencias exclusivamente editoriales; no previsión de cierre semántico. Alcance previo del 065 (preservado como histórico): continuar media/V4L2 con formato, selección y colorimetría de subdispositivos y colas; contrastar grupos documentales aún sin referencia literal del inventario y los proveedores pertinentes, distinguiendo correcciones editoriales de cambios efectivos. No repetir 060–064 (ISP, AV1/HEVC, flash, Wave5, VB2 y routing/controles). Mantener L064-A–O/T, incertidumbres históricas, otros proveedores media/audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por proyección. Lote 064 documentado estáticamente; conservar L064-A–O/T, 302 incertidumbres previas intactas y dieciséis adiciones. 159/514 rutas literales, residual 355, 85 lotes adicionales a ritmo móvil (horizonte 149); no previsión de cierre semántico. Alcance previo del 064 (preservado como histórico): continuar media/V4L2 con eliminación de buffers, consultas y enrutamiento de controles/subdispositivos según inventario fijado; seleccionar proveedores de implementación y UAPI/documentos pertinentes. No repetir Wave5 062–063, flash, ISP ni AV1/HEVC 060–061. Mantener L063-A–O/T, las incertidumbres históricas, otros proveedores media/audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por proyección. Lote 063 documentado estáticamente; conservar L063-A–O/T, 286 incertidumbres previas intactas y dieciséis adiciones. 151/514 rutas literales, residual 363, 96 lotes adicionales a ritmo móvil (horizonte 159); no previsión de cierre semántico. Alcance previo del 063 (preservado como histórico): continuar media/V4L2; contrastar cambios aún no tratados de Wave5 en colas, EOS, reintentos, vida y concurrencia, seleccionar proveedores y UAPI/documentos por inventario fijado; no repetir background detection, controles flash, capacidades Mali-C55, atribución fwnode ni asignación focalizada del 062 ni ISP y AV1/HEVC de 060–061. Mantener L062-C/E/G/H/I/J/K/L (materialización, cuantización, rango, nombres, máscara, concurrencia, error y recursos), L061-I/K/L/M/E, L060-B/H/J/K/L/N, L059-H/J/K, L058-K, otros proveedores media/audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por proyección. Lote 062 documentado estáticamente; conservar L062-A–L/T, 273 incertidumbres previas intactas y trece adiciones. 146/514 rutas literales, residual 368, 109 lotes adicionales a ritmo móvil (horizonte 171); no previsión de cierre semántico. Alcance previo del 062 (preservado como histórico): continuar el delta V4L2 de v4l2-controls.h, ext-ctrls-codec.rst y otros controles pendientes (background detection, flash duration/strobe OE, Mali-C55 base de controles y proveedores), por inventario y objetos fijados. No repetir AV01, HEVC SPS extendidos, Iris ni RPS Rockchip de 061, cuatro fourcc, formato ISP, Mali-C55 metadatos ni RPPX1/R-Car del 060. Conservar L061-I/K/L/M (dimensiones, coherencia, caché y reacciones), L061-E (evento color), L060-B/H/J/K/L/N, L059-H/J/K, L058-K, otros proveedores media/audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por proyección. Lote 061 documentado estáticamente; conservar L061-A–M/T, 259 incertidumbres previas intactas y catorce adiciones. 144/514 rutas literales, residual 370, 106 lotes adicionales a ritmo móvil (horizonte 167); no previsión de cierre semántico. Alcance previo del 061 (preservado como histórico): continuar familia media/V4L2 con los cambios restantes de videodev2.h y v4l2-ioctl.c no tratados en 060 y proveedores/formato asociados; seleccionar por inventario y objetos fijados, no repetir cuatro fourcc, helpers ISP, Mali-C55 ni RPPX1/R-Car ya acreditados. Mantener L060-B (comentario/longitud), L060-H (timestamp), L060-J/K/L/N (tipos, retorno, capacidad, datos efectivos y ejemplos), L059-H/J/K, L058-K, otros proveedores de media/audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por estimación. Lote 060 documentado estáticamente; conservar L060-A–N/T, 244 incertidumbres previas intactas y quince adiciones. 138/514 rutas literales, residual 376, 118 lotes adicionales a ritmo móvil (horizonte 178); no previsión de cierre semántico. Alcance previo del 060 (preservado como histórico): iniciar familia media/V4L2 ISP: contrastar include/uapi/linux/media/v4l2-isp.h y Documentation/userspace-api/media/v4l/v4l2-isp.rst incorporados, distinguir contrato común, proveedor y formatos de metadatos; seleccionar Mali-C55 y RPPX1 como siguientes candidatos según alcance, sin repetir lotes 046/047. Conservar L059-H retorno de mapeo, L059-J/K control de tarjeta, L058-K 211/212, otros proveedores de audio, VFS/fs_context/netfs, QCE/crypto físicos, GPIB, IIO/GPIO/Comedi, DMA-BUF, revisión humana/textual y pruebas. No cerrar T-002 por estimación. Lote 059 documentado estáticamente; conservar L059-A–N/T, tokens QAIF, selección de módulo, mapeo y posible discordancia de retorno, control de tarjeta, PCM, secuenciador y FireWire, autoridad, compat, recursos, concurrencia, firmware/hardware, ensayos y revisión humana/textual. Previsión literal del corte 059: rectificación de cinco referencias antiguas 001–003 y reasignación de siete primeras referencias; cuatro nuevas del 059; 129/514 referenciadas, 385 rutas restantes, 125 lotes adicionales a ritmo móvil (horizonte 184), no previsión de cierre semántico. Lote 058 documentado estáticamente; conservar L058-A–M/T, retirada de cabeceras obsoletas separada de retirada histórica del controlador, selección AVS/SOF/HDA/Atom, discrepancia 211/212 y nuevo formato/memoria IPC, consumidores externos, firmware, permisos, compat, recursos, concurrencia, hardware, ensayos y revisión humana/textual. Previsión literal del corte 058: 394 rutas restantes, 132 lotes adicionales a ritmo móvil (horizonte 190), no previsión de cierre semántico. Lote 057 documentado estáticamente; conservar L057-A–Q/T, retirada sysfs DMA-BUF, observabilidad, descriptores, revocación, heaps/CoCo y discrepancias textuales; conservar L020/L046/L050 sin doble cómputo, autoridad, compat, recursos, concurrencia, hardware, ensayos y revisión humana/textual. Previsión literal del corte 057: 397 rutas restantes, 142 lotes adicionales a ritmo móvil (horizonte 199), no previsión de cierre semántico. Lote 056 documentado estáticamente; conservar L056-A–N/T, Configfs, guest_memfd y dos comprobaciones contextuales de nullfs/failfs ya acreditados en L003, autoridad, compat, recursos, concurrencia, hardware, ensayos y revisión humana/textual; discrepancias de close binario y mmap registradas. Previsión literal del corte 056: 399 rutas restantes, 148 lotes adicionales a ritmo móvil (horizonte 204), no previsión de cierre semántico. Lote 055 documentado estáticamente; conservar L055-A–N/T, CacheFiles on-demand, EFS, selección y registro VFS, identidades, autoridad, compat, recursos, concurrencia, hardware, ensayos y revisión humana/textual; proveedores de las adiciones magic.h y delta genérico netfs/VFS pendientes. Previsión literal del corte 055: 400 rutas restantes, 138 lotes adicionales a ritmo móvil (horizonte 193), no previsión de cierre semántico. Lote 054 documentado estáticamente; conservar L054-A–N/T, proveedores Baycom, CAPI, mISDN, identidad y autoridad, compat, recursos, hardware, concurrencia, ensayos y revisión humana/textual. Previsión literal del corte 054: 403 rutas restantes, 155 lotes adicionales a ritmo móvil (horizonte 209), no previsión de cierre semántico. Lote 053 documentado estáticamente; conservar L053-A–K/T, identidad de puerto, autoridad, compat, hardware, concurrencia, I2C/SMBus y revisión humana/textual. Previsión literal del corte 053: 407 rutas restantes, 163 lotes adicionales a ritmo móvil (horizonte 216), no previsión de cierre semántico. Lote 052 documentado estáticamente; conservar L052-A–G/T, compat, autoridad, hardware, cambios declarativos serie y proveedores, revisión humana/textual y ocho originales de cruce. Previsión literal del corte 052: 408 rutas restantes, 164 lotes adicionales a ritmo móvil (horizonte 216), no previsión de cierre semántico. Lote 051 documentado en alcance estático focalizado; conservar L051-A–Q/T, incertidumbre de sellos, autoridad, compat, concurrencia, recursos, hardware, ensayos, otros proveedores y revisión humana/textual. Lote 050 documentado en alcance estático focalizado; conservar L050-A–S/T, IIO/GPIO y Comedi restante, incertidumbres de restitución, autoridad, compat, concurrencia, recursos, hardware, ensayos y revisión humana/textual. Lote 049 documentado en alcance estático focalizado; conservar L049-A–O/T, GPIB, incertidumbre Ines, autoridad, compat, concurrencia, recursos, hardware, ensayos y revisión humana/textual. Lote 048 documentado en alcance estático focalizado; conservar L048-A–N/T, retiros char, RNG y crypto físicos, GPIB, media, autoridad, compat, concurrencia, recursos, hardware, ensayos y revisión humana/textual. Lote 047 documentado en alcance estático focalizado; conservar L047-A–K/T, consola, crypto, entropía, sonido, media, autoridad, compat, concurrencia, recursos, host/hardware, ensayos y revisión humana/textual. Lote 046 documentado en alcance estático focalizado; conservar L046-A–N/T, virtio-fs/GPU, ABI, autoridad, concurrencia, recursos, host/hardware, ensayos y revisión humana/textual. Lote 045 documentado en alcance estático focalizado; conservar L045-A–O/T, balloon/mem/input/RTC/pmem/vhost-SCSI/test, autoridad, compat, recursos, concurrencia, hardware, ensayos y revisión humana/textual; media no concluido. No cerrar T-002 por estimación de lotes. Lote 044 documentado en alcance estático focalizado; conservar L044-A–S/T, VDUSE, vDPA proveedores físicos, virtio transportes, autoridad, compat, concurrencia, perfiles, recursos, hardware, ensayos y revisión humana/textual. Lote 043 documentado en alcance estático focalizado; conservar L043-A–R/T, netdevsim, virtio-net/failover, vDPA/vhost, autoridad, compat, concurrencia, perfiles, recursos, hardware, ensayos y revisión humana/textual. Lote 042 documentado en alcance estático focalizado; conservar L042-A–N/T, VLAN, MACsec, HSR/PRP, RedBox, autoridad, compat, concurrencia, perfiles, recursos, hardware, ensayos y revisión humana/textual. Lote 041 documentado en alcance estático focalizado; conservar L041-A–Q/T, MACVLAN/IPVLAN/TAP, bonding/team, VRF, autoridad, compat, concurrencia, perfiles, recursos, hardware, ensayos y revisión humana/textual. Lote 040 documentado en alcance estático focalizado; conservar L040-A–N/T, OVS, psample, autoridad, compat, concurrencia, perfiles, recursos, ensayos y revisión humana/textual. Lote 039 documentado en alcance estático focalizado; conservar L039-A–S/T, VXLAN/MDB/VNI, BareUDP, GTP, OVS, autoridad, compat, perfiles, concurrencia, hardware, ensayos y revisión humana/textual. Lote 038 documentado en alcance estático focalizado; conservar L038-A–S/T, WireGuard/YNL, OVS, túneles, autoridad, compat, perfiles, concurrencia, criptografía, hardware, ensayos y revisión humana/textual. Lote 037 documentado en alcance estático focalizado; conservar L037-A–S/T, ATM USB/PPP restantes, autoridad, compat, hardware/firmware, perfiles, concurrencia, módulos externos, ensayos y revisión humana/textual. Lote 036 documentado en alcance estático focalizado; conservar L036-A–S/T, ATM/PPP restantes, autoridad, compat, perfiles, hardware, concurrencia, módulos externos, ensayos y revisión humana/textual. Lote 035 documentado en alcance estático focalizado; conservar L035-A–S/T, IUCV/Phonet/L2TP/PPPoX/PPTP/PPP restantes, autoridad, compat, perfiles, hardware, concurrencia, módulos externos, ensayos y revisión humana/textual. Lote 034 documentado en alcance estático focalizado; conservar L034-A–S/T, retirada AppleTalk/CAIF/HIPPI, autoridad, compat, identificadores, hardware, módulos externos, ensayos y revisión humana/textual. Lote 033 documentado en alcance estático focalizado; conservar L033-A–S/T, KCM/TLS/ULP, X25/LAPB, retirada radio, compat, hardware, autoridad, concurrencia, pruebas y revisión humana/textual. Lote 032 documentado en alcance estático focalizado; conservar L032-A–S/T, SMC/MCTP restantes, RDMA/PNET/ISM, compat, hardware, autoridad, concurrencia, pruebas y revisión humana/textual. Lote 031 documentado en alcance estático focalizado; conservar L031-A–R/T, BNEP/HIDP/6LoWPAN y NFC restantes, compat, hardware, autoridad, concurrencia, pruebas y revisión humana/textual. Lote 030 documentado en alcance estático focalizado; conservar L030-A–T, HCI/Management/SMP restantes, proveedores criptográficos, controladores/compat/autoridad y ejecución; rectificación L029-B de anchura x86 no contabilizable. Lote 029 documentado en alcance estático focalizado; conservar L029-A–R/T, configuración, compat, controladores/hardware y pruebas, además de proveedores pendientes. Lote 028 documentado en alcance estático focalizado; conservar L028-A–R/T, otros proveedores RXRPC/LLC/IEEE 802.15.4, 6LoWPAN, FIPS/Kconfig, KUnit y ensayos. Lote 027 documentado en alcance estático focalizado; conservar L027-A/B, F, H–T, SCTP restante y ensayos. Conservar L026-C/D, H/I, R/T, ensayos y proveedores. conservar L025-D/E/T e I/O y ensayos, L024-E/H y compat Q/R, resto de extensiones, otros contratos TC/offload/drivers, verificador/JIT y matriz BPF de autorización/proveedores, pruebas (también compat TCP_INFO y representación Devlink L020-H) y cotejo textual integral. Conservar pendientes de dispositivos/FS, URING_CMD, MM/VFS, epoll y pruebas. No se expresa un porcentaje de cierre semántico usando el número de rutas cambiadas como sustituto de la cobertura por contrato.

**Continuidad:** [protocolo de recuperación intermedia de lotes T-002](recuperacion-lotes.md). Los checkpoints en ramas separadas no se contabilizan como lotes terminados.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
