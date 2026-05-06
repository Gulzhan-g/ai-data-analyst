# AI Data Analysis with Gemini
## Overview
This project performs exploratory data analysis (EDA) on a global credit card dataset and generates structured insights using a Large Language Model (Google Gemini).
It was developed as a practical application of Prompt Engineering concepts, integrating Generative AI into a data analysis workflow.
The project combines traditional data analysis (Pandas, visualization) with LLM-based reasoning to produce structured, business-oriented insights and recommendations.

## Dataset
**Global Credit Card Profiles & Rewards Dataset (120+ Cards)**
The dataset contains structured information about 120+ credit card products across multiple regions:
* India
* USA
* UK
* Canada
* Australia
* Singapore
* UAE
* KSA
### Data includes:
* Annual fees
* Issuers
* Regions
* Card attributes and rewards
### Use cases:
* Exploratory Data Analysis (EDA)
* Market comparison
* Recommendation systems
---
## Features
* Data cleaning and preprocessing
* Feature transformation (Annual Fee normalization)
* Exploratory Data Analysis (EDA)
* Data visualization (Seaborn / Matplotlib)
* AI-powered insights using Gemini API
* Prompt Engineering for structured output
---
## Tech Stack
* Python
* Pandas
* Matplotlib / Seaborn
* Google Gemini API
* python-dotenv
---
## Project Structure

```
project/
│
├── data/                  # dataset
│   └── data.csv
│
├── notebooks/             # Jupyter notebooks
│
├── src/                   # main source code
│   └── main.py
│
├── Visualizations.png     # example plots
├── output.txt             # AI-generated insights
│
├── .env                   # environment variables (not tracked)
├── .gitignore
├── requirements.txt
└── README.md
```

---
## Setup
### 1. Clone repository

```bash
git clone https://github.com/Gulzhan-g/ai-data-analysis-gemini.git
cd ai-data-analysis-gemini
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create `.env` file

```env
GEMINI_API_KEY=your_api_key_here
```

---

## Run the project

```bash
python src/main.py
```
---
## Visualization Example
![Visualization](Visualizations.png)
---
## Example Workflow
1. Load dataset
2. Clean and preprocess data
3. Generate statistical summary
4. Send structured prompt to Gemini
5. Receive insights and recommendations
---
## Example Prompt

```
You are a senior data analyst.

Dataset columns:
...

Dataset summary:
...

Tasks:
1. Key insights
2. Patterns
3. Business recommendations
```

---
## Example Output

* Key insights about regional distribution
* Patterns in annual fees and issuers
* Business recommendations for product positioning
---
## Key Learnings
* Integration of LLMs into data pipelines
* Prompt Engineering for analytical tasks
* Combining EDA with AI-generated insights
* Working with environment variables and API security
---
## Notes
* `.env` is excluded from version control for security
* API key is required to run AI analysis
---
## Author
Pet-project focused on Data Analysis and Generative AI integration.
