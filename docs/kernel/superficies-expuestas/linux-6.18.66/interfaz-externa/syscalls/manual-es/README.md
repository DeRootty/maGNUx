# Biblioteca española de Linux man-pages 6.20

> [Catálogo de syscalls x86](../README.md) · [Interfaz externa](../../README.md) · [Fuentes](../fuentes-man-pages.md) · [Constantes y tipos](../constantes-tipos.md) · [Método y trazabilidad](metodo.md) · [Cotejo semántico y correcciones](auditoria-semantica/README.md)

**Edición no oficial, 17-12-2026.** Contiene todas las 260 páginas canónicas localizadas para el catálogo de syscalls x86 y las 241 adicionales a las que remiten las entradas de constantes/tipos. No se duplican páginas por aliases ni las siete traducciones previas. Las 494 páginas nuevas se incorporaron como traducciones automáticas de texto completo; su estado de cotejo actual figura abajo. Todas las páginas siguen pendientes de revisión humana; no se certifica su comportamiento ni que el manual de Linux abarque todas las interfaces del kernel.

**Estado del cotejo (20-12-2026)** [427 de 501 páginas cotejadas directamente en su totalidad](auditoria-semantica/cotejo-directo.md). Quedan 74 pendientes de este nivel de cotejo. El [cribado anterior](auditoria-semantica/README.md) comparó automáticamente 501 páginas y documentó 206 pasajes corregidos en 104 páginas. Revisión humana y validación de ejecución pendientes.

## Páginas relacionadas con las syscalls (260)

| Página | Original | Estado |
|---|---|---|
| [_llseek.2](_llseek.md) | [roff](original/_llseek.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [accept.2](accept.md) | [roff](original/accept.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [access.2](access.md) | [roff](original/access.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [acct.2](acct.md) | [roff](original/acct.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [add_key.2](add_key.md) | [roff](original/add_key.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [adjtimex.2](adjtimex.md) | [roff](original/adjtimex.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [alarm.2](alarm.md) | [roff](original/alarm.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [arch_prctl.2](arch_prctl.md) | [roff](original/arch_prctl.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [bdflush.2](bdflush.md) | [roff](original/bdflush.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [bind.2](bind.md) | [roff](original/bind.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [bpf.2](bpf.md) | [roff](original/bpf.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [brk.2](brk.md) | [roff](original/brk.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [cachestat.2](cachestat.md) | [roff](original/cachestat.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [capget.2](capget.md) | [roff](original/capget.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [chdir.2](chdir.md) | [roff](original/chdir.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [chmod.2](chmod.md) | [roff](original/chmod.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [chown.2](chown.md) | [roff](original/chown.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [chroot.2](chroot.md) | [roff](original/chroot.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [clock_getres.2](clock_getres.md) | [roff](original/clock_getres.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [clock_nanosleep.2](clock_nanosleep.md) | [roff](original/clock_nanosleep.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [clone.2](clone.md) | [roff](original/clone.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [close.2](close.md) | [roff](original/close.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [close_range.2](close_range.md) | [roff](original/close_range.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [connect.2](connect.md) | [roff](original/connect.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [copy_file_range.2](copy_file_range.md) | [roff](original/copy_file_range.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [create_module.2](create_module.md) | [roff](original/create_module.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [delete_module.2](delete_module.md) | [roff](original/delete_module.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [dup.2](dup.md) | [roff](original/dup.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [epoll_create.2](epoll_create.md) | [roff](original/epoll_create.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [epoll_ctl.2](epoll_ctl.md) | [roff](original/epoll_ctl.2) | Borrador automático íntegro |
| [epoll_wait.2](epoll_wait.md) | [roff](original/epoll_wait.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [eventfd.2](eventfd.md) | [roff](original/eventfd.2) | Borrador íntegro; 3 pasajes corregidos en cotejo parcial |
| [execve.2](execve.md) | [roff](original/execve.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [execveat.2](execveat.md) | [roff](original/execveat.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [exit.2](exit.md) | [roff](original/exit.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [exit_group.2](exit_group.md) | [roff](original/exit_group.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [fallocate.2](fallocate.md) | [roff](original/fallocate.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [fanotify_init.2](fanotify_init.md) | [roff](original/fanotify_init.2) | Borrador íntegro; 2 pasajes corregidos en cotejo parcial |
| [fanotify_mark.2](fanotify_mark.md) | [roff](original/fanotify_mark.2) | Borrador íntegro; 3 pasajes corregidos en cotejo parcial |
| [fcntl.2](fcntl.md) | [roff](original/fcntl.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [flock.2](flock.md) | [roff](original/flock.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [fork.2](fork.md) | [roff](original/fork.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [fsconfig.2](fsconfig.md) | [roff](original/fsconfig.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [fsmount.2](fsmount.md) | [roff](original/fsmount.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [fsopen.2](fsopen.md) | [roff](original/fsopen.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [fspick.2](fspick.md) | [roff](original/fspick.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [fsync.2](fsync.md) | [roff](original/fsync.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [futex.2](futex.md) | [roff](original/futex.2) | Borrador automático íntegro |
| [futex_waitv.2](futex_waitv.md) | [roff](original/futex_waitv.2) | Borrador íntegro; 2 pasajes corregidos en cotejo parcial |
| [futimesat.2](futimesat.md) | [roff](original/futimesat.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [get_kernel_syms.2](get_kernel_syms.md) | [roff](original/get_kernel_syms.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [get_mempolicy.2](get_mempolicy.md) | [roff](original/get_mempolicy.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [get_robust_list.2](get_robust_list.md) | [roff](original/get_robust_list.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getcpu.2](getcpu.md) | [roff](original/getcpu.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getdents.2](getdents.md) | [roff](original/getdents.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getdomainname.2](getdomainname.md) | [roff](original/getdomainname.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getgid.2](getgid.md) | [roff](original/getgid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getgroups.2](getgroups.md) | [roff](original/getgroups.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [gethostname.2](gethostname.md) | [roff](original/gethostname.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getitimer.2](getitimer.md) | [roff](original/getitimer.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getpeername.2](getpeername.md) | [roff](original/getpeername.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getpid.2](getpid.md) | [roff](original/getpid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getpriority.2](getpriority.md) | [roff](original/getpriority.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getrandom.2](getrandom.md) | [roff](original/getrandom.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getresuid.2](getresuid.md) | [roff](original/getresuid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getrlimit.2](getrlimit.md) | [roff](original/getrlimit.2) | Borrador íntegro; 2 pasajes corregidos en cotejo parcial |
| [getrusage.2](getrusage.md) | [roff](original/getrusage.2) | Borrador automático íntegro |
| [getsid.2](getsid.md) | [roff](original/getsid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getsockname.2](getsockname.md) | [roff](original/getsockname.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getsockopt.2](getsockopt.md) | [roff](original/getsockopt.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [gettid.2](gettid.md) | [roff](original/gettid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [gettimeofday.2](gettimeofday.md) | [roff](original/gettimeofday.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getuid.2](getuid.md) | [roff](original/getuid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getxattr.2](getxattr.md) | [roff](original/getxattr.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [idle.2](idle.md) | [roff](original/idle.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [init_module.2](init_module.md) | [roff](original/init_module.2) | Borrador automático íntegro |
| [inotify_add_watch.2](inotify_add_watch.md) | [roff](original/inotify_add_watch.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [inotify_init.2](inotify_init.md) | [roff](original/inotify_init.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [inotify_rm_watch.2](inotify_rm_watch.md) | [roff](original/inotify_rm_watch.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [io_cancel.2](io_cancel.md) | [roff](original/io_cancel.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [io_destroy.2](io_destroy.md) | [roff](original/io_destroy.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [io_getevents.2](io_getevents.md) | [roff](original/io_getevents.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [io_setup.2](io_setup.md) | [roff](original/io_setup.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [io_submit.2](io_submit.md) | [roff](original/io_submit.2) | Borrador automático íntegro |
| [ioctl.2](ioctl.md) | [roff](original/ioctl.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [ioperm.2](ioperm.md) | [roff](original/ioperm.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [iopl.2](iopl.md) | [roff](original/iopl.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [ioprio_set.2](ioprio_set.md) | [roff](original/ioprio_set.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [ipc.2](ipc.md) | [roff](original/ipc.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [kcmp.2](kcmp.md) | [roff](original/kcmp.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [kexec_load.2](kexec_load.md) | [roff](original/kexec_load.2) | Borrador automático íntegro |
| [keyctl.2](keyctl.md) | [roff](original/keyctl.2) | Borrador automático íntegro |
| [kill.2](kill.md) | [roff](original/kill.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [landlock_add_rule.2](landlock_add_rule.md) | [roff](original/landlock_add_rule.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [landlock_create_ruleset.2](landlock_create_ruleset.md) | [roff](original/landlock_create_ruleset.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [landlock_restrict_self.2](landlock_restrict_self.md) | [roff](original/landlock_restrict_self.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [link.2](link.md) | [roff](original/link.2) | Borrador automático íntegro |
| [listen.2](listen.md) | [roff](original/listen.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [listmount.2](listmount.md) | [roff](original/listmount.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [listxattr.2](listxattr.md) | [roff](original/listxattr.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [lookup_dcookie.2](lookup_dcookie.md) | [roff](original/lookup_dcookie.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [lseek.2](lseek.md) | [roff](original/lseek.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [madvise.2](madvise.md) | [roff](original/madvise.2) | Borrador íntegro; 4 pasajes corregidos en cotejo parcial |
| [mbind.2](mbind.md) | [roff](original/mbind.2) | Borrador íntegro; 2 pasajes corregidos en cotejo parcial |
| [membarrier.2](membarrier.md) | [roff](original/membarrier.2) | Borrador automático íntegro |
| [memfd_create.2](memfd_create.md) | [roff](original/memfd_create.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [memfd_secret.2](memfd_secret.md) | [roff](original/memfd_secret.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [migrate_pages.2](migrate_pages.md) | [roff](original/migrate_pages.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mincore.2](mincore.md) | [roff](original/mincore.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mkdir.2](mkdir.md) | [roff](original/mkdir.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mknod.2](mknod.md) | [roff](original/mknod.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mlock.2](mlock.md) | [roff](original/mlock.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [mmap.2](mmap.md) | [roff](original/mmap.2) | Borrador íntegro; 6 pasajes corregidos en cotejo parcial |
| [mmap2.2](mmap2.md) | [roff](original/mmap2.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [modify_ldt.2](modify_ldt.md) | [roff](original/modify_ldt.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mount.2](mount.md) | [roff](original/mount.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mount_setattr.2](mount_setattr.md) | [roff](original/mount_setattr.2) | Borrador íntegro; 5 pasajes corregidos en cotejo parcial |
| [move_mount.2](move_mount.md) | [roff](original/move_mount.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [move_pages.2](move_pages.md) | [roff](original/move_pages.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [mprotect.2](mprotect.md) | [roff](original/mprotect.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [mq_getsetattr.2](mq_getsetattr.md) | [roff](original/mq_getsetattr.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mremap.2](mremap.md) | [roff](original/mremap.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [msgctl.2](msgctl.md) | [roff](original/msgctl.2) | Borrador automático íntegro |
| [msgget.2](msgget.md) | [roff](original/msgget.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [msgop.2](msgop.md) | [roff](original/msgop.2) | Borrador íntegro; 3 pasajes corregidos en cotejo parcial |
| [msync.2](msync.md) | [roff](original/msync.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [nanosleep.2](nanosleep.md) | [roff](original/nanosleep.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [nfsservctl.2](nfsservctl.md) | [roff](original/nfsservctl.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [nice.2](nice.md) | [roff](original/nice.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [open.2](open.md) | [roff](original/open.2) | Borrador íntegro; 4 pasajes corregidos en cotejo parcial |
| [open_by_handle_at.2](open_by_handle_at.md) | [roff](original/open_by_handle_at.2) | Borrador íntegro; 2 pasajes corregidos en cotejo parcial |
| [open_tree.2](open_tree.md) | [roff](original/open_tree.2) | Borrador automático íntegro |
| [openat2.2](openat2.md) | [roff](original/openat2.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [pause.2](pause.md) | [roff](original/pause.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [perf_event_open.2](perf_event_open.md) | [roff](original/perf_event_open.2) | Borrador íntegro; 11 pasajes corregidos en cotejo parcial |
| [personality.2](personality.md) | [roff](original/personality.2) | Borrador automático íntegro |
| [pidfd_getfd.2](pidfd_getfd.md) | [roff](original/pidfd_getfd.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [pidfd_open.2](pidfd_open.md) | [roff](original/pidfd_open.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [pidfd_send_signal.2](pidfd_send_signal.md) | [roff](original/pidfd_send_signal.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [pipe.2](pipe.md) | [roff](original/pipe.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [pivot_root.2](pivot_root.md) | [roff](original/pivot_root.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [pkey_alloc.2](pkey_alloc.md) | [roff](original/pkey_alloc.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [poll.2](poll.md) | [roff](original/poll.2) | Borrador automático íntegro |
| [posix_fadvise.2](posix_fadvise.md) | [roff](original/posix_fadvise.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [prctl.2](prctl.md) | [roff](original/prctl.2) | Borrador automático íntegro |
| [pread.2](pread.md) | [roff](original/pread.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [process_madvise.2](process_madvise.md) | [roff](original/process_madvise.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [process_vm_readv.2](process_vm_readv.md) | [roff](original/process_vm_readv.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [ptrace.2](ptrace.md) | [roff](original/ptrace.2) | Borrador íntegro; 4 pasajes corregidos en cotejo parcial |
| [query_module.2](query_module.md) | [roff](original/query_module.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [quotactl.2](quotactl.md) | [roff](original/quotactl.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [read.2](read.md) | [roff](original/read.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [readahead.2](readahead.md) | [roff](original/readahead.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [readdir.2](readdir.md) | [roff](original/readdir.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [readlink.2](readlink.md) | [roff](original/readlink.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [readv.2](readv.md) | [roff](original/readv.2) | Borrador automático íntegro |
| [reboot.2](reboot.md) | [roff](original/reboot.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [recv.2](recv.md) | [roff](original/recv.2) | Borrador íntegro; 4 pasajes corregidos en cotejo parcial |
| [recvmmsg.2](recvmmsg.md) | [roff](original/recvmmsg.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [remap_file_pages.2](remap_file_pages.md) | [roff](original/remap_file_pages.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [removexattr.2](removexattr.md) | [roff](original/removexattr.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [rename.2](rename.md) | [roff](original/rename.2) | Borrador automático íntegro |
| [request_key.2](request_key.md) | [roff](original/request_key.2) | Borrador automático íntegro |
| [restart_syscall.2](restart_syscall.md) | [roff](original/restart_syscall.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [rmdir.2](rmdir.md) | [roff](original/rmdir.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [rt_sigqueueinfo.2](rt_sigqueueinfo.md) | [roff](original/rt_sigqueueinfo.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sched_get_priority_max.2](sched_get_priority_max.md) | [roff](original/sched_get_priority_max.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sched_rr_get_interval.2](sched_rr_get_interval.md) | [roff](original/sched_rr_get_interval.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sched_setaffinity.2](sched_setaffinity.md) | [roff](original/sched_setaffinity.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sched_setattr.2](sched_setattr.md) | [roff](original/sched_setattr.2) | Borrador automático íntegro |
| [sched_setparam.2](sched_setparam.md) | [roff](original/sched_setparam.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sched_setscheduler.2](sched_setscheduler.md) | [roff](original/sched_setscheduler.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sched_yield.2](sched_yield.md) | [roff](original/sched_yield.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [seccomp.2](seccomp.md) | [roff](original/seccomp.2) | Borrador íntegro; 3 pasajes corregidos en cotejo parcial |
| [select.2](select.md) | [roff](original/select.2) | Borrador automático íntegro |
| [semctl.2](semctl.md) | [roff](original/semctl.2) | Borrador íntegro; 3 pasajes corregidos en cotejo parcial |
| [semget.2](semget.md) | [roff](original/semget.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [semop.2](semop.md) | [roff](original/semop.2) | Borrador automático íntegro |
| [send.2](send.md) | [roff](original/send.2) | Borrador íntegro; 2 pasajes corregidos en cotejo parcial |
| [sendfile.2](sendfile.md) | [roff](original/sendfile.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sendmmsg.2](sendmmsg.md) | [roff](original/sendmmsg.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [set_mempolicy.2](set_mempolicy.md) | [roff](original/set_mempolicy.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [set_thread_area.2](set_thread_area.md) | [roff](original/set_thread_area.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [set_tid_address.2](set_tid_address.md) | [roff](original/set_tid_address.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setfsgid.2](setfsgid.md) | [roff](original/setfsgid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setfsuid.2](setfsuid.md) | [roff](original/setfsuid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setgid.2](setgid.md) | [roff](original/setgid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setns.2](setns.md) | [roff](original/setns.2) | Borrador automático íntegro |
| [setpgid.2](setpgid.md) | [roff](original/setpgid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setresuid.2](setresuid.md) | [roff](original/setresuid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setreuid.2](setreuid.md) | [roff](original/setreuid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setsid.2](setsid.md) | [roff](original/setsid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setuid.2](setuid.md) | [roff](original/setuid.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [setxattr.2](setxattr.md) | [roff](original/setxattr.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sgetmask.2](sgetmask.md) | [roff](original/sgetmask.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [shmctl.2](shmctl.md) | [roff](original/shmctl.2) | Borrador automático íntegro |
| [shmget.2](shmget.md) | [roff](original/shmget.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [shmop.2](shmop.md) | [roff](original/shmop.2) | Borrador íntegro; 2 pasajes corregidos en cotejo parcial |
| [shutdown.2](shutdown.md) | [roff](original/shutdown.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sigaction.2](sigaction.md) | [roff](original/sigaction.2) | Borrador íntegro; 14 pasajes corregidos en cotejo parcial |
| [sigaltstack.2](sigaltstack.md) | [roff](original/sigaltstack.2) | Borrador automático íntegro |
| [signal.2](signal.md) | [roff](original/signal.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [signalfd.2](signalfd.md) | [roff](original/signalfd.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [sigpending.2](sigpending.md) | [roff](original/sigpending.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sigprocmask.2](sigprocmask.md) | [roff](original/sigprocmask.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sigreturn.2](sigreturn.md) | [roff](original/sigreturn.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sigsuspend.2](sigsuspend.md) | [roff](original/sigsuspend.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sigwaitinfo.2](sigwaitinfo.md) | [roff](original/sigwaitinfo.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [socket.2](socket.md) | [roff](original/socket.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [socketcall.2](socketcall.md) | [roff](original/socketcall.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [socketpair.2](socketpair.md) | [roff](original/socketpair.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [splice.2](splice.md) | [roff](original/splice.2) | Cotejo directo completo por asistente, revisión humana pendiente |
| [stat.2](stat.md) | [roff](original/stat.2) | Borrador automático íntegro |
| [statfs.2](statfs.md) | [roff](original/statfs.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [statmount.2](statmount.md) | [roff](original/statmount.2) | Borrador automático íntegro |
| [statx.2](statx.md) | [roff](original/statx.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [stime.2](stime.md) | [roff](original/stime.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [swapon.2](swapon.md) | [roff](original/swapon.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [symlink.2](symlink.md) | [roff](original/symlink.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sync.2](sync.md) | [roff](original/sync.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sync_file_range.2](sync_file_range.md) | [roff](original/sync_file_range.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sysctl.2](sysctl.md) | [roff](original/sysctl.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sysfs.2](sysfs.md) | [roff](original/sysfs.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [sysinfo.2](sysinfo.md) | [roff](original/sysinfo.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [syslog.2](syslog.md) | [roff](original/syslog.2) | Borrador automático íntegro |
| [tee.2](tee.md) | [roff](original/tee.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [time.2](time.md) | [roff](original/time.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [timer_create.2](timer_create.md) | [roff](original/timer_create.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [timer_delete.2](timer_delete.md) | [roff](original/timer_delete.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [timer_getoverrun.2](timer_getoverrun.md) | [roff](original/timer_getoverrun.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [timer_settime.2](timer_settime.md) | [roff](original/timer_settime.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [timerfd_create.2](timerfd_create.md) | [roff](original/timerfd_create.2) | Borrador automático íntegro |
| [times.2](times.md) | [roff](original/times.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [tkill.2](tkill.md) | [roff](original/tkill.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [truncate.2](truncate.md) | [roff](original/truncate.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [umask.2](umask.md) | [roff](original/umask.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [umount.2](umount.md) | [roff](original/umount.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [uname.2](uname.md) | [roff](original/uname.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [unimplemented.2](unimplemented.md) | [roff](original/unimplemented.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [unlink.2](unlink.md) | [roff](original/unlink.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [unshare.2](unshare.md) | [roff](original/unshare.2) | Borrador íntegro; 2 pasajes corregidos en cotejo parcial |
| [uretprobe.2](uretprobe.md) | [roff](original/uretprobe.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [uselib.2](uselib.md) | [roff](original/uselib.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [userfaultfd.2](userfaultfd.md) | [roff](original/userfaultfd.2) | Borrador íntegro; 5 pasajes corregidos en cotejo parcial |
| [ustat.2](ustat.md) | [roff](original/ustat.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [utime.2](utime.md) | [roff](original/utime.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [utimensat.2](utimensat.md) | [roff](original/utimensat.2) | Borrador automático íntegro |
| [vfork.2](vfork.md) | [roff](original/vfork.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [vhangup.2](vhangup.md) | [roff](original/vhangup.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [vm86.2](vm86.md) | [roff](original/vm86.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [vmsplice.2](vmsplice.md) | [roff](original/vmsplice.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [wait.2](wait.md) | [roff](original/wait.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [wait4.2](wait4.md) | [roff](original/wait4.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [write.2](write.md) | [roff](original/write.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [getcwd.3](getcwd.md) | [roff](original/getcwd.3) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [mq_notify.3](mq_notify.md) | [roff](original/mq_notify.3) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mq_open.3](mq_open.md) | [roff](original/mq_open.3) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [mq_receive.3](mq_receive.md) | [roff](original/mq_receive.3) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mq_send.3](mq_send.md) | [roff](original/mq_send.3) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mq_unlink.3](mq_unlink.md) | [roff](original/mq_unlink.3) | Cotejo directo completo por asistente; revisión humana pendiente |

## Constantes y tipos: páginas adicionales (241)

| Página | Original | Estado |
|---|---|---|
| [fcntl_locking.2](fcntl_locking.md) | [roff](original/fcntl_locking.2) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [ioctl_eventpoll.2](ioctl_eventpoll.md) | [roff](original/ioctl_eventpoll.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [ioctl_fsmap.2](ioctl_fsmap.md) | [roff](original/ioctl_fsmap.2) | Borrador automático íntegro |
| [ioctl_kd.2](ioctl_kd.md) | [roff](original/ioctl_kd.2) | Borrador íntegro; 7 pasajes corregidos en cotejo parcial |
| [ioctl_vt.2](ioctl_vt.md) | [roff](original/ioctl_vt.2) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_DUPFD.2const](F_DUPFD.md) | [roff](original/F_DUPFD.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_GET_RW_HINT.2const](F_GET_RW_HINT.md) | [roff](original/F_GET_RW_HINT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_GET_SEALS.2const](F_GET_SEALS.md) | [roff](original/F_GET_SEALS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_GETDELEG.2const](F_GETDELEG.md) | [roff](original/F_GETDELEG.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_GETFD.2const](F_GETFD.md) | [roff](original/F_GETFD.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_GETFL.2const](F_GETFL.md) | [roff](original/F_GETFL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_GETLEASE.2const](F_GETLEASE.md) | [roff](original/F_GETLEASE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_GETPIPE_SZ.2const](F_GETPIPE_SZ.md) | [roff](original/F_GETPIPE_SZ.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [F_GETSIG.2const](F_GETSIG.md) | [roff](original/F_GETSIG.2const) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [F_NOTIFY.2const](F_NOTIFY.md) | [roff](original/F_NOTIFY.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FAT_IOCTL_GET_VOLUME_ID.2const](FAT_IOCTL_GET_VOLUME_ID.md) | [roff](original/FAT_IOCTL_GET_VOLUME_ID.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FAT_IOCTL_SET_ATTRIBUTES.2const](FAT_IOCTL_SET_ATTRIBUTES.md) | [roff](original/FAT_IOCTL_SET_ATTRIBUTES.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FICLONE.2const](FICLONE.md) | [roff](original/FICLONE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FIDEDUPERANGE.2const](FIDEDUPERANGE.md) | [roff](original/FIDEDUPERANGE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FIONREAD.2const](FIONREAD.md) | [roff](original/FIONREAD.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FS_IOC_SETFLAGS.2const](FS_IOC_SETFLAGS.md) | [roff](original/FS_IOC_SETFLAGS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FS_IOC_SETFSLABEL.2const](FS_IOC_SETFSLABEL.md) | [roff](original/FS_IOC_SETFSLABEL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_CMP_REQUEUE_PI.2const](FUTEX_CMP_REQUEUE_PI.md) | [roff](original/FUTEX_CMP_REQUEUE_PI.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_CMP_REQUEUE.2const](FUTEX_CMP_REQUEUE.md) | [roff](original/FUTEX_CMP_REQUEUE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_FD.2const](FUTEX_FD.md) | [roff](original/FUTEX_FD.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_LOCK_PI.2const](FUTEX_LOCK_PI.md) | [roff](original/FUTEX_LOCK_PI.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_LOCK_PI2.2const](FUTEX_LOCK_PI2.md) | [roff](original/FUTEX_LOCK_PI2.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_REQUEUE.2const](FUTEX_REQUEUE.md) | [roff](original/FUTEX_REQUEUE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_TRYLOCK_PI.2const](FUTEX_TRYLOCK_PI.md) | [roff](original/FUTEX_TRYLOCK_PI.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_UNLOCK_PI.2const](FUTEX_UNLOCK_PI.md) | [roff](original/FUTEX_UNLOCK_PI.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_WAIT_BITSET.2const](FUTEX_WAIT_BITSET.md) | [roff](original/FUTEX_WAIT_BITSET.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_WAIT_REQUEUE_PI.2const](FUTEX_WAIT_REQUEUE_PI.md) | [roff](original/FUTEX_WAIT_REQUEUE_PI.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_WAIT.2const](FUTEX_WAIT.md) | [roff](original/FUTEX_WAIT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_WAKE_OP.2const](FUTEX_WAKE_OP.md) | [roff](original/FUTEX_WAKE_OP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [FUTEX_WAKE.2const](FUTEX_WAKE.md) | [roff](original/FUTEX_WAKE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_ADD_MEMBERSHIP.2const](IP_ADD_MEMBERSHIP.md) | [roff](original/IP_ADD_MEMBERSHIP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_ADD_SOURCE_MEMBERSHIP.2const](IP_ADD_SOURCE_MEMBERSHIP.md) | [roff](original/IP_ADD_SOURCE_MEMBERSHIP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_BIND_ADDRESS_NO_PORT.2const](IP_BIND_ADDRESS_NO_PORT.md) | [roff](original/IP_BIND_ADDRESS_NO_PORT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_BLOCK_SOURCE.2const](IP_BLOCK_SOURCE.md) | [roff](original/IP_BLOCK_SOURCE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_DROP_MEMBERSHIP.2const](IP_DROP_MEMBERSHIP.md) | [roff](original/IP_DROP_MEMBERSHIP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_DROP_SOURCE_MEMBERSHIP.2const](IP_DROP_SOURCE_MEMBERSHIP.md) | [roff](original/IP_DROP_SOURCE_MEMBERSHIP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_FREEBIND.2const](IP_FREEBIND.md) | [roff](original/IP_FREEBIND.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_HDRINCL.2const](IP_HDRINCL.md) | [roff](original/IP_HDRINCL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_LOCAL_PORT_RANGE.2const](IP_LOCAL_PORT_RANGE.md) | [roff](original/IP_LOCAL_PORT_RANGE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_MSFILTER.2const](IP_MSFILTER.md) | [roff](original/IP_MSFILTER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_MTU_DISCOVER.2const](IP_MTU_DISCOVER.md) | [roff](original/IP_MTU_DISCOVER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_MTU.2const](IP_MTU.md) | [roff](original/IP_MTU.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_MULTICAST_ALL.2const](IP_MULTICAST_ALL.md) | [roff](original/IP_MULTICAST_ALL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_MULTICAST_IF.2const](IP_MULTICAST_IF.md) | [roff](original/IP_MULTICAST_IF.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_MULTICAST_LOOP.2const](IP_MULTICAST_LOOP.md) | [roff](original/IP_MULTICAST_LOOP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_MULTICAST_TTL.2const](IP_MULTICAST_TTL.md) | [roff](original/IP_MULTICAST_TTL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_NODEFRAG.2const](IP_NODEFRAG.md) | [roff](original/IP_NODEFRAG.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_OPTIONS.2const](IP_OPTIONS.md) | [roff](original/IP_OPTIONS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_PASSSEC.2const](IP_PASSSEC.md) | [roff](original/IP_PASSSEC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_PKTINFO.2const](IP_PKTINFO.md) | [roff](original/IP_PKTINFO.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_RECVERR.2const](IP_RECVERR.md) | [roff](original/IP_RECVERR.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_RECVOPTS.2const](IP_RECVOPTS.md) | [roff](original/IP_RECVOPTS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_RECVORIGDSTADDR.2const](IP_RECVORIGDSTADDR.md) | [roff](original/IP_RECVORIGDSTADDR.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_RECVTOS.2const](IP_RECVTOS.md) | [roff](original/IP_RECVTOS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_RECVTTL.2const](IP_RECVTTL.md) | [roff](original/IP_RECVTTL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_RETOPTS.2const](IP_RETOPTS.md) | [roff](original/IP_RETOPTS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_ROUTER_ALERT.2const](IP_ROUTER_ALERT.md) | [roff](original/IP_ROUTER_ALERT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_TOS.2const](IP_TOS.md) | [roff](original/IP_TOS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_TRANSPARENT.2const](IP_TRANSPARENT.md) | [roff](original/IP_TRANSPARENT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_TTL.2const](IP_TTL.md) | [roff](original/IP_TTL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IP_UNBLOCK_SOURCE.2const](IP_UNBLOCK_SOURCE.md) | [roff](original/IP_UNBLOCK_SOURCE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPPROTO_IP.2const](IPPROTO_IP.md) | [roff](original/IPPROTO_IP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPPROTO_IPV6.2const](IPPROTO_IPV6.md) | [roff](original/IPPROTO_IPV6.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_ADD_MEMBERSHIP.2const](IPV6_ADD_MEMBERSHIP.md) | [roff](original/IPV6_ADD_MEMBERSHIP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_ADDRFORM.2const](IPV6_ADDRFORM.md) | [roff](original/IPV6_ADDRFORM.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_MTU_DISCOVER.2const](IPV6_MTU_DISCOVER.md) | [roff](original/IPV6_MTU_DISCOVER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_MTU.2const](IPV6_MTU.md) | [roff](original/IPV6_MTU.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_MULTICAST_HOPS.2const](IPV6_MULTICAST_HOPS.md) | [roff](original/IPV6_MULTICAST_HOPS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_MULTICAST_IF.2const](IPV6_MULTICAST_IF.md) | [roff](original/IPV6_MULTICAST_IF.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_MULTICAST_LOOP.2const](IPV6_MULTICAST_LOOP.md) | [roff](original/IPV6_MULTICAST_LOOP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_RECVERR.2const](IPV6_RECVERR.md) | [roff](original/IPV6_RECVERR.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_RECVPKTINFO.2const](IPV6_RECVPKTINFO.md) | [roff](original/IPV6_RECVPKTINFO.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_ROUTER_ALERT.2const](IPV6_ROUTER_ALERT.md) | [roff](original/IPV6_ROUTER_ALERT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_RTHDR.2const](IPV6_RTHDR.md) | [roff](original/IPV6_RTHDR.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_UNICAST_HOPS.2const](IPV6_UNICAST_HOPS.md) | [roff](original/IPV6_UNICAST_HOPS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [IPV6_V6ONLY.2const](IPV6_V6ONLY.md) | [roff](original/IPV6_V6ONLY.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_ASSUME_AUTHORITY.2const](KEYCTL_ASSUME_AUTHORITY.md) | [roff](original/KEYCTL_ASSUME_AUTHORITY.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_CHOWN.2const](KEYCTL_CHOWN.md) | [roff](original/KEYCTL_CHOWN.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_CLEAR.2const](KEYCTL_CLEAR.md) | [roff](original/KEYCTL_CLEAR.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_DESCRIBE.2const](KEYCTL_DESCRIBE.md) | [roff](original/KEYCTL_DESCRIBE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_DH_COMPUTE.2const](KEYCTL_DH_COMPUTE.md) | [roff](original/KEYCTL_DH_COMPUTE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_GET_KEYRING_ID.2const](KEYCTL_GET_KEYRING_ID.md) | [roff](original/KEYCTL_GET_KEYRING_ID.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_GET_PERSISTENT.2const](KEYCTL_GET_PERSISTENT.md) | [roff](original/KEYCTL_GET_PERSISTENT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_GET_SECURITY.2const](KEYCTL_GET_SECURITY.md) | [roff](original/KEYCTL_GET_SECURITY.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_INSTANTIATE.2const](KEYCTL_INSTANTIATE.md) | [roff](original/KEYCTL_INSTANTIATE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_INVALIDATE.2const](KEYCTL_INVALIDATE.md) | [roff](original/KEYCTL_INVALIDATE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_JOIN_SESSION_KEYRING.2const](KEYCTL_JOIN_SESSION_KEYRING.md) | [roff](original/KEYCTL_JOIN_SESSION_KEYRING.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_LINK.2const](KEYCTL_LINK.md) | [roff](original/KEYCTL_LINK.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_READ.2const](KEYCTL_READ.md) | [roff](original/KEYCTL_READ.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_RESTRICT_KEYRING.2const](KEYCTL_RESTRICT_KEYRING.md) | [roff](original/KEYCTL_RESTRICT_KEYRING.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_REVOKE.2const](KEYCTL_REVOKE.md) | [roff](original/KEYCTL_REVOKE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_SEARCH.2const](KEYCTL_SEARCH.md) | [roff](original/KEYCTL_SEARCH.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_SESSION_TO_PARENT.2const](KEYCTL_SESSION_TO_PARENT.md) | [roff](original/KEYCTL_SESSION_TO_PARENT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_SET_REQKEY_KEYRING.2const](KEYCTL_SET_REQKEY_KEYRING.md) | [roff](original/KEYCTL_SET_REQKEY_KEYRING.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_SET_TIMEOUT.2const](KEYCTL_SET_TIMEOUT.md) | [roff](original/KEYCTL_SET_TIMEOUT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_SETPERM.2const](KEYCTL_SETPERM.md) | [roff](original/KEYCTL_SETPERM.2const) | Borrador automático íntegro |
| [KEYCTL_UNLINK.2const](KEYCTL_UNLINK.md) | [roff](original/KEYCTL_UNLINK.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [KEYCTL_UPDATE.2const](KEYCTL_UPDATE.md) | [roff](original/KEYCTL_UPDATE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [NS_GET_NSTYPE.2const](NS_GET_NSTYPE.md) | [roff](original/NS_GET_NSTYPE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [NS_GET_OWNER_UID.2const](NS_GET_OWNER_UID.md) | [roff](original/NS_GET_OWNER_UID.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [NS_GET_USERNS.2const](NS_GET_USERNS.md) | [roff](original/NS_GET_USERNS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PAGEMAP_SCAN.2const](PAGEMAP_SCAN.md) | [roff](original/PAGEMAP_SCAN.2const) | Borrador automático íntegro |
| [PR_CAP_AMBIENT_CLEAR_ALL.2const](PR_CAP_AMBIENT_CLEAR_ALL.md) | [roff](original/PR_CAP_AMBIENT_CLEAR_ALL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_CAP_AMBIENT_IS_SET.2const](PR_CAP_AMBIENT_IS_SET.md) | [roff](original/PR_CAP_AMBIENT_IS_SET.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_CAP_AMBIENT_LOWER.2const](PR_CAP_AMBIENT_LOWER.md) | [roff](original/PR_CAP_AMBIENT_LOWER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_CAP_AMBIENT_RAISE.2const](PR_CAP_AMBIENT_RAISE.md) | [roff](original/PR_CAP_AMBIENT_RAISE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_CAP_AMBIENT.2const](PR_CAP_AMBIENT.md) | [roff](original/PR_CAP_AMBIENT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_CAPBSET_DROP.2const](PR_CAPBSET_DROP.md) | [roff](original/PR_CAPBSET_DROP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_CAPBSET_READ.2const](PR_CAPBSET_READ.md) | [roff](original/PR_CAPBSET_READ.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_FUTEX_HASH_GET_SLOTS.2const](PR_FUTEX_HASH_GET_SLOTS.md) | [roff](original/PR_FUTEX_HASH_GET_SLOTS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_FUTEX_HASH_SET_SLOTS.2const](PR_FUTEX_HASH_SET_SLOTS.md) | [roff](original/PR_FUTEX_HASH_SET_SLOTS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_FUTEX_HASH.2const](PR_FUTEX_HASH.md) | [roff](original/PR_FUTEX_HASH.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_AUXV.2const](PR_GET_AUXV.md) | [roff](original/PR_GET_AUXV.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_CHILD_SUBREAPER.2const](PR_GET_CHILD_SUBREAPER.md) | [roff](original/PR_GET_CHILD_SUBREAPER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_DUMPABLE.2const](PR_GET_DUMPABLE.md) | [roff](original/PR_GET_DUMPABLE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_ENDIAN.2const](PR_GET_ENDIAN.md) | [roff](original/PR_GET_ENDIAN.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_FP_MODE.2const](PR_GET_FP_MODE.md) | [roff](original/PR_GET_FP_MODE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_FPEMU.2const](PR_GET_FPEMU.md) | [roff](original/PR_GET_FPEMU.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_FPEXC.2const](PR_GET_FPEXC.md) | [roff](original/PR_GET_FPEXC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_IO_FLUSHER.2const](PR_GET_IO_FLUSHER.md) | [roff](original/PR_GET_IO_FLUSHER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_KEEPCAPS.2const](PR_GET_KEEPCAPS.md) | [roff](original/PR_GET_KEEPCAPS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_MDWE.2const](PR_GET_MDWE.md) | [roff](original/PR_GET_MDWE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_NO_NEW_PRIVS.2const](PR_GET_NO_NEW_PRIVS.md) | [roff](original/PR_GET_NO_NEW_PRIVS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_PDEATHSIG.2const](PR_GET_PDEATHSIG.md) | [roff](original/PR_GET_PDEATHSIG.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_SECCOMP.2const](PR_GET_SECCOMP.md) | [roff](original/PR_GET_SECCOMP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_SECUREBITS.2const](PR_GET_SECUREBITS.md) | [roff](original/PR_GET_SECUREBITS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_SPECULATION_CTRL.2const](PR_GET_SPECULATION_CTRL.md) | [roff](original/PR_GET_SPECULATION_CTRL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_TAGGED_ADDR_CTRL.2const](PR_GET_TAGGED_ADDR_CTRL.md) | [roff](original/PR_GET_TAGGED_ADDR_CTRL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_THP_DISABLE.2const](PR_GET_THP_DISABLE.md) | [roff](original/PR_GET_THP_DISABLE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_TID_ADDRESS.2const](PR_GET_TID_ADDRESS.md) | [roff](original/PR_GET_TID_ADDRESS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_TIMERSLACK.2const](PR_GET_TIMERSLACK.md) | [roff](original/PR_GET_TIMERSLACK.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_TIMING.2const](PR_GET_TIMING.md) | [roff](original/PR_GET_TIMING.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_TSC.2const](PR_GET_TSC.md) | [roff](original/PR_GET_TSC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_GET_UNALIGN.2const](PR_GET_UNALIGN.md) | [roff](original/PR_GET_UNALIGN.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_MCE_KILL_CLEAR.2const](PR_MCE_KILL_CLEAR.md) | [roff](original/PR_MCE_KILL_CLEAR.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_MCE_KILL_GET.2const](PR_MCE_KILL_GET.md) | [roff](original/PR_MCE_KILL_GET.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_MCE_KILL_SET.2const](PR_MCE_KILL_SET.md) | [roff](original/PR_MCE_KILL_SET.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_MCE_KILL.2const](PR_MCE_KILL.md) | [roff](original/PR_MCE_KILL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_MPX_ENABLE_MANAGEMENT.2const](PR_MPX_ENABLE_MANAGEMENT.md) | [roff](original/PR_MPX_ENABLE_MANAGEMENT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_PAC_RESET_KEYS.2const](PR_PAC_RESET_KEYS.md) | [roff](original/PR_PAC_RESET_KEYS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_RISCV_SET_ICACHE_FLUSH_CTX.2const](PR_RISCV_SET_ICACHE_FLUSH_CTX.md) | [roff](original/PR_RISCV_SET_ICACHE_FLUSH_CTX.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_CHILD_SUBREAPER.2const](PR_SET_CHILD_SUBREAPER.md) | [roff](original/PR_SET_CHILD_SUBREAPER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_DUMPABLE.2const](PR_SET_DUMPABLE.md) | [roff](original/PR_SET_DUMPABLE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_ENDIAN.2const](PR_SET_ENDIAN.md) | [roff](original/PR_SET_ENDIAN.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_FP_MODE.2const](PR_SET_FP_MODE.md) | [roff](original/PR_SET_FP_MODE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_FPEMU.2const](PR_SET_FPEMU.md) | [roff](original/PR_SET_FPEMU.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_FPEXC.2const](PR_SET_FPEXC.md) | [roff](original/PR_SET_FPEXC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_IO_FLUSHER.2const](PR_SET_IO_FLUSHER.md) | [roff](original/PR_SET_IO_FLUSHER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_KEEPCAPS.2const](PR_SET_KEEPCAPS.md) | [roff](original/PR_SET_KEEPCAPS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MDWE.2const](PR_SET_MDWE.md) | [roff](original/PR_SET_MDWE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_ARG_START.2const](PR_SET_MM_ARG_START.md) | [roff](original/PR_SET_MM_ARG_START.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_AUXV.2const](PR_SET_MM_AUXV.md) | [roff](original/PR_SET_MM_AUXV.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_BRK.2const](PR_SET_MM_BRK.md) | [roff](original/PR_SET_MM_BRK.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_EXE_FILE.2const](PR_SET_MM_EXE_FILE.md) | [roff](original/PR_SET_MM_EXE_FILE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_MAP.2const](PR_SET_MM_MAP.md) | [roff](original/PR_SET_MM_MAP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_START_BRK.2const](PR_SET_MM_START_BRK.md) | [roff](original/PR_SET_MM_START_BRK.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_START_CODE.2const](PR_SET_MM_START_CODE.md) | [roff](original/PR_SET_MM_START_CODE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_START_DATA.2const](PR_SET_MM_START_DATA.md) | [roff](original/PR_SET_MM_START_DATA.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM_START_STACK.2const](PR_SET_MM_START_STACK.md) | [roff](original/PR_SET_MM_START_STACK.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_MM.2const](PR_SET_MM.md) | [roff](original/PR_SET_MM.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_NAME.2const](PR_SET_NAME.md) | [roff](original/PR_SET_NAME.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_NO_NEW_PRIVS.2const](PR_SET_NO_NEW_PRIVS.md) | [roff](original/PR_SET_NO_NEW_PRIVS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_PDEATHSIG.2const](PR_SET_PDEATHSIG.md) | [roff](original/PR_SET_PDEATHSIG.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_PTRACER.2const](PR_SET_PTRACER.md) | [roff](original/PR_SET_PTRACER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_SECCOMP.2const](PR_SET_SECCOMP.md) | [roff](original/PR_SET_SECCOMP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_SECUREBITS.2const](PR_SET_SECUREBITS.md) | [roff](original/PR_SET_SECUREBITS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_SPECULATION_CTRL.2const](PR_SET_SPECULATION_CTRL.md) | [roff](original/PR_SET_SPECULATION_CTRL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_SYSCALL_USER_DISPATCH.2const](PR_SET_SYSCALL_USER_DISPATCH.md) | [roff](original/PR_SET_SYSCALL_USER_DISPATCH.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_TAGGED_ADDR_CTRL.2const](PR_SET_TAGGED_ADDR_CTRL.md) | [roff](original/PR_SET_TAGGED_ADDR_CTRL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_THP_DISABLE.2const](PR_SET_THP_DISABLE.md) | [roff](original/PR_SET_THP_DISABLE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_TIMERSLACK.2const](PR_SET_TIMERSLACK.md) | [roff](original/PR_SET_TIMERSLACK.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_TIMING.2const](PR_SET_TIMING.md) | [roff](original/PR_SET_TIMING.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_TSC.2const](PR_SET_TSC.md) | [roff](original/PR_SET_TSC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_UNALIGN.2const](PR_SET_UNALIGN.md) | [roff](original/PR_SET_UNALIGN.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SET_VMA.2const](PR_SET_VMA.md) | [roff](original/PR_SET_VMA.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SVE_GET_VL.2const](PR_SVE_GET_VL.md) | [roff](original/PR_SVE_GET_VL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_SVE_SET_VL.2const](PR_SVE_SET_VL.md) | [roff](original/PR_SVE_SET_VL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [PR_TASK_PERF_EVENTS_DISABLE.2const](PR_TASK_PERF_EVENTS_DISABLE.md) | [roff](original/PR_TASK_PERF_EVENTS_DISABLE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_GETFMT.2const](Q_GETFMT.md) | [roff](original/Q_GETFMT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_GETINFO.2const](Q_GETINFO.md) | [roff](original/Q_GETINFO.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_GETNEXTQUOTA.2const](Q_GETNEXTQUOTA.md) | [roff](original/Q_GETNEXTQUOTA.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_GETQUOTA.2const](Q_GETQUOTA.md) | [roff](original/Q_GETQUOTA.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_GETSTATS.2const](Q_GETSTATS.md) | [roff](original/Q_GETSTATS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_QUOTAOFF.2const](Q_QUOTAOFF.md) | [roff](original/Q_QUOTAOFF.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_QUOTAON.2const](Q_QUOTAON.md) | [roff](original/Q_QUOTAON.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_SETINFO.2const](Q_SETINFO.md) | [roff](original/Q_SETINFO.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_SETQUOTA.2const](Q_SETQUOTA.md) | [roff](original/Q_SETQUOTA.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_SYNC.2const](Q_SYNC.md) | [roff](original/Q_SYNC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XGETNEXTQUOTA.2const](Q_XGETNEXTQUOTA.md) | [roff](original/Q_XGETNEXTQUOTA.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XGETQSTAT.2const](Q_XGETQSTAT.md) | [roff](original/Q_XGETQSTAT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XGETQSTATV.2const](Q_XGETQSTATV.md) | [roff](original/Q_XGETQSTATV.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XGETQUOTA.2const](Q_XGETQUOTA.md) | [roff](original/Q_XGETQUOTA.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XQUOTAOFF.2const](Q_XQUOTAOFF.md) | [roff](original/Q_XQUOTAOFF.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XQUOTAON.2const](Q_XQUOTAON.md) | [roff](original/Q_XQUOTAON.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XQUOTARM.2const](Q_XQUOTARM.md) | [roff](original/Q_XQUOTARM.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XQUOTASYNC.2const](Q_XQUOTASYNC.md) | [roff](original/Q_XQUOTASYNC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [Q_XSETQLIM.2const](Q_XSETQLIM.md) | [roff](original/Q_XSETQLIM.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [SO_PEERSEC.2const](SO_PEERSEC.md) | [roff](original/SO_PEERSEC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TCSBRK.2const](TCSBRK.md) | [roff](original/TCSBRK.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TCSETS.2const](TCSETS.md) | [roff](original/TCSETS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TCXONC.2const](TCXONC.md) | [roff](original/TCXONC.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCCONS.2const](TIOCCONS.md) | [roff](original/TIOCCONS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCEXCL.2const](TIOCEXCL.md) | [roff](original/TIOCEXCL.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCLINUX.2const](TIOCLINUX.md) | [roff](original/TIOCLINUX.2const) | Borrador íntegro; 1 pasaje corregido en cotejo parcial |
| [TIOCMSET.2const](TIOCMSET.md) | [roff](original/TIOCMSET.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCPKT.2const](TIOCPKT.md) | [roff](original/TIOCPKT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCSCTTY.2const](TIOCSCTTY.md) | [roff](original/TIOCSCTTY.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCSETD.2const](TIOCSETD.md) | [roff](original/TIOCSETD.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCSLCKTRMIOS.2const](TIOCSLCKTRMIOS.md) | [roff](original/TIOCSLCKTRMIOS.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCSPGRP.2const](TIOCSPGRP.md) | [roff](original/TIOCSPGRP.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCSSOFTCAR.2const](TIOCSSOFTCAR.md) | [roff](original/TIOCSSOFTCAR.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCSTI.2const](TIOCSTI.md) | [roff](original/TIOCSTI.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCSWINSZ.2const](TIOCSWINSZ.md) | [roff](original/TIOCSWINSZ.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [TIOCTTYGSTRUCT.2const](TIOCTTYGSTRUCT.md) | [roff](original/TIOCTTYGSTRUCT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_API.2const](UFFDIO_API.md) | [roff](original/UFFDIO_API.2const) | Borrador automático íntegro |
| [UFFDIO_CONTINUE.2const](UFFDIO_CONTINUE.md) | [roff](original/UFFDIO_CONTINUE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_COPY.2const](UFFDIO_COPY.md) | [roff](original/UFFDIO_COPY.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_MOVE.2const](UFFDIO_MOVE.md) | [roff](original/UFFDIO_MOVE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_POISON.2const](UFFDIO_POISON.md) | [roff](original/UFFDIO_POISON.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_REGISTER.2const](UFFDIO_REGISTER.md) | [roff](original/UFFDIO_REGISTER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_RWPROTECT.2const](UFFDIO_RWPROTECT.md) | [roff](original/UFFDIO_RWPROTECT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_SET_MODE.2const](UFFDIO_SET_MODE.md) | [roff](original/UFFDIO_SET_MODE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_UNREGISTER.2const](UFFDIO_UNREGISTER.md) | [roff](original/UFFDIO_UNREGISTER.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_WAKE.2const](UFFDIO_WAKE.md) | [roff](original/UFFDIO_WAKE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_WRITEPROTECT.2const](UFFDIO_WRITEPROTECT.md) | [roff](original/UFFDIO_WRITEPROTECT.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [UFFDIO_ZEROPAGE.2const](UFFDIO_ZEROPAGE.md) | [roff](original/UFFDIO_ZEROPAGE.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [VFAT_IOCTL_READDIR_BOTH.2const](VFAT_IOCTL_READDIR_BOTH.md) | [roff](original/VFAT_IOCTL_READDIR_BOTH.2const) | Cotejo directo completo por asistente; revisión humana pendiente |
| [dqblk.2type](dqblk.md) | [roff](original/dqblk.2type) | Cotejo directo completo por asistente; revisión humana pendiente |
| [dqinfo.2type](dqinfo.md) | [roff](original/dqinfo.2type) | Cotejo directo completo por asistente; revisión humana pendiente |
| [file_attr.2type](file_attr.md) | [roff](original/file_attr.2type) | Borrador automático íntegro |
| [fs_disk_quota.2type](fs_disk_quota.md) | [roff](original/fs_disk_quota.2type) | Cotejo directo completo por asistente; revisión humana pendiente |
| [in_pktinfo.2type](in_pktinfo.md) | [roff](original/in_pktinfo.2type) | Cotejo directo completo por asistente; revisión humana pendiente |
| [ip_mreq_source.2type](ip_mreq_source.md) | [roff](original/ip_mreq_source.2type) | Cotejo directo completo por asistente; revisión humana pendiente |
| [ip_mreqn.2type](ip_mreqn.md) | [roff](original/ip_mreqn.2type) | Cotejo directo completo por asistente; revisión humana pendiente |
| [mount_attr.2type](mount_attr.md) | [roff](original/mount_attr.2type) | Cotejo directo completo por asistente; revisión humana pendiente |
| [open_how.2type](open_how.md) | [roff](original/open_how.2type) | Cotejo directo completo por asistente; revisión humana pendiente |

La edición de man-pages no es idéntica a la versión del kernel. Las páginas de sección 3 se incluyen únicamente cuando una página de la sección 2 remite a ellas, no como traducción general de glibc. Para nombres sin página en la edición consultar [el manifiesto de correspondencias](../fuentes-man-pages.md).
