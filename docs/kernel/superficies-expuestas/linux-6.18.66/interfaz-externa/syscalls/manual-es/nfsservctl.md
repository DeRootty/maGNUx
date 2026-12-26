# nfsservctl(2) — manual en castellano

> [Índice de traducciones](README.md) · [Original roff de man-pages 6.20](original/nfsservctl.2) · [Fuentes](../fuentes-man-pages.md)

**Traducción íntegra corregida mediante cotejo directo por el asistente; revisión humana pendiente.** 17-12-2026. Se tradujo el texto visible de la página completa; se conservan los bloques de código del original renderizado. El cotejo contextual de todas las secciones y la sinopsis queda documentado en el [registro de cotejo directo](auditoria-semantica/cotejo-directo.md). Pueden persistir errores no detectados. No es documentación oficial ni una validación de comportamiento en el kernel v6.18.66. Para decisiones de autorización o ABI se debe contrastar el original.

Autoría: Véanse los avisos del original. Licencia original: Declaración de dominio público en el original; sin SPDX declarado.

Fuente exacta: `man/man2/nfsservctl.2`; SHA-256 `82e49c3d63c7c19eb3d08d6747afad00f47e6b8435ade6cce3f383083ef038a4`. Motor local Argos en→es 1.0; revisión humana pendiente. Apartados principales cotejados: 8; segmentos con conservación literal por fragmentos: 0.

## Nombre

`nfsservctl` - interfaz de llamada al sistema para el demonio NFS del kernel

## Biblioteca

Biblioteca C estándar (`libc`, `-lc`)

## Sinopsis

```
#include <linux/nfsd/syscall.h>
```

```
long nfsservctl(int cmd, struct nfsctl_arg *argp,
                union nfsctl_res *resp);
```

## Descripción

Nota: Desde Linux 3.1, esta llamada al sistema ya no existe. Ha sido reemplazada por un conjunto de archivos en el sistema de archivos `nfsd`; véase `nfsd(7)`.

```
/*

 * These are the commands understood by nfsctl().

 */
#define NFSCTL_SVC        0  /* This is a server process.  */
#define NFSCTL_ADDCLIENT  1  /* Add an NFS client.  */
#define NFSCTL_DELCLIENT  2  /* Remove an NFS client.  */
#define NFSCTL_EXPORT     3  /* Export a filesystem.  */
#define NFSCTL_UNEXPORT   4  /* Unexport a filesystem.  */
#define NFSCTL_UGIDUPDATE 5  /* Update a client's UID/GID map

                                (only in Linux 2.4.x and earlier).  */
#define NFSCTL_GETFH      6  /* Get a file handle (used by mountd(8))

                                (only in Linux 2.4.x and earlier).  */
struct nfsctl_arg {

    int                       ca_version;     /* safeguard */

    union {

        struct nfsctl_svc     u_svc;

        struct nfsctl_client  u_client;

        struct nfsctl_export  u_export;

        struct nfsctl_uidmap  u_umap;

        struct nfsctl_fhparm  u_getfh;

        unsigned int          u_debug;

    } u;
}
union nfsctl_res {

        struct knfs_fh          cr_getfh;

        unsigned int            cr_debug;
};
```

## Valor de retorno

En caso de éxito, se devuelve cero. En caso de error, -1 es devuelto, y `errno` se establece para indicar el error.

## Estándares

Linux.

## Historia

Eliminada en Linux 3.1 y en glibc 2.28.

## Véase también

`nfsd(7)`

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../README.md)

<!-- magnux:navigation:end -->
