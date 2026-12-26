# Documentación de la ABI entre Linux y el espacio de usuario

> [Índice de la interfaz externa](../README.md) · [Registro editorial](../../registro.md) · [Original íntegro](../original/Documentation/ABI/README)

**IEX-003 — Traducción técnica al castellano, no oficial; modificación editorial del 17-12-2026 asistida por IA, pendiente de revisión humana.**

- Fuente: [`Documentation/ABI/README`](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/ABI/README) · Linux v6.18.66, commit `2c7bb1d0212c23234a9f85123eb7a36eecc76776` · blob `315fffe1f831fd6c4e7c07325473820f3cca4894`.
- Licencia del original: Sin SPDX propio; COPYING de Linux; véanse [COPYING](../original/COPYING) y [texto GPL](../original/LICENSES/preferred/GPL-2.0) ([excepción de syscall](../original/LICENSES/exceptions/Linux-syscall-note), en su alcance original). Autoría y avisos del proyecto Linux preservados en el original; no se someten al permiso alternativo de maGNUx.
- Cobertura: Completa. Conservación de identificadores y ejemplos; enlaces de ReST convertidos a Markdown. No se certifica el comportamiento en ejecución.


Esta parte de la documentación, dentro del directorio `Documentation/ABI`, intenta documentar la ABI entre el kernel Linux y el espacio de usuario, así como la estabilidad relativa de estas interfaces. Debido a la naturaleza siempre cambiante de Linux y a los distintos niveles de madurez, los programas de espacio de usuario deben emplear estas interfaces de distintas maneras.

Tenemos cuatro niveles diferentes de estabilidad de la ABI, representados por los cuatro subdirectorios de esta ubicación. Las interfaces pueden cambiar de nivel de estabilidad según las reglas descritas más adelante.

Los distintos niveles de estabilidad son:

- **`stable/`:** este directorio documenta las interfaces que el desarrollador ha definido como estables. Los programas de espacio de usuario pueden utilizar estas interfaces sin restricciones, y se garantizará su compatibilidad con versiones anteriores durante al menos dos años. Se espera que la mayoría de las interfaces (como las llamadas al sistema) no cambien nunca y estén siempre disponibles.
- **`testing/`:** este directorio documenta las interfaces que se consideran estables, puesto que se ha completado su desarrollo principal. La interfaz puede cambiar para añadir funcionalidades, pero ello no romperá la interfaz actual, salvo que se encuentren errores graves o problemas de seguridad. Los programas de espacio de usuario pueden comenzar a confiar en estas interfaces, pero deben tener presentes los cambios que puedan ocurrir antes de que las interfaces pasen a considerarse estables. Se recomienda encarecidamente que los programas que utilizan estas interfaces añadan su nombre a la descripción de las mismas, para que los desarrolladores del kernel puedan avisarles con facilidad si se producen cambios (véase más abajo la descripción de la estructura de los archivos para saber cómo hacerlo).
- **`obsolete/`:** este directorio documenta las interfaces que todavía permanecen en el kernel pero están marcadas para su eliminación en algún momento posterior. La descripción de la interfaz documentará por qué es obsoleta y cuándo se prevé que sea eliminada.
- **`removed/`:** este directorio contiene una lista de las interfaces antiguas que han sido eliminadas del kernel.

Todos los archivos de estos directorios contendrán la siguiente información:

| Campo (literal original) | Significado |
|---|---|
| `What:` | Descripción breve de la interfaz. |
| `Date:` | Fecha de creación. |
| `KernelVersion:` | (Opcional) Versión del kernel en la que apareció esta funcionalidad por primera vez. Nota: el historial de Git suele ofrecer información más precisa sobre la versión, por lo que este campo puede omitirse. |
| `Contact:` | Contacto principal de esta interfaz (puede ser una lista de correo). |
| `Description:` | Descripción extensa de la interfaz y del modo de utilizarla. |
| `Users:` | Todos los usuarios de la interfaz que deseen recibir notificaciones cuando cambie. Esto es muy importante para las interfaces en la fase `testing`, de modo que los desarrolladores del kernel puedan trabajar con los del espacio de usuario para garantizar que no se produzcan roturas inaceptables. También es importante recibir comentarios sobre estas interfaces para asegurarse de que funcionan adecuadamente y no necesitan más cambios. |

**Nota:** los campos deben utilizar una notación sencilla, compatible con el marcado ReST. Además, el archivo **no debe** tener un índice de nivel superior, como:

```rst
===
foo
===
```

## Cómo se pasa de un nivel a otro

Las interfaces de `stable` pueden pasar a `obsolete` siempre que se realice la notificación pertinente.

Las interfaces pueden eliminarse de `obsolete` y del kernel una vez transcurrido el período de tiempo documentado.

Las interfaces en estado `testing` pueden pasar a `stable` cuando los desarrolladores consideren que están terminadas. No pueden eliminarse del árbol del kernel sin pasar antes por el estado `obsolete`.

Corresponde al desarrollador situar sus interfaces en la categoría en la que desee que comiencen.

## Elementos destacables que no forman parte de la ABI y que en ningún caso deben considerarse estables

- Kconfig. El espacio de usuario no debe depender de la presencia o ausencia de ningún símbolo Kconfig concreto ni en `/proc/config.gz`, ni en la copia de `.config` que se instala habitualmente en `/boot`, ni en ninguna invocación del proceso de construcción del kernel.
- Símbolos internos del kernel. No se debe depender de la presencia, ausencia, ubicación o tipo de ningún símbolo del kernel, ni en los archivos `System.map` ni en el propio binario del kernel. Véase [Documentation/process/stable-api-nonsense.rst](https://github.com/gregkh/linux/blob/2c7bb1d0212c23234a9f85123eb7a36eecc76776/Documentation/process/stable-api-nonsense.rst).

<!-- magnux:navigation:start -->

> Navegación: [Inicio de maGNUx](../../../../../../README.md)

<!-- magnux:navigation:end -->
