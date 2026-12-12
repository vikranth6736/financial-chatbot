# Financial Chatbot Prototype

## How to run
    pip install pandas
    python chatbot.py         # chat in the terminal
    python test_chatbot.py    # run the tests

## How it works
The script loads `financial_data.csv` (10-K figures, USD millions) with pandas. The user picks a
company, then types a question or its number. if/else rules match the question and build the answer
from the data. Matching ignores capital letters, outer spaces and the final question mark.

## Predefined queries
1. What is the total revenue?
2. How has net income changed over the last year?
3. What is the net profit margin?
4. What are the total assets and liabilities?
5. How has operating cash flow changed over the last year?

Answers use FY2025; "over the last year" compares FY2025 with FY2024.

## Limitations
- Only exact predefined questions work; rephrasings and typos are rejected.
- Only Microsoft, Tesla and Apple, and five metrics, are covered.
- No memory of earlier questions and no explanation of why a figure changed.
- Data is static and must be updated by hand.
- Fiscal years end in different months, so company comparisons are approximate.
- Tesla net income is the amount attributable to common stockholders.
- This is not investment advice.

## Possible improvements
Natural language matching, year selection, company comparisons and a web interface (Flask).

## About this project
Built as a learning project during the BCG X GenAI Job Simulation on Forage, with AI assistance.
