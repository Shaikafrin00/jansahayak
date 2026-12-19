# Using IBM Bob on this project (coin-friendly plan)

The project is already complete and tested. Use Bob for a **few high-value, small tasks** so you stay within your coins, and keep the prompts you used as proof in your submission.

Open the `jansahayak` folder in Bob (File → Open Folder), then try these in order:

1. **Explain** — *"Explain the architecture of this project file by file in simple words."*
2. **Review** — *"Review app/engine.py for bugs and edge cases. Suggest improvements; do not rewrite the file."*
3. **Extend (data only, cheap)** — *"Add 3 more schemes to app/data/schemes.json in the same format, with en/hi/te text: <scheme names>. Run pytest."*
4. **Test** — *"Add 5 more pytest cases for app/engine.py covering boundary ages and incomes."*
5. **Docs** — *"Generate a Mermaid architecture diagram for the README."*
6. **Stretch** — *"Add a voice-input button using the browser Web Speech API."*

Tips: ask for small diffs, reference specific files, and run `pytest -q` after each change. Screenshot each Bob session for your demo.
