# Course notebooks

Read the explanations on the [course website](https://shahbaaz12.github.io/rag-to-the-future/), then open the notebook linked from your lesson.

| Folder | Lessons |
| --- | --- |
| [Part I](<Part I Understanding the Basics/>) | 1–8 · Chat models, prompts, memory, tools, and agents |
| [Part II](<Part II Connecting the dots/>) | 9–16 · Graphs, branching, loops, streaming, and approval |
| [Part III](<Part III Give the model something to read/>) | 17–21 · Embeddings, PDF retrieval, follow-ups, and search |

From this folder, run:

```sh
uv sync
uv run jupyter lab
```

Open each notebook in its own part folder and run its cells from the top. Sample documents are in [doc/](doc/). Add the API keys requested by your notebook to a local `.env` file in this folder. The PDF and conversational RAG examples use `OPENAI_API_KEY` for embeddings, and the answer examples also use `GROQ_API_KEY`.

`hi.py` is the installation check used in Lesson 2. The dependencies are declared in `pyproject.toml` and pinned by `uv.lock`.
