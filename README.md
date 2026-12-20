# 🧭 Deep Research Desk – Multi-Agent AI Research System

**Ask once. Four AI agents work together to research, analyze, write, and review a detailed report.**

Deep Research Desk is an AI-powered research application built using Python, LangChain, Groq, Tavily, and Streamlit. It uses a multi-agent workflow to automate the research process, from searching the web for relevant information to generating a structured research report and evaluating its quality.

The application provides an interactive dashboard where users can enter a research topic and watch four AI agents work sequentially to produce a comprehensive research report.

## 🚀 Features

- **Multi-Agent Architecture:** Four specialized AI agents collaborate to complete the research workflow.
- **AI-Powered Web Search:** Searches the web for recent and relevant information using Tavily.
- **Automated Web Scraping:** Extracts useful information from selected web pages.
- **AI Report Generation:** Generates detailed, structured, and professional research reports.
- **AI Critic and Evaluation:** Reviews the generated report and provides a score, strengths, and areas for improvement.
- **Interactive Streamlit Dashboard:** Provides a modern interface with live agent status updates.
- **Execution Time Tracking:** Displays the execution time of individual agents and the complete pipeline.
- **Report Export:** Download generated reports in Markdown and TXT formats.
- **Example Research Topics:** Includes predefined topics to help users get started quickly.

## 🧠 Multi-Agent Workflow

The system consists of four specialized agents working sequentially.

### 1. Search Agent 🔎
- Searches the web using the Tavily Search API.
- Finds recent and relevant information.
- Returns source titles, URLs, and search snippets.

### 2. Reader Agent 📖
- Selects a relevant URL from the search results.
- Scrapes the selected web page.
- Extracts useful textual information for deeper research.

### 3. Writer Agent ✍️
- Uses the collected search results and scraped content.
- Generates a detailed research report.
- Organizes the report into:
  - Introduction
  - Key Findings
  - Conclusion
  - Sources

### 4. Critic Agent 🧐
- Evaluates the generated research report.
- Provides a score out of 10.
- Identifies strengths and areas for improvement.
- Gives a final verdict on the report quality.

## 🔄 System Architecture

```text
             USER INPUT
                  |
                  v
          RESEARCH TOPIC
                  |
                  v
          +---------------+
          | SEARCH AGENT  |
          |    Tavily     |
          +---------------+
                  |
                  v
          +---------------+
          | READER AGENT  |
          | Web Scraping  |
          +---------------+
                  |
                  v
          +---------------+
          | WRITER AGENT  |
          | Report Writing|
          +---------------+
                  |
                  v
          +---------------+
          | CRITIC AGENT  |
          | Report Review |
          +---------------+
                  |
                  v
          FINAL RESEARCH REPORT
                  |
                  v
          CRITIC FEEDBACK
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent creation and LLM workflows |
| LangChain Core | Prompt templates and runnable chains |
| Groq | LLM inference |
| GPT-OSS-120B | Language model used for research and report generation |
| Tavily | Web search API |
| BeautifulSoup | Web page content extraction |
| Requests | HTTP requests and web scraping |
| Streamlit | Interactive web application |
| Rich | Terminal output formatting |
| Python Dotenv | Environment variable management |

## 📁 Project Structure

```text
Deep-Research-Desk/
│
├── Uiproject.py
│   └── Streamlit application and dashboard
│
├── agents.py
│   └── Search agent, reader agent,
│       writer chain and critic chain
│
├── pipeline.py
│   └── Command-line research pipeline
│
├── tools.py
│   └── Tavily search and web scraping tools
│
├── requirements.txt
│   └── Project dependencies
│
├── .env
│   └── API keys and environment variables
│
└── README.md
    └── Project documentation
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate to the project directory:

```bash
cd Deep-Research-Desk
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Install additional packages used by the application:

```bash
pip install langchain-groq rich streamlit
```

### Step 4: Configure API Keys

Create a `.env` file in the root directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

**Note:** Obtain API keys from:

- Groq: https://console.groq.com/
- Tavily: https://tavily.com/

Never upload your actual `.env` file or expose API credentials publicly.

### Step 5: Run the Application

Start the Streamlit application:

```bash
streamlit run Uiproject.py
```

Open the local URL displayed in your terminal to access the application.

### Deploy to Streamlit Community Cloud

1. Connect the GitHub repository in Streamlit Community Cloud and select `Uiproject.py` as the app file.
2. In **Advanced settings → Secrets**, add the keys in TOML format:

   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   TAVILY_API_KEY = "your_tavily_api_key"
   ```

3. Deploy the app. Keep these values in Streamlit secrets; do not commit them to GitHub.

## 💻 Command-Line Execution

The project also supports running the research pipeline directly through the terminal.

Execute:

```bash
python pipeline.py
```

Enter your research topic when prompted.

The pipeline will execute all four stages and return the research results, scraped content, generated report, and critic feedback.

## 📊 Application Dashboard

The Streamlit dashboard provides:

- Research topic input.
- Predefined example topics.
- Live status tracking for all four agents.
- Individual agent execution times.
- Total execution time.
- Generated research report.
- Critic evaluation and feedback.
- Search results and scraped content.
- Markdown and TXT report downloads.

## 🔮 Future Improvements

Potential enhancements for future versions include:

- Parallel execution of independent research agents.
- Multiple-source scraping and information extraction.
- Improved source verification and citation handling.
- Automatic report improvement using critic feedback.
- PDF report generation.
- Research history and report storage.
- User authentication and personalized research workspaces.
- Advanced agent orchestration and workflow optimization.

## ⚠️ Limitations

- Search results depend on the Tavily API.
- Some websites may block automated scraping.
- The reader currently processes a limited portion of search results.
- The critic evaluates the report but does not automatically rewrite it.
- Generated reports should be fact-checked before being used for important decisions.

## 👨‍💻 Author

**Developed as a Multi-Agent AI Research Automation Project.**

Built with Python, LangChain, Groq, Tavily, and Streamlit.


## 👨‍💻 Author

**Aditya ([@adityami2245](https://github.com/adityami2245))**

GitHub: https://github.com/adityami2245

Developed as a Multi-Agent AI Research Automation Project.

Built with Python, LangChain, Groq, Tavily, and Streamlit.

---

⭐ If you find this project interesting, consider giving the repository a star!

**Ask once. Research smarter. Let AI agents do the work.**

---
