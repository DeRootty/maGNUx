# guest_memfd: identidad, vistas de la VM y acceso del host

**Lote 056 — Linux 6.18.66 → 7.3.10.** Contraste estático con extremos fijos. [Manifiesto](lote-056.json) · [Índice](README.md) · [Cruce man-pages](man-pages-lote-056.md).

La identidad de filesystem, la creación de objeto y la autoridad de una vista no son equivalentes. Los aspectos KVM se acotan al proveedor de GUEST_MEMFD_MAGIC y a contratos alcanzables desde sus descriptores; no constituyen una revisión general de KVM.

## L056-F — Identidad del descriptor guest_memfd y proveedor statfs

**Clasificación:** modificación de implementación con observabilidad estática.

En base, la creación usa anon_inode_create_getfile; en destino usa anon_inode_make_secure_inode sobre el montaje interno guest_memfd y alloc_file_pseudo. El superblock nuevo define GUEST_MEMFD_MAGIC y simple_statfs devuelve s_magic como f_type. El tipo específico es una diferencia observable previsiblemente por fstatfs sobre el descriptor, condicionada por las comprobaciones VFS/LSM. No implica un nuevo montaje por el usuario. El montaje interno se marca MNT_NOEXEC; la inicialización de gmem pasa a poder fallar por memoria o montaje.

**Evidencia fijada:** [6.18.66 virt/kvm/guest_memfd.c:497–550](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/guest_memfd.c#L497-L550) · [7.3.10 virt/kvm/guest_memfd.c:523–590](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L523-L590) · [7.3.10 virt/kvm/guest_memfd.c:945–1009](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L945-L1009) · [7.3.10 fs/libfs.c:43–53](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/fs/libfs.c#L43-L53) · [7.3.10 include/uapi/linux/magic.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/magic.h).

**Pendiente L056-F:** Medir fstatfs del fd en ambos cortes con KVM habilitado y comprobar permisos, errores de inicialización y representación del descriptor; no confundir identidad con autorización.

## L056-G — Creación por ioctl y capacidades de memoria del invitado

**Clasificación:** continuidad focal de contrato UAPI.

El despacho KVM_CREATE_GUEST_MEMFD copia la estructura desde user space y devuelve EFAULT si falla, bajo CONFIG_KVM_GUEST_MEMFD. En ambos cortes se rechazan flags no admitidos y tamaños no positivos o no alineados a página; el éxito instala un fd. El encabezado mantiene este comando y los bits MMAP e INIT_SHARED; no se atribuye al cambio de filesystem una nueva syscall o ioctl. El campo reserved existe; estos tramos no justifican afirmar que se valida su contenido.

**Evidencia fijada:** [6.18.66 virt/kvm/kvm_main.c:5424–5435](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/kvm_main.c#L5424-L5435) · [7.3.10 virt/kvm/kvm_main.c:5443–5454](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/kvm_main.c#L5443-L5454) · [6.18.66 virt/kvm/guest_memfd.c:552–564](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/guest_memfd.c#L552-L564) · [7.3.10 virt/kvm/guest_memfd.c:592–604](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L592-L604) · [6.18.66 include/uapi/linux/kvm.h:1610–1620](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/kvm.h#L1610-L1620) · [7.3.10 include/uapi/linux/kvm.h:1658–1668](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/kvm.h#L1658-L1668) · [6.18.66 Documentation/virt/kvm/api.rst:6399–6422](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/virt/kvm/api.rst#L6399-L6422) · [7.3.10 Documentation/virt/kvm/api.rst:6432–6455](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/virt/kvm/api.rst#L6432-L6455).

**Pendiente L056-G:** Verificar gates de arquitectura/capacidades, campo reservado, compatibilidad ioctl y errores de recursos bajo compilación real.

## L056-H — Mapeo del host y acceso compartido/privado

**Clasificación:** continuidad focal con discrepancia documental heredada.

En ambos cortes mmap necesita GUEST_MEMFD_FLAG_MMAP y VM_SHARED|VM_MAYSHARE; sin el bit devuelve ENODEV, sin esas condiciones EINVAL. El fault fuera de tamaño o sobre memoria privada causa SIGBUS y los folios se preparan antes de devolver página. En destino la consulta de flags se extrae a GMEM_I y kvm_gmem_is_shared_mem; actualmente depende de INIT_SHARED, no demuestra aún conversión dinámica por índice. El párrafo general del manual afirma que no se puede mapear, pero la tabla del mismo apartado y los callbacks ya permiten el mapeo condicionado en ambos extremos. .read/.write no se añaden.

**Evidencia fijada:** [6.18.66 virt/kvm/guest_memfd.c:347–421](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/guest_memfd.c#L347-L421) · [7.3.10 virt/kvm/guest_memfd.c:64–72](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L64-L72) · [7.3.10 virt/kvm/guest_memfd.c:353–398](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L353-L398) · [7.3.10 virt/kvm/guest_memfd.c:428–456](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L428-L456) · [6.18.66 Documentation/virt/kvm/api.rst:6408–6456](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/virt/kvm/api.rst#L6408-L6456) · [7.3.10 Documentation/virt/kvm/api.rst:6441–6489](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/virt/kvm/api.rst#L6441-L6489).

**Pendiente L056-H:** Resolver contradicción textual upstream mediante pruebas mmap con combinaciones permitidas/prohibidas, faltas fuera de rango y configuración/arquitectura; no prometer acceso a memoria privada.

## L056-I — Política NUMA de la memoria compartida del invitado

**Clasificación:** ampliación funcional condicionada.

En base vm_ops solo registra fault. En destino, con CONFIG_NUMA, se registran get_policy y set_policy; almacenan/recuperan política compartida del inode según índice. No existir política explícita devuelve NULL para que el llamador distinga política por defecto. La asignación de folio consulta esta política en la ruta lenta; el inode la inicializa y destruye. Se aprecia ampliación del efecto posible de mbind sobre el mapeo permitido, sin afirmar plena equivalencia en todas las topologías.

**Evidencia fijada:** [6.18.66 virt/kvm/guest_memfd.c:397–399](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/guest_memfd.c#L397-L399) · [7.3.10 virt/kvm/guest_memfd.c:83–112](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L83-L112) · [7.3.10 virt/kvm/guest_memfd.c:399–434](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L399-L434) · [7.3.10 virt/kvm/guest_memfd.c:920–938](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L920-L938).

**Pendiente L056-I:** Cotejar callers mm/mempolicy y pruebas mbind/get_mempolicy, CONFIG_NUMA deshabilitado, topología y fallos; no inferir colocación física garantizada.

## L056-J — Vinculación de descriptor a slots de una VM

**Clasificación:** continuidad focal con refactor de soporte.

La preparación de región comprueba que fd existe (EBADF), que f_op identifica guest_memfd, que la VM coincide y que el offset está alineado y dentro del tamaño; inválidos devuelven EINVAL. La consolidación bajo invalidate_lock impide solapamientos por vista (EEXIST). La estructura de bindings por archivo persiste; MMAP condiciona KVM_MEMSLOT_GMEM_ONLY. La documentación de KVM_SET_USER_MEMORY_REGION2 conserva la relación de fd y desplazamiento. El cambio de tipos internos u64 a uoff_t no acredita una mutación del layout UAPI.

**Evidencia fijada:** [6.18.66 virt/kvm/guest_memfd.c:566–648](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/guest_memfd.c#L566-L648) · [7.3.10 virt/kvm/guest_memfd.c:606–688](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L606-L688) · [6.18.66 Documentation/virt/kvm/api.rst:6432–6438](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/virt/kvm/api.rst#L6432-L6438) · [7.3.10 Documentation/virt/kvm/api.rst:6465–6471](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/virt/kvm/api.rst#L6465-L6471) · [6.18.66 include/uapi/linux/kvm.h](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/uapi/linux/kvm.h) · [7.3.10 include/uapi/linux/kvm.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/include/uapi/linux/kvm.h).

**Pendiente L056-J:** Probar slots disjuntos, solapados, fd de otra VM y errores de rango, con arquitectura/configuración; revisar interacción con memslots y protección de referencias.

## L056-K — Reserva y descarte de páginas sin redimensionar

**Clasificación:** continuidad focal con refactor de invalidación.

fallocate mantiene FALLOC_FL_KEEP_SIZE como requisito y únicamente admite adicionalmente PUNCH_HOLE; combinación distinta EOPNOTSUPP y tamaño/desplazamiento no alineados EINVAL. La reserva excediendo i_size devuelve EINVAL; puede interrumpirse con EINTR. El descarte invalida bindings y trunca páginas del rango bajo lock, sin cambiar el tamaño. En destino se renombra/refactoriza la invalidación; la equivalencia completa de efectos concurrentes no se deriva de la coincidencia del despacho.

**Evidencia fijada:** [6.18.66 virt/kvm/guest_memfd.c:198–280](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/guest_memfd.c#L198-L280) · [7.3.10 virt/kvm/guest_memfd.c:200–288](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L200-L288) · [6.18.66 Documentation/virt/kvm/api.rst:6408–6414](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/virt/kvm/api.rst#L6408-L6414) · [7.3.10 Documentation/virt/kvm/api.rst:6441–6447](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/virt/kvm/api.rst#L6441-L6447).

**Pendiente L056-K:** Pruebas fallocate por modo, rango y señales, observación en invitado/host, invalidación de mapeos y concurrencia; revisar integración MMU por arquitectura.

## L056-L — Vida del inode frente a la vista de la VM

**Clasificación:** refactor estructural con continuidad contractual focal.

La documentación ya distinguía inode como memoria y archivo como vista ligada a struct kvm. Base conserva flags en i_private y la lista en i_mapping; destino separa gmem_inode (flags, policy, lista) y gmem_file (VM y bindings). En ambos, release de última referencia al archivo desvincula slots, invalida traducciones y elimina la vista; no debe liberar por ello el backing que vive con el inode. El comentario sobre múltiples vistas no demuestra una nueva operación UAPI para compartirlo; creación sigue asignando inode/file. No es el cierre de un descriptor individual necesariamente el último fput.

**Evidencia fijada:** [6.18.66 virt/kvm/guest_memfd.c:282–329](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/guest_memfd.c#L282-L329) · [6.18.66 virt/kvm/guest_memfd.c:497–543](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/virt/kvm/guest_memfd.c#L497-L543) · [7.3.10 virt/kvm/guest_memfd.c:16–45](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L16-L45) · [7.3.10 virt/kvm/guest_memfd.c:290–337](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L290-L337) · [7.3.10 virt/kvm/guest_memfd.c:547–579](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.c#L547-L579) · [6.18.66 Documentation/virt/kvm/api.rst:6424–6438](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/virt/kvm/api.rst#L6424-L6438) · [7.3.10 Documentation/virt/kvm/api.rst:6457–6471](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/Documentation/virt/kvm/api.rst#L6457-L6471) · [7.3.10 virt/kvm/guest_memfd.h](https://github.com/gregkh/linux/blob/ea5adf2e9e933a41805de530979d773340ee0cc0/virt/kvm/guest_memfd.h).

**Pendiente L056-L:** Verificar referencias duplicadas, cierre final, vida del inode, carreras y capacidades de múltiples vistas/migración; no atribuir un contrato público nuevo a un encabezado interno.

**Límite:** no se han probado ABI, permisos, concurrencia, hardware o ejecución; no se ha cotejado íntegramente el código auxiliar. Las fuentes permanecen bajo sus licencias originales.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../README.md)

<!-- magnux:navigation:end -->
