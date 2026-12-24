# Day 3: Fix B2: Escape everything

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day3.png)

> How: open Day 3 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day3.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Errors can carry what the user typed
- Escape every piece of user text, every time
- A field NAME is user text too

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-vlsi-design-l4` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-vlsi-design-l4.git` (first time only), then `%cd cbc-internship-vlsi-design-l4` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-03` (it is fine if it is already there).
3. Make the file `day-03/fix_escape_errors.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-03/fix_escape_errors.py`. Colab: start a new cell with the line `%%writefile day-03/fix_escape_errors.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-03/fix_escape_errors.py`. Colab: `!python day-03/fix_escape_errors.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day3.png`.
6. Open your Level 4 repo in Colab or VS Code and pull the latest files (`git pull`).
7. Run: `python reports.py` B2 (it says BUG: the report is real).
8. Open app/page.py and read the fixed lines: say in README.md why the old code was wrong.
9. Finish `day-03/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day3.png` and add the line `![output](output_day3.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 3: Fix B2: Escape everything"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-vlsi-design-l4/tree/main/day-03 and check your files are there. Copy that address, paste it in the Day 3 box below and press Send. Day 4 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-vlsi-design-l4` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Fix B2 in app/page.py: users said a field named <b>x</b> showed bold text on the page.

## Run
```
python day-03/fix_escape_errors.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
