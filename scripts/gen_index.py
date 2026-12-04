import os
import re

SKILLS_DIR = os.path.expanduser("~/skills")
output_lines = []

skills_data = []

for skill_name in sorted(os.listdir(SKILLS_DIR)):
    skill_path = os.path.join(SKILLS_DIR, skill_name)
    if not os.path.isdir(skill_path):
        continue
    skill_md = os.path.join(skill_path, "SKILL.md")
    if not os.path.exists(skill_md):
        continue
    
    with open(skill_md, "r", errors="replace") as f:
        content = f.read()
    
    # Parse YAML frontmatter
    fm_match = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    
    name = skill_name  # fallback
    description = ""
    triggers = ""
    category = ""
    
    if fm_match:
        fm = fm_match.group(1)
        
        n = re.search(r'^name:\s*(.+)$', fm, re.MULTILINE)
        if n: name = n.group(1).strip().strip('"\'')
        
        d = re.search(r'^description:\s*(.+)$', fm, re.MULTILINE)
        if d: description = d.group(1).strip().strip('"\'')
        
        t = re.search(r'^triggers:\s*(.+)$', fm, re.MULTILINE)
        if t: triggers = t.group(1).strip().strip('"\'')
        
        c = re.search(r'^(?:od\.category|category):\s*(.+)$', fm, re.MULTILINE)
        if c: category = c.group(1).strip().strip('"\'')
    
    # If no description in frontmatter, grab first non-header line from body
    if not description:
        body = content[fm_match.end():] if fm_match else content
        for line in body.split('\n'):
            line = line.strip()
            if line and not line.startswith('#') and not line.startswith('---') and len(line) > 10:
                description = line[:120]
                break
    
    skills_data.append({
        "folder": skill_name,
        "name": name,
        "description": description[:120] if description else "",
        "triggers": triggers[:80] if triggers else "",
        "category": category,
    })

# Write SKILLS_INDEX.md
with open(os.path.join(SKILLS_DIR, "SKILLS_INDEX.md"), "w") as f:
    f.write("# Skills Index\n\n")
    f.write("> **Universal lookup index** for all AI agents and IDEs.\n")
    f.write("> Source of truth: `~/skills/` — symlinked from Windsurf, ClaudeCode, and any other IDE.\n")
    f.write(f"> Total: **{len(skills_data)} skills**\n\n")
    f.write("## How to Use This Index\n\n")
    f.write("At the start of any session, load this file to instantly find the right skill:\n")
    f.write("- **Search by keyword** in the Trigger Phrases column\n")
    f.write("- **Browse by Category** using the section headers below\n")
    f.write("- **Load a skill** by reading `~/skills/<folder>/SKILL.md`\n\n")
    f.write("---\n\n")
    
    # Group by category
    from collections import defaultdict
    by_category = defaultdict(list)
    for s in skills_data:
        cat = s["category"] if s["category"] else "general"
        by_category[cat].append(s)
    
    # Sort categories, put general last
    cats = sorted([c for c in by_category if c != "general"]) + ["general"]
    
    for cat in cats:
        skills = by_category[cat]
        f.write(f"## {cat.replace('-', ' ').title()} ({len(skills)})\n\n")
        f.write("| Skill Name | Folder | Description | Trigger Phrases |\n")
        f.write("|---|---|---|---|\n")
        for s in sorted(skills, key=lambda x: x["folder"]):
            name_clean = s["name"].replace("|", "\\|")
            desc_clean = s["description"].replace("|", "\\|").replace("\n", " ")
            trig_clean = s["triggers"].replace("|", "\\|")
            f.write(f"| {name_clean} | `{s['folder']}` | {desc_clean} | {trig_clean} |\n")
        f.write("\n")

with open(os.path.join(SKILLS_DIR, "llms.txt"), "w") as f:
    f.write("# Skills Directory — LLM Quick Reference\n\n")
    f.write("Canonical location: ~/skills\n")
    f.write(f"Total skills: {len(skills_data)}\n\n")
    f.write("Format: FOLDER | NAME | DESCRIPTION | TRIGGERS\n\n")
    for s in skills_data:
        desc_clean = s["description"].replace("\n", " ")
        f.write(f"{s['folder']} | {s['name']} | {desc_clean} | {s['triggers']}\n")

print(f"Generated SKILLS_INDEX.md and llms.txt with {len(skills_data)} skills")
