"""Run every predefined query for every company, plus invalid inputs."""
from chatbot import COMPANIES, QUERIES, simple_chatbot

passed = total = 0


def run(query, company, expect_refusal=False):
    global passed, total
    answer = simple_chatbot(query, company)
    ok = answer.startswith("Sorry") == expect_refusal
    passed += ok
    total += 1
    print(f"[{'PASS' if ok else 'FAIL'}] {company} | {query}\n       {answer}")


for company in COMPANIES:
    for query in QUERIES:
        run(query, company)
run("1", "apple")
run("  WHAT IS THE TOTAL REVENUE  ", "TESLA")
run("Should I buy this stock?", "Apple", expect_refusal=True)
run("What is the total revenue?", "Google", expect_refusal=True)
run("", "Microsoft", expect_refusal=True)
print(f"\n{passed}/{total} tests passed")

# Spot checks of calculated values
assert "$281.7 billion" in simple_chatbot("1", "Microsoft")
assert "-46.5%" in simple_chatbot("2", "Tesla")
assert "26.9%" in simple_chatbot("3", "Apple")
print("Value spot checks passed")
