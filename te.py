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