## Minibot

`Minibot` is a `lightweight` command-line chatbot built with Python, leveraging `Google Generative AI` to answer user queries. Its `minimalistic design` makes it easy to set up and `use directly` from your terminal.

### 🚀 Features

- Simple CLI interface, fast to use
- Powered by `Google Generative AI`
- Fast setup and minimal dependencies
- Customizable for your own use cases

### ⚙️ Prerequisites

- Python `3.7` or higher

### 🛠️ Setup

- Access [Google AI Studio](https://ai.google.dev/) and login with your Google account.
- `Create a new project` > `create a new API key`.
- On terminal, run the following command to install dependencies:
  ```bash
  pip install -q -U google-generativeai
  ```

### 💻 Usage

To run the chatbot, you need to set the environment variable `API_KEY` with your API key. You can do this in your terminal:

```bash
export API_KEY='your_api_key_here'
```

Then, you can run the chatbot application using the following command:

```bash
python main.py
# If you use macOS or Linux, you use python3 command instead:
python3 main.py
```

### ✨ Example

```bash
$ python main.py

Minibot: Hello! How can I assist you today?
You: What is the capital of France?
Minibot: The capital of France is Paris.
```
