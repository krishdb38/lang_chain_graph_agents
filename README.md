# LangChain and LangGraph Agents

Learning workspace for LangChain, LangGraph, Hugging Face, and agent examples.

## Setup With uv

Install `uv` if it is not already installed:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Create a Python 3.12 virtual environment with the project name in your terminal prompt:

```bash
uv venv --python 3.12 --prompt lang_chain_graph_agents
```

Activate it:

```bash
source .venv/bin/activate
```

Install the project dependencies:

```bash
uv sync
```

Add the environment as a Jupyter kernel:

```bash
python -m ipykernel install --user --name lang-chain-graph-agents --display-name "Python 3.12 (LangChain Graph Agents)"
```

## Environment Variables

Copy the example file and add only the keys needed for the examples you are running:

```bash
cp .env.example .env
```

Common keys:

- `OPENAI_API_KEY` for OpenAI-backed LangChain examples.
- `HUGGINGFACEHUB_API_TOKEN` for Hugging Face model and hub examples.
- `LANGSMITH_API_KEY` for optional LangSmith tracing.

## Useful uv Commands

Add a package:

```bash
uv add package-name
```

Add a development package:

```bash
uv add --dev package-name
```

Run Python inside the environment:

```bash
uv run python
```

Start JupyterLab:

```bash
uv run jupyter lab
```

Check formatting and linting:

```bash
uv run ruff check .
```
