
import os
import time
from ddgs import DDGS
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


# Common Gemini function with automatic retries
def ask_gemini(prompt):
    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )

            return response.text or ""

        except Exception as e:
            print(f"Gemini attempt {attempt + 1} failed: {e}")

            if attempt < 2:
                wait_time = 3 * (attempt + 1)
                print(f"Retrying in {wait_time} seconds...")
                time.sleep(wait_time)

    return None


# Agent 1: Web Researcher
def web_research(topic, max_results=8):
    if not topic.strip():
        return []

    print("\nAgent 1: Web Researcher started...")

    try:
        with DDGS() as search:
            results = search.text(
                topic,
                max_results=max_results + 5,
                backend="bing"
            )

        research_data = []
        seen_urls = set()

        for result in results:
            url = result.get("href", "")

            if not url or "bing.com/aclick" in url:
                continue

            if url.startswith("/"):
                continue

            if url in seen_urls:
                continue

            seen_urls.add(url)

            research_data.append({
                "title": result.get("title", "No title"),
                "url": url,
                "body": result.get("body", "")
            })

            if len(research_data) == max_results:
                break

        print(f"Research completed! Found {len(research_data)} results.")
        return research_data

    except Exception as e:
        print("Web search error:", str(e))
        return []


# Agent 2: Research Summarizer
def summarize_research(topic, research_data):
    print("\nAgent 2: Research Summarizer started...")

    if not research_data:
        return "No research data available."

    research_text = ""

    for i, result in enumerate(research_data, 1):
        research_text += (
            f"\nSource {i}: {result['title']}\n"
            f"Information: {result['body']}\n"
            f"URL: {result['url']}\n"
        )

    prompt = f"""
You are an expert research analyst.

Research Topic: {topic}

Analyze the following search results.

Create a structured research summary with:
1. Introduction
2. Key Findings
3. Benefits
4. Challenges
5. Conclusion

Use simple professional English.
Only use information supported by the sources.
Do not invent facts or statistics.

Research Data:
{research_text}
"""

    summary = ask_gemini(prompt)

    if summary:
        print("Research summary generated successfully!")
        return summary

    print("Could not generate the summary.")
    return "Could not generate the summary."


# Agent 3: Research Report Generator
def generate_report(topic, summary, research_data):
    print("\nAgent 3: Report Generator started...")

    if not summary or summary.startswith("Could not"):
        return None

    sources = ""

    for i, result in enumerate(research_data, 1):
        sources += (
            f"{i}. {result['title']}\n"
            f"   {result['url']}\n"
        )

    prompt = f"""
You are a professional academic report writer.

Create a complete research report.

Research Title: {topic}

Research Summary:
{summary}

Source References:
{sources}

Report format:

# {topic}

## 1. Introduction
## 2. Key Findings
## 3. Benefits
## 4. Challenges and Limitations
## 5. Conclusion
## 6. References

Requirements:
- Use clear professional English.
- Preserve the meaning of the summary.
- Do not invent facts or statistics.
- Include the provided source titles and URLs.
"""

    report = ask_gemini(prompt)

    if report:
        print("Research report generated successfully!")
        return report

    print("Gemini is unavailable. Creating a report using the existing summary.")

    fallback_report = f"""# {topic}

## 1. Introduction

{summary}

## 2. Research Sources

The following sources were used during the web research:

{sources}

## 3. Conclusion

This report is based on the available search results and AI-generated research summary.

Note: Gemini was temporarily unavailable during detailed report generation.
"""

    return fallback_report


# Run all three agents
if __name__ == "__main__":
    topic = input("Enter a research topic: ")

    results = web_research(topic)

    if results:
        summary = summarize_research(topic, results)

        print("\n" + "=" * 60)
        print("AGENT 2: RESEARCH SUMMARY")
        print("=" * 60)
        print(summary)

        report = generate_report(topic, summary, results)

        if report:
            print("\n" + "=" * 60)
            print("AGENT 3: FINAL RESEARCH REPORT")
            print("=" * 60)
            print(report)

            with open("research_report.md", "w", encoding="utf-8") as file:
                file.write(report)

            print("\nReport saved as research_report.md")

        else:
            print("\nReport generation failed.")

    else:
        print("No research results found. Cannot continue.")
