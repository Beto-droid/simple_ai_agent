# Simple AI Coding Agent

This project is an AI-powered coding assistant that can:
- List files and directories
- Read file contents
- Execute Python files
- Write or overwrite files

It uses Google Gemini API for AI-driven code assistance and planning.

## Features
- Command-line interface for natural language coding queries
- Function calling for file operations and code execution
- Iterative AI responses with configurable max iterations

## Setup
1. Clone the repository.
2. Install dependencies (recommended: use a virtual environment):
   ```sh
   pip install -r requirements.txt
   ```
   Or using [uv](https://github.com/astral-sh/uv):
   ```sh
   uv pip install -r requirements.txt
   ```
3. Set your Google Gemini API key in a `.env` file:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```

## Usage
Run the assistant from the command line:
```sh
python main.py "your prompt here" [--verbose]
```
Or using uv:
```sh
uv run main.py -- "your prompt here" [--verbose]
```
Example:
```sh
python main.py "How do I fix the calculator?"
uv run main.py -- "How do I fix the calculator?"
```

## Testing
Run tests with:
```sh
python -m unittest tests.py
```
Or using uv:
```sh
uv run tests.py
```

## Project Structure
- `main.py`: Entry point and CLI
- `call_function.py`: Function call dispatcher
- `functions/`: File and code operation functions
- `prompts.py`: System prompt for the AI agent
- `config.py`: Configuration constants

## License
MIT
