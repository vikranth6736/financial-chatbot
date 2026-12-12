"""Rule-based financial chatbot for Microsoft, Tesla and Apple (FY2023-FY2025)."""
from pathlib import Path
import pandas as pd

DATA = pd.read_csv(Path(__file__).with_name("financial_data.csv")).set_index(["Company", "Year"])
COMPANIES = ["Microsoft", "Tesla", "Apple"]
QUERIES = [
    "What is the total revenue?",
    "How has net income changed over the last year?",
    "What is the net profit margin?",
    "What are the total assets and liabilities?",
    "How has operating cash flow changed over the last year?",
]


def money(millions):
    return f"${millions / 1000:,.1f} billion"


def change(company, metric):
    old, new = DATA.loc[(company, 2024), metric], DATA.loc[(company, 2025), metric]
    word = "increased" if new > old else "decreased" if new < old else "did not change"
    return (f"{company}'s {metric.lower()} {word} by {money(abs(new - old))} "
            f"({(new - old) / old:+.1%}), from {money(old)} in FY2024 to {money(new)} in FY2025.")


def normalise(text):
    return text.strip().lower().rstrip("?").strip()


def simple_chatbot(user_query, company):
    """Return the answer to a predefined query (text or number 1-5) about one company."""
    name = company.strip().title()
    if name not in COMPANIES:
        return "Sorry, I only have data for Microsoft, Tesla and Apple."
    query = normalise(user_query)
    if query in ("1", "2", "3", "4", "5"):
        query = normalise(QUERIES[int(query) - 1])
    latest = DATA.loc[(name, 2025)]

    if query == normalise(QUERIES[0]):
        return f"{name}'s total revenue in FY2025 was {money(latest['Total Revenue'])}."
    elif query == normalise(QUERIES[1]):
        return change(name, "Net Income")
    elif query == normalise(QUERIES[2]):
        margin = latest["Net Income"] / latest["Total Revenue"]
        return f"{name}'s net profit margin in FY2025 was {margin:.1%}."
    elif query == normalise(QUERIES[3]):
        return (f"At the end of FY2025, {name} had total assets of {money(latest['Total Assets'])} "
                f"and total liabilities of {money(latest['Total Liabilities'])}.")
    elif query == normalise(QUERIES[4]):
        return change(name, "Operating Cash Flow")
    else:
        return "Sorry, I can only provide information on predefined queries."


def main():
    print("Financial Chatbot (FY2023-FY2025). Type 'quit' to exit.")
    try:
        while True:
            company = input("\nCompany (Microsoft, Tesla, Apple): ").strip()
            if company.lower() == "quit":
                break
            if company.title() not in COMPANIES:
                print("Bot: Sorry, I only have data for Microsoft, Tesla and Apple.")
                continue
            for number, question in enumerate(QUERIES, 1):
                print(f"  {number}. {question}")
            query = input("Your question (number or text): ")
            if query.strip().lower() == "quit":
                break
            print("Bot:", simple_chatbot(query, company))
    except (EOFError, KeyboardInterrupt):
        print()
    print("Goodbye!")


if __name__ == "__main__":
    main()
