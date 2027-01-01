# Netlink: tamaño, validación y multicast

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 071](lote-071.json) · [Cruce man-pages](man-pages-lote-071.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado; sin ejecución del kernel, solicitudes Netlink, NFS, compilación ni revisión textual integral. Acreditaciones previas sólo contextuales.

## L071-A — Tamaño de mensajes y memoria de recepción

**Clasificación:** rectificación documental, no nuevo máximo de ABI.

El texto anterior decía al menos 8 KiB o página, el mayor; destino dice como máximo 8 KiB o página, el menor. NLMSG_GOODSIZE usa min(PAGE_SIZE,8192) menos overhead; NLMSG_DEFAULT_SIZE descuenta cabecera. Los 32 KiB recomendados para volcados no son límite general; el código considera min_dump_alloc y puede elegir otro tamaño o fallback. recvmsg marca MSG_TRUNC si no cabe y, con el flag de entrada, retorna longitud completa aunque copie menos. No equiparar heurística de asignación al tamaño exigible de un datagrama o garantía de recepción sin pérdida. Cabeceras UAPI netlink y genetlink idénticas.

**Evidencia:** [intro.rst · 6.18.66 · L526-L534](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/netlink/intro.rst#L526-L534) · [intro.rst · 7.3.10 · L526-L534](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/netlink/intro.rst#L526-L534) · [netlink.h · 6.18.66 · L266-L278](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/netlink.h#L266-L278) · [netlink.h · 7.3.10 · L269-L281](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/netlink.h#L269-L281) · [af_netlink.c · 7.3.10 · L1975-L2008](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/af_netlink.c#L1975-L2008) · [af_netlink.c · 7.3.10 · L2313-L2356](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/af_netlink.c#L2313-L2356) · [netlink.h · 6.18.66 · L1-L383](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/netlink.h#L1-L383) · [netlink.h · 7.3.10 · L1-L383](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/netlink.h#L1-L383) · [genetlink.h · 6.18.66 · L1-L103](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/genetlink.h#L1-L103) · [genetlink.h · 7.3.10 · L1-L103](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/genetlink.h#L1-L103).

**Verificación pendiente:** Contrastar mensajes de familias, tamaño de página, MSG_TRUNC, multipart, ENOBUFS, pérdida, capacidad y memoria real; no repetir acreditación previa.

## L071-B — Política genl sin atributos

**Clasificación:** cambio de validación focal.

La política reject-all pasa de dos entradas a una, sin forzar maxattr=1. La búsqueda split rellena política reject-all; sin política no se construye attrbuf; con maxattr cero se valida con attrbuf NULL. nlattr.c idéntico: según flags de validación, tipo fuera de rango se rechaza o se ignora. La ausencia de atributos declarados no implica aceptación universal ni identidad de todas las operaciones.

**Evidencia:** [genetlink.c · 6.18.66 · L96-L123](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c#L96-L123) · [genetlink.c · 7.3.10 · L96-L123](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c#L96-L123) · [genetlink.c · 7.3.10 · L239-L254](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c#L239-L254) · [genetlink.c · 7.3.10 · L921-L953](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c#L921-L953) · [nlattr.c · 6.18.66 · L606-L650](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/lib/nlattr.c#L606-L650) · [nlattr.c · 7.3.10 · L606-L650](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/lib/nlattr.c#L606-L650).

**Verificación pendiente:** Ensayar familias y políticas split/legacy, flags estrictos y liberales, atributos desconocidos y mensajes vacíos.

## L071-C — Multicast y autoridad de operaciones

**Clasificación:** cambio de error y vida de skb.

El bind multicast genérico retorna ENOENT si no encuentra grupo registrado en destino, frente al retorno 0 anterior; subsisten controles por grupo. En multicast a todos los namespaces y notificación se libera skb al detectar grupo inválido en los recorridos contrastados. GENL_ADMIN_PERM y GENL_UNS_ADMIN_PERM son comprobaciones distintas: no confundir namespace de encaminamiento con autoridad o alcance material. No se acredita la totalidad de af_netlink/genetlink.

**Evidencia:** [genetlink.c · 6.18.66 · L1825-L1863](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c#L1825-L1863) · [genetlink.c · 7.3.10 · L1826-L1865](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c#L1826-L1865) · [genetlink.c · 6.18.66 · L1985-L2010](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/netlink/genetlink.c#L1985-L2010) · [genetlink.c · 7.3.10 · L1987-L2015](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c#L1987-L2015) · [genetlink.c · 7.3.10 · L1174-L1198](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/netlink/genetlink.c#L1174-L1198).

**Verificación pendiente:** Ensayar suscripción, grupos inexistentes, namespaces, credenciales, lifetime y concurrencia; revisar llamantes y errores.
