# Part III notebooks

Start with [Lesson 17](https://shahbaaz12.github.io/rag-to-the-future/lesson-17.html) for the visual introduction to RAG, embeddings, and chunking. Then follow the notebook linked from each lesson.

| Lesson | Notebook | What it does |
| --- | --- | --- |
| 18 | [2-pdf-retrieval.ipynb](2-pdf-retrieval.ipynb) | Loads the fables PDF, splits it into chunks, saves them in Chroma, and prints retrieved passages with scores. |
| 19 | [3-conversational-rag.ipynb](3-conversational-rag.ipynb) | Uses conversation history to clarify a follow-up question before searching the fables. |
| 20 | [4-hybrid-rag.ipynb](4-hybrid-rag.ipynb) | Combines vector search and BM25 over product guides. |
| 21 | [5-hierarchical-rag.ipynb](5-hierarchical-rag.ipynb) | Routes catalog questions to product details or subcategory summaries. |

[1-first-rag.ipynb](1-first-rag.ipynb) is an additional small retrieval example.

From the `code/` folder, run `uv sync` and `uv run jupyter lab`. Open the notebook in this folder so its `../doc` paths resolve to the supplied documents.

Put `OPENAI_API_KEY` and `GROQ_API_KEY` in `code/.env` for the live examples. OpenAI creates embeddings, and Groq handles answers, question rewrites, and routing. Chroma stores the indexes locally. Conversation history is kept separately in Python.
