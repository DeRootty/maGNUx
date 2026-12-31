# Retirada de cabeceras públicas de la topología Intel Skylake histórica

**Lote 058 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-058.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-058.md).

La retirada de dos cabeceras del UAPI no equivale a la retirada, en el mismo intervalo, del controlador que las utilizaba. Se separan cronología, formato de entrada, números de token, envoltura ALSA y consumidor. La ausencia se prueba mediante el inventario completo del directorio en destino; no mediante un error HTTP aislado.

## L058-A — Cronología y frontera de la retirada

**Clasificación:** retirada literal UAPI; antecedente histórico separado.

`skl-tplg-interface.h` y `snd_sst_tokens.h` existen en el corte base y no en destino (inventario `include/uapi/sound`: 21 → 19 entradas). El [commit de retirada de cabeceras](https://github.com/gregkh/linux/commit/c53cb1f46be5e67e2a87c4d06418718869707886) explica que eran obsoletas; la retirada del antiguo controlador Skylake se acredita antes de ambos cortes en [a882f4d750ee0ec7e264c015019d0d642e136ff6](https://github.com/gregkh/linux/commit/a882f4d750ee0ec7e264c015019d0d642e136ff6). Su [Makefile histórico](https://github.com/gregkh/linux/blob/6de8dddc56b0577df996212b634f82f6f1fb013c/sound/soc/intel/skylake/Makefile#L2) integraba `skl-topology`; el árbol Intel de ambos extremos ya carece de ese subdirectorio. La desaparición puede romper compilación de consumidores externos de las cabeceras, pero no prueba una nueva pérdida de operación del controlador entre cortes. La ausencia de terceros no queda demostrada.

**Evidencia fijada:** [6.18.66 include/uapi/sound/skl-tplg-interface.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/skl-tplg-interface.h) · [6.18.66 include/uapi/sound/snd_sst_tokens.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/snd_sst_tokens.h) · [6.18.66 sound/soc/intel/Makefile](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/Makefile) · [7.3.10 sound/soc/intel/Makefile](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/Makefile) · [6.18.66 sound/soc/intel/Kconfig](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/Kconfig) · [7.3.10 sound/soc/intel/Kconfig](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/Kconfig).

**Pendiente L058-A:** Buscar consumidores externos y comprobar una compilación diferencial de clientes históricos; no agregar una syscall retirada.

## L058-B — Formato privado de topología expuesto en cabecera

**Clasificación:** retirada de definición pública; no equivalencia de ABI.

La cabecera histórica contenía enumeraciones de controles, configuración de canal, módulo, núcleo y conexiones, tipos de muestra y `skl_dfw_algo_data` empaquetado con datos variables. Su uso histórico se confirma en [skl-topology.c](https://github.com/gregkh/linux/blob/6de8dddc56b0577df996212b634f82f6f1fb013c/sound/soc/intel/skylake/skl-topology.c#L19-L20) y [skl-topology.h](https://github.com/gregkh/linux/blob/6de8dddc56b0577df996212b634f82f6f1fb013c/sound/soc/intel/skylake/skl-topology.h#L19). El AVS vigente tiene formatos internos, p. ej. `avs_audio_format`, y mensajes IPC en `messages.h`, no una equivalencia contractual pública de cada estructura. No existe aquí un nuevo número de ioctl eliminado ni una conversión afirmada de binarios.

**Evidencia fijada:** [6.18.66 include/uapi/sound/skl-tplg-interface.h:56–156](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/skl-tplg-interface.h#L56-L156) · [6.18.66 sound/soc/intel/avs/messages.h:661–717](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/messages.h#L661-L717) · [7.3.10 sound/soc/intel/avs/messages.h:661–717](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/messages.h#L661-L717).

**Pendiente L058-B:** Validar tamaños, alineación, endianidad y límites con blobs legítimos por versión y consumidor; inventariar clientes de compilación externos.

## L058-C — Tokens antiguos SST y espacios de nombres AVS

**Clasificación:** retirada de enumeración; identidad numérica no semántica.

La enumeración `SKL_TKN_*` de SST no se puede traducir por igualdad de entero: `SKL_TKN_UUID=1` y `AVS_TKN_MANIFEST_NAME_STRING=1` designan campos distintos. El [parser histórico](https://github.com/gregkh/linux/blob/6de8dddc56b0577df996212b634f82f6f1fb013c/sound/soc/intel/skylake/skl-topology.c#L2162-L2190) despachaba tokens propios y otros bloques. Los tokens AVS se conservan idénticos en ambos cortes, con familias para manifiesto, bibliotecas, formatos, configuraciones y pipelines. No se acredita un renombrado uno a uno ni una carga compatible de archivos antiguos.

**Evidencia fijada:** [6.18.66 include/uapi/sound/snd_sst_tokens.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/snd_sst_tokens.h) · [6.18.66 include/uapi/sound/intel/avs/tokens.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/intel/avs/tokens.h) · [7.3.10 include/uapi/sound/intel/avs/tokens.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/sound/intel/avs/tokens.h).

**Pendiente L058-C:** Contrastar fixtures por familia y generador; identificar semánticamente cada campo antes de una eventual migración.

## L058-D — Envoltura ASoC y control de cabeceras

**Clasificación:** continuidad focal de envoltura y validación.

`asoc.h` permanece idéntica (magic, versión ABI, cabecera y tuplas de vendor). El cargador común sigue verificando magic y rango de ABI con conversiones little-endian, y recorre cabeceras y despacha bloques. La continuidad de la envoltura no garantiza que cualquier payload privado, firmware o proveedor pueda interpretar un archivo anterior; tampoco todo cambio interno del cargador se considera revisado aquí.

**Evidencia fijada:** [6.18.66 include/uapi/sound/asoc.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/sound/asoc.h) · [7.3.10 include/uapi/sound/asoc.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/sound/asoc.h) · [6.18.66 sound/soc/soc-topology.c:2006–2035](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/soc-topology.c#L2006-L2035) · [7.3.10 sound/soc/soc-topology.c:2011–2040](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/soc-topology.c#L2011-L2040) · [6.18.66 sound/soc/soc-topology.c:2117–2189](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/soc-topology.c#L2117-L2189) · [7.3.10 sound/soc/soc-topology.c:2124–2196](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/soc-topology.c#L2124-L2196).

**Pendiente L058-D:** Prueba negativa de magic, ABI fuera de rango, longitud truncada y token incompatible; comprobar errores observables y no confundirlos con errno de una syscall directa.

## L058-E — Consumidor AVS de los tokens y carga de firmware

**Clasificación:** continuidad focal con cambio interno de gestión de vida.

`avs/topology.c` incluye `uapi/sound/intel/avs/tokens.h` en ambos cortes. Sus funciones parsean bibliotecas, formatos, configuración y manifiesto en orden. La carga solicita firmware y llama al cargador genérico; la gestión de liberación cambia a `__free(firmware)` en destino frente a liberación explícita. Este cambio no demuestra una nueva codificación AVS ni compatibilidad automática con SST; `topology.h` permanece idéntica.

**Evidencia fijada:** [6.18.66 sound/soc/intel/avs/topology.c:14–14](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/topology.c#L14-L14) · [7.3.10 sound/soc/intel/avs/topology.c:14–14](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/topology.c#L14-L14) · [6.18.66 sound/soc/intel/avs/topology.c:530–644](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/topology.c#L530-L644) · [7.3.10 sound/soc/intel/avs/topology.c:530–644](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/topology.c#L530-L644) · [6.18.66 sound/soc/intel/avs/topology.c:1955–2130](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/topology.c#L1955-L2130) · [7.3.10 sound/soc/intel/avs/topology.c:1955–2130](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/topology.c#L1955-L2130) · [6.18.66 sound/soc/intel/avs/topology.c:2232–2247](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/topology.c#L2232-L2247) · [7.3.10 sound/soc/intel/avs/topology.c:2232–2247](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/topology.c#L2232-L2247) · [6.18.66 sound/soc/intel/avs/topology.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/sound/soc/intel/avs/topology.h) · [7.3.10 sound/soc/intel/avs/topology.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/sound/soc/intel/avs/topology.h).

**Pendiente L058-E:** Probar solicitud, ausencia y fallo de parseo de firmware con AVS; confirmar liberación en todos los caminos y compatibilidad real de fixtures.

**Límite:** no ejecución, compilación, arquitectura, configuración, permisos, concurrencia ni hardware comprobados. No cotejo exhaustivo de dependencias ni sustitución del corpus bilingüe. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
