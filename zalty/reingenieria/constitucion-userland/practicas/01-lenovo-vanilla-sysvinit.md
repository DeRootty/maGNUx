# Práctica 01 · Lenovo: Linux vanilla 6.18.66 → SysVinit → login local

> [Prácticas maGNUx](README.md) · [Práctica 02](02-sysvinit-a-xmetuped.md)

**Estado:** propuesta de laboratorio, no ejecutada. **Resultado:** comprobar que el Lenovo físico arranca con Linux vanilla 6.18.66, ejecuta SysVinit como PID 1 y permite iniciar y cerrar una sesión local en `tty1`. No es todavía una prueba de xMETUpeD ni de Portage.

## Qué arranca y qué no se modifica

- **Anfitrión de compilación:** puede ser Gentoo. No se cambia su init ni se instala el kernel de ensayo en su raíz.
- **Sistema de ensayo:** raíz aparte con SysVinit y una base de referencia Slackware64 15.0. Usar sus paquetes y scripts identificados para el primer control no equivale a haber reconstruido toda la semilla con LFS. Registrar por separado cualquier binario reutilizado.
- **Kernel destino:** [Linux vanilla v6.18.66](https://kernel.googlesource.com/pub/scm/linux/kernel/git/stable/linux-stable/+/refs/tags/v6.18.66) sin Genpatches ni parches maGNUx. Registrar commit y verificación de la fuente antes de compilar. El catálogo Kconfig ayuda a seleccionar opciones, pero no sustituye la configuración efectiva.
- **Primero VM; luego hardware:** comprobar la cadena en una VM desechable y sin discos físicos expuestos. Una VM en el Lenovo no demuestra que funcionen los controladores del Lenovo físico. Para esa segunda tanda, preferir una unidad externa dedicada, con su raíz y su EFI independientes, seleccionada desde el menú de arranque del firmware. No formatear ni reconfigurar las unidades internas, su ESP, GRUB ni el orden permanente de arranque. Si no hay destino dedicado inequívoco, detenerse al terminar la fase VM.

## 1. Inventario de solo lectura

En el Lenovo, cuando esté habilitado, registrar la salida de:

```sh
uname -r
findmnt -no SOURCE,FSTYPE,OPTIONS /
lsblk -o NAME,TYPE,FSTYPE,TRAN,SIZE,MOUNTPOINTS
lspci -nnk
test -d /sys/firmware/efi && printf '%s\n' UEFI
```

Localizar la `.config` del kernel que realmente arrancó (por ejemplo `/proc/config.gz`, si está disponible, o la copia de `/boot` o del árbol de construcción). Confirmar el controlador de almacenamiento, el sistema de archivos destino, el modo UEFI y el estado de Secure Boot. No desactivar Secure Boot para resolver un fallo de firma: detenerse y documentarlo. No publicar números de serie, contraseñas ni identificadores que no hagan falta para reproducir el ensayo.

## 2. Construcción candidata, sin instalar

Guardar por separado la configuración de la VM y la del Lenovo. Para el Lenovo, partir de la configuración conocida que funcionó; para la VM, de una configuración que cubra su disco virtual y su consola. Trabajar en un directorio de salida **nuevo**, y no ejecutar el objetivo `install` contra el anfitrión.

```sh
# Definir antes: SRC = fuente verificada; OUT = salida nueva; SEED = archivo de configuración.
mkdir -p "$OUT"
cp -- "$SEED" "$OUT/.config.semilla"
cp -- "$SEED" "$OUT/.config"
make -C "$SRC" O="$OUT" ARCH=x86_64 listnewconfig
make -C "$SRC" O="$OUT" ARCH=x86_64 olddefconfig
"$SRC/scripts/diffconfig" "$OUT/.config.semilla" "$OUT/.config"
# Revisar la diferencia y ajustar con menuconfig antes de compilar.
make -C "$SRC" O="$OUT" ARCH=x86_64 menuconfig
make -C "$SRC" O="$OUT" ARCH=x86_64 kernelrelease
make -C "$SRC" O="$OUT" ARCH=x86_64 bzImage modules
```

En `menuconfig`, fijar una etiqueta única, por ejemplo `-magnux-lenovo-r0`, y desactivar el sufijo automático si se quiere una etiqueta reproducible. Guardar la `.config` final, su diff, la versión y ruta del compilador, la versión de binutils, `kernelrelease` y los hashes del kernel, configuración e initramfs.

**Revisión antes de dar por buena la configuración:**

- **Inicio y consola:** ELF, TTY/VT, consola virtual, salida visible y teclado operativo, `devtmpfs`, procfs, sysfs y tmpfs. Mantener el soporte de scripts con intérprete.
- **Raíz:** si el destino físico es USB, no basta el controlador SATA/NVMe del disco interno. Comprobar la cadena que Linux ve realmente: controlador USB, USB Mass Storage o UAS, capa de disco SCSI si corresponde, tabla de particiones y sistema de archivos. Si alguna pieza necesaria es módulo, debe estar disponible en el initramfs **antes** del montaje de la raíz. Para una raíz directa sin initramfs, las piezas necesarias deben estar integradas.
- **Instalación de ensayo:** preparar los módulos y el initramfs de **ese** `kernelrelease` e instalar los artefactos solo en la raíz y medio de ensayo, tras verificar el destino. No reutilizar un initramfs generado para otro kernel ni para la raíz anfitriona. Si hay un `/init` temprano, comprobar que entrega el control a `/sbin/init` de la raíz definitiva. El montaje de la raíz de ensayo debe quedar identificado sin depender de letras como `sda`.
- **Comparación:** si es posible, arrancar primero la misma raíz de ensayo con su kernel de control. Cambiar después únicamente a la imagen 6.18.66 y su initramfs correspondiente. Sin Portage, red para autenticación, entorno gráfico ni servicios semióticos en este hito.

Las órdenes de instalación en el medio y la entrada de arranque se concretan al conocer el dispositivo y la disposición de particiones. No se incluyen órdenes de particionado ni de escritura en la EFI interna.

## 3. Qué cuenta como aprobado

1. Arrancar el sistema de ensayo instalado (no el instalador ni un medio de rescate) **sin red** y ver el prompt en `tty1`. Iniciar sesión con una cuenta local de prueba **no root**.
2. En la sesión comprobar:
   ```sh
   uname -r
   ps -p 1 -o pid,comm,args
   findmnt -no SOURCE,FSTYPE /
   tty
   id
   ```
   La versión debe coincidir con la imagen ensayada; un operador autorizado debe comprobar por separado `readlink /proc/1/exe` y contrastar el ejecutable con el SysVinit inventariado en la raíz de ensayo. Ver `init` en la columna `comm` no basta para distinguir implementaciones. La TTY debe ser `/dev/tty1`, la raíz debe ser la prevista y las credenciales deben ser las de la cuenta local.
3. Ejecutar `exit` y verificar que reaparece `login:`. Apagar de forma ordenada desde la base de ensayo con un operador autorizado. En la VM repetir además el arranque y documentar un control negativo según el protocolo de semilla. No provocar el control negativo en el equipo físico.
4. Retirar la unidad de ensayo y verificar que el arranque original sigue funcionando. Si falla el kernel de ensayo, guardar el último mensaje y volver al original; no reparar el ensayo escribiendo a ciegas sobre la instalación interna.

**Evidencia:** un registro por ejecución con perfil (VM o físico), imagen, configuración, raíz, PID 1, consola, login, salida, segundo prompt y retorno al arranque original. Diferenciar «prompt visible», «sesión autenticada» y «recuperación verificada». La fase física solo se marca aprobada con evidencia del Lenovo físico.

## Referencias

- [Protocolo de semilla y pruebas SEED-P01 a P08](https://github.com/DeRootty/maGNUx/blob/master/zalty/reingenieria/constitucion-userland/02-protocolo-semilla.md)
- [Plantilla de evidencias](https://github.com/DeRootty/maGNUx/blob/master/zalty/reingenieria/constitucion-userland/03-registro-evidencia.md)
- [`inittab` distribuido por Slackware64 15.0](https://mirrors.slackware.com/slackware/slackware64-15.0/source/a/sysvinit-scripts/scripts/inittab)
- [Linux: entrega a init](https://github.com/gregkh/linux/blob/v6.18.66/init/main.c#L1461-L1506) y [documentación Kconfig](https://docs.kernel.org/6.18/kbuild/kconfig.html)
- [Manual de GNU GRUB](https://www.gnu.org/software/grub/manual/grub/grub.html)

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../README.md)

<!-- magnux:navigation:end -->
