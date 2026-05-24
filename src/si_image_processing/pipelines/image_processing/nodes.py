from PIL import Image, ImageDraw, ImageFilter


def process_image(
    input_path: str,
    output_path: str,
    rotation_angle: int,
    filter_name: str,
    watermark_text: str,
) -> str:
    image = Image.open(input_path)

    # Dynamic rotation
    rotated = image.rotate(rotation_angle)

    # Dynamic filter application
    filter_map = {
        "EMBOSS": ImageFilter.EMBOSS,
        "FIND_EDGES": ImageFilter.FIND_EDGES,
    }
    selected_filter = filter_map.get(filter_name.upper())

    if selected_filter:
        filtered = rotated.filter(selected_filter)
    else:
        filtered = rotated

    # Dynamic watermark text
    draw = ImageDraw.Draw(filtered)
    draw.text((20, 20), watermark_text, fill="white")

    # Save output
    filtered.save(output_path)

    return output_path
