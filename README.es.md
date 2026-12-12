![BLACKARCH OPS | Cyber Pacman](Cyber%20Pacman_%20BlackArch%20Neon%20Ops.png)

<h1 align="center">BlackArch OPS | Cyber Pacman</h1>
<p align="center"><strong>BLACKARCH OPS | Investigación &amp; Desarrollo</strong></p>

<p align="center">
  <a href="https://blackarch.org/"><img alt="BlackArch" src="https://img.shields.io/badge/BlackArch-101015?style=for-the-badge&amp;logo=archlinux&amp;logoColor=E82127"></a>
  <a href="https://archlinux.org/"><img alt="Arch Linux" src="https://img.shields.io/badge/Arch_Linux-101015?style=for-the-badge&amp;logo=archlinux&amp;logoColor=E82127"></a>
  <a href="https://gitlab.archlinux.org/pacman/pacman"><img alt="Pacman" src="https://img.shields.io/badge/Pacman-101015?style=for-the-badge&amp;logo=archlinux&amp;logoColor=E82127"></a>
  <img alt="AArch64 research" src="https://img.shields.io/badge/AArch64-ANDROID_RESEARCH-101015?style=for-the-badge&amp;logo=android&amp;logoColor=E82127">
  <img alt="C language" src="https://img.shields.io/badge/C-101015?style=for-the-badge&amp;logo=c&amp;logoColor=E82127">
  <img alt="GPL-2.0-or-later" src="https://img.shields.io/badge/GPL-2.0--or--later-101015?style=for-the-badge&amp;logo=gnu&amp;logoColor=E82127">
</p>

[English](README.md) · [Español](README.es.md) · [Perfil BLACKARCH OPS](https://github.com/Sylviomanuel-netizen)

Investigación independiente de dos estilos opcionales de progreso para la terminal de Pacman: **CyberProgress** y **StealthMatrix**. Este repositorio conserva un parche downstream de cuatro archivos y documenta la instalación nativa firmada V1.2-2 en BlackArch Android AArch64.

> **ANDROID AARCH64 · OPERATIVO (REPORTADO):** A08.6 completado en el chroot Android del operador; A09 (validación y recuperación), A10.1 (reproducibilidad local) y A10.2-B4 (identidad upstream y trazabilidad fuente) completados según lo reportado. Pacman original permanece intacto. Este repositorio privado documenta la instalación; no distribuye un instalador ni un lanzamiento oficial.

## Último checkpoint | 2026-12-10

C4-I.4-A.5 PASS (según evidencia del operador): [validación criptográfica](docs/ANDROID_KEYRING_VALIDATION.md). C4-I.5: preparación privada de requisitos de lanzamiento en curso: [lista de verificación](docs/ANDROID_RELEASE_READINESS.md). Firma de producción, instalación real, carga de binarios, distribución pública y desarrollo desktop permanecen en HOLD.

## Resumen del proyecto

| **CAMPO** | **DETALLES** |
|:---|:---|
| Versión instalada en Android | Cyber Pacman `1.2-2` (reportado) |
| Candidato privado para Android | Cyber Pacman `1.2-3` AArch64, sin firma |
| Proyecto upstream | [Pacman](https://gitlab.archlinux.org/pacman/pacman) |
| Objetivo activo | AArch64 / BlackArch Android |
| Último checkpoint | C4-I.4-A.5 cierre criptográfico PASS (reportado); C4-I.5 preparación privada en curso. [Validación](docs/ANDROID_KEYRING_VALIDATION.md) · [Requisitos](docs/ANDROID_RELEASE_READINESS.md) |
| Alcance del parche | Cuatro archivos del frontend; 66 inserciones y 3 eliminaciones |
| Límite de biblioteca | Este parche no modifica libalpm |
| x86_64 / ThinkPad | Pruebas posteriores a la publicación de Android y sujetas a autorización separada de Central Command |
| Lanzamiento | `1.2-2` firmado e instalado según lo reportado. `1.2-3` permanece sin firma y sin instalar. Firma de producción, instalación real y distribución en HOLD. |
| Evidencia | Transcripciones aportadas por el operador; revisión independiente pendiente |

## Uso rápido (edición Android instalada)

~~~bash
cyber-pacman --version
cyber-pacman-conf CyberProgress
CYBER_PACMAN_STYLE=stealth cyber-pacman-conf StealthMatrix
CYBER_PACMAN_STYLE=stealth cyber-pacman -Q pacman
~~~

El launcher local opcional `stealth-pacman` también funciona según el operador; no forma parte del paquete firmado. Consulta la [guía de instalación operativa, uso y reversión](docs/ANDROID_RELEASE.md) (inglés). Los comandos `sudo cyber-pacman -Syu` y `sudo stealth-pacman -Syu` (si existe el launcher opcional) realizan una actualización real; no son demostraciones de animación.

## 01 / Funciones

| **MODO** | **RENDERIZADO** | **COMPORTAMIENTO** |
|:---|:---|:---|
| **CyberProgress** | ▓ lleno · ▒ restante · ◆ marcador | Barra cyber roja/gris cuando el ancho y Unicode lo permiten |
| **StealthMatrix** | · celdas · ◆ marcador | Barra minimalista tipo matriz; tiene prioridad sobre CyberProgress |
| **Fallback ASCII** | # lleno · - restante · > marcador | Se usa cuando no se cumplen los requisitos de ancho Unicode |
| **NoProgressBar** | Sin barra | Comportamiento existente de Pacman para ocultar el progreso |

Vista ilustrativa, no captura de pantalla:

~~~text
CyberProgress  [▓▓▓▓▓▓▓◆▒▒▒▒▒▒]  50%
StealthMatrix  [·······◆······]  50%
~~~

El color depende de la configuración de Pacman. Unicode depende de las comprobaciones de ancho de glifo del terminal. Consulta [comportamiento de renderizado](docs/RENDERING.md).

## 02 / Módulos técnicos

| **MÓDULO** | **DOCUMENTACIÓN** | **PROPÓSITO** |
|:---|:---|:---|
| **01 / Arquitectura** | [Arquitectura](docs/ARCHITECTURE.md) | Límites del parche, configuración y renderizador |
| **02 / Laboratorio Android** | [Laboratorio AArch64](docs/ANDROID_LAB.md) | Alcance de pruebas y aislamiento |
| **03 / Renderizado** | [Matriz de renderizado](docs/RENDERING.md) | Glifos, colores, prioridad y fallback |
| **04 / Checkpoints** | [Checkpoints](docs/CHECKPOINTS.md) | Resultados reportados y limitaciones |
| **05 / Procedencia** | [Procedencia del código](docs/PROVENANCE.md) | Referencias upstream y discrepancia de receta |
| **06 / Empaquetado** | [Estado de packaging](packaging/README.md) | Bloqueos de lanzamiento |
| **07 / Pruebas** | [Inventario de pruebas](tests/README.md) | Ejercicios de laboratorio y cobertura |
| **08 / Reproducibilidad** | [Informe de reproducibilidad](docs/REPRODUCIBILITY.md) | Reconstrucción limpia y comparación de binarios y paquete |
| **09 / Recuperación** | [Informe de recuperación](docs/RECOVERY.md) | Cancelación, revisiones y restauración selectiva |

## 03 / Validación reportada

**Hito A08.6:** instalación nativa firmada 1.2-2 mediante Pacman oficial; 19 entradas, cero alteradas; nueve archivos verificados; ambos modos, consultas y repositorios equivalentes. Consulta [implementación Android](docs/ANDROID_RELEASE.md).

Los resultados siguientes proceden de transcripciones de terminal aportadas por el operador. No han sido reproducidos independientemente ni sometidos a una revisión forense del dispositivo Android.

| **CHECKPOINT** | **RESULTADO REPORTADO** |
|:---|:---|
| A06.1-R3 | Fakeroot TCP privado; UID simulado 0 mientras el UID del kernel permaneció en 1001; bind/listen en 127.0.0.1; archivos del sistema sin cambios |
| A06.1-R5 | 6/6 transacciones; 12/12 instalaciones de paquetes; 6/6 comprobaciones de renderizado; NoProgressBar produjo cero frames |
| A06.2-R1 | Firma confiable aceptada; paquetes sin firma, alterados y no confiables rechazados; cero instalaciones rechazadas |
| A07.1 | Firma del paquete oficial de recuperación verificada; activación y rollback ensayados en laboratorio privado |
| A07.2 | Paquete oficial de Pacman instalado y reinstalado en una raíz privada; payload y configuración original verificados |
| A07.3 | 2/2 ciclos de descarga HTTP local firmada, instalación y eliminación; glifos y colores ANSI observados; servidor loopback detenido |

**Límites importantes:** A07.3 utilizó un servidor HTTP temporal en loopback, no un repositorio HTTPS de producción. A07.2 utilizó **-dd** y **--noscriptlet** en una raíz de laboratorio vacía, por lo que no valida resolución de dependencias ni ejecución de scriptlets. Fakeroot no es un sandbox de seguridad ni forma parte del parche Pacman.

### Últimos hitos de investigación (reportados)

| Checkpoint | Resultado |
|---|---|
| A09.2–A09.3 | Validación visual de los modos instalados; 20 transacciones aisladas de regresión de terminal y 40/40 comprobaciones de payload |
| A09.4 | Cancelación, interrupción previa al commit, bloqueo residual, ciclo de revisiones y recuperación selectiva; 3,077 archivos restaurados y 1,008 registros históricos |
| A10.1 | 831 entradas fuente verificadas; 57/57 tareas de compilación limpia; 2/2 binarios finales y 9/9 payloads idénticos |
| A10.1-D3 | 20/22 entradas del archivo idénticas en atributos y contenido comparados; diferencias en BUILDINFO y MTREE; archivo completo no idéntico byte por byte |
| A10.2-B3 | 5/5 identidades Git exactas; parches de distribución y Cyber Pacman aplicados y revertidos en aislamiento |
| C4-D.2–D.3 | Paquete privado AArch64 `1.2-3` generado. Sus nueve archivos y la auditoría estática pasaron. |
| C4-D.4.1–D.4.3 | Aislamiento Android y staging autenticado establecidos; launchers, directivas de modo y rechazo de ABI de ambos launchers aprobados según lo reportado. |
| C4-D.4.4 | HOLD: la transacción aislada no encontró la clave de firma del laboratorio. No se completó ninguna instalación de las muestras; la preservación posterior de los originales pasó. |

La reproducibilidad local y la trazabilidad del código se demostraron según los resultados aportados, para el entorno examinado. A10.2-B4 confirmó la coincidencia del commit y árbol recuperados mediante HTTPS oficial; no se encontró firma incorporada. Revisión independiente de la evidencia, cumplimiento GPL y auditoría final pendientes. ThinkPad permanece pausado y la distribución pública en HOLD.

Consulta el [registro completo de checkpoints](docs/CHECKPOINTS.md), [reproducibilidad](docs/REPRODUCIBILITY.md) y [recuperación](docs/RECOVERY.md).

## 04 / Seguridad y estado de lanzamiento

- Los hashes de /usr/bin/pacman, /usr/bin/pacman-conf y /etc/pacman.conf del sistema se comprobaron según las transcripciones aportadas.
- El parche modifica el frontend; no reemplaza libalpm ni implementa infraestructura de firma de paquetes.
- Las pruebas de política de firmas utilizaron keyrings aislados y paquetes de prueba.
- Se instaló un paquete firmado en el chroot Android; el repositorio no distribuye binarios, instaladores ni archivos de claves.
- La procedencia exacta de la receta oficial del paquete ARM sigue sin resolverse. Es una cuestión de verificación pendiente, no evidencia de actividad maliciosa.
- Android alcanzó el hito funcional reportado de `1.2-2`. El candidato final `1.2-3` superó las pruebas aisladas de renderizado, launchers, instalación con firma obligatoria y eliminación. El fallo histórico de clave fue superado mediante recuperación de laboratorio.

Lee [SECURITY.md](SECURITY.md), [procedencia](docs/PROVENANCE.md) y el [roadmap](ROADMAP.md) antes de reutilizar cualquier artefacto.

## 05 / Parche fuente

El parche conservado está en [patches/cyber-pacman-v1.2.patch](patches/cyber-pacman-v1.2.patch).

Verifica el digest desde la raíz del repositorio:

~~~bash
sha256sum -c SHA256SUMS
~~~

SHA-256 esperado:

~~~text
5a5c4866bc78b50fd1e8ba2944543f24b087ba5cb0ce23b52987fdda326de884  patches/cyber-pacman-v1.2.patch
~~~

Este snapshot no incluye un checkout completo de upstream, un PKGBUILD validado, binarios de producción, claves de firma ni logs originales del dispositivo. Un digest coincidente identifica el archivo, pero no demuestra reproducibilidad de compilación ni compatibilidad upstream.

## 06 / Referencias e independencia

[Pacman upstream](https://gitlab.archlinux.org/pacman/pacman) · [Guía de contribución Pacman](https://pacman.archlinux.page/submitting-patches.html) · [Arch Linux](https://archlinux.org/) · [BlackArch](https://blackarch.org/) · [GNU GPL](https://www.gnu.org/licenses/old-licenses/gpl-2.0.html)

Proyecto de investigación independiente. No está afiliado, respaldado ni publicado oficialmente por Arch Linux, Arch Linux ARM, BlackArch o los mantenedores de Pacman. Conserva los avisos de copyright y licencia upstream al redistribuir código derivado.

**BLACKARCH OPS | Investigar. Renderizar. Verificar. Preservar.**

[Perfil BLACKARCH OPS](https://github.com/Sylviomanuel-netizen) · [Hydra Lab](https://github.com/Sylviomanuel-netizen/BlackArch-OPS-Hydra-Lab) · [Traffic Ops](https://github.com/Sylviomanuel-netizen/BlackArch-OPS-Traffic-Ops) · [SimpleX](https://github.com/Sylviomanuel-netizen/BlackArch-OPS-SimpleX)

## Android AArch64 | Distribución de código fuente V1.2-3

- [Código fuente](android/1.2-3/)
- [Estado de distribución y limitaciones](docs/ANDROID_SOURCE_DISTRIBUTION.md)
- [Documentación de compilación](android/1.2-3/BUILDING.md)
- [Estado de versión](android/1.2-3/RELEASE-STATUS.md)

V1.2-3 es un candidato Android validado en privado.
La reconstrucción independiente permanece sin verificar.
No se establece despliegue de producción ni
compatibilidad con sistemas x86_64.
