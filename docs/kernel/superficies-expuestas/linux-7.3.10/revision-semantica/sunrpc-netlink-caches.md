# SUNRPC: interfaz administrativa de cachés

> [Índice semántico](README.md) · [Inicio de maGNUx](../../../../../README.md) · [Manifiesto 071](lote-071.json) · [Cruce man-pages](man-pages-lote-071.md)

**01-01-2027 · Linux 6.18.66 → 7.3.10.** Contraste estático focalizado; sin ejecución del kernel, solicitudes Netlink, NFS, compilación ni revisión textual integral. Acreditaciones previas sólo contextuales.

## L071-D — Familia SUNRPC y comandos generados

**Clasificación:** incorporación UAPI.

Se incorpora familia sunrpc versión 1: seis identificadores, uno de notificación y cinco operaciones invocables (GET/SET de dos cachés y flush). Las cinco declaran admin-perm; dos grupos multicast exportd/none; netnsok y parallel_ops no prueban autorización general. Políticas de atributos anidados y máscara flush 0x3. No se ha recorrido registro y ciclo de vida completo de la familia.

**Evidencia:** [sunrpc_cache.yaml · 7.3.10 · L1-L149](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/netlink/specs/sunrpc_cache.yaml#L1-L149) · [sunrpc_netlink.h · 7.3.10 · L1-L84](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/sunrpc_netlink.h#L1-L84) · [netlink.c · 7.3.10 · L1-L97](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sunrpc/netlink.c#L1-L97).

**Verificación pendiente:** Comprobar generación contra YAML, registro, disponibilidad/configuración, privilegios y pertenencia a grupos; ejecutar solicitudes y respuestas.

## L071-E — Solicitudes pendientes y notificación

**Clasificación:** nueva exposición de cola de caché.

Al encolar se asigna secuencia y se intenta notificar sin propagarse ese retorno como resultado de la cola. Volcado obtiene referencias bajo lock y aplica mínimo seqno; recorrido posterior no acredita fotografía atómica de la caché. Notificar sin receptores puede producir ENOLINK. Notificación es señal de trabajo, no prueba de entrega, resolución ni identidad autenticada de proveedor.

**Evidencia:** [cache.c · 7.3.10 · L1198-L1245](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sunrpc/cache.c#L1198-L1245) · [cache.c · 7.3.10 · L1907-L2008](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sunrpc/cache.c#L1907-L2008).

**Verificación pendiente:** Contrastar pérdidas, rollover seqno, dump concurrente, refcount, suscripción y reintentos; verificar alcance por namespace.

## L071-F — Mapeo UID y grupos

**Clasificación:** nuevo GET/SET administrativo.

GET usa cursor y conversiones desde init_user_ns; SET interpreta UID y GID respecto a current_user_ns. El SET exige atributos, contempla entrada negativa, caducidad convertida respecto de boottime, máximo 8192 grupos y ordenación. Puede terminar tras aplicar entradas anteriores; no se demuestra atomicidad ni correspondencia de seqno con el update. GET contempla EMSGSIZE si no cabe una entrada y errores de memoria.

**Evidencia:** [svcauth_unix.c · 7.3.10 · L614-L697](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sunrpc/svcauth_unix.c#L614-L697) · [svcauth_unix.c · 7.3.10 · L698-L828](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sunrpc/svcauth_unix.c#L698-L828).

**Verificación pendiente:** Probar mapas UID/GID, IDs inválidos, caducidad, listas grandes, múltiples entradas, compat y aislamiento; esclarecer validación y correlación seqno.

## L071-G — Mapeo IP/dominio y vaciado

**Clasificación:** nuevo GET/SET y flush.

GET recorre pendientes con cursor; SET exige clase, dirección, caducidad y dominio para entrada positiva; valida longitud de clase, IPv4 mapeada/IPv6 según configuración, entrada negativa y actualización. Flush admite bits 1/2 y por omisión activa ambos; máscara de política limita atributos. No se equipara el mapa de dominios a identidad criptográfica ni se afirma transacción de lote.

**Evidencia:** [svcauth_unix.c · 7.3.10 · L841-L860](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sunrpc/svcauth_unix.c#L841-L860) · [svcauth_unix.c · 7.3.10 · L1317-L1538](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/sunrpc/svcauth_unix.c#L1317-L1538).

**Verificación pendiente:** Probar familias de dirección, clases, configuración, caducidad, entradas negativas, máscaras, namespaces y concurrencia.
