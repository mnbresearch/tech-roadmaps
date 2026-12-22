# AI / LLM engineer · 6 months

[All roadmaps](../README.md) · You will be able to: build, evaluate and ship applications on top of large language models, such as retrieval, agents and tool use, and know when a model's output can be trusted.

**Before you start:** you are comfortable in Python and have built a small web API. If not, do months 1 to 3 of the [backend roadmap](backend.md) first.

---

## Month 1 · Machine learning foundations

**Learn**
- **Intuition** for neural networks: [3Blue1Brown: Neural networks](https://www.3blue1brown.com/topics/neural-networks).
- **Classical machine learning:** train/test splits, overfitting, metrics (precision, recall, F1, ROC-AUC), cross-validation. See the [scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html).
- **Practical deep learning,** top-down: [fast.ai](https://course.fast.ai/).
- **NumPy and pandas** fluency.

**Build:** a classifier on a public tabular dataset. Beat a simple baseline, and explain which metric you chose and why.

**You are ready when** you can explain why 99% accuracy can be a bad result.

## Month 2 · How transformers and LLMs work

**Learn**
- **PyTorch basics:** tensors, autograd, a training loop. See the [PyTorch tutorials](https://pytorch.org/tutorials/).
- **Building a tiny GPT** from scratch: [Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html).
- **The core paper:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762).
- **Tokens, context windows, sampling** (temperature, top-p), and why models hallucinate.
- **The Hugging Face ecosystem:** [Hugging Face LLM course](https://huggingface.co/learn/llm-course).

**Build:** train a character-level language model on a small text you choose, and sample from it.

**You are ready when** you can explain, without notes, what a model does between receiving a prompt and returning its next token.

## Month 3 · Building with model APIs

**Learn**
- **Prompting:** clear instructions, examples, output formats, structured output with JSON schemas. Read your provider's own guide, such as the [Claude docs](https://platform.claude.com/docs) or the [OpenAI docs](https://platform.openai.com/docs).
- **Tool use and function calling.**
- **Production concerns:** streaming, retries, timeouts, cost and latency, caching.

**Build:** a document Q&A command-line tool with streaming answers, structured citations, and a cost counter.

**You are ready when** you can make a model return valid JSON in a fixed schema every time, and handle the times it does not.

## Month 4 · Retrieval (RAG)

**Learn**
- **Embeddings** and semantic search. See [Sentence Transformers](https://www.sbert.net/).
- **Chunking,** hybrid search (BM25 plus vectors), re-ranking, metadata filters.
- **The original RAG paper:** [Lewis et al., 2020](https://arxiv.org/abs/2005.11401).
- **Vector stores:** start with Postgres and pgvector, or an in-process index, before reaching for a dedicated database.

**Build:** a RAG system over a real corpus, such as the docs of a library you use. Every answer must cite its source passages, and it must say "I don't know" when retrieval finds nothing relevant.

**You are ready when** you can show a case your system answers wrongly and explain which stage failed: chunking, retrieval or generation.

## Month 5 · Evaluation and safety

This is what separates a demo from a product.

**Learn**
- **Building an evaluation set** from real failures, with labelled expected behaviour. See [Hamel Husain on evals](https://hamel.dev/blog/posts/evals/).
- **Graders:** exact match, code checks, and model-as-judge, together with their biases.
- **Groundedness:** is each claim supported by the sources? Measure false approvals separately from false rejections.
- **Security:** prompt injection, data leakage, excessive agency. See the [OWASP Top 10 for LLM applications](https://genai.owasp.org/llm-top-10/).

**Build:** an evaluation harness for your RAG system: at least 50 labelled questions, an accuracy and groundedness report, and a regression check in CI.

**You are ready when** you can change a prompt and show with numbers whether it got better.

## Month 6 · Agents and shipping

**Learn**
- **Agent loops:** plan, act, observe. Know when an agent is the wrong tool, because a fixed workflow is simpler and more reliable.
- **Connecting models to tools and data** with the [Model Context Protocol](https://modelcontextprotocol.io/).
- **Fine-tuning,** and when not to do it: try prompting and retrieval first.
- **Deploying:** rate limits, observability, human review for high-risk outputs.

**Build:** an agent that completes a real multi-step task, such as triaging GitHub issues or filling a report from several sources. It needs guardrails, logs of every tool call, and an evaluation set.

---

## Your portfolio after 6 months

1. A RAG application with citations and an evaluation report.
2. An evaluation harness running in CI.
3. One agent project with logged tool calls and documented failure cases.

Being honest about where your system fails is the strongest signal you can give.
