# AF_IUCV: admisión, identidad, opciones y proveedor S390

> [Índice semántico](README.md) · [Manifiesto lote 035](lote-035.json) · [Cruce man-pages](man-pages-lote-035.md)

**Corte:** Linux 6.18.66 → 7.3.10. Inventarios completos de net/iucv e include/net/iucv; no se presume disponibilidad en amd64. Cotejo estático focalizado; sin ejecución, certificación de compat, autoridad efectiva ni hardware.

## L035-A — Construcción, registro y admisión de AF_IUCV

**Estado:** equivalencia-estatica-localizada.

Kconfig/Makefile y af_iucv.h idénticos: CONFIG_IUCV y CONFIG_AFIUCV dependen de S390; el primero se dirige a z/VM y el segundo admite también HiperSockets. afiucv_init consulta identidad CP si machine_is_vm y CONFIG_IUCV, registra proto y familia, handler IUCV si procede y notifier/receptor ETH_P_AF_IUCV; conserva rollback. iucv_sock_create admite protocol cero o PF_IUCV, STREAM/SEQPACKET, no comprueba capacidad local explícita. No confundir disponibilidad del número AF con materialización ni concluir acceso libre: perfil, mediación socket/LSM, autorización CP y hardware pendientes. En amd64 el Kconfig citado no ofrece este proveedor in-tree.

Fuentes: `net/iucv/Kconfig`, `net/iucv/Makefile`, `net/iucv/af_iucv.c`, `include/net/iucv/af_iucv.h`, `include/linux/socket.h`, `net/socket.c`.

## L035-B — Bind, autobind, dirección y selección de transporte

**Estado:** equivalencia-localizada-con-adaptacion-interna.

En ambos cortes bind exige longitud mínima de sockaddr_iucv y familia, estado OPEN y nombre no ocupado; usa identidad local si camino z/VM, busca dispositivo Hiper en init_net por dirección permanente cuando procede, toma referencia o retorna ENODEV sin proveedor adecuado. Autobind exige pr_iucv y genera nombre de ocho bytes hexadecimales con exclusión de duplicados; sprintf pasa a scnprintf con búfer de 12, formato y copia de ocho bytes conservados. Bind/connect/path_connect pasan a sockaddr_unsized internamente, sin modificación de af_iucv.h ni de validación local; connect exige OPEN/BOUND, bind explícito para Hiper, y espera confirmación; CP 0x0f se mapea a EACCES, entre otros. No equiparar nombre a identidad autenticada ni prueba de conexión; pendiente ABI efectiva, namespace (búsqueda init_net), restricciones CP, carreras y transportes.

Fuentes: `net/iucv/af_iucv.c`, `net/iucv/iucv.c`, `include/net/iucv/af_iucv.h`, `include/linux/net.h`, `include/linux/socket.h`.

## L035-C — SOL_IUCV getsockopt: copia, longitud y error observable

**Estado:** cambio-semantico-localizado.

SO_IPRMDATA_MSG, SO_MSGLIMIT y SO_MSGSIZE conservan valores/estado seleccionados; SO_MSGSIZE en OPEN da EBADFD, nivel inválido ENOPROTOOPT y opción desconocida ENOPROTOOPT; longitud negativa EINVAL, límite sizeof(int). Base callback recibe punteros de usuario y escribe longitud antes de copiar valor. Destino getsockopt_iter usa sockopt_t, copia valor por copy_to_iter (copia incompleta EFAULT) y el dispatcher escribe optlen incluso si callback falla, pudiendo enmascarar error con EFAULT; inicializa el iterador antes del callback. Camino SOL_SOCKET aparte, LSM y BPF no-compat en dispatcher. setsockopt conserva SO_MSGLIMIT permitido en OPEN/BOUND y rango 1..U16_MAX. Pendiente matriz optlen/optval inválidos o solapados, orden de efectos parciales, buffers de kernel, compat, BPF/LSM, ensayos.

Fuentes: `net/iucv/af_iucv.c`, `include/net/iucv/af_iucv.h`, `include/linux/net.h`, `net/socket.c`.

## L035-D — Proveedor CP, paths, mensajes y asignación

**Estado:** equivalencia-estatica-localizada-con-limites.

iucv.h mueve documentación de exports a iucv.c y mantiene prototipos seleccionados; iucv_path_alloc cambia kzalloc a kzalloc_obj con mismo tipo, gfp y asignación de msglim/flags. iucv.c usa helpers tipados para dev, parámetro DMA y lista IRQ; vscnprintf sustituye vsnprintf en nombre de dispositivo (retorno ignorado, ambos acotan buf); pr_fmt conserva prefijo. No se detecta cambio de llamada CP en los hunks de path_connect, path_accept, send/receive, sever, IRQ; comentarios reestructurados no acreditan el proveedor completo, semántica de firmware ni entorno de máquina. Pendiente acotación de llamadas b2f0, DMA, interrupciones, bloqueo, vida útil y ensayos z/VM/HiperSockets.

Fuentes: `net/iucv/iucv.c`, `include/net/iucv/iucv.h`, `net/iucv/af_iucv.c`, `include/linux/slab.h`.

## Fuentes fijadas

| Ruta | Base | Destino |
|---|---|---|
| `include/linux/net.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/net.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/net.h) |
| `include/linux/slab.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/slab.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/slab.h) |
| `include/linux/socket.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/socket.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/socket.h) |
| `include/net/iucv/af_iucv.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/iucv/af_iucv.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/iucv/af_iucv.h) |
| `include/net/iucv/iucv.h` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/net/iucv/iucv.h) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/net/iucv/iucv.h) |
| `net/iucv/Kconfig` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/iucv/Kconfig) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/iucv/Kconfig) |
| `net/iucv/Makefile` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/iucv/Makefile) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/iucv/Makefile) |
| `net/iucv/af_iucv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/iucv/af_iucv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/iucv/af_iucv.c) |
| `net/iucv/iucv.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/iucv/iucv.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/iucv/iucv.c) |
| `net/socket.c` | [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/net/socket.c) | [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/net/socket.c) |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
