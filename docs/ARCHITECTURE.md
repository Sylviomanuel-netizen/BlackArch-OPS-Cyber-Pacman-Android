# Architecture

## Scope

Cyber Pacman V1.2 is a downstream Pacman frontend experiment. The preserved patch changes four source files:

| **FILE** | **RESPONSIBILITY** |
|:---|:---|
| src/pacman/callback.c | Selects and renders progress-bar glyphs, colors and percentage |
| src/pacman/conf.c | Parses CyberProgress and StealthMatrix configuration directives |
| src/pacman/conf.h | Adds the two option fields to the frontend configuration structure |
| src/pacman/pacman-conf.c | Exposes the directives through Pacman configuration inspection |

The recorded patch contains 66 insertions and 3 deletions. This patch does not modify libalpm.

## Runtime flow

~~~mermaid
flowchart TD
    A[pacman.conf] --> B[conf.c option parser]
    B --> C[frontend configuration]
    C --> D[callback.c progress renderer]
    D --> E{renderer mode}
    E -->|StealthMatrix| F[matrix glyph set]
    E -->|CyberProgress| G[cyber block glyph set]
    E -->|legacy| H[existing Pacman renderer]
    E -->|NoProgressBar| I[no progress display]
    J[pacman-conf] --> K[configuration reporting]
    C --> K
~~~

## Mode selection

- StealthMatrix takes priority when enabled.
- CyberProgress is selected when enabled and StealthMatrix is not enabled.
- Both custom modes take precedence over the legacy ILoveCandy rendering branch in the patched callback.
- NoProgressBar suppresses progress display through the existing Pacman behavior.

## Rendering boundaries

CyberProgress uses U+2593 for filled cells, U+2592 for remaining cells and U+25C6 for the moving marker. StealthMatrix uses U+00B7 for cells and U+25C6 for the marker. Unicode output is selected only when the relevant wcwidth checks return one column. Otherwise, the renderer falls back to ASCII characters.

Color is conditional on Pacman's color setting. The patch uses the existing error and meta color strings plus ANSI 256-color values for remaining cells and brackets.

See [RENDERING.md](RENDERING.md) for the mode matrix and [CHECKPOINTS.md](CHECKPOINTS.md) for reported validation.

## Android laboratory boundary

The reported Android runtime used a private TCP fakeroot build to provide simulated ownership semantics without real root privileges. The process bound its coordination socket to 127.0.0.1. Fakeroot is not a sandbox, does not isolate filesystem or kernel access, and is not a production dependency of the patch.