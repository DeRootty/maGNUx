# HSR/PRP: descarte de duplicados y continuidad de nodos

> [Índice semántico](README.md) · [Manifiesto lote 042](lote-042.json) · [Cruce man-pages](man-pages-lote-042.md)

**Corte:** Linux 6.18.66 → 7.3.10. Cotejo estático focalizado; separar identidad UAPI, autoridad, observabilidad, implementación y pruebas. Sin ejecución ni certificación de compatibilidad; no duplicar acreditación de 019/020/038–041.

## L042-L — Nuevo seguimiento de secuencia por bitmap disperso

**Estado:** cambio-de-algoritmo-confirmado-estaticamente.

Se sustituyen sec_out/time_out HSR y ventanas seq_start/seq_expected PRP por xarray de bloques de 128 bits por slot, búfer circular de 64 bloques por nodo. Bloques expiran según HSR_ENTRY_FORGET_TIME=400 ms desde la marca inicial, o se reutilizan por presión del búfer; no es ventana deslizante exacta ni memoria de todo el espacio u16. hsr_check_duplicate bajo seq_out_lock obtiene bloque y test_and_set_bit; si xa_store falla, bloque no disponible o slot inválido retorna 0 (aceptación en vez de descarte demostrado). HSR usa port->type-1; PRP desde master no deduplica aquí, interlink usa slot 1, master slot 0 y otros puertos devuelven 1. PRP normal reserva un slot, RedBox dos. Cambios en entrega fuera de orden, vuelta de secuencia y duplicados bajo presión posibles; no probar que jamás se pierda trama legítima, cumplimiento IEC, ni latencia.

Fuentes: `net/hsr/hsr_framereg.c`, `net/hsr/hsr_framereg.h`, `net/hsr/hsr_main.h`.

## L042-M — Fusión, caducidad y vida del registro de nodos

**Estado:** cambio-de-estado-y-recursos-confirmado.

hsr_add_node reserva nodo y block_buf con GFP_ATOMIC, inicializa xarray y timestamps; puede devolver NULL si no obtiene memoria. Fusión bajo dos seq_out_lock ordenados por dirección (uno si igual); copia timestamps más recientes no stale, omite bloques expirados, obtiene bloque destino, combina OR por mínimo de slots y conserva menor marca temporal; puede omitir si reserva falla. hsr_register_frame_in deja de descartar actualización de tiempo por secuencia anterior, actualiza time_in/stale para reinicios y fuera de orden. Retirada/prune/fusión usa call_rcu y callback que destruye xarray y libera búfer/nodo en vez de kfree_rcu directo. No afirmar que todos los nodos y secuencias se fusionan ni que recursos estén acotados globalmente. Pendientes memoria, expiración y wrap de jiffies, reinicio, lockdep, descarga y carreras.

Fuentes: `net/hsr/hsr_framereg.c`, `net/hsr/hsr_framereg.h`, `net/hsr/hsr_device.c`, `net/hsr/hsr_main.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `net/hsr/hsr_device.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_device.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_device.c) |
| `net/hsr/hsr_framereg.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_framereg.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_framereg.c) |
| `net/hsr/hsr_framereg.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_framereg.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_framereg.h) |
| `net/hsr/hsr_main.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/hsr/hsr_main.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/hsr/hsr_main.h) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
