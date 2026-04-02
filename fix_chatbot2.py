import json

with open('1-Langchain/ChatBot1.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        for i, line in enumerate(cell['source']):
            if 'input_message_key="messages"' in line:
                cell['source'][i] = line.replace('input_message_key="messages"', 'input_messages_key="messages"')
        
        # Clear outputs with error
        if cell.get('outputs'):
            has_error = False
            for out in cell['outputs']:
                if out.get('output_type') == 'error' or 'KeyError' in str(out):
                    has_error = True
            if has_error:
                cell['outputs'] = []

with open('1-Langchain/ChatBot1.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
