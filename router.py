def select_tool(question):

    question = question.lower()

    chart_keywords = [
        "chart",
        "graph",
        "plot",
        "visualize"
    ]

    analysis_keywords = [
        "tickets",
        "statistics",
        "analyze",
        "resolution time",
        "most common",
        "ticket count"
    ]

    if any(
        keyword in question
        for keyword in chart_keywords
    ):
        return "chart_generation"

    if any(
        keyword in question
        for keyword in analysis_keywords
    ):
        return "ticket_analysis"

    return "rag"