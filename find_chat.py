import json

with open('1-Langchain/GettingStarted.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)
for i, cell in enumerate(nb['cells']):
    if cell['cell_type'] == 'code' and any('ChatGroq' in line for line in cell['source']):
        print(f'Found ChatGroq in cell {i}:')
        print(repr(cell['source']))
