# CD-20261220-070 — Atributos de montaje y mapeo de identificadores

[Registro central](cotejo-directo.md) · [Índice](../README.md) · [Manifiesto](cotejo-directo-070.json) · [Base](https://github.com/DeRootty/maGNUx/commit/1f42befcf82403996f42e98205953fda220b99d2)

20-12-2026. Se incorpora una página. El acumulado alcanza 449 de 501 (89,62 %). Quedan 52 pendientes.

## CD-20261220-070-01 — [mount_setattr(2)](../mount_setattr.md) · [Original roff](../original/mount_setattr.2)

El borrador perdía la garantía de idempotencia, traducía atime como «a veces» y omitía que el tercer número de cada entrada de mapeo indica la longitud del intervalo. Se precisan el orden de attr_clr y attr_set, la máscara completa MOUNT_ATTR__ATIME, los cambios locales y temporales de propiedad y la diferencia entre atributos del montaje y parámetros del superbloque.

Se cotejaron 11 apartados y se conservaron los bloques literales (7).

Se comprobaron los tres subapartados y el orden de las 45 entradas, incluidas 26 de error. Se conservaron los doce sistemas de archivos y sus versiones. Los cinco ejemplos de código se compararon con el roff tras interpretar los escapes, excluir comentarios editoriales y normalizar espacios.

### Dos discrepancias del original

- El resumen del primer ejemplo atribuye a NOSUID el bloqueo de la ejecución de programas con bits set-user-ID y set-group-ID. La definición detallada indica que se ignora su efecto y el de las capacidades del archivo. NOEXEC es el atributo que prohíbe ejecutar programas y el ejemplo lo desactiva.
- Una entrada EINVAL dice que el montaje no está separado y añade que nunca ha sido visible. La segunda afirmación describe un requisito del montaje separado según las notas. Se distingue la aclaración contradictoria de la condición de error.

### Comprobación del programa en Linux 6.18.64, x86_64

El programa se compiló con GCC y `-Wall -Werror`. Sin origen ni destino rechazó la invocación con el diagnóstico esperado. Para comprobar los argumentos sin modificar montajes, se enlazó otra copia con sustitutos de open_tree(), mount_setattr() y move_mount() mediante la opción --wrap del enlazador.

- Sin opciones, las máscaras de atributos, la propagación y userns_fd quedaron a cero. La llamada simulada a mount_setattr() recibió AT_EMPTY_PATH.
- Con las siete opciones del ejemplo se comprobó AT_RECURSIVE tanto en open_tree() como en mount_setattr(). Se verificaron RDONLY, NOSUID, NODEV, NOEXEC, NOATIME e IDMAP en attr_set, la máscara MOUNT_ATTR__ATIME en attr_clr y el descriptor del espacio de nombres de usuario propio. La propagación siguió a cero.
- En ambas ejecuciones se comprobó el orden de las tres llamadas y el uso de MOVE_MOUNT_F_EMPTY_PATH en la última. Las cabeceras locales dieron un tamaño de 32 bytes para struct mount_attr y el valor 0 para MOUNT_ATTR_RELATIME.

Estas pruebas comprueban cómo prepara los argumentos el programa. No se ejecutaron operaciones reales sobre montajes ni se verificaron los permisos, la propagación o el mapeo de identificadores en el núcleo.

Se conservaron el original, la autoría y la licencia. Quedan pendientes la revisión humana y las pruebas en Linux 6.18.66.

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../../../README.md) · [Índice de sección](README.md)

<!-- magnux:navigation:end -->
