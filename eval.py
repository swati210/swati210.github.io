def old_agent(question, data):
    if not data:
        return "cannot calculate"
    if question == "total":
        return sum(data)
    if question == "average":
        return sum(data) / len(data)
    if question == "highest":
        return max(data)

def new_agent(question, data):
    # A deliberate bug: the empty-data check is gone.
    if question == "average":
        return sum(data) / max(len(data), 1)
    return old_agent(question, data)

TESTS = [
    ("total", [10, 20, 30], 60),
    ("average", [10, 20, 30], 20),
    ("highest", [10, 20, 30], 30),
    ("average", [], "cannot calculate"),
]

regressions = 0
for question, data, expected in TESTS:
    before = old_agent(question, data) == expected
    after = new_agent(question, data) == expected
    status = "REGRESSION" if before and not after else "PASS" if after else "FAIL"
    regressions += status == "REGRESSION"
    print(f"{status:10} {question} {data}")

print(f"Regressions found: {regressions}")
