import json

from model_client import ask_model
from retrieval import retrieve
from tools import analyze_tickets, generate_ticket_chart
from router import select_tool


INSTRUCTIONS = """
You are an IT Support Agent for Contoso Corporation.

Rules:
- Answer using the provided context or tool results.
- Do not invent information.
- Keep answers clear and concise.
- If information is unavailable, say so clearly.
"""


class ITSupportAgent:

    def __init__(self):
        self.messages = []

    def chat(self, question):

        # 1. Select operation
        selected_tool = select_tool(question)

        print(f"\n[Selected Tool: {selected_tool}]")

        # 2. Generate chart
        if selected_tool == "chart_generation":

            output_path = generate_ticket_chart()

            print("\n[Tool Executed: generate_ticket_chart]")

            return (
                "Chart generated successfully.\n"
                f"Saved to: {output_path}"
            )

        # 3. Analyze tickets
        if selected_tool == "ticket_analysis":

            result = analyze_tickets()

            context = json.dumps(result, indent=4)

            print("\n[Tool Executed: analyze_tickets]")

        # 4. RAG
        else:

            results = retrieve(question, top_k=2)

            if not results:
                return (
                    "This information is not available "
                    "in the IT Support Policy."
                )

            context = "\n\n".join(
                chunk for score, chunk in results
            )

            print("\n[Retrieved Sources]")

            for score, chunk in results:

                title = chunk.splitlines()[0]

                print(f"- {title} | Score: {score}")

        # 5. Build prompt
        system_prompt = f"""
{INSTRUCTIONS}

AVAILABLE INFORMATION:
{context}
"""

        messages = [
            {
                "role": "system",
                "content": system_prompt
            },
            *self.messages[-6:],
            {
                "role": "user",
                "content": question
            }
        ]

        # 6. Generate answer
        answer = ask_model(messages)

        # 7. Save conversation
        self.messages.append({
            "role": "user",
            "content": question
        })

        self.messages.append({
            "role": "assistant",
            "content": answer
        })

        return answer