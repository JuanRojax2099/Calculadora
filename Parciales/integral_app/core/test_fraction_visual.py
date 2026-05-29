import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ui.latex_renderer import ProfessionalLaTeXRenderer


def test_fraction_visual_conversion_uses_fraction_style():
    renderer = ProfessionalLaTeXRenderer()

    rendered = renderer.convert_to_text_format('1/2')

    assert '½' in rendered or '⁄' in rendered
