import csv
import MeCab
tagger = MeCab.Tagger()
# ---------- csvファイル処理　----------
# 表層形\t品詞,品詞細分類1,品詞細分類2,品詞細分類3,活用型,活用形,原形,読み,発音
row_header = ["表層形","品詞","品詞細分類1","品詞細分類2","品詞細分類3","活用型","活用形","原形","読み","発音","SL文字出現数"]

# rowsはappendでsurfaceとfeaturesをやればいける?
sentence = "こんにちは，今日の天気は晴れのち曇りです"
sl_num = [6,7,17]


rows = []
m = tagger.parseToNode(sentence)
surfaces = []
while m:
    surface = m.surface
    features = m.feature.split(",")
    # print(features)
    # get surface list
    if surface != "": rows.append([surface] + features)
    m = m.next

# 作成方法
with open("output.csv", mode="w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(row_header)


# 追記方法
f = open("output.csv", mode="a", newline="")
writer = csv.writer(f)
# 追加したいデータリスト
i = 0
for row in rows:
    row.append(i)
    writer.writerow(row)
    i += 1
f.close()


# 取得方法
with open("output.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    # header = next(reader)
    # print(f"length of reader:{len(reader)}")
    for row in reader:
        print(row[10])