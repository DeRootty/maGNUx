# SCC de radio e identificadores serie

**Lote 052 — Linux 6.18.66 → 7.3.10.** Contraste estático de extremos fijados; [manifiesto](lote-052.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-052.md).

## L052-E — SCC de radio: proveedor y dispositivos de red

**Clasificación:** retirada de interfaz específica; ampliación de análisis L033-R.

[L033-R](sockets-radio-identificadores.md) ya registró retirada del menú y del directorio hamradio, con SCC identificado por nombre, y analizó MKISS, 6PACK, BPQETHER y HDLCDRV. No repite ese mérito esta ficha: añade la cabecera específica retirada y su proveedor `scc.c` (z8530drv), ausente junto al directorio en destino según inventarios fijados. La base registra un dispositivo de red `scc0` al iniciar el controlador; `scc_net_alloc` registra dispositivos, asigna estado privado y temporizadores; el tipo es ARPHRD_AX25, con operaciones de interfaz y `ndo_siocdevprivate`. El controlador también crea la entrada `z8530drv` en proc de red inicial. No es una afirmación de retirada universal de ioctl de red, ARPHRD_AX25, KISS o de cualquier radio.

**Evidencia:** [6.18.66 · L20-L31](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/scc.h#L20-L31); [6.18.66 · L1517-L1570](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/scc.c#L1517-L1570) · [6.18.66 · L2098-L2117](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/scc.c#L2098-L2117) · [6.18.66 · L2170](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/scc.c#L2170); [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/Kconfig) y [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/Makefile) (contexto L033-R); inventario de UAPI y de directorio.

**Verificación pendiente:** No se ha probado hardware, sustitución, redes aisladas ni equivalentes fuera del árbol. El mérito anterior L033-R sobre hamradio no se vuelve a contabilizar.

## L052-F — SCC ioctl privado: estados, autoridad y compatibilidad

**Clasificación:** retirada de contrato específico.

Los comandos de SCC parten de SIOCDEVPRIVATE; describen configuración de hardware, inicialización de controlador/canal, búfer, lectura/escritura de parámetros KISS, estadísticas y calibración. La función `scc_net_siocdevprivate` separa tres fases: antes de inicializar controlador, CFG e INI (ambos CAP_SYS_RAWIO, CFG rechaza compat explícitamente con -EOPNOTSUPP, exige puntero y copia válida, INI exige al menos un chip); antes de inicializar canal, CHANINI (CAP_NET_ADMIN, puntero/copia inválidos -EINVAL); canal inicializado, memoria y calibración CAP_SYS_RAWIO, modificación de KISS CAP_NET_ADMIN; consulta KISS/estadística no tiene ese chequeo explícito dentro de este despachador (no prueba acceso universal en la ruta superior). En estado inicializado, RESERVED y default devuelven -ENOIOCTLCMD interno, y varios fallos de copia devuelven -EINVAL, no siempre -EFAULT. `scc_stat`, `scc_modem`, `scc_hw_config` incluyen `long`; la negativa compat de CFG no autoriza afirmar que todas las demás estructuras tienen representación portable o que todas rechazan compat. Se retira este proveedor, no se asigna un errno único a programas antiguos en destino.

**Evidencia:** [6.18.66 · L20-L31](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/scc.h#L20-L31), [6.18.66 · L112-L174](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/scc.h#L112-L174); [6.18.66 · L1708-L1740](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/scc.c#L1708-L1740), [6.18.66 · L1837-L1862](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/scc.c#L1837-L1862), [6.18.66 · L1893-L1948](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/drivers/net/hamradio/scc.c#L1893-L1948).

**Verificación pendiente:** No se ha trazado cada ruta externa desde el núcleo de red, autoridad efectiva en namespaces, layout compat de cada estructura ni errno tras retirada; no inferirlo del despachador interno.

## L052-G — Identificadores serie: PORT_MUEX50 y SERIAL_IO_BUS

**Clasificación:** ampliación declarativa de UAPI, proveedor no certificado.

El cotejo textual de los dos pares de archivos muestra únicamente adiciones: en serial_core.h se añade el identificador de puerto `PORT_MUEX50 65` con comentario Moxa MUEx50 UART; en serial.h se añade `SERIAL_IO_BUS 8`. Son constantes UAPI, no nuevas syscalls ni prueba de que todos los puertos las acepten. serial.h ya es fuente de L017; se registra ahora el cambio declarativo sin volver a atribuir mérito literal a esa ruta. No se han certificado los consumidores/proveedores ni la semántica en tiempo de ejecución, por lo que queda pendiente el rastreo de implementación.

**Evidencia:** [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/serial_core.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/serial_core.h); [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/serial.h) / [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/serial.h); el manifiesto registra los cuatro blobs.

**Verificación pendiente:** Rastrear proveedores, operaciones de lectura/escritura y exposición efectiva de ambos identificadores; no inferir nuevas capacidades, número de syscall ni disponibilidad universal. serial.h ya referida en 017.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
