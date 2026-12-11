# sysXinit — Plan de estudios I

> [Aula de Estudios](README.md) · [Hito ROOT](../../../zalty/reingenieria/constitucion-userland/01-hito-root.md)

11-12-2026 · Plan de investigación aprobado para publicación; sin implementación ni acreditación experimental.

## Objetivo

**Planteamiento del autor:** estudiar si SysVinit puede factorizarse en cuatro ámbitos de competencia, organizando su interfaz en las clases xMETUpeD, xGNUpeD, Dernel y Trilobytes. Trasplantar el código conservando los nombres de las interfaces originales. sysXinit designa esta etapa de reingeniería, no un nuevo init publicado.

La hipótesis es que los solapamientos de competencias que se descubran permitan profundizar en la filosofía Unix: delimitar responsabilidades y autoridad con el objetivo de mejorar la seguridad, sin fragmentar innecesariamente la ingeniería existente.

## Itinerario

| Etapa | Trabajo | Resultado esperado |
|---|---|---|
| 1. Semilla | Linux vanilla + SysVinit hasta login; fijar versiones, configuración y entorno | Arranque reproducible y registro de referencia |
| 2. Disección | Inventariar funciones, datos, llamadas, señales y dependencias; estudiar init.c, inittab, rc.S/rc.M, getty/login y auxiliares | Mapa de competencias con referencias al código original |
| 3. Factorización | Clasificar en cuatro ámbitos; marcar solapamientos, factores comunes y competencias ausentes | Mapa revisable, sin alterar fuentes |
| 4. Trasplante | Organizar en cuatro clases, conservar nombres y documentar firmas, estado y efectos; mantener comportamiento | Refactorización contrastable con la semilla |
| 5. Acreditación | Comparar arranque, login, supervisión de hijos, señales, parada, fallos y recuperación | Evidencia de equivalencia dentro del alcance ensayado |
| 6. Especialización | Solo después, justificar cortes y contratos; priorizar ROOT y contratos hardware en /boot/metal/ | Fundamento para el hito xMETUpeD |

## Vista de estudio por competencias

| Clase | Ámbito candidato |
|---|---|
| xMETUpeD | Constitución material y arranque basal |
| xGNUpeD | Comunicación y resolución de peticiones |
| Dernel | Configuración y administración |
| Trilobytes | Entorno y acceso de usuario |

**Propuesta asistida:** editor o vista con scope por clase, capaz de mostrar también llamadas cruzadas, código compartido y fragmentos sin clasificar. Conservar ubicación y revisión original. Estudiar [GNU cflow](https://www.gnu.org/software/cflow/), [Frama-C](https://frama-c.com/) y [Clang](https://clang.llvm.org/) como ayudas, no dependencias. El análisis estático no sustituye la observación de ejecución. No forzar una partición exhaustiva en cuatro grupos si la evidencia no la sostiene.

## Criterio de contraste

Registrar si cada cruce de competencias es dependencia legítima, factor común, posible invasión de autoridad o relación candidata a contrato. La clasificación debe justificarse, no deducirse solo del nombre de una función. La existencia de solapamientos no demuestra inseguridad de SysVinit. Separar clases no crea por sí mismo aislamiento de memoria o privilegios; la mejora de seguridad requiere pruebas específicas posteriores.

**Fuente primaria:** [SysVinit](https://github.com/slicer69/sysvinit), [init.c](https://github.com/slicer69/sysvinit/blob/main/src/init.c). Fijar revisión antes de ensayar. Organización física, firmas definitivas y mecanismos de aislamiento pendientes. Preservar licencias y procedencia del código trasplantado. No se ha compilado sysXinit ni modificado Linux; se conserva el camino crítico y la prioridad de la primera mutación ROOT.

## Precisión del autor — 11-12-2026

La semilla se conserva intacta. **sysBinit**: reorganizar el mismo código C de SysVinit según su flujo procedimental constitutivo, conservando ramas, ciclos, señales y comportamiento; no inventar un orden lineal para concurrencia. **sysXinit**: aislar abstracciones mediante funciones y módulos C por competencia, conservando nombres originales; C no tiene clases nativas. Acreditar equivalencia en cada etapa. Después trasladar a Go cuatro ejecutables independientes xMETUpeD, xGNUpeD, Dernel y Trilobytes, introduciendo tipos, métodos e instancias; acreditar funcionamiento separado antes de decidir integración posterior. El traslado no concede derecho a relicenciar código GPL. Estudiar gccgo y gccrs como alternativas, sin presumir paridad con gc/rustc; Go BSD-3-Clause, Rust MIT o Apache-2.0 generalmente, verificar dependencias. No se modifica la prioridad de la semilla.
