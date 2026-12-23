# LangChain Multi-Agent Research System

An autonomous research application that uses multiple LangChain agents and LCEL chains to search the web, extract relevant content, draft a structured report, and provide a critical review.

The project includes a Streamlit web interface and a command-line entry point.

## Features

- Searches recent and reliable web sources with Tavily
- Scrapes and extracts readable content from the most relevant URL
- Generates a structured Markdown research report with Google Gemini
- Reviews the report with a separate critic chain
- Provides search, scraped-content, report, and feedback tabs in Streamlit
- Supports downloading the final report as a Markdown file

## Technology Stack

- **Python 3.11**
- **LangChain** and **LangChain Core** for agents and LangChain Expression Language (LCEL)
- **Google Gemini** through `langchain-google-genai`
- **Tavily** for web search
- **Streamlit** for the interactive application
- **Requests** and **BeautifulSoup** for web scraping
- **Trafilatura**, `readability-lxml`, and `lxml` for content extraction
- **python-dotenv** for environment variable loading
- **Rich** for enhanced terminal output

## Architecture

The application runs as a four-step research pipeline:

```mermaid
flowchart LR
    A[Research topic] --> B[Search agent]
    B -->|Tavily web search| C[Search results]
    C --> D[Reader agent]
    D -->|Scrape and extract URL content| E[Detailed content]
    C --> F[Writer LCEL chain]
    E --> F
    F --> G[Structured report]
    G --> H[Critic LCEL chain]
    H --> I[Score and feedback]
```

| Component | Responsibility |
| --- | --- |
| Search agent | Uses the Tavily tool to find up to five relevant sources |
| Reader agent | Selects a source and uses the URL scraper to collect readable text |
| Writer chain | Converts the topic and gathered research into a structured report |
| Critic chain | Scores the report and provides strengths and areas for improvement |
| Streamlit UI | Runs the pipeline and displays or downloads the results |

## Project Structure

```text
LangChain-Multi-Agent-Research-System/
├── app.py                  # Streamlit web application
├── main.py                 # Command-line pipeline entry point
├── requirements.txt        # Python dependencies
├── src/
│   ├── agents/
│   │   └── agents.py       # Gemini model, search/reader agents, and LCEL chains
│   ├── pipelines/
│   │   └── pipeline.py     # Four-step pipeline implementation
│   └── tools/
│       └── tools.py        # Tavily search and URL scraping tools
└── LICENSE
```

## Prerequisites

- Python 3.11
- A Google Gemini API key
- A Tavily API key

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd LangChain-Multi-Agent-Research-System
```

### 2. Create and activate a virtual environment

Using Conda:

```bash
conda create -n langagent python=3.11 -y
conda activate langagent
```

Or using Python's built-in `venv`:

**macOS/Linux**

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

**Windows**

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure API keys

Create a `.env` file in the project root:

```dotenv
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Keep API keys out of source control. The `.env` file is ignored by Git.

## Usage

### Run the Streamlit application

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, enter a research topic, and start the pipeline.

### Run the command-line pipeline

```bash
python main.py
```

The topic is currently configured in `main.py` and can be changed before running.

## Example Output

The system produces:

- A detailed report with an introduction, key findings, conclusion, and sources
- A critic score with strengths, improvement areas, and a one-line verdict
- Search results and scraped content for review

## Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch:

   ```bash
   git checkout -b feature/your-feature-name
   ```

3. Make and test your changes.
4. Commit the changes and open a pull request.

Please do not commit API keys or generated environment files.

## License

This project is licensed under the [Apache License 2.0](LICENSE).
