#!/bin/bash
# noun.csv 日本語評価極性辞書(名詞編)の名詞と極性をcsvで保持
python ./csv/noun.py
# csv/sentence_with_sl_pos.csv: SLタグの出現位置と文そのもののcsvファイル
python preprocessing.py "./data/test_SL_merge.TextGrid"
python preprocessing.py "./data/test_SL_merge_2.TextGrid"

# 形態素解析の結果とその形態素に何文字SLの文字が含まれているかをcsvで保持
python ./csv/morpheme_with_sl.py
# 形態素解析の結果を元に，コーパス全体とSLのみの形態素のそれぞれの極性と出現回数を保持
python make_corpus_dict.py
