import os

from PIL import Image

from si_image_processing.pipelines.image_processing.nodes import process_image


def test_process_image_emboss(tmp_path):
    output_file = tmp_path / "output_emboss.jpg"
    result = process_image(
        input_path="data/01_raw/marte.jpg",
        output_path=str(output_file),
        rotation_angle=45,
        filter_name="EMBOSS",
        watermark_text="Test Emboss Watermark",
    )

    assert os.path.exists(result)
    assert result == str(output_file)

    # Verify that the image can be loaded back
    with Image.open(result) as img:
        assert img.size[0] > 0


def test_process_image_find_edges(tmp_path):
    output_file = tmp_path / "output_edges.jpg"
    result = process_image(
        input_path="data/01_raw/marte.jpg",
        output_path=str(output_file),
        rotation_angle=90,
        filter_name="FIND_EDGES",
        watermark_text="Test Edges Watermark",
    )

    assert os.path.exists(result)
    assert result == str(output_file)


def test_process_image_invalid_filter(tmp_path):
    output_file = tmp_path / "output_fallback.jpg"
    result = process_image(
        input_path="data/01_raw/marte.jpg",
        output_path=str(output_file),
        rotation_angle=180,
        filter_name="NON_EXISTENT_FILTER",
        watermark_text="Fallback Test",
    )

    assert os.path.exists(result)
    assert result == str(output_file)
