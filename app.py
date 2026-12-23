
import os
import gradio as gr

from agents import (
    web_research,
    summarize_research,
    generate_report
)


def run_research(topic):
    if not topic or not topic.strip():
        return (
            "Please enter a research topic.",
            "",
            "",
            None,
            ""
        )

    try:
        # Agent 1: Web Research
        results = web_research(topic)

        if not results:
            return (
                "No research results found. Check your internet connection.",
                "",
                "",
                None,
                ""
            )

        # Agent 2: Summarization
        summary = summarize_research(topic, results)

        if not summary or summary.startswith("Could not"):
            return (
                "Research summary generation failed. Please try again.",
                "",
                "",
                None,
                ""
            )

        # Agent 3: Report Generation
        report = generate_report(topic, summary, results)

        if not report:
            return (
                "Report generation failed.",
                summary,
                "",
                None,
                ""
            )

        # Save report
        report_path = os.path.abspath("research_report.md")

        with open(report_path, "w", encoding="utf-8") as file:
            file.write(report)

        # Prepare source links
        sources = ""

        for i, result in enumerate(results, 1):
            sources += (
                f"{i}. [{result['title']}]({result['url']})\n\n"
            )

        return (
            "Research completed successfully!",
            summary,
            report,
            report_path,
            sources
        )

    except Exception as e:
        return (
            f"An error occurred: {str(e)}",
            "",
            "",
            None,
            ""
        )


# Gradio interface
with gr.Blocks(title="AI Research Assistant") as demo:

    gr.Markdown(
        """
        # AI Research Assistant

        Enter any research topic and let three AI agents
        research, summarize, and generate a report.
        """
    )

    topic_input = gr.Textbox(
        label="Research Topic",
        placeholder="Example: Impact of Artificial Intelligence on Healthcare",
        lines=2
    )

    generate_button = gr.Button(
        "Generate Research Report",
        variant="primary"
    )

    status_output = gr.Markdown()

    with gr.Tab("Research Summary"):
        summary_output = gr.Markdown()

    with gr.Tab("Final Research Report"):
        report_output = gr.Markdown()

    with gr.Tab("Download Report"):
        download_output = gr.File(
            label="Download your research report"
        )

    with gr.Tab("Research Sources"):
        sources_output = gr.Markdown()

    generate_button.click(
        fn=run_research,
        inputs=topic_input,
        outputs=[
            status_output,
            summary_output,
            report_output,
            download_output,
            sources_output
        ]
    )


if __name__ == "__main__":
    demo.launch()
