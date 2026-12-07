# Rendering behavior

## Progress modes

| **MODE** | **FILLED / CELL** | **REMAINING** | **MARKER** | **SELECTION** |
|:---|:---:|:---:|:---:|:---|
| CyberProgress | U+2593 ▓ | U+2592 ▒ | U+25C6 ◆ | When enabled and StealthMatrix is disabled |
| StealthMatrix | U+00B7 · | U+00B7 · | U+25C6 ◆ | Highest custom-mode priority |
| ASCII fallback | # | - | > | Used when required Unicode width checks fail |
| Legacy ILoveCandy | Existing Pacman behavior | Existing behavior | Existing behavior | Used only when custom modes are inactive |
| NoProgressBar | None | None | None | Existing Pacman suppression behavior |

## Selection precedence

1. StealthMatrix
2. CyberProgress
3. Existing ILoveCandy behavior
4. Existing default progress rendering

NoProgressBar suppresses the progress display through Pacman's existing option handling.

## Color behavior

The patch applies custom colors only when Pacman's color mode is enabled:

- Filled cells and percentage use the existing error color.
- The moving marker uses the existing meta color.
- Remaining cells use ANSI 256-color value 238.
- Brackets use ANSI 256-color value 252.
- The renderer resets to Pacman's configured no-color sequence after colored output.

Custom color is conditional on Pacman's color setting. A09.3 exercised no-color output in both modes under the recorded test conditions. The installed custom configurations enable Color.

## Width and fallback

The patch checks the terminal width of the required Unicode characters using wcwidth. Unicode glyphs are used only when each required glyph occupies exactly one column. Otherwise the renderer uses ASCII fallback characters.

A09.3 checked widths of 40, 60 and 120 columns, locale and glyph fallback, noninteractive output and dynamic resizing in the Android lab. Coverage applies to the tested fixtures and terminal settings. The exact packaged `1.2-3` remains pending functional validation.

## Configuration reporting

The patch adds CyberProgress and StealthMatrix to Pacman's frontend option parsing and to pacman-conf output/listing. These directives are not recognized by an unmodified Pacman build. Do not add them to the official /etc/pacman.conf. The installed Android edition selects separate cyber.conf and stealth.conf through its launchers. See [deployment guide](ANDROID_RELEASE.md).