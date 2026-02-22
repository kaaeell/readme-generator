# 📝 README Generator

> Automatically generate a `README.md` for any Python project in seconds.

---

## 🚀 Quick Start

```bash
python readme_gen.py /path/to/your/project
```

That's it. A `README.md` will be created inside your project folder.

---

## 💻 Usage

### Interactive mode
Run without arguments and the program will prompt you for everything:

```bash
python readme_gen.py
```

```
enter your project folder path: ./my-project
what does your project do? A web scraper for job listings
your name: johndoe
how do you run it? python main.py
```

### Direct mode
Pass the folder path directly as an argument:

```bash
python readme_gen.py ./my-project
```

---

## ⚙️ How It Works

1. Scans the target folder for all `.py` files
2. Reads each file line by line to extract function names
3. Checks for a `requirements.txt` and lists dependencies automatically
4. Asks a few quick questions to fill in the description and usage
5. Writes a clean, structured `README.md` into the project folder

---

## 📄 Output Example

The generated README includes:

- **Project name** — taken from the folder name
- **About section** — from your description input
- **Installation steps** — auto-filled with the repo name
- **How to run** — from your input
- **File list** — all `.py` files found in the folder
- **Functions list** — all public functions detected
- **Dependencies** — pulled from `requirements.txt` if it exists
- **Author** — from your name input

---

## ⚠️ Limitations

- Only scans the top-level folder, not subfolders
- Only detects `.py` files
- Function detection is line-based, not AST-based (so decorators or multiline defs might get missed)

---

## 📋 Requirements

None. Uses only Python standard library (`os`, `sys`).
