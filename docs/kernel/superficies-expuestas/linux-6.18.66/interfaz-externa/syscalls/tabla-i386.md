<!-- SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note -->

# Tabla completa i386 — 459 filas

> [Catálogo alfabético](README.md) · [Tabla original](../original/arch/x86/entry/syscalls/syscall_32.tbl)

> [Interfaz externa](../README.md) · [Registro editorial](../../registro.md)

**Fuente:** Linux vanilla v6.18.66, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776`. Catálogo documental asistido por IA fechado 17-12-2026; no es una certificación de disponibilidad, una traducción íntegra del manual ni una modificación del kernel. Se preserva la expresión de licencia de ambas tablas: GPL-2.0 WITH Linux-syscall-note. [COPYING](../original/COPYING) · [GPL-2.0](../original/LICENSES/preferred/GPL-2.0) · [Linux-syscall-note](../original/LICENSES/exceptions/Linux-syscall-note).

Campos de destino: se reproducen sin interpretar el punto de entrada, su posible variante de compatibilidad y `noreturn`. «Destino declarado» no implica que la llamada esté habilitada, que resulte permitida bajo las credenciales presentes ni que se pueda invocar el símbolo directamente. Se conservan incluso las filas históricas y las que carecen de destino. El identificador SC-32-N identifica la fila de la tabla fuente, no un número universal de syscall. Los huecos sin fila no se inventan; los comentarios originales sobre rangos reservados siguen en la tabla de origen.

| ID estable | Nº de tabla y línea original | ABI | Nombre | Campos de destino originales | Evidencia en tabla |
|---|---:|---|---|---|---|
| SC-32-0 | [0](../original/arch/x86/entry/syscalls/syscall_32.tbl#L15) | `i386` | `restart_syscall` | `sys_restart_syscall` | Destino declarado |
| SC-32-1 | [1](../original/arch/x86/entry/syscalls/syscall_32.tbl#L16) | `i386` | `exit` | `sys_exit` `-` `noreturn` | Destino declarado |
| SC-32-2 | [2](../original/arch/x86/entry/syscalls/syscall_32.tbl#L17) | `i386` | `fork` | `sys_fork` | Destino declarado |
| SC-32-3 | [3](../original/arch/x86/entry/syscalls/syscall_32.tbl#L18) | `i386` | `read` | `sys_read` | Destino declarado |
| SC-32-4 | [4](../original/arch/x86/entry/syscalls/syscall_32.tbl#L19) | `i386` | `write` | `sys_write` | Destino declarado |
| SC-32-5 | [5](../original/arch/x86/entry/syscalls/syscall_32.tbl#L20) | `i386` | `open` | `sys_open` `compat_sys_open` | Destino declarado |
| SC-32-6 | [6](../original/arch/x86/entry/syscalls/syscall_32.tbl#L21) | `i386` | `close` | `sys_close` | Destino declarado |
| SC-32-7 | [7](../original/arch/x86/entry/syscalls/syscall_32.tbl#L22) | `i386` | `waitpid` | `sys_waitpid` | Destino declarado |
| SC-32-8 | [8](../original/arch/x86/entry/syscalls/syscall_32.tbl#L23) | `i386` | `creat` | `sys_creat` | Destino declarado |
| SC-32-9 | [9](../original/arch/x86/entry/syscalls/syscall_32.tbl#L24) | `i386` | `link` | `sys_link` | Destino declarado |
| SC-32-10 | [10](../original/arch/x86/entry/syscalls/syscall_32.tbl#L25) | `i386` | `unlink` | `sys_unlink` | Destino declarado |
| SC-32-11 | [11](../original/arch/x86/entry/syscalls/syscall_32.tbl#L26) | `i386` | `execve` | `sys_execve` `compat_sys_execve` | Destino declarado |
| SC-32-12 | [12](../original/arch/x86/entry/syscalls/syscall_32.tbl#L27) | `i386` | `chdir` | `sys_chdir` | Destino declarado |
| SC-32-13 | [13](../original/arch/x86/entry/syscalls/syscall_32.tbl#L28) | `i386` | `time` | `sys_time32` | Destino declarado |
| SC-32-14 | [14](../original/arch/x86/entry/syscalls/syscall_32.tbl#L29) | `i386` | `mknod` | `sys_mknod` | Destino declarado |
| SC-32-15 | [15](../original/arch/x86/entry/syscalls/syscall_32.tbl#L30) | `i386` | `chmod` | `sys_chmod` | Destino declarado |
| SC-32-16 | [16](../original/arch/x86/entry/syscalls/syscall_32.tbl#L31) | `i386` | `lchown` | `sys_lchown16` | Destino declarado |
| SC-32-17 | [17](../original/arch/x86/entry/syscalls/syscall_32.tbl#L32) | `i386` | `break` | — | Sin destino explícito |
| SC-32-18 | [18](../original/arch/x86/entry/syscalls/syscall_32.tbl#L33) | `i386` | `oldstat` | `sys_stat` | Destino declarado |
| SC-32-19 | [19](../original/arch/x86/entry/syscalls/syscall_32.tbl#L34) | `i386` | `lseek` | `sys_lseek` `compat_sys_lseek` | Destino declarado |
| SC-32-20 | [20](../original/arch/x86/entry/syscalls/syscall_32.tbl#L35) | `i386` | `getpid` | `sys_getpid` | Destino declarado |
| SC-32-21 | [21](../original/arch/x86/entry/syscalls/syscall_32.tbl#L36) | `i386` | `mount` | `sys_mount` | Destino declarado |
| SC-32-22 | [22](../original/arch/x86/entry/syscalls/syscall_32.tbl#L37) | `i386` | `umount` | `sys_oldumount` | Destino declarado |
| SC-32-23 | [23](../original/arch/x86/entry/syscalls/syscall_32.tbl#L38) | `i386` | `setuid` | `sys_setuid16` | Destino declarado |
| SC-32-24 | [24](../original/arch/x86/entry/syscalls/syscall_32.tbl#L39) | `i386` | `getuid` | `sys_getuid16` | Destino declarado |
| SC-32-25 | [25](../original/arch/x86/entry/syscalls/syscall_32.tbl#L40) | `i386` | `stime` | `sys_stime32` | Destino declarado |
| SC-32-26 | [26](../original/arch/x86/entry/syscalls/syscall_32.tbl#L41) | `i386` | `ptrace` | `sys_ptrace` `compat_sys_ptrace` | Destino declarado |
| SC-32-27 | [27](../original/arch/x86/entry/syscalls/syscall_32.tbl#L42) | `i386` | `alarm` | `sys_alarm` | Destino declarado |
| SC-32-28 | [28](../original/arch/x86/entry/syscalls/syscall_32.tbl#L43) | `i386` | `oldfstat` | `sys_fstat` | Destino declarado |
| SC-32-29 | [29](../original/arch/x86/entry/syscalls/syscall_32.tbl#L44) | `i386` | `pause` | `sys_pause` | Destino declarado |
| SC-32-30 | [30](../original/arch/x86/entry/syscalls/syscall_32.tbl#L45) | `i386` | `utime` | `sys_utime32` | Destino declarado |
| SC-32-31 | [31](../original/arch/x86/entry/syscalls/syscall_32.tbl#L46) | `i386` | `stty` | — | Sin destino explícito |
| SC-32-32 | [32](../original/arch/x86/entry/syscalls/syscall_32.tbl#L47) | `i386` | `gtty` | — | Sin destino explícito |
| SC-32-33 | [33](../original/arch/x86/entry/syscalls/syscall_32.tbl#L48) | `i386` | `access` | `sys_access` | Destino declarado |
| SC-32-34 | [34](../original/arch/x86/entry/syscalls/syscall_32.tbl#L49) | `i386` | `nice` | `sys_nice` | Destino declarado |
| SC-32-35 | [35](../original/arch/x86/entry/syscalls/syscall_32.tbl#L50) | `i386` | `ftime` | — | Sin destino explícito |
| SC-32-36 | [36](../original/arch/x86/entry/syscalls/syscall_32.tbl#L51) | `i386` | `sync` | `sys_sync` | Destino declarado |
| SC-32-37 | [37](../original/arch/x86/entry/syscalls/syscall_32.tbl#L52) | `i386` | `kill` | `sys_kill` | Destino declarado |
| SC-32-38 | [38](../original/arch/x86/entry/syscalls/syscall_32.tbl#L53) | `i386` | `rename` | `sys_rename` | Destino declarado |
| SC-32-39 | [39](../original/arch/x86/entry/syscalls/syscall_32.tbl#L54) | `i386` | `mkdir` | `sys_mkdir` | Destino declarado |
| SC-32-40 | [40](../original/arch/x86/entry/syscalls/syscall_32.tbl#L55) | `i386` | `rmdir` | `sys_rmdir` | Destino declarado |
| SC-32-41 | [41](../original/arch/x86/entry/syscalls/syscall_32.tbl#L56) | `i386` | `dup` | `sys_dup` | Destino declarado |
| SC-32-42 | [42](../original/arch/x86/entry/syscalls/syscall_32.tbl#L57) | `i386` | `pipe` | `sys_pipe` | Destino declarado |
| SC-32-43 | [43](../original/arch/x86/entry/syscalls/syscall_32.tbl#L58) | `i386` | `times` | `sys_times` `compat_sys_times` | Destino declarado |
| SC-32-44 | [44](../original/arch/x86/entry/syscalls/syscall_32.tbl#L59) | `i386` | `prof` | — | Sin destino explícito |
| SC-32-45 | [45](../original/arch/x86/entry/syscalls/syscall_32.tbl#L60) | `i386` | `brk` | `sys_brk` | Destino declarado |
| SC-32-46 | [46](../original/arch/x86/entry/syscalls/syscall_32.tbl#L61) | `i386` | `setgid` | `sys_setgid16` | Destino declarado |
| SC-32-47 | [47](../original/arch/x86/entry/syscalls/syscall_32.tbl#L62) | `i386` | `getgid` | `sys_getgid16` | Destino declarado |
| SC-32-48 | [48](../original/arch/x86/entry/syscalls/syscall_32.tbl#L63) | `i386` | `signal` | `sys_signal` | Destino declarado |
| SC-32-49 | [49](../original/arch/x86/entry/syscalls/syscall_32.tbl#L64) | `i386` | `geteuid` | `sys_geteuid16` | Destino declarado |
| SC-32-50 | [50](../original/arch/x86/entry/syscalls/syscall_32.tbl#L65) | `i386` | `getegid` | `sys_getegid16` | Destino declarado |
| SC-32-51 | [51](../original/arch/x86/entry/syscalls/syscall_32.tbl#L66) | `i386` | `acct` | `sys_acct` | Destino declarado |
| SC-32-52 | [52](../original/arch/x86/entry/syscalls/syscall_32.tbl#L67) | `i386` | `umount2` | `sys_umount` | Destino declarado |
| SC-32-53 | [53](../original/arch/x86/entry/syscalls/syscall_32.tbl#L68) | `i386` | `lock` | — | Sin destino explícito |
| SC-32-54 | [54](../original/arch/x86/entry/syscalls/syscall_32.tbl#L69) | `i386` | `ioctl` | `sys_ioctl` `compat_sys_ioctl` | Destino declarado |
| SC-32-55 | [55](../original/arch/x86/entry/syscalls/syscall_32.tbl#L70) | `i386` | `fcntl` | `sys_fcntl` `compat_sys_fcntl64` | Destino declarado |
| SC-32-56 | [56](../original/arch/x86/entry/syscalls/syscall_32.tbl#L71) | `i386` | `mpx` | — | Sin destino explícito |
| SC-32-57 | [57](../original/arch/x86/entry/syscalls/syscall_32.tbl#L72) | `i386` | `setpgid` | `sys_setpgid` | Destino declarado |
| SC-32-58 | [58](../original/arch/x86/entry/syscalls/syscall_32.tbl#L73) | `i386` | `ulimit` | — | Sin destino explícito |
| SC-32-59 | [59](../original/arch/x86/entry/syscalls/syscall_32.tbl#L74) | `i386` | `oldolduname` | `sys_olduname` | Destino declarado |
| SC-32-60 | [60](../original/arch/x86/entry/syscalls/syscall_32.tbl#L75) | `i386` | `umask` | `sys_umask` | Destino declarado |
| SC-32-61 | [61](../original/arch/x86/entry/syscalls/syscall_32.tbl#L76) | `i386` | `chroot` | `sys_chroot` | Destino declarado |
| SC-32-62 | [62](../original/arch/x86/entry/syscalls/syscall_32.tbl#L77) | `i386` | `ustat` | `sys_ustat` `compat_sys_ustat` | Destino declarado |
| SC-32-63 | [63](../original/arch/x86/entry/syscalls/syscall_32.tbl#L78) | `i386` | `dup2` | `sys_dup2` | Destino declarado |
| SC-32-64 | [64](../original/arch/x86/entry/syscalls/syscall_32.tbl#L79) | `i386` | `getppid` | `sys_getppid` | Destino declarado |
| SC-32-65 | [65](../original/arch/x86/entry/syscalls/syscall_32.tbl#L80) | `i386` | `getpgrp` | `sys_getpgrp` | Destino declarado |
| SC-32-66 | [66](../original/arch/x86/entry/syscalls/syscall_32.tbl#L81) | `i386` | `setsid` | `sys_setsid` | Destino declarado |
| SC-32-67 | [67](../original/arch/x86/entry/syscalls/syscall_32.tbl#L82) | `i386` | `sigaction` | `sys_sigaction` `compat_sys_sigaction` | Destino declarado |
| SC-32-68 | [68](../original/arch/x86/entry/syscalls/syscall_32.tbl#L83) | `i386` | `sgetmask` | `sys_sgetmask` | Destino declarado |
| SC-32-69 | [69](../original/arch/x86/entry/syscalls/syscall_32.tbl#L84) | `i386` | `ssetmask` | `sys_ssetmask` | Destino declarado |
| SC-32-70 | [70](../original/arch/x86/entry/syscalls/syscall_32.tbl#L85) | `i386` | `setreuid` | `sys_setreuid16` | Destino declarado |
| SC-32-71 | [71](../original/arch/x86/entry/syscalls/syscall_32.tbl#L86) | `i386` | `setregid` | `sys_setregid16` | Destino declarado |
| SC-32-72 | [72](../original/arch/x86/entry/syscalls/syscall_32.tbl#L87) | `i386` | `sigsuspend` | `sys_sigsuspend` | Destino declarado |
| SC-32-73 | [73](../original/arch/x86/entry/syscalls/syscall_32.tbl#L88) | `i386` | `sigpending` | `sys_sigpending` `compat_sys_sigpending` | Destino declarado |
| SC-32-74 | [74](../original/arch/x86/entry/syscalls/syscall_32.tbl#L89) | `i386` | `sethostname` | `sys_sethostname` | Destino declarado |
| SC-32-75 | [75](../original/arch/x86/entry/syscalls/syscall_32.tbl#L90) | `i386` | `setrlimit` | `sys_setrlimit` `compat_sys_setrlimit` | Destino declarado |
| SC-32-76 | [76](../original/arch/x86/entry/syscalls/syscall_32.tbl#L91) | `i386` | `getrlimit` | `sys_old_getrlimit` `compat_sys_old_getrlimit` | Destino declarado |
| SC-32-77 | [77](../original/arch/x86/entry/syscalls/syscall_32.tbl#L92) | `i386` | `getrusage` | `sys_getrusage` `compat_sys_getrusage` | Destino declarado |
| SC-32-78 | [78](../original/arch/x86/entry/syscalls/syscall_32.tbl#L93) | `i386` | `gettimeofday` | `sys_gettimeofday` `compat_sys_gettimeofday` | Destino declarado |
| SC-32-79 | [79](../original/arch/x86/entry/syscalls/syscall_32.tbl#L94) | `i386` | `settimeofday` | `sys_settimeofday` `compat_sys_settimeofday` | Destino declarado |
| SC-32-80 | [80](../original/arch/x86/entry/syscalls/syscall_32.tbl#L95) | `i386` | `getgroups` | `sys_getgroups16` | Destino declarado |
| SC-32-81 | [81](../original/arch/x86/entry/syscalls/syscall_32.tbl#L96) | `i386` | `setgroups` | `sys_setgroups16` | Destino declarado |
| SC-32-82 | [82](../original/arch/x86/entry/syscalls/syscall_32.tbl#L97) | `i386` | `select` | `sys_old_select` `compat_sys_old_select` | Destino declarado |
| SC-32-83 | [83](../original/arch/x86/entry/syscalls/syscall_32.tbl#L98) | `i386` | `symlink` | `sys_symlink` | Destino declarado |
| SC-32-84 | [84](../original/arch/x86/entry/syscalls/syscall_32.tbl#L99) | `i386` | `oldlstat` | `sys_lstat` | Destino declarado |
| SC-32-85 | [85](../original/arch/x86/entry/syscalls/syscall_32.tbl#L100) | `i386` | `readlink` | `sys_readlink` | Destino declarado |
| SC-32-86 | [86](../original/arch/x86/entry/syscalls/syscall_32.tbl#L101) | `i386` | `uselib` | `sys_uselib` | Destino declarado |
| SC-32-87 | [87](../original/arch/x86/entry/syscalls/syscall_32.tbl#L102) | `i386` | `swapon` | `sys_swapon` | Destino declarado |
| SC-32-88 | [88](../original/arch/x86/entry/syscalls/syscall_32.tbl#L103) | `i386` | `reboot` | `sys_reboot` | Destino declarado |
| SC-32-89 | [89](../original/arch/x86/entry/syscalls/syscall_32.tbl#L104) | `i386` | `readdir` | `sys_old_readdir` `compat_sys_old_readdir` | Destino declarado |
| SC-32-90 | [90](../original/arch/x86/entry/syscalls/syscall_32.tbl#L105) | `i386` | `mmap` | `sys_old_mmap` `compat_sys_ia32_mmap` | Destino declarado |
| SC-32-91 | [91](../original/arch/x86/entry/syscalls/syscall_32.tbl#L106) | `i386` | `munmap` | `sys_munmap` | Destino declarado |
| SC-32-92 | [92](../original/arch/x86/entry/syscalls/syscall_32.tbl#L107) | `i386` | `truncate` | `sys_truncate` `compat_sys_truncate` | Destino declarado |
| SC-32-93 | [93](../original/arch/x86/entry/syscalls/syscall_32.tbl#L108) | `i386` | `ftruncate` | `sys_ftruncate` `compat_sys_ftruncate` | Destino declarado |
| SC-32-94 | [94](../original/arch/x86/entry/syscalls/syscall_32.tbl#L109) | `i386` | `fchmod` | `sys_fchmod` | Destino declarado |
| SC-32-95 | [95](../original/arch/x86/entry/syscalls/syscall_32.tbl#L110) | `i386` | `fchown` | `sys_fchown16` | Destino declarado |
| SC-32-96 | [96](../original/arch/x86/entry/syscalls/syscall_32.tbl#L111) | `i386` | `getpriority` | `sys_getpriority` | Destino declarado |
| SC-32-97 | [97](../original/arch/x86/entry/syscalls/syscall_32.tbl#L112) | `i386` | `setpriority` | `sys_setpriority` | Destino declarado |
| SC-32-98 | [98](../original/arch/x86/entry/syscalls/syscall_32.tbl#L113) | `i386` | `profil` | — | Sin destino explícito |
| SC-32-99 | [99](../original/arch/x86/entry/syscalls/syscall_32.tbl#L114) | `i386` | `statfs` | `sys_statfs` `compat_sys_statfs` | Destino declarado |
| SC-32-100 | [100](../original/arch/x86/entry/syscalls/syscall_32.tbl#L115) | `i386` | `fstatfs` | `sys_fstatfs` `compat_sys_fstatfs` | Destino declarado |
| SC-32-101 | [101](../original/arch/x86/entry/syscalls/syscall_32.tbl#L116) | `i386` | `ioperm` | `sys_ioperm` | Destino declarado |
| SC-32-102 | [102](../original/arch/x86/entry/syscalls/syscall_32.tbl#L117) | `i386` | `socketcall` | `sys_socketcall` `compat_sys_socketcall` | Destino declarado |
| SC-32-103 | [103](../original/arch/x86/entry/syscalls/syscall_32.tbl#L118) | `i386` | `syslog` | `sys_syslog` | Destino declarado |
| SC-32-104 | [104](../original/arch/x86/entry/syscalls/syscall_32.tbl#L119) | `i386` | `setitimer` | `sys_setitimer` `compat_sys_setitimer` | Destino declarado |
| SC-32-105 | [105](../original/arch/x86/entry/syscalls/syscall_32.tbl#L120) | `i386` | `getitimer` | `sys_getitimer` `compat_sys_getitimer` | Destino declarado |
| SC-32-106 | [106](../original/arch/x86/entry/syscalls/syscall_32.tbl#L121) | `i386` | `stat` | `sys_newstat` `compat_sys_newstat` | Destino declarado |
| SC-32-107 | [107](../original/arch/x86/entry/syscalls/syscall_32.tbl#L122) | `i386` | `lstat` | `sys_newlstat` `compat_sys_newlstat` | Destino declarado |
| SC-32-108 | [108](../original/arch/x86/entry/syscalls/syscall_32.tbl#L123) | `i386` | `fstat` | `sys_newfstat` `compat_sys_newfstat` | Destino declarado |
| SC-32-109 | [109](../original/arch/x86/entry/syscalls/syscall_32.tbl#L124) | `i386` | `olduname` | `sys_uname` | Destino declarado |
| SC-32-110 | [110](../original/arch/x86/entry/syscalls/syscall_32.tbl#L125) | `i386` | `iopl` | `sys_iopl` | Destino declarado |
| SC-32-111 | [111](../original/arch/x86/entry/syscalls/syscall_32.tbl#L126) | `i386` | `vhangup` | `sys_vhangup` | Destino declarado |
| SC-32-112 | [112](../original/arch/x86/entry/syscalls/syscall_32.tbl#L127) | `i386` | `idle` | — | Sin destino explícito |
| SC-32-113 | [113](../original/arch/x86/entry/syscalls/syscall_32.tbl#L128) | `i386` | `vm86old` | `sys_vm86old` `sys_ni_syscall` | Destino declarado |
| SC-32-114 | [114](../original/arch/x86/entry/syscalls/syscall_32.tbl#L129) | `i386` | `wait4` | `sys_wait4` `compat_sys_wait4` | Destino declarado |
| SC-32-115 | [115](../original/arch/x86/entry/syscalls/syscall_32.tbl#L130) | `i386` | `swapoff` | `sys_swapoff` | Destino declarado |
| SC-32-116 | [116](../original/arch/x86/entry/syscalls/syscall_32.tbl#L131) | `i386` | `sysinfo` | `sys_sysinfo` `compat_sys_sysinfo` | Destino declarado |
| SC-32-117 | [117](../original/arch/x86/entry/syscalls/syscall_32.tbl#L132) | `i386` | `ipc` | `sys_ipc` `compat_sys_ipc` | Destino declarado |
| SC-32-118 | [118](../original/arch/x86/entry/syscalls/syscall_32.tbl#L133) | `i386` | `fsync` | `sys_fsync` | Destino declarado |
| SC-32-119 | [119](../original/arch/x86/entry/syscalls/syscall_32.tbl#L134) | `i386` | `sigreturn` | `sys_sigreturn` `compat_sys_sigreturn` | Destino declarado |
| SC-32-120 | [120](../original/arch/x86/entry/syscalls/syscall_32.tbl#L135) | `i386` | `clone` | `sys_clone` `compat_sys_ia32_clone` | Destino declarado |
| SC-32-121 | [121](../original/arch/x86/entry/syscalls/syscall_32.tbl#L136) | `i386` | `setdomainname` | `sys_setdomainname` | Destino declarado |
| SC-32-122 | [122](../original/arch/x86/entry/syscalls/syscall_32.tbl#L137) | `i386` | `uname` | `sys_newuname` | Destino declarado |
| SC-32-123 | [123](../original/arch/x86/entry/syscalls/syscall_32.tbl#L138) | `i386` | `modify_ldt` | `sys_modify_ldt` | Destino declarado |
| SC-32-124 | [124](../original/arch/x86/entry/syscalls/syscall_32.tbl#L139) | `i386` | `adjtimex` | `sys_adjtimex_time32` | Destino declarado |
| SC-32-125 | [125](../original/arch/x86/entry/syscalls/syscall_32.tbl#L140) | `i386` | `mprotect` | `sys_mprotect` | Destino declarado |
| SC-32-126 | [126](../original/arch/x86/entry/syscalls/syscall_32.tbl#L141) | `i386` | `sigprocmask` | `sys_sigprocmask` `compat_sys_sigprocmask` | Destino declarado |
| SC-32-127 | [127](../original/arch/x86/entry/syscalls/syscall_32.tbl#L142) | `i386` | `create_module` | — | Sin destino explícito |
| SC-32-128 | [128](../original/arch/x86/entry/syscalls/syscall_32.tbl#L143) | `i386` | `init_module` | `sys_init_module` | Destino declarado |
| SC-32-129 | [129](../original/arch/x86/entry/syscalls/syscall_32.tbl#L144) | `i386` | `delete_module` | `sys_delete_module` | Destino declarado |
| SC-32-130 | [130](../original/arch/x86/entry/syscalls/syscall_32.tbl#L145) | `i386` | `get_kernel_syms` | — | Sin destino explícito |
| SC-32-131 | [131](../original/arch/x86/entry/syscalls/syscall_32.tbl#L146) | `i386` | `quotactl` | `sys_quotactl` | Destino declarado |
| SC-32-132 | [132](../original/arch/x86/entry/syscalls/syscall_32.tbl#L147) | `i386` | `getpgid` | `sys_getpgid` | Destino declarado |
| SC-32-133 | [133](../original/arch/x86/entry/syscalls/syscall_32.tbl#L148) | `i386` | `fchdir` | `sys_fchdir` | Destino declarado |
| SC-32-134 | [134](../original/arch/x86/entry/syscalls/syscall_32.tbl#L149) | `i386` | `bdflush` | `sys_ni_syscall` | Destino no implementado |
| SC-32-135 | [135](../original/arch/x86/entry/syscalls/syscall_32.tbl#L150) | `i386` | `sysfs` | `sys_sysfs` | Destino declarado |
| SC-32-136 | [136](../original/arch/x86/entry/syscalls/syscall_32.tbl#L151) | `i386` | `personality` | `sys_personality` | Destino declarado |
| SC-32-137 | [137](../original/arch/x86/entry/syscalls/syscall_32.tbl#L152) | `i386` | `afs_syscall` | — | Sin destino explícito |
| SC-32-138 | [138](../original/arch/x86/entry/syscalls/syscall_32.tbl#L153) | `i386` | `setfsuid` | `sys_setfsuid16` | Destino declarado |
| SC-32-139 | [139](../original/arch/x86/entry/syscalls/syscall_32.tbl#L154) | `i386` | `setfsgid` | `sys_setfsgid16` | Destino declarado |
| SC-32-140 | [140](../original/arch/x86/entry/syscalls/syscall_32.tbl#L155) | `i386` | `_llseek` | `sys_llseek` | Destino declarado |
| SC-32-141 | [141](../original/arch/x86/entry/syscalls/syscall_32.tbl#L156) | `i386` | `getdents` | `sys_getdents` `compat_sys_getdents` | Destino declarado |
| SC-32-142 | [142](../original/arch/x86/entry/syscalls/syscall_32.tbl#L157) | `i386` | `_newselect` | `sys_select` `compat_sys_select` | Destino declarado |
| SC-32-143 | [143](../original/arch/x86/entry/syscalls/syscall_32.tbl#L158) | `i386` | `flock` | `sys_flock` | Destino declarado |
| SC-32-144 | [144](../original/arch/x86/entry/syscalls/syscall_32.tbl#L159) | `i386` | `msync` | `sys_msync` | Destino declarado |
| SC-32-145 | [145](../original/arch/x86/entry/syscalls/syscall_32.tbl#L160) | `i386` | `readv` | `sys_readv` | Destino declarado |
| SC-32-146 | [146](../original/arch/x86/entry/syscalls/syscall_32.tbl#L161) | `i386` | `writev` | `sys_writev` | Destino declarado |
| SC-32-147 | [147](../original/arch/x86/entry/syscalls/syscall_32.tbl#L162) | `i386` | `getsid` | `sys_getsid` | Destino declarado |
| SC-32-148 | [148](../original/arch/x86/entry/syscalls/syscall_32.tbl#L163) | `i386` | `fdatasync` | `sys_fdatasync` | Destino declarado |
| SC-32-149 | [149](../original/arch/x86/entry/syscalls/syscall_32.tbl#L164) | `i386` | `_sysctl` | `sys_ni_syscall` | Destino no implementado |
| SC-32-150 | [150](../original/arch/x86/entry/syscalls/syscall_32.tbl#L165) | `i386` | `mlock` | `sys_mlock` | Destino declarado |
| SC-32-151 | [151](../original/arch/x86/entry/syscalls/syscall_32.tbl#L166) | `i386` | `munlock` | `sys_munlock` | Destino declarado |
| SC-32-152 | [152](../original/arch/x86/entry/syscalls/syscall_32.tbl#L167) | `i386` | `mlockall` | `sys_mlockall` | Destino declarado |
| SC-32-153 | [153](../original/arch/x86/entry/syscalls/syscall_32.tbl#L168) | `i386` | `munlockall` | `sys_munlockall` | Destino declarado |
| SC-32-154 | [154](../original/arch/x86/entry/syscalls/syscall_32.tbl#L169) | `i386` | `sched_setparam` | `sys_sched_setparam` | Destino declarado |
| SC-32-155 | [155](../original/arch/x86/entry/syscalls/syscall_32.tbl#L170) | `i386` | `sched_getparam` | `sys_sched_getparam` | Destino declarado |
| SC-32-156 | [156](../original/arch/x86/entry/syscalls/syscall_32.tbl#L171) | `i386` | `sched_setscheduler` | `sys_sched_setscheduler` | Destino declarado |
| SC-32-157 | [157](../original/arch/x86/entry/syscalls/syscall_32.tbl#L172) | `i386` | `sched_getscheduler` | `sys_sched_getscheduler` | Destino declarado |
| SC-32-158 | [158](../original/arch/x86/entry/syscalls/syscall_32.tbl#L173) | `i386` | `sched_yield` | `sys_sched_yield` | Destino declarado |
| SC-32-159 | [159](../original/arch/x86/entry/syscalls/syscall_32.tbl#L174) | `i386` | `sched_get_priority_max` | `sys_sched_get_priority_max` | Destino declarado |
| SC-32-160 | [160](../original/arch/x86/entry/syscalls/syscall_32.tbl#L175) | `i386` | `sched_get_priority_min` | `sys_sched_get_priority_min` | Destino declarado |
| SC-32-161 | [161](../original/arch/x86/entry/syscalls/syscall_32.tbl#L176) | `i386` | `sched_rr_get_interval` | `sys_sched_rr_get_interval_time32` | Destino declarado |
| SC-32-162 | [162](../original/arch/x86/entry/syscalls/syscall_32.tbl#L177) | `i386` | `nanosleep` | `sys_nanosleep_time32` | Destino declarado |
| SC-32-163 | [163](../original/arch/x86/entry/syscalls/syscall_32.tbl#L178) | `i386` | `mremap` | `sys_mremap` | Destino declarado |
| SC-32-164 | [164](../original/arch/x86/entry/syscalls/syscall_32.tbl#L179) | `i386` | `setresuid` | `sys_setresuid16` | Destino declarado |
| SC-32-165 | [165](../original/arch/x86/entry/syscalls/syscall_32.tbl#L180) | `i386` | `getresuid` | `sys_getresuid16` | Destino declarado |
| SC-32-166 | [166](../original/arch/x86/entry/syscalls/syscall_32.tbl#L181) | `i386` | `vm86` | `sys_vm86` `sys_ni_syscall` | Destino declarado |
| SC-32-167 | [167](../original/arch/x86/entry/syscalls/syscall_32.tbl#L182) | `i386` | `query_module` | — | Sin destino explícito |
| SC-32-168 | [168](../original/arch/x86/entry/syscalls/syscall_32.tbl#L183) | `i386` | `poll` | `sys_poll` | Destino declarado |
| SC-32-169 | [169](../original/arch/x86/entry/syscalls/syscall_32.tbl#L184) | `i386` | `nfsservctl` | — | Sin destino explícito |
| SC-32-170 | [170](../original/arch/x86/entry/syscalls/syscall_32.tbl#L185) | `i386` | `setresgid` | `sys_setresgid16` | Destino declarado |
| SC-32-171 | [171](../original/arch/x86/entry/syscalls/syscall_32.tbl#L186) | `i386` | `getresgid` | `sys_getresgid16` | Destino declarado |
| SC-32-172 | [172](../original/arch/x86/entry/syscalls/syscall_32.tbl#L187) | `i386` | `prctl` | `sys_prctl` | Destino declarado |
| SC-32-173 | [173](../original/arch/x86/entry/syscalls/syscall_32.tbl#L188) | `i386` | `rt_sigreturn` | `sys_rt_sigreturn` `compat_sys_rt_sigreturn` | Destino declarado |
| SC-32-174 | [174](../original/arch/x86/entry/syscalls/syscall_32.tbl#L189) | `i386` | `rt_sigaction` | `sys_rt_sigaction` `compat_sys_rt_sigaction` | Destino declarado |
| SC-32-175 | [175](../original/arch/x86/entry/syscalls/syscall_32.tbl#L190) | `i386` | `rt_sigprocmask` | `sys_rt_sigprocmask` `compat_sys_rt_sigprocmask` | Destino declarado |
| SC-32-176 | [176](../original/arch/x86/entry/syscalls/syscall_32.tbl#L191) | `i386` | `rt_sigpending` | `sys_rt_sigpending` `compat_sys_rt_sigpending` | Destino declarado |
| SC-32-177 | [177](../original/arch/x86/entry/syscalls/syscall_32.tbl#L192) | `i386` | `rt_sigtimedwait` | `sys_rt_sigtimedwait_time32` `compat_sys_rt_sigtimedwait_time32` | Destino declarado |
| SC-32-178 | [178](../original/arch/x86/entry/syscalls/syscall_32.tbl#L193) | `i386` | `rt_sigqueueinfo` | `sys_rt_sigqueueinfo` `compat_sys_rt_sigqueueinfo` | Destino declarado |
| SC-32-179 | [179](../original/arch/x86/entry/syscalls/syscall_32.tbl#L194) | `i386` | `rt_sigsuspend` | `sys_rt_sigsuspend` `compat_sys_rt_sigsuspend` | Destino declarado |
| SC-32-180 | [180](../original/arch/x86/entry/syscalls/syscall_32.tbl#L195) | `i386` | `pread64` | `sys_ia32_pread64` | Destino declarado |
| SC-32-181 | [181](../original/arch/x86/entry/syscalls/syscall_32.tbl#L196) | `i386` | `pwrite64` | `sys_ia32_pwrite64` | Destino declarado |
| SC-32-182 | [182](../original/arch/x86/entry/syscalls/syscall_32.tbl#L197) | `i386` | `chown` | `sys_chown16` | Destino declarado |
| SC-32-183 | [183](../original/arch/x86/entry/syscalls/syscall_32.tbl#L198) | `i386` | `getcwd` | `sys_getcwd` | Destino declarado |
| SC-32-184 | [184](../original/arch/x86/entry/syscalls/syscall_32.tbl#L199) | `i386` | `capget` | `sys_capget` | Destino declarado |
| SC-32-185 | [185](../original/arch/x86/entry/syscalls/syscall_32.tbl#L200) | `i386` | `capset` | `sys_capset` | Destino declarado |
| SC-32-186 | [186](../original/arch/x86/entry/syscalls/syscall_32.tbl#L201) | `i386` | `sigaltstack` | `sys_sigaltstack` `compat_sys_sigaltstack` | Destino declarado |
| SC-32-187 | [187](../original/arch/x86/entry/syscalls/syscall_32.tbl#L202) | `i386` | `sendfile` | `sys_sendfile` `compat_sys_sendfile` | Destino declarado |
| SC-32-188 | [188](../original/arch/x86/entry/syscalls/syscall_32.tbl#L203) | `i386` | `getpmsg` | — | Sin destino explícito |
| SC-32-189 | [189](../original/arch/x86/entry/syscalls/syscall_32.tbl#L204) | `i386` | `putpmsg` | — | Sin destino explícito |
| SC-32-190 | [190](../original/arch/x86/entry/syscalls/syscall_32.tbl#L205) | `i386` | `vfork` | `sys_vfork` | Destino declarado |
| SC-32-191 | [191](../original/arch/x86/entry/syscalls/syscall_32.tbl#L206) | `i386` | `ugetrlimit` | `sys_getrlimit` `compat_sys_getrlimit` | Destino declarado |
| SC-32-192 | [192](../original/arch/x86/entry/syscalls/syscall_32.tbl#L207) | `i386` | `mmap2` | `sys_mmap_pgoff` | Destino declarado |
| SC-32-193 | [193](../original/arch/x86/entry/syscalls/syscall_32.tbl#L208) | `i386` | `truncate64` | `sys_ia32_truncate64` | Destino declarado |
| SC-32-194 | [194](../original/arch/x86/entry/syscalls/syscall_32.tbl#L209) | `i386` | `ftruncate64` | `sys_ia32_ftruncate64` | Destino declarado |
| SC-32-195 | [195](../original/arch/x86/entry/syscalls/syscall_32.tbl#L210) | `i386` | `stat64` | `sys_stat64` `compat_sys_ia32_stat64` | Destino declarado |
| SC-32-196 | [196](../original/arch/x86/entry/syscalls/syscall_32.tbl#L211) | `i386` | `lstat64` | `sys_lstat64` `compat_sys_ia32_lstat64` | Destino declarado |
| SC-32-197 | [197](../original/arch/x86/entry/syscalls/syscall_32.tbl#L212) | `i386` | `fstat64` | `sys_fstat64` `compat_sys_ia32_fstat64` | Destino declarado |
| SC-32-198 | [198](../original/arch/x86/entry/syscalls/syscall_32.tbl#L213) | `i386` | `lchown32` | `sys_lchown` | Destino declarado |
| SC-32-199 | [199](../original/arch/x86/entry/syscalls/syscall_32.tbl#L214) | `i386` | `getuid32` | `sys_getuid` | Destino declarado |
| SC-32-200 | [200](../original/arch/x86/entry/syscalls/syscall_32.tbl#L215) | `i386` | `getgid32` | `sys_getgid` | Destino declarado |
| SC-32-201 | [201](../original/arch/x86/entry/syscalls/syscall_32.tbl#L216) | `i386` | `geteuid32` | `sys_geteuid` | Destino declarado |
| SC-32-202 | [202](../original/arch/x86/entry/syscalls/syscall_32.tbl#L217) | `i386` | `getegid32` | `sys_getegid` | Destino declarado |
| SC-32-203 | [203](../original/arch/x86/entry/syscalls/syscall_32.tbl#L218) | `i386` | `setreuid32` | `sys_setreuid` | Destino declarado |
| SC-32-204 | [204](../original/arch/x86/entry/syscalls/syscall_32.tbl#L219) | `i386` | `setregid32` | `sys_setregid` | Destino declarado |
| SC-32-205 | [205](../original/arch/x86/entry/syscalls/syscall_32.tbl#L220) | `i386` | `getgroups32` | `sys_getgroups` | Destino declarado |
| SC-32-206 | [206](../original/arch/x86/entry/syscalls/syscall_32.tbl#L221) | `i386` | `setgroups32` | `sys_setgroups` | Destino declarado |
| SC-32-207 | [207](../original/arch/x86/entry/syscalls/syscall_32.tbl#L222) | `i386` | `fchown32` | `sys_fchown` | Destino declarado |
| SC-32-208 | [208](../original/arch/x86/entry/syscalls/syscall_32.tbl#L223) | `i386` | `setresuid32` | `sys_setresuid` | Destino declarado |
| SC-32-209 | [209](../original/arch/x86/entry/syscalls/syscall_32.tbl#L224) | `i386` | `getresuid32` | `sys_getresuid` | Destino declarado |
| SC-32-210 | [210](../original/arch/x86/entry/syscalls/syscall_32.tbl#L225) | `i386` | `setresgid32` | `sys_setresgid` | Destino declarado |
| SC-32-211 | [211](../original/arch/x86/entry/syscalls/syscall_32.tbl#L226) | `i386` | `getresgid32` | `sys_getresgid` | Destino declarado |
| SC-32-212 | [212](../original/arch/x86/entry/syscalls/syscall_32.tbl#L227) | `i386` | `chown32` | `sys_chown` | Destino declarado |
| SC-32-213 | [213](../original/arch/x86/entry/syscalls/syscall_32.tbl#L228) | `i386` | `setuid32` | `sys_setuid` | Destino declarado |
| SC-32-214 | [214](../original/arch/x86/entry/syscalls/syscall_32.tbl#L229) | `i386` | `setgid32` | `sys_setgid` | Destino declarado |
| SC-32-215 | [215](../original/arch/x86/entry/syscalls/syscall_32.tbl#L230) | `i386` | `setfsuid32` | `sys_setfsuid` | Destino declarado |
| SC-32-216 | [216](../original/arch/x86/entry/syscalls/syscall_32.tbl#L231) | `i386` | `setfsgid32` | `sys_setfsgid` | Destino declarado |
| SC-32-217 | [217](../original/arch/x86/entry/syscalls/syscall_32.tbl#L232) | `i386` | `pivot_root` | `sys_pivot_root` | Destino declarado |
| SC-32-218 | [218](../original/arch/x86/entry/syscalls/syscall_32.tbl#L233) | `i386` | `mincore` | `sys_mincore` | Destino declarado |
| SC-32-219 | [219](../original/arch/x86/entry/syscalls/syscall_32.tbl#L234) | `i386` | `madvise` | `sys_madvise` | Destino declarado |
| SC-32-220 | [220](../original/arch/x86/entry/syscalls/syscall_32.tbl#L235) | `i386` | `getdents64` | `sys_getdents64` | Destino declarado |
| SC-32-221 | [221](../original/arch/x86/entry/syscalls/syscall_32.tbl#L236) | `i386` | `fcntl64` | `sys_fcntl64` `compat_sys_fcntl64` | Destino declarado |
| SC-32-224 | [224](../original/arch/x86/entry/syscalls/syscall_32.tbl#L239) | `i386` | `gettid` | `sys_gettid` | Destino declarado |
| SC-32-225 | [225](../original/arch/x86/entry/syscalls/syscall_32.tbl#L240) | `i386` | `readahead` | `sys_ia32_readahead` | Destino declarado |
| SC-32-226 | [226](../original/arch/x86/entry/syscalls/syscall_32.tbl#L241) | `i386` | `setxattr` | `sys_setxattr` | Destino declarado |
| SC-32-227 | [227](../original/arch/x86/entry/syscalls/syscall_32.tbl#L242) | `i386` | `lsetxattr` | `sys_lsetxattr` | Destino declarado |
| SC-32-228 | [228](../original/arch/x86/entry/syscalls/syscall_32.tbl#L243) | `i386` | `fsetxattr` | `sys_fsetxattr` | Destino declarado |
| SC-32-229 | [229](../original/arch/x86/entry/syscalls/syscall_32.tbl#L244) | `i386` | `getxattr` | `sys_getxattr` | Destino declarado |
| SC-32-230 | [230](../original/arch/x86/entry/syscalls/syscall_32.tbl#L245) | `i386` | `lgetxattr` | `sys_lgetxattr` | Destino declarado |
| SC-32-231 | [231](../original/arch/x86/entry/syscalls/syscall_32.tbl#L246) | `i386` | `fgetxattr` | `sys_fgetxattr` | Destino declarado |
| SC-32-232 | [232](../original/arch/x86/entry/syscalls/syscall_32.tbl#L247) | `i386` | `listxattr` | `sys_listxattr` | Destino declarado |
| SC-32-233 | [233](../original/arch/x86/entry/syscalls/syscall_32.tbl#L248) | `i386` | `llistxattr` | `sys_llistxattr` | Destino declarado |
| SC-32-234 | [234](../original/arch/x86/entry/syscalls/syscall_32.tbl#L249) | `i386` | `flistxattr` | `sys_flistxattr` | Destino declarado |
| SC-32-235 | [235](../original/arch/x86/entry/syscalls/syscall_32.tbl#L250) | `i386` | `removexattr` | `sys_removexattr` | Destino declarado |
| SC-32-236 | [236](../original/arch/x86/entry/syscalls/syscall_32.tbl#L251) | `i386` | `lremovexattr` | `sys_lremovexattr` | Destino declarado |
| SC-32-237 | [237](../original/arch/x86/entry/syscalls/syscall_32.tbl#L252) | `i386` | `fremovexattr` | `sys_fremovexattr` | Destino declarado |
| SC-32-238 | [238](../original/arch/x86/entry/syscalls/syscall_32.tbl#L253) | `i386` | `tkill` | `sys_tkill` | Destino declarado |
| SC-32-239 | [239](../original/arch/x86/entry/syscalls/syscall_32.tbl#L254) | `i386` | `sendfile64` | `sys_sendfile64` | Destino declarado |
| SC-32-240 | [240](../original/arch/x86/entry/syscalls/syscall_32.tbl#L255) | `i386` | `futex` | `sys_futex_time32` | Destino declarado |
| SC-32-241 | [241](../original/arch/x86/entry/syscalls/syscall_32.tbl#L256) | `i386` | `sched_setaffinity` | `sys_sched_setaffinity` `compat_sys_sched_setaffinity` | Destino declarado |
| SC-32-242 | [242](../original/arch/x86/entry/syscalls/syscall_32.tbl#L257) | `i386` | `sched_getaffinity` | `sys_sched_getaffinity` `compat_sys_sched_getaffinity` | Destino declarado |
| SC-32-243 | [243](../original/arch/x86/entry/syscalls/syscall_32.tbl#L258) | `i386` | `set_thread_area` | `sys_set_thread_area` | Destino declarado |
| SC-32-244 | [244](../original/arch/x86/entry/syscalls/syscall_32.tbl#L259) | `i386` | `get_thread_area` | `sys_get_thread_area` | Destino declarado |
| SC-32-245 | [245](../original/arch/x86/entry/syscalls/syscall_32.tbl#L260) | `i386` | `io_setup` | `sys_io_setup` `compat_sys_io_setup` | Destino declarado |
| SC-32-246 | [246](../original/arch/x86/entry/syscalls/syscall_32.tbl#L261) | `i386` | `io_destroy` | `sys_io_destroy` | Destino declarado |
| SC-32-247 | [247](../original/arch/x86/entry/syscalls/syscall_32.tbl#L262) | `i386` | `io_getevents` | `sys_io_getevents_time32` | Destino declarado |
| SC-32-248 | [248](../original/arch/x86/entry/syscalls/syscall_32.tbl#L263) | `i386` | `io_submit` | `sys_io_submit` `compat_sys_io_submit` | Destino declarado |
| SC-32-249 | [249](../original/arch/x86/entry/syscalls/syscall_32.tbl#L264) | `i386` | `io_cancel` | `sys_io_cancel` | Destino declarado |
| SC-32-250 | [250](../original/arch/x86/entry/syscalls/syscall_32.tbl#L265) | `i386` | `fadvise64` | `sys_ia32_fadvise64` | Destino declarado |
| SC-32-252 | [252](../original/arch/x86/entry/syscalls/syscall_32.tbl#L267) | `i386` | `exit_group` | `sys_exit_group` `-` `noreturn` | Destino declarado |
| SC-32-253 | [253](../original/arch/x86/entry/syscalls/syscall_32.tbl#L268) | `i386` | `lookup_dcookie` | — | Sin destino explícito |
| SC-32-254 | [254](../original/arch/x86/entry/syscalls/syscall_32.tbl#L269) | `i386` | `epoll_create` | `sys_epoll_create` | Destino declarado |
| SC-32-255 | [255](../original/arch/x86/entry/syscalls/syscall_32.tbl#L270) | `i386` | `epoll_ctl` | `sys_epoll_ctl` | Destino declarado |
| SC-32-256 | [256](../original/arch/x86/entry/syscalls/syscall_32.tbl#L271) | `i386` | `epoll_wait` | `sys_epoll_wait` | Destino declarado |
| SC-32-257 | [257](../original/arch/x86/entry/syscalls/syscall_32.tbl#L272) | `i386` | `remap_file_pages` | `sys_remap_file_pages` | Destino declarado |
| SC-32-258 | [258](../original/arch/x86/entry/syscalls/syscall_32.tbl#L273) | `i386` | `set_tid_address` | `sys_set_tid_address` | Destino declarado |
| SC-32-259 | [259](../original/arch/x86/entry/syscalls/syscall_32.tbl#L274) | `i386` | `timer_create` | `sys_timer_create` `compat_sys_timer_create` | Destino declarado |
| SC-32-260 | [260](../original/arch/x86/entry/syscalls/syscall_32.tbl#L275) | `i386` | `timer_settime` | `sys_timer_settime32` | Destino declarado |
| SC-32-261 | [261](../original/arch/x86/entry/syscalls/syscall_32.tbl#L276) | `i386` | `timer_gettime` | `sys_timer_gettime32` | Destino declarado |
| SC-32-262 | [262](../original/arch/x86/entry/syscalls/syscall_32.tbl#L277) | `i386` | `timer_getoverrun` | `sys_timer_getoverrun` | Destino declarado |
| SC-32-263 | [263](../original/arch/x86/entry/syscalls/syscall_32.tbl#L278) | `i386` | `timer_delete` | `sys_timer_delete` | Destino declarado |
| SC-32-264 | [264](../original/arch/x86/entry/syscalls/syscall_32.tbl#L279) | `i386` | `clock_settime` | `sys_clock_settime32` | Destino declarado |
| SC-32-265 | [265](../original/arch/x86/entry/syscalls/syscall_32.tbl#L280) | `i386` | `clock_gettime` | `sys_clock_gettime32` | Destino declarado |
| SC-32-266 | [266](../original/arch/x86/entry/syscalls/syscall_32.tbl#L281) | `i386` | `clock_getres` | `sys_clock_getres_time32` | Destino declarado |
| SC-32-267 | [267](../original/arch/x86/entry/syscalls/syscall_32.tbl#L282) | `i386` | `clock_nanosleep` | `sys_clock_nanosleep_time32` | Destino declarado |
| SC-32-268 | [268](../original/arch/x86/entry/syscalls/syscall_32.tbl#L283) | `i386` | `statfs64` | `sys_statfs64` `compat_sys_statfs64` | Destino declarado |
| SC-32-269 | [269](../original/arch/x86/entry/syscalls/syscall_32.tbl#L284) | `i386` | `fstatfs64` | `sys_fstatfs64` `compat_sys_fstatfs64` | Destino declarado |
| SC-32-270 | [270](../original/arch/x86/entry/syscalls/syscall_32.tbl#L285) | `i386` | `tgkill` | `sys_tgkill` | Destino declarado |
| SC-32-271 | [271](../original/arch/x86/entry/syscalls/syscall_32.tbl#L286) | `i386` | `utimes` | `sys_utimes_time32` | Destino declarado |
| SC-32-272 | [272](../original/arch/x86/entry/syscalls/syscall_32.tbl#L287) | `i386` | `fadvise64_64` | `sys_ia32_fadvise64_64` | Destino declarado |
| SC-32-273 | [273](../original/arch/x86/entry/syscalls/syscall_32.tbl#L288) | `i386` | `vserver` | — | Sin destino explícito |
| SC-32-274 | [274](../original/arch/x86/entry/syscalls/syscall_32.tbl#L289) | `i386` | `mbind` | `sys_mbind` | Destino declarado |
| SC-32-275 | [275](../original/arch/x86/entry/syscalls/syscall_32.tbl#L290) | `i386` | `get_mempolicy` | `sys_get_mempolicy` | Destino declarado |
| SC-32-276 | [276](../original/arch/x86/entry/syscalls/syscall_32.tbl#L291) | `i386` | `set_mempolicy` | `sys_set_mempolicy` | Destino declarado |
| SC-32-277 | [277](../original/arch/x86/entry/syscalls/syscall_32.tbl#L292) | `i386` | `mq_open` | `sys_mq_open` `compat_sys_mq_open` | Destino declarado |
| SC-32-278 | [278](../original/arch/x86/entry/syscalls/syscall_32.tbl#L293) | `i386` | `mq_unlink` | `sys_mq_unlink` | Destino declarado |
| SC-32-279 | [279](../original/arch/x86/entry/syscalls/syscall_32.tbl#L294) | `i386` | `mq_timedsend` | `sys_mq_timedsend_time32` | Destino declarado |
| SC-32-280 | [280](../original/arch/x86/entry/syscalls/syscall_32.tbl#L295) | `i386` | `mq_timedreceive` | `sys_mq_timedreceive_time32` | Destino declarado |
| SC-32-281 | [281](../original/arch/x86/entry/syscalls/syscall_32.tbl#L296) | `i386` | `mq_notify` | `sys_mq_notify` `compat_sys_mq_notify` | Destino declarado |
| SC-32-282 | [282](../original/arch/x86/entry/syscalls/syscall_32.tbl#L297) | `i386` | `mq_getsetattr` | `sys_mq_getsetattr` `compat_sys_mq_getsetattr` | Destino declarado |
| SC-32-283 | [283](../original/arch/x86/entry/syscalls/syscall_32.tbl#L298) | `i386` | `kexec_load` | `sys_kexec_load` `compat_sys_kexec_load` | Destino declarado |
| SC-32-284 | [284](../original/arch/x86/entry/syscalls/syscall_32.tbl#L299) | `i386` | `waitid` | `sys_waitid` `compat_sys_waitid` | Destino declarado |
| SC-32-286 | [286](../original/arch/x86/entry/syscalls/syscall_32.tbl#L301) | `i386` | `add_key` | `sys_add_key` | Destino declarado |
| SC-32-287 | [287](../original/arch/x86/entry/syscalls/syscall_32.tbl#L302) | `i386` | `request_key` | `sys_request_key` | Destino declarado |
| SC-32-288 | [288](../original/arch/x86/entry/syscalls/syscall_32.tbl#L303) | `i386` | `keyctl` | `sys_keyctl` `compat_sys_keyctl` | Destino declarado |
| SC-32-289 | [289](../original/arch/x86/entry/syscalls/syscall_32.tbl#L304) | `i386` | `ioprio_set` | `sys_ioprio_set` | Destino declarado |
| SC-32-290 | [290](../original/arch/x86/entry/syscalls/syscall_32.tbl#L305) | `i386` | `ioprio_get` | `sys_ioprio_get` | Destino declarado |
| SC-32-291 | [291](../original/arch/x86/entry/syscalls/syscall_32.tbl#L306) | `i386` | `inotify_init` | `sys_inotify_init` | Destino declarado |
| SC-32-292 | [292](../original/arch/x86/entry/syscalls/syscall_32.tbl#L307) | `i386` | `inotify_add_watch` | `sys_inotify_add_watch` | Destino declarado |
| SC-32-293 | [293](../original/arch/x86/entry/syscalls/syscall_32.tbl#L308) | `i386` | `inotify_rm_watch` | `sys_inotify_rm_watch` | Destino declarado |
| SC-32-294 | [294](../original/arch/x86/entry/syscalls/syscall_32.tbl#L309) | `i386` | `migrate_pages` | `sys_migrate_pages` | Destino declarado |
| SC-32-295 | [295](../original/arch/x86/entry/syscalls/syscall_32.tbl#L310) | `i386` | `openat` | `sys_openat` `compat_sys_openat` | Destino declarado |
| SC-32-296 | [296](../original/arch/x86/entry/syscalls/syscall_32.tbl#L311) | `i386` | `mkdirat` | `sys_mkdirat` | Destino declarado |
| SC-32-297 | [297](../original/arch/x86/entry/syscalls/syscall_32.tbl#L312) | `i386` | `mknodat` | `sys_mknodat` | Destino declarado |
| SC-32-298 | [298](../original/arch/x86/entry/syscalls/syscall_32.tbl#L313) | `i386` | `fchownat` | `sys_fchownat` | Destino declarado |
| SC-32-299 | [299](../original/arch/x86/entry/syscalls/syscall_32.tbl#L314) | `i386` | `futimesat` | `sys_futimesat_time32` | Destino declarado |
| SC-32-300 | [300](../original/arch/x86/entry/syscalls/syscall_32.tbl#L315) | `i386` | `fstatat64` | `sys_fstatat64` `compat_sys_ia32_fstatat64` | Destino declarado |
| SC-32-301 | [301](../original/arch/x86/entry/syscalls/syscall_32.tbl#L316) | `i386` | `unlinkat` | `sys_unlinkat` | Destino declarado |
| SC-32-302 | [302](../original/arch/x86/entry/syscalls/syscall_32.tbl#L317) | `i386` | `renameat` | `sys_renameat` | Destino declarado |
| SC-32-303 | [303](../original/arch/x86/entry/syscalls/syscall_32.tbl#L318) | `i386` | `linkat` | `sys_linkat` | Destino declarado |
| SC-32-304 | [304](../original/arch/x86/entry/syscalls/syscall_32.tbl#L319) | `i386` | `symlinkat` | `sys_symlinkat` | Destino declarado |
| SC-32-305 | [305](../original/arch/x86/entry/syscalls/syscall_32.tbl#L320) | `i386` | `readlinkat` | `sys_readlinkat` | Destino declarado |
| SC-32-306 | [306](../original/arch/x86/entry/syscalls/syscall_32.tbl#L321) | `i386` | `fchmodat` | `sys_fchmodat` | Destino declarado |
| SC-32-307 | [307](../original/arch/x86/entry/syscalls/syscall_32.tbl#L322) | `i386` | `faccessat` | `sys_faccessat` | Destino declarado |
| SC-32-308 | [308](../original/arch/x86/entry/syscalls/syscall_32.tbl#L323) | `i386` | `pselect6` | `sys_pselect6_time32` `compat_sys_pselect6_time32` | Destino declarado |
| SC-32-309 | [309](../original/arch/x86/entry/syscalls/syscall_32.tbl#L324) | `i386` | `ppoll` | `sys_ppoll_time32` `compat_sys_ppoll_time32` | Destino declarado |
| SC-32-310 | [310](../original/arch/x86/entry/syscalls/syscall_32.tbl#L325) | `i386` | `unshare` | `sys_unshare` | Destino declarado |
| SC-32-311 | [311](../original/arch/x86/entry/syscalls/syscall_32.tbl#L326) | `i386` | `set_robust_list` | `sys_set_robust_list` `compat_sys_set_robust_list` | Destino declarado |
| SC-32-312 | [312](../original/arch/x86/entry/syscalls/syscall_32.tbl#L327) | `i386` | `get_robust_list` | `sys_get_robust_list` `compat_sys_get_robust_list` | Destino declarado |
| SC-32-313 | [313](../original/arch/x86/entry/syscalls/syscall_32.tbl#L328) | `i386` | `splice` | `sys_splice` | Destino declarado |
| SC-32-314 | [314](../original/arch/x86/entry/syscalls/syscall_32.tbl#L329) | `i386` | `sync_file_range` | `sys_ia32_sync_file_range` | Destino declarado |
| SC-32-315 | [315](../original/arch/x86/entry/syscalls/syscall_32.tbl#L330) | `i386` | `tee` | `sys_tee` | Destino declarado |
| SC-32-316 | [316](../original/arch/x86/entry/syscalls/syscall_32.tbl#L331) | `i386` | `vmsplice` | `sys_vmsplice` | Destino declarado |
| SC-32-317 | [317](../original/arch/x86/entry/syscalls/syscall_32.tbl#L332) | `i386` | `move_pages` | `sys_move_pages` | Destino declarado |
| SC-32-318 | [318](../original/arch/x86/entry/syscalls/syscall_32.tbl#L333) | `i386` | `getcpu` | `sys_getcpu` | Destino declarado |
| SC-32-319 | [319](../original/arch/x86/entry/syscalls/syscall_32.tbl#L334) | `i386` | `epoll_pwait` | `sys_epoll_pwait` | Destino declarado |
| SC-32-320 | [320](../original/arch/x86/entry/syscalls/syscall_32.tbl#L335) | `i386` | `utimensat` | `sys_utimensat_time32` | Destino declarado |
| SC-32-321 | [321](../original/arch/x86/entry/syscalls/syscall_32.tbl#L336) | `i386` | `signalfd` | `sys_signalfd` `compat_sys_signalfd` | Destino declarado |
| SC-32-322 | [322](../original/arch/x86/entry/syscalls/syscall_32.tbl#L337) | `i386` | `timerfd_create` | `sys_timerfd_create` | Destino declarado |
| SC-32-323 | [323](../original/arch/x86/entry/syscalls/syscall_32.tbl#L338) | `i386` | `eventfd` | `sys_eventfd` | Destino declarado |
| SC-32-324 | [324](../original/arch/x86/entry/syscalls/syscall_32.tbl#L339) | `i386` | `fallocate` | `sys_ia32_fallocate` | Destino declarado |
| SC-32-325 | [325](../original/arch/x86/entry/syscalls/syscall_32.tbl#L340) | `i386` | `timerfd_settime` | `sys_timerfd_settime32` | Destino declarado |
| SC-32-326 | [326](../original/arch/x86/entry/syscalls/syscall_32.tbl#L341) | `i386` | `timerfd_gettime` | `sys_timerfd_gettime32` | Destino declarado |
| SC-32-327 | [327](../original/arch/x86/entry/syscalls/syscall_32.tbl#L342) | `i386` | `signalfd4` | `sys_signalfd4` `compat_sys_signalfd4` | Destino declarado |
| SC-32-328 | [328](../original/arch/x86/entry/syscalls/syscall_32.tbl#L343) | `i386` | `eventfd2` | `sys_eventfd2` | Destino declarado |
| SC-32-329 | [329](../original/arch/x86/entry/syscalls/syscall_32.tbl#L344) | `i386` | `epoll_create1` | `sys_epoll_create1` | Destino declarado |
| SC-32-330 | [330](../original/arch/x86/entry/syscalls/syscall_32.tbl#L345) | `i386` | `dup3` | `sys_dup3` | Destino declarado |
| SC-32-331 | [331](../original/arch/x86/entry/syscalls/syscall_32.tbl#L346) | `i386` | `pipe2` | `sys_pipe2` | Destino declarado |
| SC-32-332 | [332](../original/arch/x86/entry/syscalls/syscall_32.tbl#L347) | `i386` | `inotify_init1` | `sys_inotify_init1` | Destino declarado |
| SC-32-333 | [333](../original/arch/x86/entry/syscalls/syscall_32.tbl#L348) | `i386` | `preadv` | `sys_preadv` `compat_sys_preadv` | Destino declarado |
| SC-32-334 | [334](../original/arch/x86/entry/syscalls/syscall_32.tbl#L349) | `i386` | `pwritev` | `sys_pwritev` `compat_sys_pwritev` | Destino declarado |
| SC-32-335 | [335](../original/arch/x86/entry/syscalls/syscall_32.tbl#L350) | `i386` | `rt_tgsigqueueinfo` | `sys_rt_tgsigqueueinfo` `compat_sys_rt_tgsigqueueinfo` | Destino declarado |
| SC-32-336 | [336](../original/arch/x86/entry/syscalls/syscall_32.tbl#L351) | `i386` | `perf_event_open` | `sys_perf_event_open` | Destino declarado |
| SC-32-337 | [337](../original/arch/x86/entry/syscalls/syscall_32.tbl#L352) | `i386` | `recvmmsg` | `sys_recvmmsg_time32` `compat_sys_recvmmsg_time32` | Destino declarado |
| SC-32-338 | [338](../original/arch/x86/entry/syscalls/syscall_32.tbl#L353) | `i386` | `fanotify_init` | `sys_fanotify_init` | Destino declarado |
| SC-32-339 | [339](../original/arch/x86/entry/syscalls/syscall_32.tbl#L354) | `i386` | `fanotify_mark` | `sys_fanotify_mark` `compat_sys_fanotify_mark` | Destino declarado |
| SC-32-340 | [340](../original/arch/x86/entry/syscalls/syscall_32.tbl#L355) | `i386` | `prlimit64` | `sys_prlimit64` | Destino declarado |
| SC-32-341 | [341](../original/arch/x86/entry/syscalls/syscall_32.tbl#L356) | `i386` | `name_to_handle_at` | `sys_name_to_handle_at` | Destino declarado |
| SC-32-342 | [342](../original/arch/x86/entry/syscalls/syscall_32.tbl#L357) | `i386` | `open_by_handle_at` | `sys_open_by_handle_at` `compat_sys_open_by_handle_at` | Destino declarado |
| SC-32-343 | [343](../original/arch/x86/entry/syscalls/syscall_32.tbl#L358) | `i386` | `clock_adjtime` | `sys_clock_adjtime32` | Destino declarado |
| SC-32-344 | [344](../original/arch/x86/entry/syscalls/syscall_32.tbl#L359) | `i386` | `syncfs` | `sys_syncfs` | Destino declarado |
| SC-32-345 | [345](../original/arch/x86/entry/syscalls/syscall_32.tbl#L360) | `i386` | `sendmmsg` | `sys_sendmmsg` `compat_sys_sendmmsg` | Destino declarado |
| SC-32-346 | [346](../original/arch/x86/entry/syscalls/syscall_32.tbl#L361) | `i386` | `setns` | `sys_setns` | Destino declarado |
| SC-32-347 | [347](../original/arch/x86/entry/syscalls/syscall_32.tbl#L362) | `i386` | `process_vm_readv` | `sys_process_vm_readv` | Destino declarado |
| SC-32-348 | [348](../original/arch/x86/entry/syscalls/syscall_32.tbl#L363) | `i386` | `process_vm_writev` | `sys_process_vm_writev` | Destino declarado |
| SC-32-349 | [349](../original/arch/x86/entry/syscalls/syscall_32.tbl#L364) | `i386` | `kcmp` | `sys_kcmp` | Destino declarado |
| SC-32-350 | [350](../original/arch/x86/entry/syscalls/syscall_32.tbl#L365) | `i386` | `finit_module` | `sys_finit_module` | Destino declarado |
| SC-32-351 | [351](../original/arch/x86/entry/syscalls/syscall_32.tbl#L366) | `i386` | `sched_setattr` | `sys_sched_setattr` | Destino declarado |
| SC-32-352 | [352](../original/arch/x86/entry/syscalls/syscall_32.tbl#L367) | `i386` | `sched_getattr` | `sys_sched_getattr` | Destino declarado |
| SC-32-353 | [353](../original/arch/x86/entry/syscalls/syscall_32.tbl#L368) | `i386` | `renameat2` | `sys_renameat2` | Destino declarado |
| SC-32-354 | [354](../original/arch/x86/entry/syscalls/syscall_32.tbl#L369) | `i386` | `seccomp` | `sys_seccomp` | Destino declarado |
| SC-32-355 | [355](../original/arch/x86/entry/syscalls/syscall_32.tbl#L370) | `i386` | `getrandom` | `sys_getrandom` | Destino declarado |
| SC-32-356 | [356](../original/arch/x86/entry/syscalls/syscall_32.tbl#L371) | `i386` | `memfd_create` | `sys_memfd_create` | Destino declarado |
| SC-32-357 | [357](../original/arch/x86/entry/syscalls/syscall_32.tbl#L372) | `i386` | `bpf` | `sys_bpf` | Destino declarado |
| SC-32-358 | [358](../original/arch/x86/entry/syscalls/syscall_32.tbl#L373) | `i386` | `execveat` | `sys_execveat` `compat_sys_execveat` | Destino declarado |
| SC-32-359 | [359](../original/arch/x86/entry/syscalls/syscall_32.tbl#L374) | `i386` | `socket` | `sys_socket` | Destino declarado |
| SC-32-360 | [360](../original/arch/x86/entry/syscalls/syscall_32.tbl#L375) | `i386` | `socketpair` | `sys_socketpair` | Destino declarado |
| SC-32-361 | [361](../original/arch/x86/entry/syscalls/syscall_32.tbl#L376) | `i386` | `bind` | `sys_bind` | Destino declarado |
| SC-32-362 | [362](../original/arch/x86/entry/syscalls/syscall_32.tbl#L377) | `i386` | `connect` | `sys_connect` | Destino declarado |
| SC-32-363 | [363](../original/arch/x86/entry/syscalls/syscall_32.tbl#L378) | `i386` | `listen` | `sys_listen` | Destino declarado |
| SC-32-364 | [364](../original/arch/x86/entry/syscalls/syscall_32.tbl#L379) | `i386` | `accept4` | `sys_accept4` | Destino declarado |
| SC-32-365 | [365](../original/arch/x86/entry/syscalls/syscall_32.tbl#L380) | `i386` | `getsockopt` | `sys_getsockopt` `sys_getsockopt` | Destino declarado |
| SC-32-366 | [366](../original/arch/x86/entry/syscalls/syscall_32.tbl#L381) | `i386` | `setsockopt` | `sys_setsockopt` `sys_setsockopt` | Destino declarado |
| SC-32-367 | [367](../original/arch/x86/entry/syscalls/syscall_32.tbl#L382) | `i386` | `getsockname` | `sys_getsockname` | Destino declarado |
| SC-32-368 | [368](../original/arch/x86/entry/syscalls/syscall_32.tbl#L383) | `i386` | `getpeername` | `sys_getpeername` | Destino declarado |
| SC-32-369 | [369](../original/arch/x86/entry/syscalls/syscall_32.tbl#L384) | `i386` | `sendto` | `sys_sendto` | Destino declarado |
| SC-32-370 | [370](../original/arch/x86/entry/syscalls/syscall_32.tbl#L385) | `i386` | `sendmsg` | `sys_sendmsg` `compat_sys_sendmsg` | Destino declarado |
| SC-32-371 | [371](../original/arch/x86/entry/syscalls/syscall_32.tbl#L386) | `i386` | `recvfrom` | `sys_recvfrom` `compat_sys_recvfrom` | Destino declarado |
| SC-32-372 | [372](../original/arch/x86/entry/syscalls/syscall_32.tbl#L387) | `i386` | `recvmsg` | `sys_recvmsg` `compat_sys_recvmsg` | Destino declarado |
| SC-32-373 | [373](../original/arch/x86/entry/syscalls/syscall_32.tbl#L388) | `i386` | `shutdown` | `sys_shutdown` | Destino declarado |
| SC-32-374 | [374](../original/arch/x86/entry/syscalls/syscall_32.tbl#L389) | `i386` | `userfaultfd` | `sys_userfaultfd` | Destino declarado |
| SC-32-375 | [375](../original/arch/x86/entry/syscalls/syscall_32.tbl#L390) | `i386` | `membarrier` | `sys_membarrier` | Destino declarado |
| SC-32-376 | [376](../original/arch/x86/entry/syscalls/syscall_32.tbl#L391) | `i386` | `mlock2` | `sys_mlock2` | Destino declarado |
| SC-32-377 | [377](../original/arch/x86/entry/syscalls/syscall_32.tbl#L392) | `i386` | `copy_file_range` | `sys_copy_file_range` | Destino declarado |
| SC-32-378 | [378](../original/arch/x86/entry/syscalls/syscall_32.tbl#L393) | `i386` | `preadv2` | `sys_preadv2` `compat_sys_preadv2` | Destino declarado |
| SC-32-379 | [379](../original/arch/x86/entry/syscalls/syscall_32.tbl#L394) | `i386` | `pwritev2` | `sys_pwritev2` `compat_sys_pwritev2` | Destino declarado |
| SC-32-380 | [380](../original/arch/x86/entry/syscalls/syscall_32.tbl#L395) | `i386` | `pkey_mprotect` | `sys_pkey_mprotect` | Destino declarado |
| SC-32-381 | [381](../original/arch/x86/entry/syscalls/syscall_32.tbl#L396) | `i386` | `pkey_alloc` | `sys_pkey_alloc` | Destino declarado |
| SC-32-382 | [382](../original/arch/x86/entry/syscalls/syscall_32.tbl#L397) | `i386` | `pkey_free` | `sys_pkey_free` | Destino declarado |
| SC-32-383 | [383](../original/arch/x86/entry/syscalls/syscall_32.tbl#L398) | `i386` | `statx` | `sys_statx` | Destino declarado |
| SC-32-384 | [384](../original/arch/x86/entry/syscalls/syscall_32.tbl#L399) | `i386` | `arch_prctl` | `sys_arch_prctl` | Destino declarado |
| SC-32-385 | [385](../original/arch/x86/entry/syscalls/syscall_32.tbl#L400) | `i386` | `io_pgetevents` | `sys_io_pgetevents_time32` `compat_sys_io_pgetevents` | Destino declarado |
| SC-32-386 | [386](../original/arch/x86/entry/syscalls/syscall_32.tbl#L401) | `i386` | `rseq` | `sys_rseq` | Destino declarado |
| SC-32-393 | [393](../original/arch/x86/entry/syscalls/syscall_32.tbl#L402) | `i386` | `semget` | `sys_semget` | Destino declarado |
| SC-32-394 | [394](../original/arch/x86/entry/syscalls/syscall_32.tbl#L403) | `i386` | `semctl` | `sys_semctl` `compat_sys_semctl` | Destino declarado |
| SC-32-395 | [395](../original/arch/x86/entry/syscalls/syscall_32.tbl#L404) | `i386` | `shmget` | `sys_shmget` | Destino declarado |
| SC-32-396 | [396](../original/arch/x86/entry/syscalls/syscall_32.tbl#L405) | `i386` | `shmctl` | `sys_shmctl` `compat_sys_shmctl` | Destino declarado |
| SC-32-397 | [397](../original/arch/x86/entry/syscalls/syscall_32.tbl#L406) | `i386` | `shmat` | `sys_shmat` `compat_sys_shmat` | Destino declarado |
| SC-32-398 | [398](../original/arch/x86/entry/syscalls/syscall_32.tbl#L407) | `i386` | `shmdt` | `sys_shmdt` | Destino declarado |
| SC-32-399 | [399](../original/arch/x86/entry/syscalls/syscall_32.tbl#L408) | `i386` | `msgget` | `sys_msgget` | Destino declarado |
| SC-32-400 | [400](../original/arch/x86/entry/syscalls/syscall_32.tbl#L409) | `i386` | `msgsnd` | `sys_msgsnd` `compat_sys_msgsnd` | Destino declarado |
| SC-32-401 | [401](../original/arch/x86/entry/syscalls/syscall_32.tbl#L410) | `i386` | `msgrcv` | `sys_msgrcv` `compat_sys_msgrcv` | Destino declarado |
| SC-32-402 | [402](../original/arch/x86/entry/syscalls/syscall_32.tbl#L411) | `i386` | `msgctl` | `sys_msgctl` `compat_sys_msgctl` | Destino declarado |
| SC-32-403 | [403](../original/arch/x86/entry/syscalls/syscall_32.tbl#L412) | `i386` | `clock_gettime64` | `sys_clock_gettime` | Destino declarado |
| SC-32-404 | [404](../original/arch/x86/entry/syscalls/syscall_32.tbl#L413) | `i386` | `clock_settime64` | `sys_clock_settime` | Destino declarado |
| SC-32-405 | [405](../original/arch/x86/entry/syscalls/syscall_32.tbl#L414) | `i386` | `clock_adjtime64` | `sys_clock_adjtime` | Destino declarado |
| SC-32-406 | [406](../original/arch/x86/entry/syscalls/syscall_32.tbl#L415) | `i386` | `clock_getres_time64` | `sys_clock_getres` | Destino declarado |
| SC-32-407 | [407](../original/arch/x86/entry/syscalls/syscall_32.tbl#L416) | `i386` | `clock_nanosleep_time64` | `sys_clock_nanosleep` | Destino declarado |
| SC-32-408 | [408](../original/arch/x86/entry/syscalls/syscall_32.tbl#L417) | `i386` | `timer_gettime64` | `sys_timer_gettime` | Destino declarado |
| SC-32-409 | [409](../original/arch/x86/entry/syscalls/syscall_32.tbl#L418) | `i386` | `timer_settime64` | `sys_timer_settime` | Destino declarado |
| SC-32-410 | [410](../original/arch/x86/entry/syscalls/syscall_32.tbl#L419) | `i386` | `timerfd_gettime64` | `sys_timerfd_gettime` | Destino declarado |
| SC-32-411 | [411](../original/arch/x86/entry/syscalls/syscall_32.tbl#L420) | `i386` | `timerfd_settime64` | `sys_timerfd_settime` | Destino declarado |
| SC-32-412 | [412](../original/arch/x86/entry/syscalls/syscall_32.tbl#L421) | `i386` | `utimensat_time64` | `sys_utimensat` | Destino declarado |
| SC-32-413 | [413](../original/arch/x86/entry/syscalls/syscall_32.tbl#L422) | `i386` | `pselect6_time64` | `sys_pselect6` `compat_sys_pselect6_time64` | Destino declarado |
| SC-32-414 | [414](../original/arch/x86/entry/syscalls/syscall_32.tbl#L423) | `i386` | `ppoll_time64` | `sys_ppoll` `compat_sys_ppoll_time64` | Destino declarado |
| SC-32-416 | [416](../original/arch/x86/entry/syscalls/syscall_32.tbl#L424) | `i386` | `io_pgetevents_time64` | `sys_io_pgetevents` `compat_sys_io_pgetevents_time64` | Destino declarado |
| SC-32-417 | [417](../original/arch/x86/entry/syscalls/syscall_32.tbl#L425) | `i386` | `recvmmsg_time64` | `sys_recvmmsg` `compat_sys_recvmmsg_time64` | Destino declarado |
| SC-32-418 | [418](../original/arch/x86/entry/syscalls/syscall_32.tbl#L426) | `i386` | `mq_timedsend_time64` | `sys_mq_timedsend` | Destino declarado |
| SC-32-419 | [419](../original/arch/x86/entry/syscalls/syscall_32.tbl#L427) | `i386` | `mq_timedreceive_time64` | `sys_mq_timedreceive` | Destino declarado |
| SC-32-420 | [420](../original/arch/x86/entry/syscalls/syscall_32.tbl#L428) | `i386` | `semtimedop_time64` | `sys_semtimedop` | Destino declarado |
| SC-32-421 | [421](../original/arch/x86/entry/syscalls/syscall_32.tbl#L429) | `i386` | `rt_sigtimedwait_time64` | `sys_rt_sigtimedwait` `compat_sys_rt_sigtimedwait_time64` | Destino declarado |
| SC-32-422 | [422](../original/arch/x86/entry/syscalls/syscall_32.tbl#L430) | `i386` | `futex_time64` | `sys_futex` | Destino declarado |
| SC-32-423 | [423](../original/arch/x86/entry/syscalls/syscall_32.tbl#L431) | `i386` | `sched_rr_get_interval_time64` | `sys_sched_rr_get_interval` | Destino declarado |
| SC-32-424 | [424](../original/arch/x86/entry/syscalls/syscall_32.tbl#L432) | `i386` | `pidfd_send_signal` | `sys_pidfd_send_signal` | Destino declarado |
| SC-32-425 | [425](../original/arch/x86/entry/syscalls/syscall_32.tbl#L433) | `i386` | `io_uring_setup` | `sys_io_uring_setup` | Destino declarado |
| SC-32-426 | [426](../original/arch/x86/entry/syscalls/syscall_32.tbl#L434) | `i386` | `io_uring_enter` | `sys_io_uring_enter` | Destino declarado |
| SC-32-427 | [427](../original/arch/x86/entry/syscalls/syscall_32.tbl#L435) | `i386` | `io_uring_register` | `sys_io_uring_register` | Destino declarado |
| SC-32-428 | [428](../original/arch/x86/entry/syscalls/syscall_32.tbl#L436) | `i386` | `open_tree` | `sys_open_tree` | Destino declarado |
| SC-32-429 | [429](../original/arch/x86/entry/syscalls/syscall_32.tbl#L437) | `i386` | `move_mount` | `sys_move_mount` | Destino declarado |
| SC-32-430 | [430](../original/arch/x86/entry/syscalls/syscall_32.tbl#L438) | `i386` | `fsopen` | `sys_fsopen` | Destino declarado |
| SC-32-431 | [431](../original/arch/x86/entry/syscalls/syscall_32.tbl#L439) | `i386` | `fsconfig` | `sys_fsconfig` | Destino declarado |
| SC-32-432 | [432](../original/arch/x86/entry/syscalls/syscall_32.tbl#L440) | `i386` | `fsmount` | `sys_fsmount` | Destino declarado |
| SC-32-433 | [433](../original/arch/x86/entry/syscalls/syscall_32.tbl#L441) | `i386` | `fspick` | `sys_fspick` | Destino declarado |
| SC-32-434 | [434](../original/arch/x86/entry/syscalls/syscall_32.tbl#L442) | `i386` | `pidfd_open` | `sys_pidfd_open` | Destino declarado |
| SC-32-435 | [435](../original/arch/x86/entry/syscalls/syscall_32.tbl#L443) | `i386` | `clone3` | `sys_clone3` | Destino declarado |
| SC-32-436 | [436](../original/arch/x86/entry/syscalls/syscall_32.tbl#L444) | `i386` | `close_range` | `sys_close_range` | Destino declarado |
| SC-32-437 | [437](../original/arch/x86/entry/syscalls/syscall_32.tbl#L445) | `i386` | `openat2` | `sys_openat2` | Destino declarado |
| SC-32-438 | [438](../original/arch/x86/entry/syscalls/syscall_32.tbl#L446) | `i386` | `pidfd_getfd` | `sys_pidfd_getfd` | Destino declarado |
| SC-32-439 | [439](../original/arch/x86/entry/syscalls/syscall_32.tbl#L447) | `i386` | `faccessat2` | `sys_faccessat2` | Destino declarado |
| SC-32-440 | [440](../original/arch/x86/entry/syscalls/syscall_32.tbl#L448) | `i386` | `process_madvise` | `sys_process_madvise` | Destino declarado |
| SC-32-441 | [441](../original/arch/x86/entry/syscalls/syscall_32.tbl#L449) | `i386` | `epoll_pwait2` | `sys_epoll_pwait2` `compat_sys_epoll_pwait2` | Destino declarado |
| SC-32-442 | [442](../original/arch/x86/entry/syscalls/syscall_32.tbl#L450) | `i386` | `mount_setattr` | `sys_mount_setattr` | Destino declarado |
| SC-32-443 | [443](../original/arch/x86/entry/syscalls/syscall_32.tbl#L451) | `i386` | `quotactl_fd` | `sys_quotactl_fd` | Destino declarado |
| SC-32-444 | [444](../original/arch/x86/entry/syscalls/syscall_32.tbl#L452) | `i386` | `landlock_create_ruleset` | `sys_landlock_create_ruleset` | Destino declarado |
| SC-32-445 | [445](../original/arch/x86/entry/syscalls/syscall_32.tbl#L453) | `i386` | `landlock_add_rule` | `sys_landlock_add_rule` | Destino declarado |
| SC-32-446 | [446](../original/arch/x86/entry/syscalls/syscall_32.tbl#L454) | `i386` | `landlock_restrict_self` | `sys_landlock_restrict_self` | Destino declarado |
| SC-32-447 | [447](../original/arch/x86/entry/syscalls/syscall_32.tbl#L455) | `i386` | `memfd_secret` | `sys_memfd_secret` | Destino declarado |
| SC-32-448 | [448](../original/arch/x86/entry/syscalls/syscall_32.tbl#L456) | `i386` | `process_mrelease` | `sys_process_mrelease` | Destino declarado |
| SC-32-449 | [449](../original/arch/x86/entry/syscalls/syscall_32.tbl#L457) | `i386` | `futex_waitv` | `sys_futex_waitv` | Destino declarado |
| SC-32-450 | [450](../original/arch/x86/entry/syscalls/syscall_32.tbl#L458) | `i386` | `set_mempolicy_home_node` | `sys_set_mempolicy_home_node` | Destino declarado |
| SC-32-451 | [451](../original/arch/x86/entry/syscalls/syscall_32.tbl#L459) | `i386` | `cachestat` | `sys_cachestat` | Destino declarado |
| SC-32-452 | [452](../original/arch/x86/entry/syscalls/syscall_32.tbl#L460) | `i386` | `fchmodat2` | `sys_fchmodat2` | Destino declarado |
| SC-32-453 | [453](../original/arch/x86/entry/syscalls/syscall_32.tbl#L461) | `i386` | `map_shadow_stack` | `sys_map_shadow_stack` | Destino declarado |
| SC-32-454 | [454](../original/arch/x86/entry/syscalls/syscall_32.tbl#L462) | `i386` | `futex_wake` | `sys_futex_wake` | Destino declarado |
| SC-32-455 | [455](../original/arch/x86/entry/syscalls/syscall_32.tbl#L463) | `i386` | `futex_wait` | `sys_futex_wait` | Destino declarado |
| SC-32-456 | [456](../original/arch/x86/entry/syscalls/syscall_32.tbl#L464) | `i386` | `futex_requeue` | `sys_futex_requeue` | Destino declarado |
| SC-32-457 | [457](../original/arch/x86/entry/syscalls/syscall_32.tbl#L465) | `i386` | `statmount` | `sys_statmount` | Destino declarado |
| SC-32-458 | [458](../original/arch/x86/entry/syscalls/syscall_32.tbl#L466) | `i386` | `listmount` | `sys_listmount` | Destino declarado |
| SC-32-459 | [459](../original/arch/x86/entry/syscalls/syscall_32.tbl#L467) | `i386` | `lsm_get_self_attr` | `sys_lsm_get_self_attr` | Destino declarado |
| SC-32-460 | [460](../original/arch/x86/entry/syscalls/syscall_32.tbl#L468) | `i386` | `lsm_set_self_attr` | `sys_lsm_set_self_attr` | Destino declarado |
| SC-32-461 | [461](../original/arch/x86/entry/syscalls/syscall_32.tbl#L469) | `i386` | `lsm_list_modules` | `sys_lsm_list_modules` | Destino declarado |
| SC-32-462 | [462](../original/arch/x86/entry/syscalls/syscall_32.tbl#L470) | `i386` | `mseal` | `sys_mseal` | Destino declarado |
| SC-32-463 | [463](../original/arch/x86/entry/syscalls/syscall_32.tbl#L471) | `i386` | `setxattrat` | `sys_setxattrat` | Destino declarado |
| SC-32-464 | [464](../original/arch/x86/entry/syscalls/syscall_32.tbl#L472) | `i386` | `getxattrat` | `sys_getxattrat` | Destino declarado |
| SC-32-465 | [465](../original/arch/x86/entry/syscalls/syscall_32.tbl#L473) | `i386` | `listxattrat` | `sys_listxattrat` | Destino declarado |
| SC-32-466 | [466](../original/arch/x86/entry/syscalls/syscall_32.tbl#L474) | `i386` | `removexattrat` | `sys_removexattrat` | Destino declarado |
| SC-32-467 | [467](../original/arch/x86/entry/syscalls/syscall_32.tbl#L475) | `i386` | `open_tree_attr` | `sys_open_tree_attr` | Destino declarado |
| SC-32-468 | [468](../original/arch/x86/entry/syscalls/syscall_32.tbl#L476) | `i386` | `file_getattr` | `sys_file_getattr` | Destino declarado |
| SC-32-469 | [469](../original/arch/x86/entry/syscalls/syscall_32.tbl#L477) | `i386` | `file_setattr` | `sys_file_setattr` | Destino declarado |

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
