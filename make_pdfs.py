"""Turn finished lessons into one PDF per unit guide, in pdf/. Needs pandoc and Google Chrome.

Only lessons with every part done are included. A guide with gaps is named *-PARTIAL.pdf.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

import workflow as w

CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS = """<style>
@page{size:letter;margin:18mm}
html body{font:11pt/1.5 -apple-system,Helvetica,Arial,sans-serif;margin:0;padding:0;max-width:none;color:#111}
h1,h2,h3,h4,h5,h6{line-height:1.25;break-after:avoid}
h2{border-bottom:1px solid #999;padding-bottom:4px}
pre{background:#f4f4f4;padding:8px;white-space:pre-wrap;overflow-wrap:anywhere;font-size:9pt}
table{border-collapse:collapse;width:100%;font-size:9.5pt}
td,th{border:1px solid #bbb;padding:4px;vertical-align:top}
a{overflow-wrap:anywhere}
</style>"""


def documents(state):
    """Yield (file stem, title, markdown) for each guide that has finished lessons."""
    full = w.render(state, complete_only=True)
    for slug, heading, numbers in w.GUIDES:
        total = sum(1 for s, _, _ in w.items() if s["number"] in numbers)
        done = total - w.unfinished(state, f"{slug}.md")
        if not done:
            continue
        text = full[f"{slug}.md"]
        if done < total:
            note = f"> **Partial guide:** {done} of {total} lessons are finished. The rest are not included.\n\n"
            text = text.replace("## Outline", note + "## Outline", 1)
        yield slug + ("-PARTIAL" if done < total else ""), heading, text


def main():
    state = w.load("state.json")
    problems = w.verify(state)
    if problems:
        sys.exit("not building PDFs; fix these first:\n" + "\n".join(problems[:10]))
    out = w.ROOT / "pdf"
    out.mkdir(exist_ok=True)
    built = []
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "style.html").write_text(CSS)
        for stem, title, text in documents(state):
            (tmp / "guide.md").write_text(text)
            subprocess.run(["pandoc", "-f", "gfm-raw_html", "-t", "html", "-s", "--metadata",
                            f"pagetitle={title}", "-H", str(tmp / "style.html"),
                            str(tmp / "guide.md"), "-o", str(tmp / "guide.html")], check=True)
            target = out / f"{stem}.pdf"
            target.unlink(missing_ok=True)
            subprocess.run([CHROME, "--headless", "--disable-gpu", f"--user-data-dir={tmp / 'profile'}",
                            "--no-pdf-header-footer", f"--print-to-pdf={target}",
                            (tmp / "guide.html").as_uri()], check=True, capture_output=True, timeout=120)
            if not target.is_file():
                sys.exit(f"Chrome did not write {target.name}")
            built.append(target.name)
    # Remove guide PDFs from earlier runs that no longer apply (e.g. PARTIAL once complete).
    known = {f"{slug}{suffix}.pdf" for slug, _, _ in w.GUIDES for suffix in ("", "-PARTIAL")}
    for old in out.glob("*.pdf"):
        if old.name in known and old.name not in built:
            old.unlink()
    print("\n".join(f"pdf/{name}" for name in built) or "no finished lessons yet; nothing to build")


if __name__ == "__main__":
    main()
