import json
import os

filepath = '1-Langchain/GettingStarted.ipynb'

with open(filepath, 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code' and any('ChatGroq' in line for line in cell['source']):
        source = cell['source']
        if not any('load_dotenv()' in line for line in source):
            # Replace the source with a version that loads env variables
            new_source = [
                "import os\n",
                "from dotenv import load_dotenv\n",
                "load_dotenv()\n",
                "\n"
            ] + source
            
            # Find the ChatGroq line and append api_key if not there
            for i, line in enumerate(new_source):
                if 'ChatGroq(' in line and 'api_key' not in line:
                    if line.endswith(')\n'):
                        line = line[:-2] + ", api_key=os.getenv(\"GROQ_API_KEY\"))\n"
                    elif line.endswith(')'):
                        line = line[:-1] + ", api_key=os.getenv(\"GROQ_API_KEY\"))"
                    new_source[i] = line
            
            cell['source'] = new_source
            if 'outputs' in cell:
                cell['outputs'] = []

with open(filepath, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)
