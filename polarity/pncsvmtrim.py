"""
mecabの前処理
辞書を使える形にする．
- 全角の数字どうしよう
- 欲しいのは名詞と極性だけ．それぞれをなんかで区切ってこの二つを出力する
"""
import unicodedata

def pad_east_asian(text, width):
    # 全角文字(F, W, A)を幅2、半角を幅1として現在の表示幅を計算
    current_width = sum(2 if unicodedata.east_asian_width(c) in "FWA" else 1 for c in text)
    # 足りない分の半角スペースを後ろに足す
    return text + " " * max(0, width - current_width)


i = 0
with open("../pn.csv.m3.120408.trim", "r", encoding="utf-8") as f:
    for line in f:  # メモリ効率よく1行ずつ処理
        split = line.strip().split("\t")
        word = split[0]
        polarity = split[1]
        status = split[2]
        # print(f"{pad_east_asian(word, 20)} {pad_east_asian(polarity, 4)} {status}")
