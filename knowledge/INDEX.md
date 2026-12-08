# Knowledge base index

All interview questions and all grading come from these sources. Save each transcript or course
text as a Markdown or plain-text file in `knowledge/transcripts/` using the file name below
(`.md` or `.txt` both work). The Anthropic Academy course has several lessons: put them in the
folder `knowledge/transcripts/01-anthropic-academy/`, one file per lesson, or all in one file
named `01-anthropic-academy.md`.

**Level** tells the interviewer which stage of the interview a source is used for:
1 = basic definitions (questions 1–2), 2 = explain / compare (questions 3–4),
3 = business application and trade-offs (questions 5–6). "Any" sources can be used at every level.

| # | File name | Concept | Source | Level |
|---|---|---|---|---|
| 00 | `00-karpathy-deep-dive-into-llms` | How LLMs are built: data, tokenization, pre-training, post-training, hallucinations, tool use, reasoning/RL | [Karpathy — Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) | Any |
| 01 | `01-anthropic-academy` | What AI can and cannot do; working with its limitations | [Anthropic Academy — AI Capabilities and Limitations](https://www.coursera.org/learn/ai-capabilities-and-limitations) | Any |
| 02 | `02-how-llms-work` | How LLMs work | [How Large Language Models Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ) | 1 |
| 03 | `03-ai-ml-dl-genai` | AI, machine learning, deep learning and generative AI | [AI, Machine Learning, Deep Learning and Generative AI Explained](https://www.youtube.com/watch?v=qYNweeDHiyU) | 1 |
| 04 | `04-transformers` | Transformers | [What are Transformers?](https://www.youtube.com/watch?v=ZXiruGOCn9s) | 2 |
| 05 | `05-context-window` | Context windows | [What is a Context Window? Unlocking LLM Secrets](https://www.youtube.com/watch?v=-QVoIxEpFkM) | 1 |
| 06 | `06-hallucinations` | Hallucinations | [Why Large Language Models Hallucinate](https://www.youtube.com/watch?v=cfqtFvWOfg0) | 2 |
| 07 | `07-agents-vs-business-rules` | Probabilistic versus deterministic outcomes | [AI Agents vs Business Rules: Which Should Make Decisions?](https://www.youtube.com/watch?v=i1ZmNUbRGD4) | 3 |
| 08 | `08-word-embeddings` | Embeddings | [What are Word Embeddings?](https://www.youtube.com/watch?v=wgfSDrqYMJ4) | 1 |
| 09 | `09-vector-databases` | Vector databases | [What is a Vector Database?](https://www.youtube.com/watch?v=t9IDoenf-lo) | 2 |
| 10 | `10-rag` | Retrieval-augmented generation (RAG) | [What is Retrieval-Augmented Generation?](https://www.youtube.com/watch?v=T-D1OfcDW1M) | 2 |
| 11 | `11-context-vs-prompt-engineering` | Prompt versus context engineering | [Context Engineering vs. Prompt Engineering](https://www.youtube.com/watch?v=vD0E3EUb8-8) | 2 |
| 12 | `12-tool-calling` | Tool calling | [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k) | 2 |
| 13 | `13-mcp-vs-api` | MCP and APIs | [MCP vs API: Simplifying AI Agent Integration with External Data](https://www.youtube.com/watch?v=7j1t3UZA1TY) | 2 |
| 14 | `14-ai-agents` | AI agents | [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI) | 2 |
| 15 | `15-agents-for-workflows` | Business workflows | [Building AI Agents for Real-World Problems & Workflows](https://www.youtube.com/watch?v=4Vg2aVtrX8k) | 3 |
| 16 | `16-agent-skills` | Agent skills | [What AI Agent Skills Are and How They Work](https://www.youtube.com/watch?v=Lg-meK5IU8Q) | 2 |
| 17 | `17-agent-memory` | Memory | [The Four Types of Memory Every AI Agent Needs](https://www.youtube.com/watch?v=BacJ6sEhqMo) | 2 |
| 18 | `18-reasoning-models` | Reasoning models | [What Are Large Reasoning Models?](https://www.youtube.com/watch?v=enLbj0igyx4) | 2 |
| 19 | `19-ai-stack` | Complete AI systems | [What Is an AI Stack?](https://www.youtube.com/watch?v=RRKwmeyIc24) | 3 |
| 20 | `20-prompt-injection` | Prompt injection | [What Is a Prompt Injection Attack?](https://www.youtube.com/watch?v=jrHRe9lSqqA) | 3 |
| 21 | `21-benchmarks` | Benchmarks | [What are Large Language Model Benchmarks?](https://www.youtube.com/watch?v=kDY4TodQwbg) | 2 |
| 22 | `22-llm-as-a-judge` | Evaluating AI outputs | [LLM as a Judge: Scaling AI Evaluation Strategies](https://www.youtube.com/watch?v=trfUBIDeI1Y) | 3 |
| 23 | `23-explainable-ai` | Explainability | [What is Explainable AI?](https://www.youtube.com/watch?v=jFHPEQi55Ko) | 3 |
| 24 | `24-synthetic-data` | Synthetic data | [What is Synthetic Data?](https://www.youtube.com/watch?v=HIusawrGBN4) | 1 |
| 25 | `25-selecting-ai-use-cases` | Selecting business applications | [Select the right AI use case for your business](https://www.youtube.com/watch?v=C1ecR-sIE1A) | 3 |

## Format of a transcript file

Put a short header at the top so the interviewer can cite the source in its feedback:

```
# What is a Context Window? Unlocking LLM Secrets
Source: IBM Technology, https://www.youtube.com/watch?v=-QVoIxEpFkM

<transcript text>
```

Timestamps in the transcript are fine; they do not need to be removed.
