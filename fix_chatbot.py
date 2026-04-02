import json

with open('1-Langchain/ChatBot1.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        for i, line in enumerate(cell['source']):
            if 'gemma3:4b' in line:
                cell['source'][i] = line.replace('gemma3:4b', 'llama-3.3-70b-versatile')
        # Clear outputs with error
        if cell.get('outputs'):
            has_error = False
            for out in cell['outputs']:
                if out.get('output_type') == 'error' or 'NotFoundError' in str(out):
                    has_error = True
            if has_error:
                cell['outputs'] = []

with open('1-Langchain/ChatBot1.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
