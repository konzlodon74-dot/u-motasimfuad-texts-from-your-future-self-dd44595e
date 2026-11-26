# Texts From Your Future Self — one line, written to /output/entry.txt
import os

LINE = "it's you from 2031. do NOT join that group chat. it becomes a co-parenting chat for a sourdough starter named Kevin. Kevin has a custody schedule now."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
