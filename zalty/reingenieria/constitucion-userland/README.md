# Constitución progresiva del userland — LFS y Slackware

> [Aula III](../README.md) · [Zalackware](../../zalackware/README.md) · [Superficies Linux](../../../docs/kernel/superficies-expuestas/README.md)

**Decisión del autor, 05-12-2026:** seguir el procedimiento LFS para reconstruir una base de filosofía Slackware hasta login, inferir las superficies del kernel que utiliza, y solo después practicar el corte que justifique xMETUpeD. No se trata de reproducir una distribución LFS y renombrarla.

## Referencias fijadas

- Linux vanilla 6.18.66: [commit y registro](../../../docs/kernel/superficies-expuestas/linux-6.18.66/README.md).
- LFS 12.4 SysVinit: referencia metodológica (usa Linux 6.16.1), no selección automática de sus versiones de paquetes. [5.4 cabeceras UAPI](https://linuxfromscratch.org/lfs/view/12.4/chapter05/linux-headers.html), [7.3 FS virtuales](https://linuxfromscratch.org/lfs/view/12.4/chapter07/kernfs.html), [9.6 SysVinit](https://linuxfromscratch.org/lfs/view/12.4/chapter09/usage.html), [10.3 kernel](https://linuxfromscratch.org/lfs/view/12.4/chapter10/kernel.html).
- Slackware 15.0: semilla propuesta a fijar con arquitectura x86_64, paquetes y revisiones efectivas; [fuentes de la serie a](https://mirrors.slackware.com/slackware/slackware-15.0/source/a/). La descarga y el cotejo íntegro de los scripts rc.S, rc.M, rc.K, rc.6, inittab y configuración de kernel no se han realizado. No atribuir líneas ni orden exacto aún.

LFS distingue construcción desde el anfitrión y arranque del sistema resultante. En chroot se consume el kernel anfitrión; ello no prueba el kernel destino. Su guía de arranque configura SysVinit y runlevels y busca inicialmente login de consola. Slackware emplea su propia organización de scripts; no copiar la de LFS por analogía. Se establecerá una matriz de equivalencias y divergencias por fuente real.

## Ruta experimental propuesta

| Nivel | Unidad | Resultado esperado, pendiente |
|---|---|---|
| 0 | Kernel y VM | consola de diagnóstico, versión, configuración, fallo controlado sin init |
| 1 | Primer ejecutable | PID 1 mínimo que permanece vivo; consola y recogida de hijos |
| 2 | Superficies virtuales | /dev, /proc, /sys, devpts y /run según necesidad |
| 3 | Entorno mínimo | ELF, loader/libc, shell y utilidades, raíz persistente |
| 4 | SysVinit | inittab mínimo, señales, wait, apagado; luego getty/login |
| 5 | Base Slackware | rc.S, rc.M, arranque y parada; atomización de operaciones |
| 6 | Primer corte | [xMETUpeD y xuped 01](01-hito-root.md) |

Comparar arranque directo y vía initramfs, sin confundir /init y /sbin/init ni asumir que ambos pueden ser PID 1 simultáneamente. Conservar dos perfiles de configuración (mínimo experimental y referencia Slackware) y su diff explicado, no eliminar capacidades legítimas de Linux por no usarlas en la VM. Montajes, red, dispositivos y recursos deben limitarse al huésped de prueba.

## Matriz de disección inicial

| Necesidad | LFS | Slackware a cotejar | Superficie candidata |
|---|---|---|---|
| Cabeceras y libc | cap. 5 | paquetes glibc/kernel-headers | KSE-01 |
| Montajes y dispositivos | §7.3, bootscripts | rc.S y herramientas | KSE-04/05/06/12 |
| Arranque material | §10.3 | config de kernel, initrd si aplica | KSE-02/03/04 |
| Inicialización | §9.6 | inittab, SysVinit | KSE-09 |
| Servicios y acceso | §9.6 | rc.M, agetty, login | KSE-12/15 |
| Parada y rescate | §9.6 | rc.K, rc.6, sulogin | KSE-09/18 |

No se asignan scripts completos a un anillo; se separan operaciones, autoridad, dependencias y evidencia. Cada unidad utilizará [fichas relacionales](../../../docs/relaciones/ficha.md). [Criterios públicos Rn](../../zalackware/acreditacion.md). La traducción pendiente de GCC continúa en 0356; este programa no la declara concluida.

## Material para comenzar el piloto

[Prácticas maGNUx: guías y entregas de alumnos](practicas/README.md). La Práctica 01 distingue la comprobación en VM del ensayo posterior sobre el Lenovo físico; no sustituye el protocolo de semilla.

[Protocolo de semilla, SEED-P01 a P08](02-protocolo-semilla.md) · [Registro de evidencia](03-registro-evidencia.md). La propuesta se ejecutará primero en VM desechable; no sobre el Lenovo ni discos físicos sin un plan separado.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../README.md)

<!-- magnux:navigation:end -->
