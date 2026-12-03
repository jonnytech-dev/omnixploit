# OmniXploit Console

A Cyberpunk-themed CLI tool for organizing, managing, and running exploit Proof-of-Concepts (PoCs) with automatic environment isolation.

## 👋 What Is It?

OmniXploit is a command-line interface designed for students and security researchers to test exploits in authorized lab environments. It solves the headache of managing different dependencies by automatically creating isolated Python virtual environments for each exploit.

### Features

- **Auto-Setup:** Creates a clean `.venv` for every exploit.
- **Auto-Install:** Installs dependencies from `requirements.txt` automatically.
- **Organization:** Keeps exploits in a clean `<Category>/<Exploit>` folder structure.
- **AI Context:** Supports `context.txt` files for AI-assisted analysis.
- **Cyberpunk Interface:** Provides a themed, interactive command-line experience.

## 🚀 Quick Start

1. Clone the repository.
2. Navigate to the project directory.
3. Launch the console:

```bash
python3 console.py
```

> No pip installation is required for the console itself!

### Console Menu

- **Browse Exploits:** View available exploit categories.
- **Help:** Learn how to add your own exploits.

## 📁 Folder Structure

```text
pocs/
├── <Category>/
│   ├── description.txt
│   └── <Exploit>/
│       ├── run_exploit.py
│       ├── requirements.txt
│       ├── context.txt
│       └── .venv/
```

| File or Directory | Description |
| --- | --- |
| `<Category>/` | Vulnerability or exploit category |
| `<Exploit>/` | Individual exploit directory |
| `description.txt` | Optional vulnerability description |
| `run_exploit.py` | Python exploit script |
| `run_exploit.sh` | Alternative Bash exploit script |
| `requirements.txt` | Required Python dependencies |
| `context.txt` | Optional background information for AI analysis |
| `.venv/` | Automatically generated Python virtual environment |

## ➕ Adding Your Own Exploit

1. Create a new directory:

   ```text
   pocs/<Category>/<Exploit>/
   ```

2. Add your script (`run_exploit.sh` or `run_exploit.py`).

3. Add a `requirements.txt` file if dependencies are needed.

4. Optionally, add a `context.txt` file containing information about the vulnerability.

5. Edit `console.py` and register the exploit in the `CATALOG`:

   ```python
   ["New Category", [
       [
           "New Exploit Name",
           "category_folder",
           "exploit_folder",
           "run_exploit.sh",
           False
       ]
   ]]
   ```

## 🛠 Contributing

OmniXploit is a shared class tool. Feel free to fork, tweak, and contribute your own improvements and Proof-of-Concepts!

Contributions are welcome, including:

- New exploit PoCs
- Bug fixes
- Documentation improvements
- Interface enhancements
- Dependency management improvements

If you have improvements or new PoCs, reply to the class thread or submit a pull request so everyone can benefit.

## ⚠️ Disclaimer

OmniXploit is intended for educational purposes, cybersecurity research, and authorized security testing only.

Python virtual environments isolate dependencies, not exploit execution. Always test untrusted scripts inside a dedicated virtual machine or properly isolated security lab.

Do not use this tool against systems without explicit authorization.

---

**OmniXploit Console — Organize. Isolate. Exploit.**
