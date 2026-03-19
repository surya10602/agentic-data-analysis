# Agentic Data Analysis System (Groq Edition)
A standard Agentic RAG (Retrieval-Augmented Generation) system tailored for tabular data analysis. This application allows users to query a CSV dataset using natural language to perform statistical analysis, anomaly detection, and data visualization.

## Architecture
The system follows a modular architecture where an LLM (Large Language Model) acts as the reasoning engine to select and execute Python tools.

User Interface (Streamlit): Captures natural language queries (e.g., "Find anomalies in cycle time").

LangChain Agent: The "brain" of the system. It parses the user's intent and determines which tool or Python operation is needed.

Model: llama-3.1-8b-instant (via Groq API) for high-speed, low-latency inference.

Tool Layer (Pandas/Python):

Anomaly Detection: Uses Z-score analysis to identify outliers.

Aggregation: Calculates mean, median, and sum.

Correlation: Computes Pearson correlation coefficients.

Visualization: Generates Matplotlib charts (saved as static images to support headless execution).

Response: The agent interprets the tool's raw output and generates a conversational response for the user.

## Features
Natural Language Querying: Ask questions in plain English.

Anomaly Detection: Automatically identifies data points deviating significantly (Z-score > 3) from the norm.

Statistical Analysis: Instant calculation of averages, sums, and correlations between metrics.

Data Visualization: Generates and displays bar charts and plots directly in the chat interface.

Secure Configuration: Uses environment variables (.env) for API key management.

## Tech Stack
Language: Python 3.8+

LLM Provider: Groq (Llama 3.1 8B)

Orchestration: LangChain (Experimental Pandas Agent)

Frontend: Streamlit

Data Processing: Pandas, NumPy, Scipy

Visualization: Matplotlib

## Setup & Installation

1. Clone the Repository
``` Bash
git clone <repository_url>
cd agent_project
```
2. Install Dependencies
``` Bash
pip install -r requirements.txt
```
3. Configure API Key
Create a .env file in the root directory and add your Groq API key:
``` Bash
GROQ_API_KEY=gsk_your_actual_api_key_here
```
4. Run the Application
``` Bash
streamlit run main.py
```