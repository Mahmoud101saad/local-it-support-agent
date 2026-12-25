import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
from datetime import datetime

from pathlib import Path
import pandas as pd


DATA_PATH = (
    Path(__file__).parent
    / "data"
    / "support_tickets.csv"
)


def analyze_tickets():

    df = pd.read_csv(DATA_PATH)

    return {
        "total_tickets": len(df),

        "open_tickets": int(
            (df["status"] == "Open").sum()
        ),

        "closed_tickets": int(
            (df["status"] == "Closed").sum()
        ),

        "tickets_by_category": (
            df["category"].value_counts().to_dict()
        ),

        "average_resolution_hours": round(
            df.loc[
                df["status"] == "Closed",
                "resolution_hours"
            ].mean(),
            2
        )
    }

def generate_ticket_chart():

    df = pd.read_csv(DATA_PATH)

    category_counts = df["category"].value_counts()

    output_dir = (
        Path(__file__).parent / "agent_outputs"
    )

    output_dir.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    output_path = (
        output_dir /
        f"tickets_by_category_{timestamp}.png"
    )

    plt.figure(figsize=(8, 5))

    category_counts.plot(
        kind="bar",
        color="steelblue"
    )

    plt.title("Support Tickets by Category")
    plt.xlabel("Category")
    plt.ylabel("Number of Tickets")

    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.savefig(output_path)

    plt.close()

    return str(output_path)