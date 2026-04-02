import json

with open('1-Langchain/SimpleLLMLCEL.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        # Replace gemma2-9b-it with llama-3.1-8b-instant
        for i, line in enumerate(cell['source']):
            if 'gemma2-9b-it' in line:
                cell['source'][i] = line.replace('gemma2-9b-it', 'llama-3.1-8b-instant')
            
            # Fix comma issue
            if 'SystemMessage(content="Translate the following from english to German")\n' == line:
                cell['source'][i] = '    SystemMessage(content="Translate the following from english to German"),\n'

with open('1-Langchain/SimpleLLMLCEL.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
