#!/usr/bin/env python3
"""Convert TP lab Markdown files into zero-padded TP0?.json files and root lessons.json."""

from __future__ import annotations

import json
import re
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def github_slug(heading: str) -> str:
    """Match GitHub/GFM heading anchor generation used in TP markdown TOCs."""
    text = heading.strip().lower()
    out_chars: list[str] = []
    for ch in text:
        if ch == " ":
            out_chars.append("-")
        elif ch == "-" or unicodedata.category(ch)[0] in ("L", "N"):
            out_chars.append(ch)
    return "".join(out_chars)


def parse_tp_markdown(raw: str, md_rel: str, json_rel: str, tp_num: int, chapter_dir: str, title_override: str | None = None, meta_override: dict[str, str] | None = None) -> dict:
    lines = raw.splitlines()
    code = f"TP{tp_num:02d}"
    title = title_override or code
    subtitle = ""
    metadata: dict[str, str] = dict(meta_override) if meta_override else {}
    toc: list[dict] = []

    in_toc = False
    first_h2_seen = False
    for line in lines:
        if re.match(r"^##+\s+Question\s+\d+:", line):
            break
        if line.startswith("# ") and not title_override:
            title = line[2:].strip()
            continue
        if line.startswith("## "):
            h2_text = line[3:].strip()
            if "table of contents" in h2_text.lower():
                in_toc = True
                first_h2_seen = True
                continue
            if not first_h2_seen and not metadata and not title_override:
                subtitle = h2_text
                first_h2_seen = True
                continue
        if in_toc:
            m_toc = re.match(r"^\s*\d+\.\s+\[([^\]]+)\]\(#([^)]+)\)\s*$", line)
            if m_toc:
                toc.append(
                    {
                        "number": len(toc) + 1,
                        "title": m_toc.group(1).strip(),
                        "anchor": m_toc.group(2).strip(),
                    }
                )
            elif line.strip() == "---":
                in_toc = False
        else:
            m_meta = re.match(r"^>\s*\*\*([^*]+)\*\*:\s*(.+?)\s*$", line)
            if m_meta and m_meta.group(1).strip() not in metadata:
                metadata[m_meta.group(1).strip()] = m_meta.group(2).strip()

    q_pattern = re.compile(r"^#{2,3}\s+(Question\s+(\d+):\s*(.+?))\s*$")
    h2_pattern = re.compile(r"^##\s+(.+?)\s*$")

    questions: list[dict] = []
    appendix_sections: list[dict] = []
    current_kind: str | None = None
    current_meta: dict = {}
    current_lines: list[str] = []

    def flush_section() -> None:
        nonlocal current_kind, current_meta, current_lines
        if current_kind is None:
            return
        body = "\n".join(current_lines).strip()
        body = re.sub(r"\n---\s*$", "", body).strip()
        if current_kind == "question":
            q_num = current_meta["number"]
            anchor = (
                toc[q_num - 1]["anchor"]
                if q_num - 1 < len(toc)
                else github_slug(current_meta["heading"])
            )
            questions.append(
                {
                    "number": q_num,
                    "title": current_meta["title"],
                    "heading": current_meta["heading"],
                    "anchor": anchor,
                    "mermaidCount": body.count("```mermaid"),
                    "imageCount": body.count("<img "),
                    "markdown": body,
                }
            )
        elif current_kind == "appendix":
            appendix_sections.append(
                {
                    "title": current_meta["title"],
                    "anchor": github_slug(current_meta["title"]),
                    "markdown": body,
                }
            )
        current_kind = None
        current_meta = {}
        current_lines = []

    started_body = False
    for line in lines:
        m_q = q_pattern.match(line)
        if m_q:
            started_body = True
            flush_section()
            current_kind = "question"
            current_meta = {
                "heading": m_q.group(1).strip(),
                "number": int(m_q.group(2)),
                "title": m_q.group(3).strip(),
            }
            current_lines = []
            continue

        if started_body:
            m_h2 = h2_pattern.match(line)
            if m_h2:
                flush_section()
                current_kind = "appendix"
                current_meta = {"title": m_h2.group(1).strip()}
                current_lines = []
                continue
            current_lines.append(line)

    flush_section()

    if not toc:
        toc = [
            {
                "number": q["number"],
                "title": q["heading"],
                "anchor": q["anchor"],
            }
            for q in questions
        ]

    chapter = subtitle or metadata.get("Topic") or chapter_dir
    stats = {
        "questionCount": len(questions),
        "mermaidCount": raw.count("```mermaid"),
        "imageCount": raw.count("<img "),
        "lineCount": len(lines),
    }

    return {
        "id": code,
        "code": code,
        "tpNumber": tp_num,
        "title": title,
        "subtitle": subtitle,
        "chapter": chapter,
        "chapterDir": chapter_dir,
        "sourceMd": md_rel,
        "jsonPath": json_rel,
        "metadata": metadata,
        "tableOfContents": toc,
        "questions": questions,
        "appendixSections": appendix_sections,
        "stats": stats,
        "rawMarkdown": raw,
    }


def extract_tp04_from_study_guide(study_guide_path: Path) -> str:
    """Extract the TP04 section from C2-System model/StudyGuide.md."""
    text = study_guide_path.read_text(encoding="utf-8")
    start_marker = "## 📝 TP04: Complete Solutions & Explanations"
    end_marker = "## 📊 Exam Review Summary"
    start_idx = text.index(start_marker)
    end_idx = text.index(end_marker, start_idx)
    section = text[start_idx:end_idx].strip()
    section = re.sub(r"\n---\s*$", "", section).strip()
    return section


def main() -> None:
    sources = [
        (ROOT / "C1-Charaterization of Distributed Systems/TP01.md", ROOT / "C1-Charaterization of Distributed Systems/TP01.json", 1, None, None),
        (ROOT / "C1-Charaterization of Distributed Systems/TP02.md", ROOT / "C1-Charaterization of Distributed Systems/TP02.json", 2, None, None),
        (ROOT / "C2-System model/TP3.md", ROOT / "C2-System model/TP03.json", 3, None, None),
        (ROOT / "C2-System model/StudyGuide.md", ROOT / "C2-System model/TP04.json", 4, "Chapter 2: System Models — TP 04 Lab Report", {
            "Course": "Distributed Systems (I4-GIC-A / I4-GIC-S1)",
            "Institution": "Institute of Technology of Cambodia (ITC / Techno)",
            "Topic": "Chapter 2 — System Models (TP04)",
            "Primary Source": "C2-System model/StudyGuide.md & TP04.pdf",
            "Reference": "Coulouris et al., *Distributed Systems: Concepts and Design (5th Ed.)*, Chapter 2",
        }),
        (ROOT / "C3-Networking and Internetworking/TP5.md", ROOT / "C3-Networking and Internetworking/TP05.json", 5, None, None),
    ]

    index_items: list[dict] = []
    for md_path, json_path, tp_num, title_override, meta_override in sources:
        if tp_num == 4:
            raw = extract_tp04_from_study_guide(md_path)
            raw_for_doc = f"# {title_override}\n\n" + raw
        else:
            raw_for_doc = md_path.read_text(encoding="utf-8")

        doc = parse_tp_markdown(
            raw=raw_for_doc,
            md_rel=md_path.relative_to(ROOT).as_posix(),
            json_rel=json_path.relative_to(ROOT).as_posix(),
            tp_num=tp_num,
            chapter_dir=json_path.parent.name,
            title_override=title_override,
            meta_override=meta_override,
        )
        json_path.write_text(
            json.dumps(doc, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        index_items.append(
            {
                "id": doc["id"],
                "code": doc["code"],
                "tpNumber": doc["tpNumber"],
                "title": doc["title"],
                "subtitle": doc["subtitle"],
                "chapter": doc["chapter"],
                "chapterDir": doc["chapterDir"],
                "sourceMd": doc["sourceMd"],
                "jsonPath": doc["jsonPath"],
                "metadata": doc["metadata"],
                "stats": doc["stats"],
                "questionTitles": [q["heading"] for q in doc["questions"]],
            }
        )
        print(
            f"Generated {doc['jsonPath']} | questions={doc['stats']['questionCount']} | mermaid={doc['stats']['mermaidCount']} | images={doc['stats']['imageCount']}"
        )

    manifest = {
        "course": "Distributed Systems",
        "institution": "Institute of Technology of Cambodia (ITC / Techno)",
        "class": "I4-GIC-A / Semester 1",
        "lecturer": "Khem Thay",
        "lessons": index_items,
    }
    manifest_path = ROOT / "lessons.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Generated lessons.json with {len(index_items)} TP lessons.")


if __name__ == "__main__":
    main()
