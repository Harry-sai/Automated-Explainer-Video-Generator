from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os
import random

from config.settings import *


def _to_rgb(color):
    if isinstance(color, tuple):
        return color[:3]

    if isinstance(color, str):
        value = color.lstrip("#")

        if len(value) == 3:
            value = "".join(channel * 2 for channel in value)

        if len(value) == 6:
            return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))

    return 255, 255, 255


def _load_font():
    for font_name in ("arial.ttf", "segoeui.ttf", "calibri.ttf", "verdana.ttf"):
        try:
            return ImageFont.truetype(font_name, FONT_SIZE)
        except OSError:
            continue

    return ImageFont.load_default()


def wrap_text(draw, text, font, max_width):
    """
    Wrap text by measured pixel width, not only character count.
    """
    words = text.split()

    if not words:
        return ""

    lines = []
    current_line = [words[0]]

    for word in words[1:]:
        candidate = " ".join(current_line + [word])

        if draw.textlength(candidate, font=font) <= max_width:
            current_line.append(word)
        else:
            lines.append(" ".join(current_line))
            current_line = [word]

    lines.append(" ".join(current_line))

    return "\n".join(lines)


def create_gradient_background(width, height, start_color, end_color):
    start_rgb = _to_rgb(start_color)
    end_rgb = _to_rgb(end_color)

    image = Image.new("RGB", (width, height), color=start_rgb)
    draw = ImageDraw.Draw(image)

    max_index = max(height - 1, 1)

    for y in range(height):
        blend = y / max_index
        row_color = tuple(
            int(start_rgb[i] + (end_rgb[i] - start_rgb[i]) * blend)
            for i in range(3)
        )
        draw.line((0, y, width, y), fill=row_color)

    return image


def add_soft_glow(image, accent_color):
    width, height = image.size
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    accent_rgb = _to_rgb(accent_color)

    draw.ellipse(
        (
            -int(width * 0.25),
            -int(height * 0.45),
            int(width * 0.75),
            int(height * 0.55),
        ),
        fill=accent_rgb + (55,),
    )
    draw.ellipse(
        (
            int(width * 0.35),
            int(height * 0.10),
            int(width * 1.15),
            int(height * 1.05),
        ),
        fill=(255, 255, 255, 30),
    )

    overlay = overlay.filter(ImageFilter.GaussianBlur(120))

    return Image.alpha_composite(image.convert("RGBA"), overlay)


def add_color_blobs(image, blob_colors, seed):
    width, height = image.size
    rng = random.Random(seed)
    overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)

    for color in blob_colors:
        rgb = _to_rgb(color)
        radius = rng.randint(int(width * 0.22), int(width * 0.45))
        center_x = rng.randint(-int(width * 0.1), int(width * 1.1))
        center_y = rng.randint(-int(height * 0.1), int(height * 1.1))

        draw.ellipse(
            (
                center_x - radius,
                center_y - radius,
                center_x + radius,
                center_y + radius,
            ),
            fill=rgb + (rng.randint(70, 120),),
        )

    overlay = overlay.filter(ImageFilter.GaussianBlur(130))

    return Image.alpha_composite(image.convert("RGBA"), overlay)


def add_film_grain(image):
    noise = Image.effect_noise(image.size, 12).convert("L")
    noise_rgba = Image.merge("RGBA", (noise, noise, noise, noise.point(lambda p: 20)))
    return Image.alpha_composite(image.convert("RGBA"), noise_rgba)


def add_vignette(image):
    width, height = image.size
    vignette_mask = Image.new("L", (width, height), 220)
    mask_draw = ImageDraw.Draw(vignette_mask)
    mask_draw.ellipse(
        (
            int(width * 0.08),
            int(height * 0.10),
            int(width * 0.92),
            int(height * 0.90),
        ),
        fill=0,
    )
    vignette_mask = vignette_mask.filter(ImageFilter.GaussianBlur(90))

    dark_overlay = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    dark_overlay.putalpha(vignette_mask)

    return Image.alpha_composite(image.convert("RGBA"), dark_overlay)


def create_slides(text_list, slides_dir):

    slide_files = []
    font = _load_font()
    os.makedirs(slides_dir, exist_ok=True)

    for i, text in enumerate(text_list):

        theme = BACKGROUND_THEMES[(i // 2) % len(BACKGROUND_THEMES)]
        gradient_start, gradient_end = theme["gradient"]
        blob_colors = theme["blobs"]

        img = create_gradient_background(
            VIDEO_WIDTH,
            VIDEO_HEIGHT,
            start_color=gradient_start,
            end_color=gradient_end,
        )
        img = add_color_blobs(img, blob_colors, seed=100 + i)
        img = add_soft_glow(img, ACCENT_COLOR)
        img = add_film_grain(img)
        img = add_vignette(img)

        draw = ImageDraw.Draw(img, "RGBA")

        panel_left = SLIDE_PADDING
        panel_right = VIDEO_WIDTH - SLIDE_PADDING
        panel_top = int(VIDEO_HEIGHT * 0.16)
        panel_bottom = int(VIDEO_HEIGHT * 0.84)

        draw.rounded_rectangle(
            (panel_left, panel_top, panel_right, panel_bottom),
            radius=36,
            fill=PANEL_FILL,
            outline=PANEL_BORDER_COLOR,
            width=2,
        )

        accent_rgb = _to_rgb(ACCENT_COLOR)
        draw.rounded_rectangle(
            (panel_left + 36, panel_top + 26, panel_left + 216, panel_top + 34),
            radius=4,
            fill=accent_rgb + (220,),
        )

        max_text_width = (panel_right - panel_left) - 120
        wrapped_text = wrap_text(draw, text, font, max_text_width)

        bbox = draw.multiline_textbbox(
            (0, 0),
            wrapped_text,
            font=font,
            align="center",
            spacing=TEXT_LINE_SPACING,
        )

        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = panel_left + ((panel_right - panel_left) - text_width) // 2
        y = panel_top + ((panel_bottom - panel_top) - text_height) // 2

        draw.multiline_text(
            (x + 2, y + 2),
            wrapped_text,
            fill=(0, 0, 0, 170),
            font=font,
            align="center",
            spacing=TEXT_LINE_SPACING,
        )

        draw.multiline_text(
            (x, y),
            wrapped_text,
            fill=_to_rgb(TEXT_COLOR) + (255,),
            font=font,
            align="center",
            spacing=TEXT_LINE_SPACING,
        )

        slide_path = os.path.join(slides_dir, f"slide_{i}.png")

        img.convert("RGB").save(slide_path)

        slide_files.append(slide_path)

    return slide_files
