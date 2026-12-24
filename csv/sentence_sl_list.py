from pathlib import Path
import csv
import ast
# test(this plane and sl_pos made by preprocessing.py now)
plane = ['発話', 'これは名前タグと一応Nタグがある箇所', 'これはただの発話です', 'ここは咳があるとこ', 'これは発話とスピーチラフが続く発話の発話部ですこれは，発話とエスエルのエスエルの部分です', '発話の中にポーズがある', 'これはエスエルと発話の続く部分です', 'エスエルと発話とエスエルの並び', 'エスエルと空白エスエルのテスト', '2つ目', '発話とbreath',"発話"]
sl_pos = [[], [], [], [], [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43], [], [0, 1, 2], [0, 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 14], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14], [0, 1, 2], [], []]



# ---------- 発話とSL出現位置をcsv形式で保存 ----------

# jsonで保存したいけど同じ発話がkeyとして出てきたらダメだからcsvで保存する
# Pathでcsvがあるか
path = Path("./csv/sentence_sl_list.csv")
if not path.is_file():
    # 作成
    header = ["sentence", "sl_pos"]
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
    f.close()
# 追加
with open("./csv/sentence_sl_list.csv", mode="a", newline="") as f:
    for sentence, sl in zip(plane, sl_pos):
        writer = csv.writer(f)
        writer.writerow([sentence, sl])
f.close()


# ---------- SL出現位置を配列に戻す ----------
# 取得
with open("./csv/sentence_sl_list.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader) # headerを飛ばしたい場合

    for row in reader:
        sl_pos = ast.literal_eval(row[1])
        if sl_pos:
            print(f"sl_pos:{sl_pos}")


