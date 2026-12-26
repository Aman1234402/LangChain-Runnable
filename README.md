# LangChain-Runnable

This project contains small Python examples using LangChain runnables,
Groq-hosted models, tools, and agents.

## What is a Runnable?

A LangChain `Runnable` is a standard executable component that accepts input
and produces output. Runnables can be connected with the `|` operator:

```text
input -> prompt -> model -> parser -> output
```

For example:

```python
chain = prompt | model | parser
result = chain.invoke({"topic": "Machine Learning"})
```

Common runnable operations include:

- `invoke(input)` - process one input.
- `batch(inputs)` - process multiple inputs.
- `stream(input)` - receive output incrementally.

## Examples

| File | Demonstrates |
| --- | --- |
| `sequencerunnable.py` | A sequential prompt -> model -> parser chain |
| `parallelrunnable.py` | `RunnableParallel` running multiple branches |
| `runnablepassthrough.py` | `RunnablePassthrough` and composing sequential/parallel runnables |
| `newssummarizer.py` | A Tavily search tool feeding a LangChain summarization chain |
| `toolcalling.py` | Binding tools to a chat model |
| `owntool.py` | Defining and invoking a custom `@tool` |
| `Agents.py` | A LangChain agent with weather/news tools and human approval |

## Setup

From Windows PowerShell, in the project directory:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Create a `.env` file in the project directory:

```dotenv
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
OPENWEATHER_API_KEY=your_openweather_api_key
```

Only the variables required by the example you run need to be set:

- Runnable/model examples require `GROQ_API_KEY`.
- `newssummarizer.py` and `Agents.py` require `TAVILY_API_KEY`.
- `Agents.py` weather requests require `OPENWEATHER_API_KEY`.

Do not commit `.env` or API keys to source control.

## Running Examples

With the virtual environment active:

```powershell
python sequencerunnable.py
python parallelrunnable.py
python runnablepassthrough.py
python toolcalling.py
python owntool.py
python newssummarizer.py
python Agents.py
```

Some scripts make live API requests and may fail if credentials, network
access, model availability, or package versions are unavailable.

## Runnable Types Used

- `ChatPromptTemplate` - formats model prompts.
- `ChatGroq` - invokes a Groq-hosted chat model.
- `StrOutputParser` - converts model output to a string.
- `RunnableLambda` - wraps a Python function as a runnable.
- `RunnableParallel` - executes named runnable branches.
- `RunnablePassthrough` - forwards input unchanged.
