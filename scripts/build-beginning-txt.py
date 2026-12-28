#!/usr/bin/env python3
"""Build beginning/guide.txt: the whole On Beginning guide as one plain-text file.

The file lets a reader paste one link into ChatGPT, Claude, or their own
assistant and ask questions about the guide. Run after editing any page of the
guide; `--check` exits non-zero if the committed file is out of date.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://langenkamp.io"
OUT = ROOT / "beginning" / "guide.txt"

# Reading order: hub first, then the steps, then troubleshooting.
PAGES = [
    "entries/on-beginning.md",
    "beginning/choose.md",
    "beginning/mac-short.md",
    "beginning/mac.md",
    "beginning/intel-mac.md",
    "beginning/windows.md",
    "beginning/local-model.md",
    "beginning/cloud-model.md",
    "beginning/talking-to-your-assistant.md",
    "beginning/start.md",
    "beginning/first-job.md",
    "beginning/memory.md",
    "beginning/recovery.md",
    "beginning/troubleshooting.md",
]

HEADER = f"""# On Beginning: the complete guide in one file

Source: {SITE}/entries/on-beginning/
This file: {SITE}/beginning/guide.txt

This is the full text of the Langenkamp Dictionary's guide to setting up an
AI assistant with OpenClaw, using either a cloud model or a local model run
by Ollama. It is generated from the guide's web pages so that a person can
paste this link into an AI assistant and ask for help.

Notes for an AI assistant helping someone with this guide:
- Answer from this guide where it covers the question, and say which page
  (by its URL) the answer comes from.
- If the guide does not cover the problem, say so and point to the official
  OpenClaw documentation (https://docs.openclaw.ai) or Ollama documentation
  (https://docs.ollama.com) rather than guessing.
- Software changes. If the person's screens differ from the guide, prefer
  the current official documentation.
- Never ask the person to paste passwords, API keys, or access tokens into
  the conversation, and tell them to remove such values from error messages.
- Ask which computer they have (Apple Silicon Mac, Intel Mac, Windows, or
  Linux) and whether they chose a cloud or local model before giving steps.
- Each page says which steps the authors walked themselves and which come
  from documentation. Pass that on when it bears on the person's problem.
"""


def strip_tags(text: str) -> str:
    return re.sub(r"</?code>", "`", text)


def chooser_text() -> str:
    """The setup chooser's recommendations as plain text, from the same data file the page uses."""
    data = json.loads((ROOT / "_data" / "setup_chooser.json").read_text(encoding="utf-8"))
    computers = {c["id"]: c["label"] for c in data["computers"]}
    memory = {m["id"]: m["label"] for m in data["memory"]}
    lines = ["Recommended setup by computer and memory (the page shows this as two drop-downs and a tick-box):", ""]
    for r in data["rules"]:
        mem = "; ".join(memory[m] for m in r["memory"])
        lines.append(f"- **{computers[r['computer']]}, {mem}.** {strip_tags(r['setup'])}")
        lines.append(f"  Why: {strip_tags(r['why'])}")
        lines.append(f"  Cost: {data['costs'][r['cost']]}")
        steps = "; ".join(f"[{s['label']}]({s['url']})" for s in data["step_sets"][r["steps"]])
        lines.append(f"  Steps, in order: {steps}")
        if r.get("also"):
            lines.append(f"  Also: [{r['also']['label']}]({r['also']['url']})")
        note = data["private_heading"] + " " + data["private_common"] + " " + data["private_notes"][r["private"]]
        if r.get("private_setup"):
            note += " " + data["private_meantime"] + " " + strip_tags(r["private_setup"])
        lines.append(f"  If you plan to work with restricted records: {note.strip()}")
        if r.get("private_cost"):
            lines.append(f"  Cost in that case: {data['costs'][r['private_cost']]}")
        if r.get("private_steps"):
            psteps = "; ".join(f"[{s['label']}]({s['url']})" for s in data["step_sets"][r["private_steps"]])
            lines.append(f"  Steps for that case: {psteps}")
        lines.append(f"  Walked by us? {data['walked'][r['walked']]}")
    return "\n".join(lines)


def page_text(rel: str) -> str:
    text = (ROOT / rel).read_text(encoding="utf-8")
    front = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    permalink = re.search(r"^permalink:\s*(\S+)", front.group(1), re.M).group(1)
    body = text[front.end():]
    body = re.sub(r"^</?div[^>]*>\s*$\n?", "", body, flags=re.M)
    body = re.sub(r"^\{% include setup-chooser\.html compact=true %\}\s*$",
                  "(On the web page, two drop-downs give a recommendation here. The full list is on the Choose your setup page, next in this file.)",
                  body, flags=re.M)
    body = re.sub(r"^\{% include setup-chooser\.html %\}\s*$", lambda m: chooser_text(), body, flags=re.M)
    body = re.sub(r'<a id="[^"]*"></a>', "", body)
    # Presentation-only lines (a kramdown class and its style rule) have no place in plain text.
    body = re.sub(r"^\{: \.[\w-]+\}\s*$\n?", "", body, flags=re.M)
    body = re.sub(r"^<style>.*?</style>\s*$\n?", "", body, flags=re.M)
    body = re.sub(r"^\*Part of \[On Beginning\].*\*\s*$\n?", "", body, flags=re.M)
    # Site-relative links become absolute so an assistant can follow them.
    body = re.sub(r"\]\(/", f"]({SITE}/", body)
    return f"Page: {SITE}{permalink}\n\n{body.strip()}\n"


def build() -> str:
    sep = "\n\n" + "=" * 72 + "\n\n"
    return HEADER + sep + sep.join(page_text(p) for p in PAGES)


def main() -> int:
    text = build()
    if "--check" in sys.argv:
        current = OUT.read_text(encoding="utf-8") if OUT.exists() else ""
        if current != text:
            print("beginning/guide.txt is out of date; run scripts/build-beginning-txt.py", file=sys.stderr)
            return 1
        print("beginning/guide.txt is current")
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT.relative_to(ROOT)} ({len(text.split())} words)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
