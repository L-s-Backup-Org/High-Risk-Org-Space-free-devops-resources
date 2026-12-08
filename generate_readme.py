#!/usr/bin/env python3
"""Regenerate README.md from free-devops-tools.json so the two never drift."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "free-devops-tools.json")))

cat_labels = {
    "cloud_infrastructure_hosting": "Cloud Infrastructure & Hosting",
    "containers_orchestration": "Containers & Orchestration",
    "ci_cd": "CI / CD",
    "monitoring_observability": "Monitoring & Observability",
    "project_management": "Project Management",
    "databases": "Databases",
    "secrets_security": "Secrets & Security",
    "analytics": "Analytics",
}
total = sum(len(v) for v in data.values())
lines = []
lines.append("# Free DevOps Resources\n")
lines.append("")
lines.append("A curated, source-verified list of developer tools and services that offer a **permanent free tier**.\n")
lines.append("")
lines.append("> **Scope:** Only tools with a free tier that does not expire are included. Capped (limited) resources are fine. Every entry links to the vendor\'s pricing page so you can double-check current limits — pricing and limits change, so treat the numbers as a point-in-time snapshot (verified 2026-12-08).\n")
lines.append("")
lines.append("## How to use this repo\n")
lines.append("")
lines.append("- **`free-devops-tools.json`** is the machine-readable source of truth. Each entry has `name`, `url`, `free_tier`, `permanent`, `use_case`, `pros`, `cons`, and `source` (vendor URLs).\n")
lines.append("- The **README** below is a human-readable summary generated from that JSON.\n")
lines.append("- To regenerate the README from the JSON: run `python3 generate_readme.py`.\n")
lines.append("")
lines.append(f"## Summary\n")
lines.append("")
lines.append("| Category | # Tools | Tools |")
lines.append("|---|---:|---|")
for cat, entries in data.items():
    names = ", ".join(e["name"] for e in entries)
    lines.append(f"| {cat_labels[cat]} | {len(entries)} | {names} |")
lines.append("")
lines.append(f"**{total} tools across {len(data)} categories.**\n")
lines.append("")
lines.append("## Categories\n")
lines.append("")
for cat, entries in data.items():
    lines.append(f"### {cat_labels[cat]}\n")
    lines.append("")
    for e in entries:
        lines.append(f"#### {e['name']}\n")
        lines.append(f"🔗 [{e['name']}]({e['url']})\n")
        lines.append(f"**Free tier:** {e['free_tier']}\n")
        lines.append(f"**Use case:** {e['use_case']}\n")
        lines.append("**Pros**")
        for p in e["pros"]:
            lines.append(f"- {p}")
        lines.append("")
        lines.append("**Cons**")
        for c in e["cons"]:
            lines.append(f"- {c}")
        lines.append("")
        lines.append(f"*Verified against: {', '.join(e['source'])}*\n")
        lines.append("")
lines.append("---\n")
lines.append("")
lines.append("*Data verified on 2026-12-08. Free tiers and their limits change over time — always confirm on the linked vendor pricing page before relying on them.*\n")
open(os.path.join(HERE, "README.md"), "w").write("\n".join(lines))
print(f"Wrote README.md ({total} tools, {len(data)} categories)")
