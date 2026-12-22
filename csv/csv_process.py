import csv
# ---------- csvファイル処理　----------
# 表層形\t品詞,品詞細分類1,品詞細分類2,品詞細分類3,活用型,活用形,原形,読み,発音
row_header = ["表層形","品詞","品詞細分類1","品詞細分類2","品詞細分類3","活用型","活用形","原形","読み","発音","SL文字出現数"]

rows = [
    ["豪鬼",3,"え","い","が"],
    ["流",12,"円","イン","あおいじぇ"]
]
# 作成方法
with open("output.csv", mode="w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(row_header)

# 追記方法
f = open("output.csv", mode="a", newline="")
writer = csv.writer(f)
# 追加したいデータリスト
for row in rows:
    writer.writerow(row)
f.close()

# 取得方法
with open("output.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    # header = next(reader)
    for row in reader:
        print(row)