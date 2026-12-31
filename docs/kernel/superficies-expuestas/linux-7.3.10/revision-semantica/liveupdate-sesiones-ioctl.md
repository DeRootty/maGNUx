# Live Update: UAPI, sesiones y ciclo de recursos

**Lote 051 — Linux 6.18.66 → 7.3.10.** Cotejo estático de extremos fijados; [manifiesto](lote-051.json) · [índice](README.md) · [cruce man-pages](man-pages-lote-051.md).

El orquestador permite solicitar conservación selectiva. Ni el FD, ni su token, ni su nombre son prueba de autoridad semiótica o continuidad integral del proceso. Las discrepancias entre documentación y código se conservan abiertas.

## L051-E — Admisión de Live Update y exclusividad del dispositivo

**Clasificación:** nueva-superficie-condicionada.

La base incluye Kexec Handover pero no el orquestador registrado en el Kconfig contrastado. En destino CONFIG_LIVEUPDATE depende de CONFIG_KEXEC_HANDOVER (este requiere soporte de arquitectura para KHO y KEXEC_FILE); LIVEUPDATE_MEMFD además depende de MEMFD_CREATE y SHMEM. `liveupdate=on` habilita el orquestador, sujeto a `kho_is_enabled` y a inicialización satisfactoria de estado saliente. `misc_register` publica `/dev/liveupdate` si habilitado. Un `atomic_cmpxchg` impide segundo open (-EBUSY), hasta release; comprueba deserialización y devuelve -EIO si falla. La exclusividad es del dispositivo abierto, no autenticación de identidad, ni exclusividad de todos los FD de sesión: pueden sobrevivir al cierre del dispositivo. No aparece comprobación explícita de capacidades en las fops LUO inspeccionadas; acceso efectivo depende de la creación del nodo, permisos y mediaciones del sistema.

**Evidencia:**
- `kernel/liveupdate/Kconfig`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/liveupdate/Kconfig) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/Kconfig)
- `kernel/liveupdate/Makefile`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/kernel/liveupdate/Makefile) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/Makefile)
- `kernel/liveupdate/luo_core.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_core.c)
- `Documentation/userspace-api/liveupdate.rst`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/liveupdate.rst)
- `include/uapi/linux/liveupdate.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/liveupdate.h)

**Verificación pendiente:** Probar perfiles KHO/LIVEUPDATE/MEMFD, parámetro, ausencia de nodo, open concurrente, release y sesión aún viva, credenciales/LSM, FD heredado/transferido, y compat; no asumir soporte general de proveedores.

## L051-F — Formato extensible, separación de comandos y compatibilidad

**Clasificación:** nueva-uapi-y-discrepancias-textuales.

Familia 0xBA: CREATE_SESSION y RETRIEVE_SESSION en 0x00–01 del nodo principal; PRESERVE_FD, RETRIEVE_FD, FINISH y GET_NAME en 0x40–43 del descriptor de sesión. Todos `_IO` con puntero explícito a estructura; el primer u32 es tamaño. El despachador valida rango, comando íntegro, tamaño mínimo y copia con `copy_struct_from_user`; la respuesta copia min(tamaño declarado, tamaño kernel). Tamaños derivados de declaraciones: 72 bytes para create/retrieve/get_name (u32, s32 o reserved, name[64]), 16 para preserve/retrieve_fd (u32, s32, aligned_u64), 8 finish. Reserved no cero se rechaza para finish/get_name. La cabecera describe ENOTTY para comando no soportado, pero los rangos ajenos dan -EINVAL y una codificación no igual da -ENOIOCTLCMD en las funciones inspeccionadas; no se atribuye aquí transformación final VFS sin cotejarla. Registry ioctl-number enumera 0xBA 00–0F, no 40–43, discrepancia documental. No hay `.compat_ioctl` explícito en las dos fops LUO; anchuras alineadas no acreditan el acceso de compat.

**Evidencia:**
- `include/uapi/linux/liveupdate.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/liveupdate.h)
- `kernel/liveupdate/luo_core.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_core.c)
- `kernel/liveupdate/luo_session.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_session.c)
- `kernel/liveupdate/luo_internal.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_internal.h)
- `Documentation/userspace-api/ioctl/ioctl-number.rst`: [6.18.66](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/userspace-api/ioctl/ioctl-number.rst) · [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/ioctl/ioctl-number.rst)
- `Documentation/userspace-api/liveupdate.rst`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/userspace-api/liveupdate.rst)

**Verificación pendiente:** Contrastar ABI i386/x32/x86-64, sizeof y números, punteros inválidos, tamaño corto/exacto/extensión cero/no cero, reserved, comando desconocido y errno final. Registrar discrepancia de rango y comprobar futuras revisiones textuales.

## L051-G — Registro y restitución de sesión por nombre

**Clasificación:** nuevo-contrato-de-identidad-local.

CREATE_SESSION valida nombre no vacío terminado en NUL dentro de 64 bytes, lista outgoing con unicidad por nombre (-EEXIST), reserva un FD O_CLOEXEC, construye anon inode `[luo_session]` O_RDWR, responde al usuario y publica con fd_install. En fallo de copia libera referencia y número reservado; la liberación saliente retira sesión y despreserva. RETRIEVE_SESSION busca por nombre en incoming, -ENOENT si ausente y -EINVAL si ya fue recuperada; establece retrieved tras obtener file, antes de responder, y libera el file/número si falla copia. GET_NAME (ambas direcciones) expone nombre, no una identidad fuerte ni una credencial; el nombre del anon inode puede truncarse en procfs. La separación de listas no equivale a aislamiento por usuario, ni puede asumirse que una segunda recuperación tras error de respuesta sea inocua. En la fuente UAPI se menciona LIVEUPDATE_STATE_UPDATED, pero el camino observado usa lista incoming y bandera retrieved.

**Evidencia:**
- `include/uapi/linux/liveupdate.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/liveupdate.h)
- `kernel/liveupdate/luo_session.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_session.c)
- `kernel/liveupdate/luo_core.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_core.c)

**Verificación pendiente:** Probar nombre vacío/63/64, duplicado, distintas listas, concurrencia, entrega de FD, copia fallida en create/retrieve, referencias compartidas y recuperación por nombre sin atribuir autoridad.

## L051-H — Preservación por token y selección del proveedor

**Clasificación:** nuevo-contrato-de-admision-de-recurso.

PRESERVE_FD solo en outgoing. El u64 token es aportado por el usuario: `luo_preserve_file` rechaza duplicado en el conjunto (-EEXIST), reserva espacio, fget del FD (-EBADF), busca handler con can_preserve y toma referencia de módulo (-ENOENT si no hay); registra identidad de proveedor en xarray global, preserva dependencias FLB, y llama callback preserve. Si falla antes de insertar, restaura las referencias/espacio según las ramas de error. Al éxito incrementa count y conserva la referencia. La cabecera es ambigua al describir que el kernel usa el token con identificador: código lo toma de entrada sin generar otro; la documentación cita clases KVM/IOMMUFD/VFIO y PREPARE, que no demuestran registro de esos proveedores ni que exista LIVEUPDATE_IOCTL_PREPARE en las seis órdenes declaradas. El handler de sesión responde después de preservar: -EFAULT en salida puede coexistir con preservación exitosa y token ocupado.

**Evidencia:**
- `include/uapi/linux/liveupdate.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/liveupdate.h)
- `kernel/liveupdate/luo_session.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_session.c)
- `kernel/liveupdate/luo_file.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_file.c)
- `include/linux/liveupdate.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/linux/liveupdate.h)
- `kernel/liveupdate/luo_flb.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_flb.c)

**Verificación pendiente:** Probar FD inválido/no soportado, duplicidad de token y de identidad entre sesiones, dependencias, fallo de memoria y salida, cierre/reintento. Inventariar otros proveedores, no adjudicarle disponibilidad por ejemplos de documentación.

## L051-I — Restitución por token, repetición y publicación del descriptor

**Clasificación:** nuevo-contrato-de-restitucion.

RETRIEVE_FD se admite solo en incoming. Reserva FD con O_CLOEXEC, busca token (-ENOENT si no existe); estado negativo anterior se devuelve sin nuevo retrieve; estado positivo toma nueva referencia al mismo file. En primer éxito ejecuta handler retrieve, mantiene referencia LUO y registra identidad; publica FD nuevo únicamente después de responder. Si copiar respuesta falla, libera la referencia de salida y el número, pero el file recuperado y retrieve_status pueden persistir en LUO. No es continuación del número de FD ni de la identidad de proceso anterior; una segunda recuperación exitosa puede compartir file/offset, y no toda clase de fallo implica que el callback se ejecutó.

**Evidencia:**
- `include/uapi/linux/liveupdate.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/liveupdate.h)
- `kernel/liveupdate/luo_session.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_session.c)
- `kernel/liveupdate/luo_file.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_file.c)

**Verificación pendiente:** Probar error de token, fallo del callback y error conservado, límite de FD, copia fallida tras recuperación y nuevo intento, duplicidad, offsets, CLOEXEC y compat.

## L051-J — Finalización, abandono y efecto de copia fallida

**Clasificación:** nuevo-contrato-de-cierre-y-restitucion-parcial.

FINISH solo incoming con reserved=0. `luo_file_finish` primero consulta can_finish de cada handler (si existe); cualquier rechazo produce -EBUSY sin ejecutar segunda fase. Si todos admiten, finaliza en orden inverso, llama finish/FLB, borra identidad, libera referencia y módulo y elimina registros. No exige por sí mismo retrieve de todos los tokens: pese al comentario de esa función que afirma recuperación previa, el código no invoca `luo_retrieve_file` en esa iteración; memfd finish descarta memoria de recursos nunca recuperados. Si se completó el cierre, una copia de respuesta -EFAULT no deshace esa finalización. Release de sesión saliente despreserva; release incoming llama finish y si falla avisa y preserva la lista; no afirmar que close informa éxito material del cierre. Una sesión finish vacía puede retornar 0 sin trabajo; no equivale a garantía de continuidad o limpieza irreversible en toda avería.

**Evidencia:**
- `include/uapi/linux/liveupdate.h`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/liveupdate.h)
- `kernel/liveupdate/luo_session.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_session.c)
- `kernel/liveupdate/luo_file.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_file.c)
- `mm/memfd_luo.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/mm/memfd_luo.c)
- `kernel/liveupdate/luo_flb.c`: [7.3.10](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/kernel/liveupdate/luo_flb.c)

**Verificación pendiente:** Probar FINISH tras recuperar todos/algunos/ninguno, can_finish que rechaza, copia de salida fallida, close sin finish, referencias supervivientes y repetición. Verificar efectos de proveedor y recuperación parcial.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
