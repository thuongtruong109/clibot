## Minibot

Minibot is a simple CLI chatbot written in Python that utilizes Google Generative AI to provide responses to user queries. It is designed to be a minimalistic and easy-to-use chatbot that can be run from the command line.

### Setup

- Access [Google AI Studio](https://ai.google.dev/) and login with your Google account.
- Create a new project > create a new API key.
- On terminal, run the following command to install dependencies:
  ```bash
  pip install -q -U google-generativeai
  ```

### Usage

To run the chatbot, you need to set the environment variable `GOOGLE_API_KEY` with your API key. You can do this in your terminal:

```bash
export GOOGLE_API_KEY='your_api_key_here'
```

Then, you can run the chatbot application using the following command:

```bash
python app.py
```

If you use macOS or Linux, you use python3 command instead:

```bash
python3 app.py
```
