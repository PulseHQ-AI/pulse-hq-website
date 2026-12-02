#!/usr/bin/env python3
"""xon_import.py — read a .xon chain sheet, produce the chain.

The sheet is the expressed form: one plain file dictating what
goes into every node of a chain (Ben's definition, 2026-12-01).
This importer reads that form and emits the chain as JSON, in
the shape chains/<name>.json already uses — plus the Skills
node, which the JSON leaves implicit (derived from the role
sheet at assembly) and the sheet states outright.

Grammar (deliberately basic, so the nodes read it fluently):
  # comment lines and blank lines are skipped.
  Top lines before any section:  CHAIN: / NAME: / VERSION:
  A section header is a node name in capitals, alone:  API:
  Inside a section, one fact per line:  key: value
  SKILLS lists one skill per line:      - skill-name
  ALLOWED TOOLS lists one per line:     - tool(arg, arg)
  END OF SHEET. closes the file; anything after it is ignored.

Node categories are a property of the node kind, fixed in the
table below — the sheet never repeats them.

Usage:
  python3 xon_import.py chains/ember.xon            # print JSON
  python3 xon_import.py chains/ember.xon --check chains/ember.json
      # verify: every node in the JSON matches the sheet's chain
      # exactly; report anything the sheet adds (the Skills node).
"""
import json
import re
import sys
from pathlib import Path

SECTIONS = {
    "API": "api",
    "ROLE": "role",
    "RESOURCES": "resources",
    "SKILLS": "skills",
    "ALLOWED TOOLS": "allowed_tools",
    "SCOPE": "scope",
    "TASK": "task",
    "JOURNAL": "journal",
}

CATEGORY = {
    "api": "configuration",
    "role": "context",
    "resources": "authority",
    "skills": "context",
    "allowed_tools": "authority",
    "scope": "authority",
    "task": "context",
    "journal": "authority",
}

TOOL_RE = re.compile(r"^- ([a-z0-9_]+)\(([^)]*)\)$")


def parse_sheet(text):
    top, sections, current = {}, {}, None
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line == "END OF SHEET.":
            break
        if line.endswith(":") and line[:-1] in SECTIONS:
            current = SECTIONS[line[:-1]]
            if current in sections:
                raise ValueError(f"duplicate section: {line[:-1]} — "
                                 "a sheet declares each node once")
            sections[current] = []
            continue
        if current is None:
            k, sep, v = line.partition(":")
            if not sep or k.strip().lower() not in ("chain", "name",
                                                    "version"):
                raise ValueError(f"malformed top line: {line!r} — "
                                 "expected CHAIN:, NAME: or VERSION:")
            top[k.strip().lower()] = v.strip()
        else:
            sections[current].append(line)
    return top, sections


def kv(lines):
    out = {}
    for line in lines:
        k, sep, v = line.partition(":")
        if not sep or not k.strip():
            raise ValueError(f"malformed line: {line!r} — "
                             "expected 'key: value'")
        out[k.strip()] = v.strip()
    return out


def build_chain(top, sections):
    # The sheet dictates the whole chain: every node section the
    # chain has must be present and carry something, or the sheet
    # fails clearly rather than producing an apparently valid
    # incomplete chain. One node may be absent by design: ROLE —
    # a home chain wears no work hat, so it declares none, and
    # the imported chain simply has no role node.
    for field in ("chain", "version"):
        if field not in top:
            raise ValueError(f"sheet is missing its {field.upper()}: line")
    missing = [n for n in ("api", "resources", "skills",
                           "allowed_tools", "scope", "task", "journal")
               if not sections.get(n)]
    if missing:
        raise ValueError("sheet does not declare the whole chain — "
                         "missing or empty sections: "
                         + ", ".join(missing))
    nodes = {}
    for node in ("api", "resources", "scope", "task"):
        fields = kv(sections.get(node, []))
        fields["category"] = CATEGORY[node]
        nodes[node] = fields
    if sections.get("role"):
        fields = kv(sections["role"])
        fields["category"] = CATEGORY["role"]
        nodes["role"] = fields
    skills = []
    for ln in sections.get("skills", []):
        if not ln.startswith("- "):
            raise ValueError(f"malformed skill line: {ln!r} — "
                             "expected '- skill-name'")
        skills.append(ln[2:].strip())
    nodes["skills"] = {"category": CATEGORY["skills"], "skills": skills}
    caps = []
    for ln in sections.get("allowed_tools", []):
        m = TOOL_RE.match(ln)
        if not m:
            raise ValueError(f"malformed tool line: {ln!r}")
        args = [a.strip() for a in m.group(2).split(",") if a.strip()]
        caps.append({"name": m.group(1),
                     "arguments": {a: "string" for a in args}})
    nodes["allowed_tools"] = {"capabilities": caps,
                              "category": CATEGORY["allowed_tools"]}
    j = kv(sections.get("journal", []))
    nodes["journal"] = {
        "category": CATEGORY["journal"],
        "key": j["key"],
        "store": j["store"],
        "mode": j["mode"],
        "auto_generate_on_seating": j["auto_generate_on_seating"] == "yes",
        "sign_off": {
            "fires_on": [s.strip() for s in
                         j["sign_off_fires_on"].split(",")],
            "produces": j["sign_off_produces"],
            "brief_store": j["brief_store"],
            "brief_for": j["brief_for"],
        },
    }
    order = ("api", "role", "resources", "skills", "allowed_tools",
             "scope", "task", "journal")
    return {"chain_id": top["chain"],
            "nodes": {k: nodes[k] for k in order if k in nodes},
            "version": int(top["version"])}


def main():
    args = sys.argv[1:]
    check = None
    if "--check" in args:
        i = args.index("--check")
        check = args[i + 1]
        del args[i:i + 2]
    chain = build_chain(*parse_sheet(Path(args[0]).read_text()))
    if check is None:
        print(json.dumps(chain, indent=2))
        return
    stored = json.loads(Path(check).read_text())
    problems = []
    if chain["chain_id"] != stored["chain_id"]:
        problems.append(f"chain_id: sheet {chain['chain_id']} "
                        f"!= stored {stored['chain_id']}")
    if chain["version"] != stored["version"]:
        problems.append(f"version: sheet {chain['version']} "
                        f"!= stored {stored['version']}")
    for name, node in stored["nodes"].items():
        if chain["nodes"].get(name) != node:
            problems.append(f"node {name} differs:\n  sheet:  "
                            f"{json.dumps(chain['nodes'].get(name))}\n"
                            f"  stored: {json.dumps(node)}")
    extra = [n for n in chain["nodes"] if n not in stored["nodes"]]
    if problems:
        print("MISMATCH")
        print("\n".join(problems))
        sys.exit(1)
    print(f"MATCH — every stored node is reproduced exactly by the sheet.")
    for n in extra:
        print(f"Sheet adds, explicitly: node {n} = "
              f"{json.dumps(chain['nodes'][n])}")


if __name__ == "__main__":
    main()
