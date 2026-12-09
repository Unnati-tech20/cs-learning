import sys, os, subprocess, tempfile
import pymupdf

TESS = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def ocr_page(page, dpi=300, psm=3, lang="eng"):
    pix = page.get_pixmap(dpi=dpi)
    fd, tmp = tempfile.mkstemp(suffix=".png")
    os.close(fd)
    pix.save(tmp)
    try:
        out = subprocess.run([TESS, tmp, "stdout", "-l", lang, "--psm", str(psm)],
                             capture_output=True, text=True, encoding="utf-8", errors="replace")
        return out.stdout
    finally:
        try:
            os.remove(tmp)
        except OSError:
            pass

def main():
    pdf = sys.argv[1]
    start = int(sys.argv[2])
    end = int(sys.argv[3])
    outpath = sys.argv[4]
    dpi = int(sys.argv[5]) if len(sys.argv) > 5 else 300
    psm = int(sys.argv[6]) if len(sys.argv) > 6 else 3
    doc = pymupdf.open(pdf)
    parts = []
    for i in range(start - 1, min(end, doc.page_count)):
        txt = ocr_page(doc[i], dpi=dpi, psm=psm)
        parts.append(f"\n\n===== PDF PAGE {i+1} =====\n{txt}")
        print(f"ocr page {i+1}/{end}", flush=True)
    with open(outpath, "w", encoding="utf-8") as f:
        f.write("".join(parts))

if __name__ == "__main__":
    main()
