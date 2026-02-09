# DeepResearchAgentSDK

## Overview

DeepResearchAgentSDK is an intelligent research assistant powered by OpenAI and custom search tools. It automates the process of researching any given topic by:
1.  **Planning**: Generating a search strategy using an LLM.
2.  **Searching**: Executing searches to gather relevant information.
3.  **Summarizing**: Synthesizing the gathered data into a concise report.

## Features

-   **Autonomous Research**: Just provide a topic, and the agent handles the rest.
-   **Plan-and-Execute Architecture**: Uses a planning step to refine search queries.
-   **Modular Design**: Easily extensible with new tools and pipelines.

## Project Structure

```bash
DeepResearchAgentSDK/
├── app/
│   ├── agents/         # core agent logic
│   ├── pipelines/      # data processing pipelines (summarization)
│   ├── prompts/        # prompt templates
│   ├── services/       # external services (e.g., search API)
│   └── tools/          # agent tools
├── .env                # environment variables (API keys)
├── main.py             # entry point
└── requirements.txt    # project dependencies
```

## Installation

### Prerequisites

-   Python 3.8+
-   OpenAI API Key

### Steps

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/DeepResearchAgentSDK.git
    cd DeepResearchAgentSDK
    ```

2.  **Create a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the root directory and add your OpenAI API key:
    ```env
    OPENAI_API_KEY=your_api_key_here
    ```

## Usage

1.  **Run the application:**
    ```bash
    python -m app.main
    ```

2.  **Enter a research topic:**
    The agent will prompt you for a topic. Enter any subject you want to research (e.g., "Quantum Computing advancements 2024").

3.  **View the report:**
    The agent will process the request and output a summarized research report in the terminal.

4.  **Exit:**
    Type `exit` to quit the application.

## Contributing

Contributions are welcome! Please fork the repository and submit a pull request for any enhancements or bug fixes.
