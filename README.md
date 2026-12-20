🤖 Multi-Agent AI Research Assistant

An AI-powered research automation system built with Python, LangChain, Groq, and Tavily. This project uses multiple specialized AI agents to search the web, extract useful information, generate detailed research reports, and review the final output.

The goal is to automate the research process using a collaborative multi-agent architecture.

🚀 Features
🔍 Search Agent: Searches the web for recent and reliable information using Tavily.
📖 Reader Agent: Extracts relevant website content using BeautifulSoup.
✍️ Writer Chain: Generates structured and detailed research reports using Groq.
🧐 Critic Chain: Reviews the generated report and provides a score, strengths, and areas for improvement.
⏱️ Execution Time Tracking: Measures execution time for individual agents and the complete pipeline.
🔗 Automated Workflow: Connects all four stages into one research pipeline.
🏗️ Project Architecture
text
          User Input (Research Topic)
                     |
                     ▼
              🔍 Search Agent
                 (Tavily)
                     |
                     ▼
              📖 Reader Agent
             (BeautifulSoup)
                     |
                     ▼
               ✍️ Writer Chain
                  (Groq)
                     |
                     ▼
               🧐 Critic Chain
                  (Groq)
                     |
                     ▼
                Final Output
              Research Report

🛠️ Technologies Used
Technology	Purpose
Python	Core programming language
LangChain	Agent and chain orchestration
LangGraph	Agent execution framework
Groq	LLM inference
Tavily	Web search
BeautifulSoup	Web scraping
Requests	HTTP requests
Python-dotenv	Environment variable management
📂 Project Structure
text
Multiagent-AI/
│
├── agents.py
├── tools.py
├── pipeline.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md

⚙️ Installation and Setup
1. Clone the repository
bash
git clone https://github.com/adityami22/Multiagent-AI.git

2. Navigate to the project directory
bash
cd Multiagent-AI

3. Create a virtual environment
bash
python -m venv .venv


Activate it on Windows:

bash
.venv\Scripts\activate

4. Install dependencies
bash
pip install -r requirements.txt

5. Configure API keys

Create a .env file in the root directory:

env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key


Get your API keys:

Groq: https://console.groq.com/
Tavily: https://app.tavily.com/

Important: Never upload your .env file or expose your API keys publicly.

▶️ Usage

Run the main pipeline:

bash
python pipeline.py


Enter your research topic:

text
Enter a research topic: Artificial Intelligence in Healthcare


The system will automatically:

Search the web for relevant information.
Select a relevant URL and scrape its content.
Generate a detailed research report.
Review the report using the Critic Chain.
Display execution time for each stage and the complete pipeline.
📊 Sample Output
text
step 1 - search agent is working ...
Search execution time: XX seconds

step 2 - reader agent is working ...
Reader execution time: XX seconds

step 3 - Writer is drafting the report ...
Writer execution time: XX seconds

step 4 - critic is reviewing the report
Critic execution time: XX seconds

TOTAL PIPELINE EXECUTION TIME
Total time: XX seconds


Execution times depend on network conditions, model response times, and API usage.

🔮 Future Improvements
Build a web-based user interface.
Add PDF report export functionality.
Improve research source verification.
Add support for multiple URLs.
Implement parallel agent execution.
Add report download functionality.
Deploy the application online.
🎯 Project Goal

The main objective of this project is to understand and implement multi-agent AI systems, tool calling, LLM orchestration, web research automation, and collaborative AI workflows.

👨‍💻 Author

Aditya

GitHub: @adityami22
Repository: Multiagent-AI

⭐ If you find this project interesting, consider giving the repository a star!
