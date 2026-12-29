# 🔬 ResearchMind – Multi-Agent AI Research System

An AI-powered research automation system that uses multiple specialized agents to search the web, extract relevant information, generate structured research reports, and evaluate the quality of the generated reports.

Built using **Python, LangChain, LangGraph, Groq, Tavily, and Streamlit**.

---

## 📌 Project Overview

ResearchMind is designed to automate the research process using an AI-powered multi-agent workflow.

Instead of manually searching multiple websites, reading articles, and preparing reports, users can simply enter a research topic. The system gathers relevant information from the web, processes it, generates a structured research report, and evaluates the final output.

The system consists of two tool-enabled agents and two LLM chains, each responsible for a specific stage of the research workflow.

## ✨ Key Features

- **Automated Web Research:** Searches the internet for relevant information using Tavily.
- **Intelligent Information Extraction:** Extracts useful content from relevant web pages.
- **AI-Powered Report Generation:** Creates detailed and structured research reports.
- **AI-Based Critic:** Evaluates generated reports and provides feedback.
- **Multi-Agent Workflow:** Separates research, information extraction, writing, and evaluation into specialized stages.
- **Interactive Interface:** Provides a user-friendly Streamlit application.
- **LLM Integration:** Uses Groq API with the GPT-OSS model for language generation.

## 🏗️ System Architecture

The project follows a sequential multi-agent research workflow.

```text
             USER INPUT
                  |
                  v
          +---------------+
          |  Streamlit UI |
          +---------------+
                  |
                  v
          +---------------+
          | Search Agent  |
          |   (Tavily)    |
          +---------------+
                  |
                  v
          +---------------+
          | Reader Agent  |
          | Website Data  |
          |  Extraction   |
          +---------------+
                  |
                  v
          +---------------+
          |  Writer Chain |
          | Research Report|
          +---------------+
                  |
                  v
          +---------------+
          |  Critic Chain |
          | Report Review |
          +---------------+
                  |
                  v
          +---------------+
          | Final Research|
          |     Report    |
          +---------------+
```

### Workflow Explanation

**1. Search Agent**

- Receives the research topic.
- Uses the Tavily search tool to find relevant web pages.
- Identifies useful sources for further processing.

**2. Reader Agent**

- Processes selected web pages.
- Extracts relevant information using the web scraping tool.
- Collects research material for report generation.

**3. Writer Chain**

- Uses the gathered research information.
- Generates a structured research report.
- Organizes the report into introduction, key findings, conclusion, and sources.

**4. Critic Chain**

- Reviews the generated research report.
- Evaluates the quality of the content.
- Identifies strengths and areas for improvement.
- Provides a score and final verdict.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent and LLM orchestration |
| LangGraph | Agent execution framework |
| Groq API | LLM inference |
| GPT-OSS | Language model |
| Tavily API | Web search |
| BeautifulSoup | HTML parsing and content extraction |
| Requests | HTTP requests and web scraping |
| Streamlit | Interactive web interface |
| python-dotenv | Environment variable management |

## 📂 Project Structure

```text
Multi-Agent-Research-System/
│
├── agents.py              # Search and Reader agents,
│                          # Writer and Critic chains
│
├── app.py                 # Streamlit application
│
├── pipeline.py            # Research workflow orchestration
│
├── tools.py               # Web search and scraping tools
│
├── requirements.txt       # Python dependencies
│
├── .env.example           # Example environment variables
│
├── .gitignore             # Files excluded from Git
│
└── README.md              # Project documentation
```

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.10 or higher
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Multi-Agent-Research-System.git
```

Navigate into the project directory:

```bash
cd Multi-Agent-Research-System
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment.

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If `langchain-groq` is not included in your requirements file, install it using:

```bash
pip install langchain-groq
```

### 4. Configure API Keys

Create a `.env` file in the root directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Get your API keys from:

- [Groq Console](https://console.groq.com/)
- [Tavily Dashboard](https://app.tavily.com/)

**Important:** Never upload your actual `.env` file or API keys to GitHub.

### 5. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🚀 How to Use

1. Launch the Streamlit application.
2. Enter a research topic in the input field.
3. Start the research process.
4. The Search Agent retrieves relevant information.
5. The Reader Agent extracts useful content.
6. The Writer Chain generates the research report.
7. The Critic Chain evaluates the generated report.
8. Review the final report and feedback.

### Example Research Topics

- Latest developments in Artificial Intelligence.
- Applications of Large Language Models.
- Impact of Machine Learning in Healthcare.
- Future of Autonomous Vehicles.
- Cybersecurity challenges in cloud computing.

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `GROQ_API_KEY` | API key for Groq LLM inference |
| `TAVILY_API_KEY` | API key for Tavily web search |

## 🔮 Future Improvements

- Implement parallel execution of independent research tasks.
- Add support for multiple LLM providers.
- Introduce source credibility verification.
- Generate downloadable PDF research reports.
- Add research history and session management.
- Improve report quality through iterative refinement.
- Add citations and references for individual claims.
- Introduce advanced multi-agent coordination.

## 🎯 Learning Outcomes

Through this project, the following concepts and technologies are explored:

- Building AI agents using LangChain.
- Creating tool-enabled agents.
- Integrating LLM APIs into Python applications.
- Performing automated web research.
- Extracting information from websites.
- Designing LLM-powered research pipelines.
- Building interactive applications using Streamlit.
- Managing API credentials using environment variables.

## 👨‍💻 Author

**Sandeep Panigrahi**

B.Tech – Computer Science and Engineering

GitHub: [Your GitHub Profile](https://github.com/YOUR_USERNAME)

---

## 📄 License

This project is developed for educational and learning purposes.

---

⭐ If you find this project interesting, consider giving it a star!
