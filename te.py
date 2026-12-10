# replaceメソッドの基本的な使用
original_text = "これは(name 名前タグ)と(N 一応Nタグ)がある箇所"
new_text = original_text.replace("(name ", "")

print(original_text)  # 元の文字列は変更されない
print(new_text)