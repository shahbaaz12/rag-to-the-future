# RAG to the Future

A hands-on Python course in building applications with language models. Across 21 lessons, you’ll send a first chat message, connect tools and decisions in a graph, and build a search that can point to the page behind an answer.

**[Start with Lesson 1](https://shahbaaz12.github.io/rag-to-the-future/lesson-1.html)** · [Browse the course](https://shahbaaz12.github.io/rag-to-the-future/)

## Choose a starting point

| Part | Lessons | What you’ll build |
| --- | --- | --- |
| [I · Out of Time](https://shahbaaz12.github.io/rag-to-the-future/part-one.html) | 1–8 | A chat app that can carry a conversation forward and call a Python function. |
| [II · The Future Workshop](https://shahbaaz12.github.io/rag-to-the-future/part-two.html) | 9–16 | LangGraph workflows that run steps in order, branch, retry, and pause for a person to approve a refund. |
| [III · The Last Departure](https://shahbaaz12.github.io/rag-to-the-future/part-three.html) | 17–21 | Retrieval-augmented generation (RAG) with Chroma. Search a PDF of fables, follow up on an answer, and combine keyword and vector search over product guides. |

You can read the lessons and try the browser demos without an account or API key. To follow the code, open the notebook linked from the lesson and run its cells in order. Each code snippet has an explanation directly below it.

## Run the notebooks

From the repository root, use [uv](https://docs.astral.sh/uv/) to set up the Python 3.12 environment and start JupyterLab.

```sh
cd code
uv sync
uv run jupyter lab
```

In JupyterLab, open the notebook in its part folder so relative paths resolve to the sample files in [code/doc](code/doc/). For exercises that call a hosted model, put the keys requested by that notebook in `code/.env`. For example, the conversational RAG notebook uses `OPENAI_API_KEY` for embeddings and `GROQ_API_KEY` for answers.

## Preview the website locally

From the repository root, run:

```sh
python scripts/serve_site.py
```

Open [the local course](http://127.0.0.1:8765/). The preview server serves both the pages and their notebook and document links. To choose another port, add `--port 8000`.

## Edit a lesson

The [lesson drafts](code/Docs/Lessons/) and corresponding [notebooks](code/) are the sources for the published lessons. The generated pages, styles, and interactive demos live in [site](site/). After editing a draft or notebook, run these commands from `code/`:

```sh
uv run python ../scripts/render_lesson_snippets.py
uv run python ../scripts/temporal_design.py
uv run python ../scripts/validate_lessons.py
uv run python ../scripts/validate_site.py
```

Commit the regenerated pages alongside their sources. Pushing to `main` publishes the course through the [GitHub Pages workflow](.github/workflows/pages.yml).
