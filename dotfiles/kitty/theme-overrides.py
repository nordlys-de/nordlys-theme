import os

theme_paths = [
    os.path.expanduser("~/.config/kitty/nordlys.conf"),
    os.path.expanduser("~/.config/kitty/dank-theme.conf"),
]
is_light = False
for theme_path in theme_paths:
    try:
        with open(theme_path, encoding="utf-8") as f:
            for line in f:
                parts = line.split()
                if len(parts) >= 2 and parts[0] == "background" and parts[1].startswith("#"):
                    hex_bg = parts[1].lstrip("#")
                    if len(hex_bg) == 6:
                        r = int(hex_bg[0:2], 16)
                        g = int(hex_bg[2:4], 16)
                        b = int(hex_bg[4:6], 16)
                        # Perceived luminance
                        is_light = (0.299 * r + 0.587 * g + 0.114 * b) > 127
                    break
        break
    except OSError:
        continue

if is_light:
    print("background_opacity 0.9")
    print('font_family family="CaskaydiaMono Nerd Font" style=SemiBold')
    print('italic_font family="CaskaydiaMono Nerd Font" style="SemiBold Italic"')
    print('bold_font family="CaskaydiaMono Nerd Font" style=Bold')
    print('bold_italic_font family="CaskaydiaMono Nerd Font" style="Bold Italic"')
    print("text_composition_strategy 1.0 30")
else:
    print("background_opacity 0.8")
    print("font_family CaskaydiaMono Nerd Font")
    print("italic_font auto")
    print("bold_font auto")
    print("bold_italic_font auto")
    print("text_composition_strategy platform")
