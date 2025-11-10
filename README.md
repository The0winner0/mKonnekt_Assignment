# Sales Insight Agent

A simple and intelligent CLI tool that analyzes sales data using **OpenAI’s LLM** and the **Mkonnekt Sales API**.  


---

## Setup & Run

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/sales-insight-agent.git
cd sales-insight-agent
````


```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root and add your API keys:

```bash
OPENAI_API_KEY=<your_openai_api_key>
MKONNEKT_API_KEY=<your_mkonnekt_api_key>
```

### 4. Run the agent

```bash
python main.py
```
