"""
(./csv/sentence_sl_list.csvによって作成された)
./csv/morpheme_with_sl.csvからコーパス全体，SLのみの名詞の辞書{単語:出現回数}を作成

作成した単語と出現回数を記録したコーパス名詞辞書とSL名詞辞書．
SLに含まれるその他単語辞書
<- ここまでやる

これらの辞書と日本語評価極性辞書を用いてネガティブポジティブを判定する
"""
import csv
import ast

# ---------- 形態素結果とSL出現位置を持つmorpheme_with_sl.csvから辞書を作成 ----------
# 辞書の定義{単語:出現数, 単語:出現数}
corpus_dict = {}
sl_dict = {}

# m:morpheme(形態素), d:dict(検索対象辞書)
def add_dict(m, d):
    if m in d:
        # exist
        d[m] += 1
    else:
        # not exist
        d[m] = 1

with open("./csv/morpheme_with_sl.csv", mode="r", encoding="utf-8", newline="") as f:
    reader = csv.reader(f)
    header = next(reader) # headerを飛ばしたい場合
    
    for row in reader:
        m = row[0]
        add_dict(m, corpus_dict)
        # SLが含まれている形態素の基本形のみ
        if (int)(row[10]) > 0:
            # print(f"SL出現単語:{row[7]}")
            add_dict(m, sl_dict)
f.close()

# 確認
# print(f"corpus_dict:{corpus_dict}")
# print(f"sl_dict:{sl_dict}")