"""
(./csv/sentence_sl_list.csvによって作成された)
./csv/morpheme_with_sl.csvからコーパス全体，SLのみの名詞の辞書{単語:出現回数}を作成

作成した単語と出現回数を記録したコーパス名詞辞書とSL名詞辞書．
SLに含まれるその他単語辞書
<- ここまでやる

これらの辞書と日本語評価極性辞書を用いてネガティブポジティブを判定する
"""
# m:morpheme(形態素), d:dict(検索対象辞書)
def add_dict(m, d):
    if m in d:
        # exist
        d[m] += 1
    else:
        # not exist
        d[m] = 1

# target_d: 評価極性辞書と照らし合わせたい辞書, polarity_d:評価極性辞書
def get_dict_polarity(target_d, polarity_d):
    target_polarity = {}
    for m in target_d:
        # print(f"m:{m}")
        if m in polarity_d:
            # 極性を辞書から持ってくる
            polarity = polarity_d[m]
        else:
            polarity = None
        target_polarity[m] = [polarity, target_d[m]]
    return target_polarity

# m_pol_n_dict: 形態素，極性情報，出現回数を記録した辞書
def calculate_pne(m_pol_n_dict):
    # p(positive), n(negative), e(neutral), non(doesn't exist in dict)
    p = 0
    n = 0
    e = 0
    non = 0

    # sum
    for key, value in m_pol_n_dict.items():
        match value[0]:
            case "p":
                p += value[1]
            case "n":
                n += value[1]
            case "e":
                e += value[1]
            case _:
                non += value[1]
    return [p, n, e, non]


import csv
import ast
from test_code import dict_to_csv

# ---------- 形態素結果とSL出現位置を持つmorpheme_with_sl.csvから辞書を作成 ----------
# 辞書の定義{単語:出現数, 単語:出現数}
corpus_dict = {}
sl_dict = {}

with open("./csv/morpheme_with_sl.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader) # headerを飛ばしたい場合
    
    for row in reader:
        m = row[0]
        if row[1] == "名詞":
            add_dict(m, corpus_dict)
            # SLが含まれている形態素の基本形のみ
            if (int)(row[-1]) > 0:
                add_dict(m, sl_dict)
f.close()

# 確認
# print(f"corpus_dict:{corpus_dict}")
# print(f"sl_dict:{sl_dict}")

# ---------- 日本語評価極性辞書と照らし合わせる ----------
# 日本語評価極性辞書(noun.csv)を辞書型で受け取る
noun_dict = {}
with open("./csv/noun.csv", mode="r", encoding="utf-8",) as f:
    reader = csv.reader(f)
    header = next(reader)

    # 各行を辞書型でまとめる
    for row in reader:
        noun_dict[row[0]] = row[1]
f.close()

# noun_dictを用いて，corpus_dictとsl_dictに含まれる単語の極性を調べる
# corpus全体をjson(辞書)で保存
# [
# 名詞: [極性, 単語出現数],
# 名詞: [極性, 単語出現数],
# ]
# corpus_polarity = {}
# for m in corpus_dict:
#     # print(f"m:{m}")
#     if m in noun_dict:
#         # 極性を辞書から持ってくる
#         polarity = noun_dict[m]
#     else:
#         polarity = None
#     corpus_polarity[m] = [polarity, corpus_dict[m]]
corpus_polarity = get_dict_polarity(corpus_dict, noun_dict)
sl_polarity = get_dict_polarity(sl_dict, noun_dict)
# print("")
print(f"corpus_polarity:{corpus_polarity}")
print(f"sl_polarity:{sl_polarity}")
# print(f"sl_polarity:{sl_polarity["デブ"][0]}")

# save as csv
dict_to_csv.make_csv_by_dict(output="./result/corpus_polarity.csv",data=corpus_polarity,head_name=["word","pol_and_count"])
dict_to_csv.make_csv_by_dict(output="./result/sl_polarity.csv",data=sl_polarity,head_name=["word","pol_and_count"])

result = calculate_pne(corpus_polarity)
print(f"result p, n, e, None:{result}")