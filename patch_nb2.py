import json

with open('1-Langchain/SimpleLLMLCEL.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        for i, line in enumerate(cell['source']):
            if 'model=' in line and 'ChatGroq' in line:
                # Just replace whatever model string with a model that Groq actually supports, like llama-3.1-8b-instant
                import re
                cell['source'][i] = re.sub(r'model="[^"]+"', 'model="llama-3.1-8b-instant"', line)
            
            # Fix comma issue robustly
            if 'SystemMessage(content="Translate' in line and not line.strip().endswith(','):
                cell['source'][i] = line.replace(')\n', '),\n') if line.endswith('\n') else line + ','

with open('1-Langchain/SimpleLLMLCEL.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
