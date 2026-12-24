"""
辞書の前処理
pn.csv.m3.120408.trimをnoun.csvに変換する
"""
import csv
from pathlib import Path
print(Path.cwd())  # Pathオブジェクト（3.4+ 推奨）

# ---------- 日本語評価極性辞書(名詞編) ----------
header = ["名詞", "極性"]
nouns = []
with open("../pn.csv.m3.120408.trim", "r", encoding="utf-8") as f:
    for line in f:
        row = line.split("\t")
        # print(f"row:{row[:2]}")
        nouns.append(row[:2])
        # print(f"nous:{nouns}")
f.close()

# 辞書csv作成
with open("./polarity/noun.csv", mode="w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(header)
f.close()


# 追記
f = open("./polarity/noun.csv", mode="a", newline="")
writer = csv.writer(f)
for row in nouns:
    writer.writerow(row)
f.close()
