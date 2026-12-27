#!/usr/bin/env python3
"""Print copy-ready high-signal prompts for summarizing complex documents."""

import argparse

MODES = {
    "bluf": "Give me a 5-bullet BLUF summary of this {doc}. Include concrete numbers, dates, and stakeholders. Skip fluff.",
    "risks": "Analyze this {doc} for hidden risks, red flags, exclusions, caveats, and missing disclosures. Quote key lines verbatim.",
    "kpis": "Extract every quantitative metric, benchmark, sample size, financial figure, and deadline from this {doc} into a Markdown table.",
    "critique": "Act as a skeptical domain expert reviewing this {doc}. Identify weak assumptions, unanswered questions, and counter-arguments.",
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate structured AI summarization prompts.")
    parser.add_argument("--doc", required=True, help="Document type, e.g. 'SEC 10-K', 'PubMed study', 'ToS'")
    parser.add_argument("--mode", choices=list(MODES.keys()), default="bluf")
    args = parser.parse_args()

    print(f"=== Prompt ({args.mode.upper()} | {args.doc}) ===")
    print(MODES[args.mode].format(doc=args.doc))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
