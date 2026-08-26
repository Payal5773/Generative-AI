# Exploring Generative AI and AI Fundamentals

## Assignment

This project explores the fundamentals and practical use of Generative AI. It focuses on:
- Generative AI and foundational AI concepts
- A specific generative model (GPT)
- Prompt engineering
- API usage in an AI application
- Practical generative AI use cases

## Selected Model: GPT

GPT (Generative Pre-trained Transformer) is a generative language model family that can understand natural-language instructions and generate text. In this project, GPT is used to build a simple command-line AI assistant.

## Generative AI Use Cases

1. **Education:** explaining concepts, generating quizzes, and creating study material.
2. **Content creation:** drafting summaries, outlines, emails, and articles.
3. **Programming:** explaining code, suggesting improvements, and helping debug programs.
4. **Customer support:** answering common questions and assisting users.
5. **Research assistance:** summarizing information and generating structured notes.

## Prompt Engineering

The application uses a structured prompt that tells the model its role, expected style, and response requirements. Good prompts are specific, provide context, and clearly describe the desired output.

Example prompt:

> Explain the topic below to a beginner. Use simple language, give one practical example, and finish with three key points.

## Application

The Python program provides an interactive terminal assistant. A user enters a question, the program sends the prompt to the GPT model through the OpenAI API, and the generated response is displayed.

The implementation uses the OpenAI Python SDK and the Responses API.

## Project Structure

```text
generative-ai-assignment/
├── README.md
├── generative_ai_app.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup

### 1. Install Python

Python 3.9 or newer is recommended.

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure the API key

Create an OpenAI API key and set it as an environment variable.

Linux/macOS:

```bash
export OPENAI_API_KEY="your_api_key_here"
```

Windows PowerShell:

```powershell
$env:OPENAI_API_KEY="your_api_key_here"
```

Do not put a real API key inside the source code or commit it to GitHub.

### 4. Run the application

```bash
python generative_ai_app.py
```

Then enter a question such as:

```text
Explain prompt engineering to a beginner.
```

Type `exit` to stop the program.

## Evaluation Approach

The application can be evaluated using prompts covering:
- factual explanations
- summarization
- creative generation
- programming assistance
- prompt-following

Responses should be checked for relevance, clarity, completeness, and factual accuracy. Generative AI output should be reviewed by a human rather than assumed to be correct.

## Conclusion

This project demonstrates how Python, prompt engineering, and an AI API can be combined to create a simple Generative AI application. It also illustrates common real-world use cases and basic evaluation considerations.

## References

- OpenAI API documentation: https://platform.openai.com/docs/quickstart
- OpenAI API reference: https://platform.openai.com/docs/api-reference
