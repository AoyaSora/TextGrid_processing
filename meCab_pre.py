"""
形態素解析のMeCabを用いて，文章を形態素にする
形態素解析した文の任意の形態素を取得する．このとき，重複がある場合はどうするか．
文字数分だけカウントすると同じ形態素が同じSL区間内に出てきたときにいくつあるかという情報が失われる．
-> 全体のフローを見て考える．
まずは，使用できる情報は，"文全体"と"SL区間の文字の出現位置(配列と同じ数え方)
同じ形態素が出てきたときに個数を数えるには，形態素の結果を用いてその出現番号の関係するのを計算する
なんか最初の文字以降のは判定しないみたいなの．SLの最初文字番号k 形態素の文字数からk+1, K+2などは判定しないとするとか．
結果として，名詞の基本形or表層系を受け取る


簡単なフロー
- data
sentence = ""
SL_num = []

- to MeCab
m = "", "", ""
m.surface <- ここでSL_numの配列番号から形態素を取得する．
何か他のデータに変換して参照してもいい．
利点: 構造体を作成し，SLが含まれていた場合の処理が楽そう．

"""
import csv
import MeCab
tagger = MeCab.Tagger()

# -------------------- data --------------------
# こんにちは，{SL:今日}の天気は晴れのち曇{SL:り}です
sentence = "こんにちは，今日の天気は晴れのち曇りです"
sl_num = [6,7,17]


# -------------------- Get morpheme --------------------
# parseToNode() ノードとして使用できる
# MeCabによる出力をcsvで保存
m = tagger.parseToNode(sentence)
surfaces = []
while m:
    sur = m.surface
    # print(m.surface, m.feature)
    part_of_speech = m.feature.split(",")[0]
    # print(f"m.feature:{m.feature}")
    # get surface list
    if sur != '': surfaces.append(sur)
    if part_of_speech == "名詞":
        # print(f"名詞:{sur}")
        "hello"
    m = m.next

"""# test 
print(surfaces)
print(len(surfaces))
for i in surfaces:
    print(i)
    print(len(i))
"""