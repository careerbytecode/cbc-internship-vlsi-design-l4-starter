# Day 15: Project: release v1.1 + mock interview

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day15.png)

> How: open Day 15 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day15.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Every release check green
- Tag v1.1
- Mock interview 1 with your trainer

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-vlsi-design-l4` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-vlsi-design-l4.git` (first time only), then `%cd cbc-internship-vlsi-design-l4` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-15` (it is fine if it is already there).
3. Make the file `day-15/release_check.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-15/release_check.py`. Colab: start a new cell with the line `%%writefile day-15/release_check.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-15/release_check.py`. Colab: `!python day-15/release_check.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day15.png`.
6. Open your Level 4 repo in Colab or VS Code and pull the latest files (`git pull`).
7. Tag v1.1 (git tag v1.1 && git push --tags) and update your live demo.
8. Send the v1.1 release link and your recorded interview answer, and book mock interview 1 with your trainer.
9. Finish `day-15/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day15.png` and add the line `![output](output_day15.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 15: Project: release v1.1 + mock interview"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Make the release: on https://github.com/<your-username>/cbc-internship-vlsi-design-l4/releases/new type the tag `v1.0`, the title `v1.0` and press Publish release (or run the git lines the check prints).
12. Open https://github.com/<your-username>/cbc-internship-vlsi-design-l4/tree/main/day-15 and check your files are there. Send that folder link in the box below (v2513: the Send check wants the folder; your release shows on the repo page).
13. Share your demo post on LinkedIn (the ready post and your progress image are in this panel) and paste the post link back.
14. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-vlsi-design-l4` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Run the release check, tag v1.1 and do mock interview 1.

## Run
```
python day-15/release_check.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
