# Credenciales, seguridad y claves
> [Volver a la guía de syscalls](README.md) · [Interfaz externa](../README.md) · [Manifiesto de fuentes](fuentes-man-pages.md)

**17-12-2026. Repertorio funcional en castellano asistido por IA.** Guía rápida de lectura para auditoría; las páginas completas se enlazan desde cada entrada con manual asociado. Números y destinos: tablas x86 del árbol Linux v6.18.66. Las declaraciones enlazadas proceden de cabeceras internas de la fuente y sirven solo para reconocer argumentos y tipos del punto de entrada; no son prototipos públicos en C ni instrucciones de ensamblador. Las variantes de una familia conservan cada nombre; las descripciones compartidas distinguen las variantes cuando corresponde.

Las menciones a errno y CAP_* se extraen del texto original de la página asociada (puede abarcar varias variantes, describir libc o citar capacidades por otros motivos); no prueban cada error, requisito o retorno en esta ABI o configuración. No se indican valores de retorno sin verificar. Sin destino explícito o sys_ni_syscall = entrada histórica/no operativa según la tabla, no funcionalidad acreditada. No se presupone autorización de xuped.

## add_key

Añade una clave al servicio de claves o actualiza una existente cuando procede.

- **Entradas de tabla:** [common 248](../original/arch/x86/entry/syscalls/syscall_64.tbl#L260) → `sys_add_key`; [i386 286](../original/arch/x86/entry/syscalls/syscall_32.tbl#L301) → `sys_add_key`.
- **Manual original 6.20:** [man/man2/add_key.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/add_key.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EDQUOT`, `EFAULT`, `EINVAL`, `EKEYEXPIRED`, `EKEYREVOKED`, `ENOKEY`, `ENOMEM`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:798`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L798) — `asmlinkage long sys_add_key(const char __user *_type, const char __user *_description, const void __user *_payload, size_t plen, key_serial_t destringid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/add_key.md)**.

## capget

Consulta conjuntos de capacidades de seguridad de una tarea.

- **Entradas de tabla:** [common 125](../original/arch/x86/entry/syscalls/syscall_64.tbl#L137) → `sys_capget`; [i386 184](../original/arch/x86/entry/syscalls/syscall_32.tbl#L199) → `sys_capget`.
- **Manual original 6.20:** [man/man2/capget.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/capget.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETPCAP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:558`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L558) — `asmlinkage long sys_capget(cap_user_header_t header, cap_user_data_t dataptr);`.
- **[Manual completo en castellano (borrador automático)](manual-es/capget.md)**.

## capset

Modifica conjuntos de capacidades de una tarea conforme a las reglas de capacidades.

- **Entradas de tabla:** [common 126](../original/arch/x86/entry/syscalls/syscall_64.tbl#L138) → `sys_capset`; [i386 185](../original/arch/x86/entry/syscalls/syscall_32.tbl#L200) → `sys_capset`.
- **Manual original 6.20:** [man/man2/capget.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/capget.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `EPERM`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETPCAP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:560`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L560) — `asmlinkage long sys_capset(cap_user_header_t header, const cap_user_data_t data);`.
- **[Manual completo en castellano (borrador automático)](manual-es/capget.md)**.

## getegid

Consulta GID efectivo; incluye la variante histórica de 32 bits.

- **Entradas de tabla:** [common 108](../original/arch/x86/entry/syscalls/syscall_64.tbl#L120) → `sys_getegid`; [i386 50](../original/arch/x86/entry/syscalls/syscall_32.tbl#L65) → `sys_getegid16`.
- **Manual original 6.20:** [man/man2/getgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:733`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L733) — `asmlinkage long sys_getegid(void);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1179`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1179) — `asmlinkage long sys_getegid16(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getgid.md)**.

## getegid32

Consulta GID efectivo; incluye la variante histórica de 32 bits.

- **Entradas de tabla:** [i386 202](../original/arch/x86/entry/syscalls/syscall_32.tbl#L217) → `sys_getegid`.
- **Manual original 6.20:** [man/man2/getgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:733`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L733) — `asmlinkage long sys_getegid(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getgid.md)**.

## geteuid

Consulta UID efectivo; incluye la variante histórica de 32 bits.

- **Entradas de tabla:** [common 107](../original/arch/x86/entry/syscalls/syscall_64.tbl#L119) → `sys_geteuid`; [i386 49](../original/arch/x86/entry/syscalls/syscall_32.tbl#L64) → `sys_geteuid16`.
- **Manual original 6.20:** [man/man2/getuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:731`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L731) — `asmlinkage long sys_geteuid(void);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1177`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1177) — `asmlinkage long sys_geteuid16(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getuid.md)**.

## geteuid32

Consulta UID efectivo; incluye la variante histórica de 32 bits.

- **Entradas de tabla:** [i386 201](../original/arch/x86/entry/syscalls/syscall_32.tbl#L216) → `sys_geteuid`.
- **Manual original 6.20:** [man/man2/getuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:731`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L731) — `asmlinkage long sys_geteuid(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getuid.md)**.

## getgid

Consulta GID real; incluye la variante histórica de 32 bits.

- **Entradas de tabla:** [common 104](../original/arch/x86/entry/syscalls/syscall_64.tbl#L116) → `sys_getgid`; [i386 47](../original/arch/x86/entry/syscalls/syscall_32.tbl#L62) → `sys_getgid16`.
- **Manual original 6.20:** [man/man2/getgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:732`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L732) — `asmlinkage long sys_getgid(void);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1178`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1178) — `asmlinkage long sys_getgid16(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getgid.md)**.

## getgid32

Consulta GID real; incluye la variante histórica de 32 bits.

- **Entradas de tabla:** [i386 200](../original/arch/x86/entry/syscalls/syscall_32.tbl#L215) → `sys_getgid`.
- **Manual original 6.20:** [man/man2/getgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:732`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L732) — `asmlinkage long sys_getgid(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getgid.md)**.

## getgroups

Consulta identificadores de grupos suplementarios; incluye la variante histórica ampliada.

- **Entradas de tabla:** [common 115](../original/arch/x86/entry/syscalls/syscall_64.tbl#L127) → `sys_getgroups`; [i386 80](../original/arch/x86/entry/syscalls/syscall_32.tbl#L95) → `sys_getgroups16`.
- **Manual original 6.20:** [man/man2/getgroups.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getgroups.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:708`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L708) — `asmlinkage long sys_getgroups(int gidsetsize, gid_t __user *grouplist);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1174`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1174) — `asmlinkage long sys_getgroups16(int gidsetsize, old_gid_t __user *grouplist);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getgroups.md)**.

## getgroups32

Consulta identificadores de grupos suplementarios; incluye la variante histórica ampliada.

- **Entradas de tabla:** [i386 205](../original/arch/x86/entry/syscalls/syscall_32.tbl#L220) → `sys_getgroups`.
- **Manual original 6.20:** [man/man2/getgroups.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getgroups.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:708`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L708) — `asmlinkage long sys_getgroups(int gidsetsize, gid_t __user *grouplist);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getgroups.md)**.

## getresgid

Consulta GID real, efectivo y guardado; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 120](../original/arch/x86/entry/syscalls/syscall_64.tbl#L132) → `sys_getresgid`; [i386 171](../original/arch/x86/entry/syscalls/syscall_32.tbl#L186) → `sys_getresgid16`.
- **Manual original 6.20:** [man/man2/getresuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getresuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:700`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L700) — `asmlinkage long sys_getresgid(gid_t __user *rgid, gid_t __user *egid, gid_t __user *sgid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1170`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1170) — `asmlinkage long sys_getresgid16(old_gid_t __user *rgid, old_gid_t __user *egid, old_gid_t __user *sgid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getresuid.md)**.

## getresgid32

Consulta GID real, efectivo y guardado; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 211](../original/arch/x86/entry/syscalls/syscall_32.tbl#L226) → `sys_getresgid`.
- **Manual original 6.20:** [man/man2/getresuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getresuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:700`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L700) — `asmlinkage long sys_getresgid(gid_t __user *rgid, gid_t __user *egid, gid_t __user *sgid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getresuid.md)**.

## getresuid

Consulta UID real, efectivo y guardado; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 118](../original/arch/x86/entry/syscalls/syscall_64.tbl#L130) → `sys_getresuid`; [i386 165](../original/arch/x86/entry/syscalls/syscall_32.tbl#L180) → `sys_getresuid16`.
- **Manual original 6.20:** [man/man2/getresuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getresuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:698`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L698) — `asmlinkage long sys_getresuid(uid_t __user *ruid, uid_t __user *euid, uid_t __user *suid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1167`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1167) — `asmlinkage long sys_getresuid16(old_uid_t __user *ruid, old_uid_t __user *euid, old_uid_t __user *suid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getresuid.md)**.

## getresuid32

Consulta UID real, efectivo y guardado; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 209](../original/arch/x86/entry/syscalls/syscall_32.tbl#L224) → `sys_getresuid`.
- **Manual original 6.20:** [man/man2/getresuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getresuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:698`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L698) — `asmlinkage long sys_getresuid(uid_t __user *ruid, uid_t __user *euid, uid_t __user *suid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getresuid.md)**.

## getuid

Consulta UID real; sufijo 32 identifica la variante histórica de UID ampliado en i386.

- **Entradas de tabla:** [common 102](../original/arch/x86/entry/syscalls/syscall_64.tbl#L114) → `sys_getuid`; [i386 24](../original/arch/x86/entry/syscalls/syscall_32.tbl#L39) → `sys_getuid16`.
- **Manual original 6.20:** [man/man2/getuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:730`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L730) — `asmlinkage long sys_getuid(void);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1176`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1176) — `asmlinkage long sys_getuid16(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getuid.md)**.

## getuid32

Consulta UID real; sufijo 32 identifica la variante histórica de UID ampliado en i386.

- **Entradas de tabla:** [i386 199](../original/arch/x86/entry/syscalls/syscall_32.tbl#L214) → `sys_getuid`.
- **Manual original 6.20:** [man/man2/getuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:730`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L730) — `asmlinkage long sys_getuid(void);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getuid.md)**.

## keyctl

Opera sobre claves y llaveros según el comando seleccionado.

- **Entradas de tabla:** [common 250](../original/arch/x86/entry/syscalls/syscall_64.tbl#L262) → `sys_keyctl`; [i386 288](../original/arch/x86/entry/syscalls/syscall_32.tbl#L303) → `sys_keyctl`.
- **Manual original 6.20:** [man/man2/keyctl.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/keyctl.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EDQUOT`, `EINVAL`, `EKEYEXPIRED`, `EKEYREJECTED`, `EKEYREVOKED`, `ENOKEY`, `ENOMEM`, `ENOTDIR`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:807`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L807) — `asmlinkage long sys_keyctl(int cmd, unsigned long arg2, unsigned long arg3, unsigned long arg4, unsigned long arg5);`.
- **[Manual completo en castellano (borrador automático)](manual-es/keyctl.md)**.

## landlock_add_rule

Añade una regla a un conjunto Landlock según tipo y atributos.

- **Entradas de tabla:** [common 445](../original/arch/x86/entry/syscalls/syscall_64.tbl#L372) → `sys_landlock_add_rule`; [i386 445](../original/arch/x86/entry/syscalls/syscall_32.tbl#L453) → `sys_landlock_add_rule`.
- **Manual original 6.20:** [man/man2/landlock_add_rule.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/landlock_add_rule.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAFNOSUPPORT`, `EBADF`, `EBADFD`, `EFAULT`, `EINVAL`, `ENOMSG`, `EOPNOTSUPP`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:986`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L986) — `asmlinkage long sys_landlock_add_rule(int ruleset_fd, enum landlock_rule_type rule_type, const void __user *rule_attr, __u32 flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/landlock_add_rule.md)**.

## landlock_create_ruleset

Crea un conjunto de reglas Landlock o consulta la versión ABI/capacidades según indicadores.

- **Entradas de tabla:** [common 444](../original/arch/x86/entry/syscalls/syscall_64.tbl#L371) → `sys_landlock_create_ruleset`; [i386 444](../original/arch/x86/entry/syscalls/syscall_32.tbl#L452) → `sys_landlock_create_ruleset`.
- **Manual original 6.20:** [man/man2/landlock_create_ruleset.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/landlock_create_ruleset.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMSG`, `EOPNOTSUPP`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:984`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L984) — `asmlinkage long sys_landlock_create_ruleset(const struct landlock_ruleset_attr __user *attr, size_t size, __u32 flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/landlock_create_ruleset.md)**.

## landlock_restrict_self

Restringe al hilo invocante mediante el conjunto Landlock.

- **Entradas de tabla:** [common 446](../original/arch/x86/entry/syscalls/syscall_64.tbl#L373) → `sys_landlock_restrict_self`; [i386 446](../original/arch/x86/entry/syscalls/syscall_32.tbl#L454) → `sys_landlock_restrict_self`.
- **Manual original 6.20:** [man/man2/landlock_restrict_self.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/landlock_restrict_self.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EBADF`, `EBADFD`, `EINVAL`, `EOPNOTSUPP`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:988`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L988) — `asmlinkage long sys_landlock_restrict_self(int ruleset_fd, __u32 flags);`.
- **[Manual completo en castellano (borrador automático)](manual-es/landlock_restrict_self.md)**.

## lsm_get_self_attr

Consulta atributos de seguridad del proceso invocante de los LSM aplicables.

- **Entradas de tabla:** [common 459](../original/arch/x86/entry/syscalls/syscall_64.tbl#L386) → `sys_lsm_get_self_attr`; [i386 459](../original/arch/x86/entry/syscalls/syscall_32.tbl#L467) → `sys_lsm_get_self_attr`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:997`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L997) — `asmlinkage long sys_lsm_get_self_attr(unsigned int attr, struct lsm_ctx __user *ctx, u32 __user *size, u32 flags);`.
- **Evidencia de la operación nueva/específica:** [`security/lsm_syscalls.c:84`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/lsm_syscalls.c#L84).

## lsm_list_modules

Enumera identificadores de módulos de seguridad Linux activos.

- **Entradas de tabla:** [common 461](../original/arch/x86/entry/syscalls/syscall_64.tbl#L388) → `sys_lsm_list_modules`; [i386 461](../original/arch/x86/entry/syscalls/syscall_32.tbl#L469) → `sys_lsm_list_modules`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1001`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1001) — `asmlinkage long sys_lsm_list_modules(u64 __user *ids, u32 __user *size, u32 flags);`.
- **Evidencia de la operación nueva/específica:** [`security/lsm_syscalls.c:103`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/lsm_syscalls.c#L103).

## lsm_set_self_attr

Establece atributos de seguridad del proceso invocante; sujeto al LSM.

- **Entradas de tabla:** [common 460](../original/arch/x86/entry/syscalls/syscall_64.tbl#L387) → `sys_lsm_set_self_attr`; [i386 460](../original/arch/x86/entry/syscalls/syscall_32.tbl#L468) → `sys_lsm_set_self_attr`.
- **Manual:** no se halló página propia o remisión aplicable en man-pages 6.20. Consultar fuente fijada; pendiente descripción íntegra.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:999`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L999) — `asmlinkage long sys_lsm_set_self_attr(unsigned int attr, struct lsm_ctx __user *ctx, u32 size, u32 flags);`.
- **Evidencia de la operación nueva/específica:** [`security/lsm_syscalls.c:55`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/security/lsm_syscalls.c#L55).

## request_key

Solicita una clave y puede iniciar su construcción si no está disponible.

- **Entradas de tabla:** [common 249](../original/arch/x86/entry/syscalls/syscall_64.tbl#L261) → `sys_request_key`; [i386 287](../original/arch/x86/entry/syscalls/syscall_32.tbl#L302) → `sys_request_key`.
- **Manual original 6.20:** [man/man2/request_key.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/request_key.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EDQUOT`, `EFAULT`, `EINTR`, `EINVAL`, `EKEYEXPIRED`, `EKEYREJECTED`, `EKEYREVOKED`, `ENOKEY`, `ENOMEM`, `EPERM`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:803`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L803) — `asmlinkage long sys_request_key(const char __user *_type, const char __user *_description, const char __user *_callout_info, key_serial_t destringid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/request_key.md)**.

## seccomp

Aplica o consulta mecanismos de filtrado de llamadas según operación.

- **Entradas de tabla:** [common 317](../original/arch/x86/entry/syscalls/syscall_64.tbl#L329) → `sys_seccomp`; [i386 354](../original/arch/x86/entry/syscalls/syscall_32.tbl#L369) → `sys_seccomp`.
- **Manual original 6.20:** [man/man2/seccomp.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/seccomp.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EACCES`, `EBUSY`, `EFAULT`, `EINVAL`, `ENOMEM`, `EOPNOTSUPP`, `ESRCH`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SYS_ADMIN`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:935`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L935) — `asmlinkage long sys_seccomp(unsigned int op, unsigned int flags, void __user *uargs);`.
- **[Manual completo en castellano (borrador automático)](manual-es/seccomp.md)**.

## setfsgid

Intenta cambiar el GID usado en comprobaciones de acceso al sistema de archivos y devuelve el anterior.

- **Entradas de tabla:** [common 123](../original/arch/x86/entry/syscalls/syscall_64.tbl#L135) → `sys_setfsgid`; [i386 139](../original/arch/x86/entry/syscalls/syscall_32.tbl#L154) → `sys_setfsgid16`.
- **Manual original 6.20:** [man/man2/setfsgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setfsgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:702`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L702) — `asmlinkage long sys_setfsgid(gid_t gid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1173`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1173) — `asmlinkage long sys_setfsgid16(old_gid_t gid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setfsgid.md)**.

## setfsgid32

Intenta cambiar el GID usado en comprobaciones de acceso al sistema de archivos y devuelve el anterior.

- **Entradas de tabla:** [i386 216](../original/arch/x86/entry/syscalls/syscall_32.tbl#L231) → `sys_setfsgid`.
- **Manual original 6.20:** [man/man2/setfsgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setfsgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:702`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L702) — `asmlinkage long sys_setfsgid(gid_t gid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setfsgid.md)**.

## setfsuid

Intenta cambiar el UID usado en comprobaciones de acceso al sistema de archivos y devuelve el anterior.

- **Entradas de tabla:** [common 122](../original/arch/x86/entry/syscalls/syscall_64.tbl#L134) → `sys_setfsuid`; [i386 138](../original/arch/x86/entry/syscalls/syscall_32.tbl#L153) → `sys_setfsuid16`.
- **Manual original 6.20:** [man/man2/setfsuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setfsuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:701`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L701) — `asmlinkage long sys_setfsuid(uid_t uid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1172`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1172) — `asmlinkage long sys_setfsuid16(old_uid_t uid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setfsuid.md)**.

## setfsuid32

Intenta cambiar el UID usado en comprobaciones de acceso al sistema de archivos y devuelve el anterior.

- **Entradas de tabla:** [i386 215](../original/arch/x86/entry/syscalls/syscall_32.tbl#L230) → `sys_setfsuid`.
- **Manual original 6.20:** [man/man2/setfsuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setfsuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:701`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L701) — `asmlinkage long sys_setfsuid(uid_t uid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setfsuid.md)**.

## setgid

Establece identidad de grupo según credenciales y permisos; incluye la variante histórica ampliada.

- **Entradas de tabla:** [common 106](../original/arch/x86/entry/syscalls/syscall_64.tbl#L118) → `sys_setgid`; [i386 46](../original/arch/x86/entry/syscalls/syscall_32.tbl#L61) → `sys_setgid16`.
- **Manual original 6.20:** [man/man2/setgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:694`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L694) — `asmlinkage long sys_setgid(gid_t gid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1163`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1163) — `asmlinkage long sys_setgid16(old_gid_t gid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setgid.md)**.

## setgid32

Establece identidad de grupo según credenciales y permisos; incluye la variante histórica ampliada.

- **Entradas de tabla:** [i386 214](../original/arch/x86/entry/syscalls/syscall_32.tbl#L229) → `sys_setgid`.
- **Manual original 6.20:** [man/man2/setgid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setgid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:694`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L694) — `asmlinkage long sys_setgid(gid_t gid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setgid.md)**.

## setgroups

Configura los grupos suplementarios, sujeto a autorización; incluye la variante histórica ampliada.

- **Entradas de tabla:** [common 116](../original/arch/x86/entry/syscalls/syscall_64.tbl#L128) → `sys_setgroups`; [i386 81](../original/arch/x86/entry/syscalls/syscall_32.tbl#L96) → `sys_setgroups16`.
- **Manual original 6.20:** [man/man2/getgroups.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getgroups.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:709`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L709) — `asmlinkage long sys_setgroups(int gidsetsize, gid_t __user *grouplist);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1175`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1175) — `asmlinkage long sys_setgroups16(int gidsetsize, old_gid_t __user *grouplist);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getgroups.md)**.

## setgroups32

Configura los grupos suplementarios, sujeto a autorización; incluye la variante histórica ampliada.

- **Entradas de tabla:** [i386 206](../original/arch/x86/entry/syscalls/syscall_32.tbl#L221) → `sys_setgroups`.
- **Manual original 6.20:** [man/man2/getgroups.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/getgroups.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EFAULT`, `EINVAL`, `ENOMEM`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:709`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L709) — `asmlinkage long sys_setgroups(int gidsetsize, gid_t __user *grouplist);`.
- **[Manual completo en castellano (borrador automático)](manual-es/getgroups.md)**.

## setregid

Modifica GID real y/o efectivo; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 114](../original/arch/x86/entry/syscalls/syscall_64.tbl#L126) → `sys_setregid`; [i386 71](../original/arch/x86/entry/syscalls/syscall_32.tbl#L86) → `sys_setregid16`.
- **Manual original 6.20:** [man/man2/setreuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setreuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`, `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:693`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L693) — `asmlinkage long sys_setregid(gid_t rgid, gid_t egid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1162`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1162) — `asmlinkage long sys_setregid16(old_gid_t rgid, old_gid_t egid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setreuid.md)**.

## setregid32

Modifica GID real y/o efectivo; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 204](../original/arch/x86/entry/syscalls/syscall_32.tbl#L219) → `sys_setregid`.
- **Manual original 6.20:** [man/man2/setreuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setreuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`, `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:693`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L693) — `asmlinkage long sys_setregid(gid_t rgid, gid_t egid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setreuid.md)**.

## setresgid

Modifica GID real, efectivo y guardado; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 119](../original/arch/x86/entry/syscalls/syscall_64.tbl#L131) → `sys_setresgid`; [i386 170](../original/arch/x86/entry/syscalls/syscall_32.tbl#L185) → `sys_setresgid16`.
- **Manual original 6.20:** [man/man2/setresuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setresuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`, `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:699`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L699) — `asmlinkage long sys_setresgid(gid_t rgid, gid_t egid, gid_t sgid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1169`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1169) — `asmlinkage long sys_setresgid16(old_gid_t rgid, old_gid_t egid, old_gid_t sgid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setresuid.md)**.

## setresgid32

Modifica GID real, efectivo y guardado; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 210](../original/arch/x86/entry/syscalls/syscall_32.tbl#L225) → `sys_setresgid`.
- **Manual original 6.20:** [man/man2/setresuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setresuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`, `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:699`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L699) — `asmlinkage long sys_setresgid(gid_t rgid, gid_t egid, gid_t sgid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setresuid.md)**.

## setresuid

Modifica UID real, efectivo y guardado; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 117](../original/arch/x86/entry/syscalls/syscall_64.tbl#L129) → `sys_setresuid`; [i386 164](../original/arch/x86/entry/syscalls/syscall_32.tbl#L179) → `sys_setresuid16`.
- **Manual original 6.20:** [man/man2/setresuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setresuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`, `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:697`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L697) — `asmlinkage long sys_setresuid(uid_t ruid, uid_t euid, uid_t suid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1166`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1166) — `asmlinkage long sys_setresuid16(old_uid_t ruid, old_uid_t euid, old_uid_t suid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setresuid.md)**.

## setresuid32

Modifica UID real, efectivo y guardado; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 208](../original/arch/x86/entry/syscalls/syscall_32.tbl#L223) → `sys_setresuid`.
- **Manual original 6.20:** [man/man2/setresuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setresuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`, `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:697`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L697) — `asmlinkage long sys_setresuid(uid_t ruid, uid_t euid, uid_t suid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setresuid.md)**.

## setreuid

Modifica UID real y/o efectivo; incluye variante histórica ampliada.

- **Entradas de tabla:** [common 113](../original/arch/x86/entry/syscalls/syscall_64.tbl#L125) → `sys_setreuid`; [i386 70](../original/arch/x86/entry/syscalls/syscall_32.tbl#L85) → `sys_setreuid16`.
- **Manual original 6.20:** [man/man2/setreuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setreuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`, `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:695`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L695) — `asmlinkage long sys_setreuid(uid_t ruid, uid_t euid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1164`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1164) — `asmlinkage long sys_setreuid16(old_uid_t ruid, old_uid_t euid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setreuid.md)**.

## setreuid32

Modifica UID real y/o efectivo; incluye variante histórica ampliada.

- **Entradas de tabla:** [i386 203](../original/arch/x86/entry/syscalls/syscall_32.tbl#L218) → `sys_setreuid`.
- **Manual original 6.20:** [man/man2/setreuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setreuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETGID`, `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:695`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L695) — `asmlinkage long sys_setreuid(uid_t ruid, uid_t euid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setreuid.md)**.

## setuid

Establece identidad de usuario según credenciales y permisos; incluye la variante histórica ampliada.

- **Entradas de tabla:** [common 105](../original/arch/x86/entry/syscalls/syscall_64.tbl#L117) → `sys_setuid`; [i386 23](../original/arch/x86/entry/syscalls/syscall_32.tbl#L38) → `sys_setuid16`.
- **Manual original 6.20:** [man/man2/setuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:696`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L696) — `asmlinkage long sys_setuid(uid_t uid);`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:1165`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L1165) — `asmlinkage long sys_setuid16(old_uid_t uid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setuid.md)**.

## setuid32

Establece identidad de usuario según credenciales y permisos; incluye la variante histórica ampliada.

- **Entradas de tabla:** [i386 213](../original/arch/x86/entry/syscalls/syscall_32.tbl#L228) → `sys_setuid`.
- **Manual original 6.20:** [man/man2/setuid.2](https://git.kernel.org/pub/scm/docs/man-pages/man-pages.git/tree/man/man2/setuid.2?h=man-pages-6.20) — directa/remisión incluida.
- **Códigos citados en ERRORS (familia):** `EAGAIN`, `EINVAL`, `EPERM`.
- **Capacidades mencionadas en la página (no requisitos exhaustivos):** `CAP_SETUID`.
- **Declaración fuente (no API C de usuario):** [`include/linux/syscalls.h:696`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/include/linux/syscalls.h#L696) — `asmlinkage long sys_setuid(uid_t uid);`.
- **[Manual completo en castellano (borrador automático)](manual-es/setuid.md)**.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
