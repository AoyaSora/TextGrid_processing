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
print(sl_appear_num[0])