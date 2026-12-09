# CS Learning — C Practice & Maths Notes Tooling

Hi, I'm **Unnati Sahay** ([@Unnati-tech20](https://github.com/Unnati-tech20)). This repository is my public learning log: my first C programs as I build up programming fundamentals, plus the small Python toolchain I wrote to turn my engineering-mathematics notes into clean, printable PDFs.

## C practice programs

| File | What it does |
|---|---|
| `hello.c` | Prints `Hello, World!` |
| `program1.c` | First program — prints `Hello, World!` |
| `add_two.c` | Reads two integers and prints their sum |
| `two_integers.c` | Reads two integers (early input/output practice) |
| `program2.c` | Reads two integers (practice variant) |
| `program3.c` | Reads two numbers and adds them |
| `square_cube.c` | Computes the square and cube of a number |
| `program4.c` | Square and cube of a number (practice variant) |

### Compile and run

```bash
gcc hello.c -o hello
./hello
```

## Notes tooling (`work/`)

A small pipeline that builds my Unit 1 (Linear Algebra I) and Unit 2 (Linear Algebra II) notes from HTML sections into print-ready PDFs.

| File | Purpose |
|---|---|
| `calc_u1.py` | SymPy script that computes the worked answers for Unit 1 |
| `calc_u2.py` | SymPy script that computes the worked answers for Unit 2 |
| `calc_checks.py` | Cross-checks the computed answers before they go into the notes |
| `build.py` | Assembles the HTML sections and renders the final PDF |
| `render_pdf.py` | Headless-Chrome HTML → PDF renderer (DevTools Protocol) |
| `ocr.py` | Extracts text from scanned pages with PyMuPDF |
| `notes.css` | Print stylesheet for the notes |
| `template_body.html` | Page template used by the build |

### Requirements

```bash
pip install pymupdf sympy websocket-client
```

## What is intentionally not in this repo

- Compiled binaries (`.exe`) — build them from the C sources instead
- Large PDFs, scanned pages and generated images — kept locally
- Textbook OCR text and my personal setup notes

## Why this repo exists

I'm early in my CS journey and I believe in learning in public: small programs, honest notes, and the tools I build along the way.
