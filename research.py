"""Small command-line client for the local FinSight filing index."""
import argparse
import json
from urllib.request import Request, urlopen


def ask(question):
    question = question.strip()
    if not 1 <= len(question) <= 2000:
        raise ValueError("Use 1 to 2000 characters.")
    req = Request("http://127.0.0.1:8000/api/ask",
                  data=json.dumps({"question": question}).encode(),
                  headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=90) as response:
        data = json.load(response)
    if not (isinstance(data, dict) and isinstance(data.get("answer"), str)
            and isinstance(data.get("grounded"), bool)
            and isinstance(data.get("citations"), list)
            and all(isinstance(c, dict) and isinstance(c.get("doc_title"), str)
                    and isinstance(c.get("cited_text"), str) for c in data["citations"])):
        raise ValueError("Unexpected response from FinSight.")
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("question")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    if not 1 <= len(args.question.strip()) <= 2000:
        parser.error("Use 1 to 2000 characters.")
    try:
        data = ask(args.question)
    except (OSError, ValueError) as err:
        parser.exit(1, f"Check FinSight on localhost port 8000. {err}\n")
    if args.json:
        print(json.dumps(data, indent=2))
        return
    print("Cited response" if data["grounded"] else "Retrieval only")
    print(data["answer"])
    for i, item in enumerate(data["citations"], 1):
        print(f"[{i}] {item['doc_title']} — {item['cited_text']}")


if __name__ == "__main__":
    main()
