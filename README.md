# AI Study Guide Generator

A Python project that uses AI agents to generate programming study guides.

## Project Structure

- `agents/` - AI agents with specialised responsibilities.
- `tools/` - Python utilities for saving and validating content.
- `output/` - Generated study guides.
- `data/` - Example programming topics.
- `main.py` - Application entry point.

## Technologies

- Python
- Google ADK
- LiteLLM
- Ollama

## Setup

### 1. Create and activate a virtual environment

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate
```

### 2. Install Python dependencies

Install the required packages listed in `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

### 3. Install Ollama

Install Ollama in Ubuntu (WSL):

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

Verify the installation:

```bash
ollama --version
```

### 4. Download a local language model

Download Qwen 2.5 1.5B:

```bash
ollama pull qwen2.5:1.5b
```

Verify the downloaded model:

```bash
ollama list
```

Test the model locally:

```bash
ollama run qwen2.5:1.5b
```

Enter a prompt to check that the model responds. Type `/bye` to exit the chat.

### 5. Configure environment variables

Copy the example environment file:

```bash
cp .env.example .env
```

The `.env` file stores the local Ollama configuration copied from `.env.example`.

Keep `.env` local and do not commit it to version control.

## Usage

Usage instructions and examples will be added as the project develops.

## Reflection

Project reflection will be added after implementation.