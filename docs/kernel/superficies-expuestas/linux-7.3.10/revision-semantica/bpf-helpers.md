# BPF: cambios de contrato de helpers de red y dynptr

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 008](lote-008.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución, certificación de seguridad ni revisión exhaustiva de todas las arquitecturas. Las API internas se citan como evidencia y no se catalogan como API pública por sí solas.

Estas interfaces son invocables desde programas BPF cargados por espacio usuario; no son directamente syscalls de un proceso ordinario. La autoridad depende del tipo de programa, hooks, verificador y carga. Véanse [BPF syscall](bpf-syscall.md) y [tracing](bpf-tracing.md).

## 1. Tamaño y offset de dynptr: u32 → u64

| Helper | Parámetros ampliados |
|---|---|
| bpf_dynptr_from_mem | size |
| bpf_dynptr_read | len, offset |
| bpf_dynptr_write | offset, len |
| bpf_dynptr_data | offset, len |

La diferencia no está solo en los comentarios UAPI: las firmas BPF_CALL y comprobaciones internas pasan de u32 a u64. Los parámetros conservan sus posiciones y los registros escalares BPF su ancho; cambia la interpretación de bits superiores antes de comprobar límites. En destino bpf_dynptr_check_size mantiene el máximo DYNPTR_MAX_SIZE; bpf_dynptr_check_off_len usa la condición len > size o offset > size - len, evitando aceptar por truncamiento del helper. E2BIG en comprobaciones de rango; data devuelve NULL en error; from_mem deja dynptr nulo en error. No significa que los buffers ahora puedan tener tamaño arbitrario de 64 bits. El verificador puede denegar argumentos antes de ejecutar el helper; la diferencia observable requiere una llamada aceptada. No se ha comprobado exhaustivamente la ampliación de las kfuncs relacionadas ni el soporte de versiones de libbpf.

## 2. bpf_fib_lookup: etiquetas VLAN

| Flag | Valor | Efecto |
|---|---:|---|
| BPF_FIB_LOOKUP_VLAN | 1 << 6 | Para XDP, si salida es VLAN de padre no VLAN en mismo namespace, sustituye ifindex por el del padre y rellena h_vlan_proto y h_vlan_TCI |
| BPF_FIB_LOOKUP_VLAN_INPUT | 1 << 7 | Usa h_vlan_proto/h_vlan_TCI como entrada para resolver interfaz VLAN sobre ifindex |

Los campos antes destinados a salida pasan a poder ser también entrada. Para salida VLAN el VID se escribe en orden de red, sin PCP/DEI; la MAC de VLAN puede diferir de la del padre (ver comentario UAPI). Si el padre es otra VLAN o está en otro namespace, BPF_FIB_LKUP_RET_VLAN_FAILURE (nuevo resultado), con ifindex restaurado a entrada; otros campos pueden haber cambiado, por lo que para repetir la operación hay que reinicializar la estructura. El helper tc/skb rechaza BPF_FIB_LOOKUP_VLAN con EINVAL. La parte de resolución de padre está condicionada a CONFIG_VLAN_8021Q.

En VLAN_INPUT se admite ETH_P_8021Q o ETH_P_8021AD en orden de red; VID de 12 bits. Si no se encuentra la VLAN, está caída o es de otro namespace: BPF_FIB_LKUP_RET_NOT_FWDED. BPF_FIB_LOOKUP_TBID y BPF_FIB_LOOKUP_OUTPUT no son combinables con VLAN_INPUT (EINVAL); no asumir que PCP o DEI seleccionen otras rutas. El camino IPv4 y el IPv6 lo incorporan. No se ha comprobado la matriz de dispositivos virtuales ni todos los estados de salida.

## 3. bpf_redirect_peer

En 6.18.66 flags debía ser cero. En 7.3.10 acepta BPF_F_EGRESS=(1ULL << 1): redirección al egress del dispositivo par; otros flags no admitidos en este helper, TC_ACT_SHOT. El helper prepara la redirección, devuelve TC_ACT_REDIRECT para la petición válida y el camino skb_do_redirect verifica dispositivo, peer activo y namespace diferente; el nuevo egress usa __bpf_redirect y el camino clásico sigue exigiendo ingreso tc. La devolución de TC_ACT_REDIRECT no garantiza entrega efectiva de paquete. No equiparar con redirección general desde cualquier hook o cualquier tipo de programa.

## 4. bpf_skb_adjust_room

Nuevos flags de desencapsulación:

- BPF_F_ADJ_ROOM_DECAP_L4_GRE (bit 9) y BPF_F_ADJ_ROOM_DECAP_L4_UDP (bit 10).
- BPF_F_ADJ_ROOM_DECAP_IPXIP4 (bit 11) y BPF_F_ADJ_ROOM_DECAP_IPXIP6 (bit 12).

En el camino de reducción se comprueba longitud mínima correspondiente. Se limpian las marcas GSO asociadas al tipo solicitado (GRE/GRE_CSUM, UDP_TUNNEL/UDP_TUNNEL_CSUM, IPXIP4 o IPXIP6); cuando no quedan marcas de túnel consideradas, se limpia encapsulation. Los flags L3 preexistentes solo determinan la modificación de versión de IP; no hay que confundirlos con limpieza de GSO de túnel. Flags no válidos y longitud insuficiente pueden dar EINVAL. No se infiere que el helper valide todo el protocolo interno del paquete ni que todas las combinaciones sean válidas.

## 5. SK_BPF_BYPASS_PROT_MEM

Nuevo identificador 1010 usado por las variantes BPF de get/set socket option en el contexto BPF_CGROUP_INET_SOCK_CREATE (el selector de proto admite estas variantes en ese attach). Para SOL_SOCKET, el handler requiere optlen == sizeof(int), y socket con contabilidad admitida (sk_has_account), o EOPNOTSUPP. Solo admite 0/1 al escribir, EINVAL en otros casos; lectura retorna su valor. El cambio afecta al campo sk_bypass_prot_mem. No se identifica como nueva opción de la syscall setsockopt(2) ordinaria; falta cotejar su efecto sobre la contabilidad en cada protocolo y su autorización efectiva en cada hook. No se interpreta como concesión general de memoria.

## Pruebas pendientes

Comprobar límites de dynptr con tamaños y offsets que ejerciten el ancho de 64 bits, sin leer ni escribir fuera de memoria válida; verificar rechazo del verificador cuando corresponda. En red de laboratorio, rutas VLAN, flags incompatibles, payload/MTU y reinicialización, redirección peer, metadatos GSO, socket con/sin contabilidad. No asignar competencias de maGNUx hasta disponer de matriz de uso y autorización. Los helpers/kfuncs fuera del delta UAPI focalizado y cambios de verificador no quedan exhaustivamente cubiertos.

## Fuentes primarias fijadas

- [include/uapi/linux/bpf.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/bpf.h) · [include/uapi/linux/bpf.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/bpf.h)
- [include/linux/bpf.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/bpf.h) · [include/linux/bpf.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/bpf.h)
- [kernel/bpf/helpers.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/helpers.c) · [kernel/bpf/helpers.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/helpers.c)
- [net/core/filter.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/core/filter.c) · [net/core/filter.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/core/filter.c)
- [kernel/bpf/verifier.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/bpf/verifier.c) · [kernel/bpf/verifier.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/bpf/verifier.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
