import csv
import ast
import MeCab
tagger = MeCab.Tagger()
# tagger = MeCab.Tagger()

# -------- data --------
# こんにちは，{SL:今日}の天気は晴れのち曇{SL:り}です
# sentence = "素敵なスター選手の登場です．一方でデブな人の登場です"
# sl_num = [6,7,17]

sentences = []
sl_nums = []
with open("./csv/sentence_with_sl_pos.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader) # headerを飛ばしたい場合

    m_sentence_group = []
    rows = []
    for row in reader:
        line = []
        # sentences
        sentence = row[0]
        # print(f"sentence:{sentence}")
        # print(f"row[1]:{row[1]}")
        # リストに変換
        sl_nums.append(ast.literal_eval(row[1]))
        # print(f"sl_nums:{sl_nums}")
        # -------- 形態素解析 --------
        # 形態素解析
        m = tagger.parseToNode(sentence)
        surfaces = []
        while m:
            surface = m.surface
            features = m.feature.split(",")
            # print(features)
            # get surface list
            if surface != "": 
                rows.append([surface] + features)
                line.append([surface] + features)
            m = m.next
        m_sentence_group.append(line)
f.close()
    
# print(f"m_sentence_group:{m_sentence_group}")
# print(f"sl_nums:{sl_nums}")

# for sentence in m_sentence_group:
#     # 形態素

#     for m in sentence:


# ---------- csvファイル処理　----------
# 表層形\t品詞,品詞細分類1,品詞細分類2,品詞細分類3,活用型,活用形,原形,読み,発音
row_header = ["表層形","品詞","品詞細分類1","品詞細分類2","品詞細分類3","活用型","活用形","原形","読み","発音","SL文字出現数"]
# 作成方法
with open("./csv/morpheme_with_sl.csv", mode="w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(row_header)


# 追記方法
f = open("./csv/morpheme_with_sl.csv", mode="a", newline="")
writer = csv.writer(f)
# 追加したいデータリスト
# i = 0

for index, sentence in enumerate(m_sentence_group):
    char_num = 0
    for m in sentence:
        # 1つの形態素の中で何文字slに含まれているか. 0より大きかったらその形態素をSLの形態素とする
        sl_counter = 0
        # print(f"単語:{m[0]}, 単語長:{len(m[0])}")
        for i in range(len(m[0])):
            if char_num in sl_nums[index]:
                # 含まれている単語
                sl_counter += 1
            char_num += 1
        # 形態素の結果を用いて，SL出現文字数を追加する
        # prinzt(f"m[0]:{m[0]}")
        m.append(sl_counter)
        writer.writerow(m)
        # i += 1
f.close()


# 取得方法
"""
with open("./csv/morpheme_with_sl.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader) # headerを飛ばしたい場合
    # print(f"length of reader:{len(reader)}")

    for row in reader:
        # print(f"row:{row}")
        # SLが含まれている形態素の基本形のみ
        if len(row) >= 11: 
            if (int)(row[-1]) > 0:
                print(f"SL出現単語:{row[7]}")          
            else:
                print(row[0])      
        else:
            if (int)(row[-1]) > 0:
                # print(f"row:{row}")
                print(f"未知，数などの形態素結果が短いSL:{row[0]}")
            else:
                print(row[0])
"""
