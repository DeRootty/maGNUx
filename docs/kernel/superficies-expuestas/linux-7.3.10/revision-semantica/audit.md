# Audit: validación netlink y formato de registros de red

> [Índice de revisión](README.md) · [Diferencial general](../README.md) · [Evidencia lote 008](lote-008.json)

**Comparación:** Linux vanilla 6.18.66 → 7.3.10, commits `2c7bb1d0212c23234a9f85123eb7a36eecc76776` → `ea5adf2e9e933a41805de530979d773340ee0cc0`. Cotejo estático de contratos seleccionados; no prueba de ejecución, certificación de seguridad ni revisión exhaustiva de todas las arquitecturas. Las API internas se citan como evidencia y no se catalogan como API pública por sí solas.

## 1. Cabecera y operación AUDIT_SET

En include/uapi/linux/audit.h no se añaden números de mensajes ni campos en el delta comprobado. Dos ajustes de espaciado y paréntesis exteriores en AUDIT_UID_UNSET conservan el valor de las constantes (mejora de agrupación de expresión C, no nuevo UID). Sin embargo, kernel/audit.c incorpora una validación de máscara en AUDIT_SET inmediatamente después de copiar la estructura:

| Solicitud | 6.18.66 | 7.3.10 |
|---|---|---|
| Solo bits reconocidos | Procesamiento de campos indicados | Procesamiento sujeto a las mismas comprobaciones locales observadas |
| Cualquier bit fuera de AUDIT_STATUS_ALL | No hay rechazo global por bits desconocidos; pueden ignorarse y procesarse otros campos | EINVAL antes del procesamiento de los campos |

AUDIT_STATUS_ALL es máscara interna, reúne ENABLED, FAILURE, PID, RATE_LIMIT, BACKLOG_LIMIT, BACKLOG_WAIT_TIME, LOST, BACKLOG_WAIT_TIME_ACTUAL. No es un valor nuevo de UAPI. El rechazo temprano es una diferencia de semántica y compatibilidad: una petición combinada que antes podía aplicar un campo conocido pese a contener un bit desconocido ahora se rechaza por esa causa **sin aplicar esos campos**. Las solicitudes que limpian LOST y WAIT_TIME_ACTUAL mantienen comparaciones de igualdad exacta; no se presume combinación acumulativa de reinicios ni atomicidad de todas las actualizaciones válidas. AUDIT_SET conserva requisito de PID namespace inicial y permiso netlink CAP_AUDIT_CONTROL en el chequeo observado.

## 2. AUDIT_NETFILTER_PKT

Se reúnen los caminos xt_AUDIT y nft_log audit en audit_log_nf_skb. La interfaz pertinente al usuario es el registro transportado al consumidor de auditoría, no la función interna. Comparación de campos:

| Caso | Base | Destino |
|---|---|---|
| IPv4, IPv6 interpretables | mark, saddr, daddr, proto | Conserva esos campos, añade sport y dport en TCP, UDP, UDPLITE, SCTP cuando puede leer cabecera |
| Familia desconocida/no IP | saddr=? daddr=? proto=-1 | saddr=? daddr=? proto=? |
| Fallo de lectura de cabecera | Caminos antiguos regresaban con falso y emitían marcador desconocido si no se reconocía | Nuevo helper retorna -ENOMEM antes de escribir campos no accesibles; los dos llamadores revisados finalizan el registro sin comprobar retorno |

Las direcciones se formatean como antes y los puertos se imprimen en orden numérico de host con ntohs. El cambio exige que el analizador de texto tolere campos adicionales, ausencia de campos y valor no numérico en proto. No se promete que los puertos existan en todos los eventos, ni exactitud para fragmentación/cabeceras de transporte no disponibles; en IPv6 se observa tratamiento de cabeceras de extensión, pendiente validar fragmentos y offsets. El tipo de registro no cambia; no implica que todo tráfico quede auditado. Las condiciones de habilitación, asignación de buffer y pérdida de mensajes siguen siendo relevantes.

## 3. Otros caminos

Se observan cambios de manejo de referencia de nombres en auditsc.c y sustitución de BUG_ON por WARN_ON_ONCE y error EINVAL en límite de aux pids. El cambio interno no basta para atribuir un nuevo formato público de PATH ni un errno directo a una syscall; se conserva como candidato para revisión del camino completo de obtención de nombres, logs y fallo. Sin evidencia de ejecución no se certifica ausencia de pérdida de registros ni cobertura de todos los tipos de auditoría.

## Pruebas posteriores

En máquina virtual con servicio audit configurado, comparar máscara desconocida sola y mezclada con campo inocuo/restaurable; verificar error netlink y estado posterior. Comparar registros de paquetes de prueba TCP/UDP/SCTP, IP/no IP, fragmentos y ausencia de cabeceras; validar analizador no posicional y campos ausentes. Probar sin cambiar la auditoría del host del usuario. Mantener el análisis de autoridad y de trazabilidad aparte de la clasificación de competencias maGNUx.

## Fuentes primarias fijadas

- [include/uapi/linux/audit.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/audit.h) · [include/uapi/linux/audit.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/audit.h)
- [include/linux/audit.h (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/audit.h) · [include/linux/audit.h (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/audit.h)
- [kernel/audit.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/audit.c) · [kernel/audit.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/audit.c)
- [kernel/auditsc.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/auditsc.c) · [kernel/auditsc.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/auditsc.c)
- [net/netfilter/xt_AUDIT.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/xt_AUDIT.c) · [net/netfilter/xt_AUDIT.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/xt_AUDIT.c)
- [net/netfilter/nft_log.c (6.18.66)](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netfilter/nft_log.c) · [net/netfilter/nft_log.c (7.3.10)](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netfilter/nft_log.c)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
