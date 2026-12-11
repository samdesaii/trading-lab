# Publishing data to the website

Run this at the end of every scheduled check, after the Claude dashboard is updated.

1. Attach and clone this repo: add_repo(owner "samdesaii", repo "trading-lab", access "push"), then clone it as that tool's result says.
2. For each name in checks, news, trades, backtests, products, signals: call db_list with slug b21172c5-72e4-4115-b2b8-d4f3ca029c10, collection "data/journal/<name>" and as_file true. If a call returns documents inline instead of a file, save its text to a file. If a collection is empty, use "-" in place of the file.
3. From the repo root: `python3 -I tools/export_data.py checks=<file> news=<file> trades=<file> backtests=<file> products=<file> signals=<file>`
4. `git add data && git commit -m "Update data YYYY-MM-DD" && git -c push.negotiate=true push origin main`. If the push is rejected, fetch, rebase onto origin/main and push once more.
