### Load with Python
import json

with open('EnergyQuizDB.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total questions: {len(data)}")
print(data[0])

### Convert to pandas DataFrame
import pandas as pd

df = pd.read_json('EnergyQuizDB.json')
print(df.head())
