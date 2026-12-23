# AI Research Assistant

An AI-powered research assistant that uses three specialized agents to research a topic, summarize findings, and generate a structured research report.

## Features

- Automated web research using DuckDuckGo Search.
- AI-powered research summarization using Google Gemini.
- Automatic research report generation.
- Structured reports with references and source URLs.
- Interactive web interface built with Gradio.
- Downloadable research reports in Markdown format.

## AI Agent Architecture

1. **Web Researcher:** Searches the web and collects relevant information.
2. **Research Summarizer:** Uses Google Gemini to analyze and summarize the collected information.
3. **Report Generator:** Creates a structured research report with references.

## Technology Stack

- Python
- Google Gemini API
- DuckDuckGo Search
- Gradio
- Python-dotenv

## Project Structure

```text
AI-Research-Assistant/
│
├── agents.py
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
└── research_report.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project directory:

```bash
cd AI-Research-Assistant
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the virtual environment:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Create a `.env` file and add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key
```

## Run the Application

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal.

## Output

The application generates:
- Research summary
- Final research report
- Downloadable Markdown report
- Research source links

## Security

Never upload your `.env` file or expose your API key publicly. The `.env` file is excluded using `.gitignore`.

## Limitations

- Research quality depends on available web search results.
- The system primarily analyzes search-result information rather than reading every full research paper.
- AI-generated findings should be verified using the original sources.

## Author

Developed as part of a Generative AI and Large Language Models internship project.