from pathlib import Path
p = Path('notebooks/house_prices_regression.ipynb')
text = p.read_text(encoding='utf-8')
old = '    "plt.title(\\"\\")\\n",\n    "plt.show() "'
new = '    "plt.show() "'
if old in text:
    text = text.replace(old, new, 1)
    p.write_text(text, encoding='utf-8')
    print('replaced')
else:
    print('old not found')
