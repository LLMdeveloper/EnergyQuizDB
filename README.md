# EnergyQuizDB: Energy Conservation Knowledge Contest Dataset

**EnergyQuizDB** is a curated dataset of objective questions from the National Energy Conservation Awareness Week Knowledge Contest, organized by the [National Energy Conservation Center (China)](http://www.chinanecc.cn). It focuses on energy conservation, environmental protection, and low-carbon topics, providing a high-quality benchmark for evaluating large language models (LLMs) in domain-specific knowledge, particularly under varied role and context settings.

## 📊 Data Source
The original question bank was sourced from the official contest to ensure authority and topical relevance. To guarantee rigorous and reproducible evaluation:
- Only **objective questions** (single- and multiple-choice) were retained to avoid the stochasticity of open-ended responses.
- Questions with low generalizability (e.g., those referencing specific regions or enterprises) were excluded.
- After screening, **264 high-quality items** are included.

## 📁 Repository Structure

EnergyQuizDB/
├── EnergyQuizDB.json       # Main dataset (JSON format)
├── README.md               # This file
└── read_data.py      # Read JSON 

## 🧾 Data Format
The dataset is provided in **JSON** format, an array of objects with the following fields:

| Field      | Type             | Description                                                  |
| ---------- | ---------------- | ------------------------------------------------------------ |
| `id`       | string           | Unique identifier. IDs starting with `s-` denote **single-choice** questions; `m-` denotes **multiple-choice** questions. |
| `question` | string           | The question stem.                                           |
| `options`  | array of strings | List of answer choices, each prefixed with its corresponding letter (e.g., `"A. 机关事务工作"`). |
| `answer`   | string           | Correct answer(s). For single-choice, a single uppercase letter (e.g., `"A"`). For multiple-choice, a concatenated string of letters (e.g., `"ABCD"`). |
| `type`     | string           | Explicit question type: `"single"` or `"multiple"`.          |

**Example:**
```json
{
  "id": "s-1",
  "question": "中华人民共和国节省能源法中规定：国务院和县级以上地方各级人民政府管理（ ）的机构会同同级有关部门制定和组织实行本级公共机构节能规划。公共机构节能规划应当包括公共机构既有建筑节能改造计划。",
  "options": [
    "A.机关事务工作",
    "B.记录工作",
    "C.审计工作",
    "D.立法工作"
  ],
  "answer": "A",
  "type": "single"
}
```

## 🚀 Usage Examples

### Load with Python
```python
import json

with open('EnergyQuizDB.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"Total questions: {len(data)}")
print(data[0])
```

### Convert to pandas DataFrame
```python
import pandas as pd

df = pd.read_json('EnergyQuizDB.json')
print(df.head())
```
