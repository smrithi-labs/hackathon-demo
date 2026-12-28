import hashlib, json

reputation = {"researcher": 50, "critic": 50, "executor": 50}
ledger = []

def record(agent, output):
    prev = ledger[-1]["hash"] if ledger else "0" * 64
    entry = {"agent": agent, "output": output, "prev": prev}
    entry["hash"] = hashlib.sha256(json.dumps(entry, sort_keys=True).encode()).hexdigest()
    ledger.append(entry)

def researcher(topic):
    return f"Key facts about {topic}: (sample facts)"

def critic(text):
    return "pass" if len(text) > 20 else "fail"

def executor(text):
    return f"Final summary: {text}"

task = "solar microgrids"
facts = researcher(task); record("researcher", facts)
verdict = critic(facts); record("critic", verdict)
if verdict == "pass":
    final = executor(facts); record("executor", final)
    reputation["researcher"] += 5
    reputation["critic"] += 5
    reputation["executor"] += 5
    print("Payment (mock): researcher -> executor, 1 test token")
print("Ledger entries:", len(ledger))
print("Reputation:", reputation)
