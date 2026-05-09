from pathlib import Path
p = Path('notebooks/house_prices_regression.ipynb')
text = p.read_text(encoding='utf-8')
idx = text.find('plt.title(\\"\\")')
print('idx', idx)
start = max(0, idx-40)
end = min(len(text), idx+80)
print(repr(text[start:end]))
