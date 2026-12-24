# JSONファイルの作成
import json

# JSONファイル
# 表記形式:基本規則
# {"name": value}
# {"name": value, "name": value}

# データは名前と値のペアで記述する
# データの最初と最後は{}で括る
# 名前と値の間に:を入れる
# 名前と値のペアがある場合は，名前と値のペアの間に,を入れる
# s配列は[]で，ネストは{で記述}

# 今回のデータ構造
# {
#     "発話":[12,4,11],
#     "発話",[1,2,3,4,8,9,10]
# }



# ------------------------------------------------------------
# test
plane = ['発話', 'これは名前タグと一応Nタグがある箇所', 'これはただの発話です', 'ここは咳があるとこ', 'これは発話とスピーチラフが続く発話の発話部ですこれは，発話とエスエルのエスエルの部分です', '発話の中にポーズがある', 'これはエスエルと発話の続く部分です', 'エスエルと発話とエスエルの並び', 'エスエルと空白エスエルのテスト', '2つ目', '発話とbreath',"発話"]
sl_pos = [[], [], [], [], [23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43], [], [0, 1, 2], [0, 1, 2, 3, 4, 8, 9, 10, 11, 12, 13, 14], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14], [0, 1, 2], [], []]
indexed_dict = {i: item for i, item in enumerate(plane)}

# to list
sentence_sl_dict =  dict(zip(indexed_dict,zip(plane,sl_pos)))
print(sentence_sl_dict)

# to json list
with open("./json/dict.json", "w", encoding="utf-8") as f:
    json.dump(sentence_sl_dict, f, ensure_ascii=False, indent=4)
f.close()

# read json
with open("./json.dict.jon", "r", encoding="utf-8") as f:
    data = json.load(f)
f.close()

# add json
data[""]
with open("./json/dict.json", "r", encoding="utf-8") as f:
    json.dump(sentence_sl_dict, f, ensure_ascii=False, indent=4)
f.close()
