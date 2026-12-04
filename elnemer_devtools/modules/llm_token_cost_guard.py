import re, json, os, argparse

MODEL_PRICING_PER_1M = {
    "gemini-flash": {"in": 0.15, "out": 0.60},
    "gemini-pro": {"in": 1.25, "out": 5.00},
    "gpt-4o-mini": {"in": 0.15, "out": 0.60},
    "claude-sonnet": {"in": 3.00, "out": 15.00},
}

def estimate_tokens(text: str) -> int:
    if not text: return 0
    ascii_words = re.findall(r"[A-Za-z0-9_]+", text)
    non_ascii = sum(1 for c in text if ord(c) > 127)
    punct = sum(1 for c in text if not c.isalnum() and not c.isspace() and ord(c) <= 127)
    word_tokens = sum(max(1, (len(w) + 3) // 4) for w in ascii_words)
    return word_tokens + punct + int(non_ascii * 0.75)

def budget_report(text: str, expected_output_tokens: int = 500) -> dict:
    in_tok = estimate_tokens(text)
    costs = {}
    for model, rates in MODEL_PRICING_PER_1M.items():
        usd = (in_tok / 1_000_000) * rates["in"] + (expected_output_tokens / 1_000_000) * rates["out"]
        costs[model] = round(usd, 6)
    return {"chars": len(text), "estimated_input_tokens": in_tok, "expected_output_tokens": expected_output_tokens, "usd_cost_estimates": costs}

def slice_to_budget(text: str, max_tokens: int) -> str:
    lines, out, used = text.splitlines(), [], 0
    for line in lines:
        t = estimate_tokens(line) + 1
        if used + t > max_tokens: break
        out.append(line)
        used += t
    return "\n".join(out)

def main(argv=None):
    p = argparse.ArgumentParser(description="Estimate LLM tokens and API costs")
    p.add_argument("input", nargs="?", default="def hello_world():\n    return 'Hello AI Engineers!'")
    p.add_argument("--out-tokens", type=int, default=500)
    args = p.parse_args(argv)
    txt = open(args.input, encoding="utf-8").read() if os.path.exists(args.input) else args.input
    print(json.dumps(budget_report(txt, args.out_tokens), indent=2))

if __name__ == "__main__":
    main()
