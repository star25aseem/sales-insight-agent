🧠 Sales Insight Agent

An intelligent sales analytics assistant that answers natural language questions about recent sales and provides interactive data insights through a CLI and web dashboard.

---

🚀 Features

* 🔍 Fetches real-time order data from the Mkonnekt Sales API
* 🧠 Integrates with OpenAI GPT (optional) for natural language Q&A
* 💾 Caching system to avoid redundant API calls
* 📊 Local analytics — compute revenue, top-selling items, and averages even offline
* 🖥️ Streamlit Web Dashboard for interactive exploration
* 🧩 Modular architecture (`analytics.py`, `llm.py`, `cache_utils.py`, `main.py`)

---

🏗️ Tech Stack

| Component              | Technology                    |
| ---------------------- | ----------------------------- |
| Programming Language   | Python 3.10+                  |
| Data Handling          | `requests`, `json`            |
| LLM Integration        | OpenAI GPT-4o-mini            |
| Date Handling          | `dateparser`                  |
| CLI                    | Python interactive prompt     |
| Web UI                 | Streamlit                     |
| Environment Management | `python-dotenv`, `.env` files |

---

⚙️ Setup Instructions

1️⃣ Clone & Install Dependencies

```bash
git clone https://github.com/star25aseem/sales-insight-agent.git
cd sales-insight-agent
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2️⃣ Add Your OpenAI API Key

Create a `.env` file:

```
OPENAI_API_KEY=sk-your-key-here
```

3️⃣ Run CLI Interface

```bash
python main.py
```

Sample commands:

```
Enter command (revenue / avg / top / exit): revenue
💰 Total revenue: $1243.56
```

4️⃣ Run Web Dashboard

```bash
streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

---

💡 Example CLI Output

```
✅ Orders fetched locally. Type 'help' to see options.

Enter command (revenue / avg / top / exit): top
🏆 Top selling items:
 - Coffee Large 20: $42.10
 - Sandwich: $39.99
 - Red Bull: $35.50
```

---

🧩 Project Structure

```
sales-insight-agent/
├── app.py               # Streamlit web UI
├── main.py              # CLI entry point
├── analytics.py         # Core analytics logic
├── llm.py               # LLM integration
├── cache_utils.py       # Local caching
├── requirements.txt
├── .env.example
└── README.md
```

---

🧠 Reflection

* Most challenging aspect: Mapping natural language to analytics without overusing the LLM.
* Improvement areas: Add date-based filtering (today, yesterday, last week).
* Interesting design: Modular design enables both CLI and web UI with minimal duplication.

---


