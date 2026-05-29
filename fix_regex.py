from pathlib import Path

p = Path('Parciales/integral_app/ui/latex_renderer.py')
text = p.read_text(encoding='utf-8')
text = text.replace("r'\\\\left\\\\[': '['", "r'\\\\left\\[': '['")
text = text.replace("r'\\\\right\\\\]': ']'", "r'\\\\right\\]': ']'" )
text = text.replace("r'\\\\left\\\\{': '{'", "r'\\\\left\\{': '{'" )
text = text.replace("r'\\\\right\\\\}': '}'", "r'\\\\right\\}': '}'" )
text = text.replace("r'\\\\left\\\\[': r'['", "r'\\\\left\\[': r'['" )
text = text.replace("r'\\\\right\\\\]': r']'", "r'\\\\right\\]': r']'" )
p.write_text(text, encoding='utf-8')
print('replacements applied to', p)
