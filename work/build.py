import os, re, sys, glob, json, subprocess
import pymupdf
import render_pdf

BASE = os.path.dirname(os.path.abspath(__file__))

def build(prefix, title, header_left, footer_left, cover_html, out_pdf, pages_json=None, do_pages=True):
    frags = sorted(f for f in glob.glob(os.path.join(BASE, f"{prefix}_body_*.html"))
                   if not f.endswith("_build.html"))
    content = "\n".join(open(f, encoding="utf-8").read() for f in frags)
    tpl = open(os.path.join(BASE, "template_body.html"), encoding="utf-8").read()
    html = tpl.replace("{{TITLE}}", title).replace("{{CONTENT}}", content)
    body_html = os.path.join(BASE, f"{prefix}_body_build.html")
    open(body_html, "w", encoding="utf-8").write(html)
    body_pdf = os.path.join(BASE, f"{prefix}_body.pdf")
    print("rendering body pass 1...")
    render_pdf.render(body_html, body_pdf, header_left, footer_left)
    if do_pages and pages_json and os.path.exists(os.path.join(BASE, pages_json)):
        mapping = json.load(open(os.path.join(BASE, pages_json), encoding="utf-8"))
        doc = pymupdf.open(body_pdf)
        found = {}
        for key, needle in mapping.items():
            hit = None
            for i, page in enumerate(doc):
                if page.search_for(needle):
                    hit = i + 1
                    break
            if hit is None:
                print("  !! heading not found:", key, needle)
            found[key] = hit
        doc.close()
        def repl(m):
            key = m.group(1)
            val = found.get(key)
            return f'<span class="pg">{val if val else "—"}</span>'
        html2 = re.sub(r'<span class="pg" data-key="([^"]+)">[^<]*</span>', repl, html)
        open(body_html, "w", encoding="utf-8").write(html2)
        print("rendering body pass 2...")
        render_pdf.render(body_html, body_pdf, header_left, footer_left)
    cover_pdf = os.path.join(BASE, f"{prefix}_cover.pdf")
    print("rendering cover...")
    render_pdf.render(os.path.join(BASE, cover_html), cover_pdf, "", "", cover=True)
    out = pymupdf.open(body_pdf)
    cover_doc = pymupdf.open(cover_pdf)
    first = out[0]
    first.show_pdf_page(first.rect, cover_doc, 0, overlay=True)
    cover_doc.close()
    out.set_metadata({"title": title, "author": "Notes prepared for B.Tech IT, Semester I",
                      "subject": "Engineering Mathematics-I (100102)"})
    out.save(out_pdf, garbage=3, deflate=True)
    n = out.page_count
    out.close()
    print("DONE", out_pdf, n, "pages")

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "u1"
    if which == "u1":
        build("u1",
              "Engineering Mathematics-I — Unit 1: Linear Algebra-I",
              "Unit 1 · Linear Algebra-I",
              "Unit 1 · Linear Algebra-I",
              "u1_cover.html",
              os.path.join(os.path.dirname(BASE), "Engineering_Maths_I_Unit_1_Linear_Algebra_I_Notes.pdf"),
              "u1_pages.json")
    else:
        build("u2",
              "Engineering Mathematics-I — Unit 2: Linear Algebra-II",
              "Unit 2 · Linear Algebra-II",
              "Unit 2 · Linear Algebra-II",
              "u2_cover.html",
              os.path.join(os.path.dirname(BASE), "Engineering_Maths_I_Unit_2_Linear_Algebra_II_Notes.pdf"),
              "u2_pages.json")
