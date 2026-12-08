"""Download the YouTube transcripts for the interview knowledge base.

Usage (from the project folder):
    pip install youtube-transcript-api
    python knowledge/download_transcripts.py

Saves one Markdown file per video in knowledge/transcripts/, named as in knowledge/INDEX.md.
Files that already exist are skipped, so you can run it again after a failure.
The Anthropic Academy course is on Coursera and must be added by hand (see INDEX.md).
"""
from pathlib import Path

from youtube_transcript_api import YouTubeTranscriptApi

VIDEOS = [
    ("00-karpathy-deep-dive-into-llms", "7xTGNNLPyMI", "Andrej Karpathy", "Deep Dive into LLMs like ChatGPT"),
    ("02-how-llms-work", "5sLYAQS9sWQ", "IBM Technology", "How Large Language Models Work"),
    ("03-ai-ml-dl-genai", "qYNweeDHiyU", "IBM Technology", "AI, Machine Learning, Deep Learning and Generative AI Explained"),
    ("04-transformers", "ZXiruGOCn9s", "IBM Technology", "What are Transformers?"),
    ("05-context-window", "-QVoIxEpFkM", "IBM Technology", "What is a Context Window? Unlocking LLM Secrets"),
    ("06-hallucinations", "cfqtFvWOfg0", "IBM Technology", "Why Large Language Models Hallucinate"),
    ("07-agents-vs-business-rules", "i1ZmNUbRGD4", "IBM Technology", "AI Agents vs Business Rules: Which Should Make Decisions?"),
    ("08-word-embeddings", "wgfSDrqYMJ4", "IBM Technology", "What are Word Embeddings?"),
    ("09-vector-databases", "t9IDoenf-lo", "IBM Technology", "What is a Vector Database?"),
    ("10-rag", "T-D1OfcDW1M", "IBM Technology", "What is Retrieval-Augmented Generation?"),
    ("11-context-vs-prompt-engineering", "vD0E3EUb8-8", "IBM Technology", "Context Engineering vs. Prompt Engineering"),
    ("12-tool-calling", "h8gMhXYAv1k", "IBM Technology", "What is Tool Calling? Connecting LLMs to Your Data"),
    ("13-mcp-vs-api", "7j1t3UZA1TY", "IBM Technology", "MCP vs API: Simplifying AI Agent Integration with External Data"),
    ("14-ai-agents", "F8NKVhkZZWI", "IBM Technology", "What are AI Agents?"),
    ("15-agents-for-workflows", "4Vg2aVtrX8k", "IBM Technology", "Building AI Agents for Real-World Problems & Workflows"),
    ("16-agent-skills", "Lg-meK5IU8Q", "IBM Technology", "What AI Agent Skills Are and How They Work"),
    ("17-agent-memory", "BacJ6sEhqMo", "IBM Technology", "The Four Types of Memory Every AI Agent Needs"),
    ("18-reasoning-models", "enLbj0igyx4", "IBM Technology", "What Are Large Reasoning Models?"),
    ("19-ai-stack", "RRKwmeyIc24", "IBM Technology", "What Is an AI Stack?"),
    ("20-prompt-injection", "jrHRe9lSqqA", "IBM Technology", "What Is a Prompt Injection Attack?"),
    ("21-benchmarks", "kDY4TodQwbg", "IBM Technology", "What are Large Language Model Benchmarks?"),
    ("22-llm-as-a-judge", "trfUBIDeI1Y", "IBM Technology", "LLM as a Judge: Scaling AI Evaluation Strategies"),
    ("23-explainable-ai", "jFHPEQi55Ko", "IBM Technology", "What is Explainable AI?"),
    ("24-synthetic-data", "HIusawrGBN4", "IBM Technology", "What is Synthetic Data?"),
    ("25-selecting-ai-use-cases", "C1ecR-sIE1A", "IBM Technology", "Select the right AI use case for your business"),
]

OUT = Path(__file__).resolve().parent / "transcripts"


def fetch_text(video_id: str) -> str:
    """Return the English transcript as paragraphs of plain text."""
    try:  # youtube-transcript-api 1.x
        snippets = [s.text for s in YouTubeTranscriptApi().fetch(video_id, languages=["en", "en-US", "en-GB"])]
    except AttributeError:  # older 0.x versions
        snippets = [s["text"] for s in YouTubeTranscriptApi.get_transcript(video_id, languages=["en", "en-US", "en-GB"])]
    words = " ".join(t.replace("\n", " ").strip() for t in snippets if t.strip())
    # Break into paragraphs of roughly 120 words so the file is readable.
    tokens = words.split()
    return "\n\n".join(" ".join(tokens[i:i + 120]) for i in range(0, len(tokens), 120))


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    ok, skipped, failed = 0, 0, []
    for name, vid, channel, title in VIDEOS:
        path = OUT / f"{name}.md"
        if path.exists():
            skipped += 1
            print(f"skip   {path.name} (already exists)")
            continue
        try:
            text = fetch_text(vid)
        except Exception as e:  # noqa: BLE001 - report and keep going
            failed.append(name)
            print(f"FAILED {name}: {type(e).__name__}: {str(e).splitlines()[0] if str(e) else ''}")
            continue
        path.write_text(
            f"# {title}\nSource: {channel}, https://www.youtube.com/watch?v={vid}\n\n{text}\n",
            encoding="utf-8",
        )
        ok += 1
        print(f"saved  {path.name} ({len(text.split())} words)")
    print(f"\nDone: {ok} saved, {skipped} skipped, {len(failed)} failed.")
    if failed:
        print("Failed:", ", ".join(failed), "- run the script again, or copy those by hand (see README).")
    print("Remember to add the Anthropic Academy course as 01-anthropic-academy (see knowledge/INDEX.md).")


if __name__ == "__main__":
    main()
