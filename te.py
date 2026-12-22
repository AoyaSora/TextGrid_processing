import tgt
import MeCab
tagger = MeCab.Tagger()


# replaceメソッドの基本的な使用
original_text = "これは(name 名前タグ)と(N 一応Nタグ)がある箇所"
new_text = original_text.replace("(name ", "")

print(original_text)  # 元の文字列は変更されない
print(new_text)

# 一文=一行としてtxtファイルに保存してみる
# sentences = ["こんにちは","どうしてこう","分けたのか"]
# with open("test_sentences.txt","w", encoding="utf-8") as f:
#     for line in sentences:
#         f.write(line + "\n")

# ファイル読み込み
f = open("./test_sentences.txt", 'r')
sentence = ["こんにちは", "どなたかいらっしゃいますか"]
test_sentence = ["こんにちは,{SL:slのタグのみ}あるよ","ふたつめの文だよ{SL:途中に一つ}，その後に{SL:二つ目}あるよ"]
# [6-12], [8-12, 18-20]
# return sentence = ["こんにちは,slのタグのみあるよ","ふたつめの文だよ途中に一つ，その後に二つ目あるよ"]
# return sl num [6,7,8,9,10,11,12], [8,9,10,11,12,18,19,20]

print(len(sentence))
print(sentence[:4])

sl_appear_num = [[] for _ in range(len(sentence))]
sl_appear_num[0].append(1)
sl_appear_num[0].append(2)
print(sl_appear_num)

# MeCabの出力確認
sentence = "こんにちはslのタグのみあるよ"
# 1文の形態素解析結果(表層形\t品詞,品詞細分類1,品詞細分類2,品詞細分類3,活用型,活用形,原形,読み,発音)を連結リストとして取得
m = tagger.parseToNode(sentence)


# 発話で出てきた単語辞書
# {単語: 回数, 単語:回数 ...}
# SLで出てきた単語辞書
# {単語: 回数, ...}

# 文章内では
# 形態素解析の配列でwhile 形態素ごと．ここで発話で出てきた単語辞書に入れていい
# その中でwhile 文字ごと　ここで，形態素の長さ分の配列を初期値0で作成し，
while m:
    surface = m.surface
    feature = m.feature
    stat = m.feature.split(",")[0]
    # print(m.feature)
    print(surface, stat)
    if stat == "名詞":
        print(m.surface, m.feature)
    # 連結リストの次を指定して上書きする必要がある?
    m = m.next

# 