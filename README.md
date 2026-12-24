# TextGrid_preprocessing
## What wanna 
TextGrid with tags -> plain sentence list and sl number what where is the sl character in sentence.
## How to treat TextGrid in Python
Read [TextGirdTools API](https://textgridtools.readthedocs.io/en/stable/api.html).
### In my code
- Wanna change(interval, text)  
I make a new tier and add tier to new TextGrid.
These codes doesn't change the original TextGrid.
```python
# make TextGrid
new_textGrid = tgt.core.TextGrid()
# make tier of TextGrid
new_tier = tgt.core.IntervalTier(start_time=...,end_time=...,name=...)
# add Interval to tier
new_interval = tgt.core.Interval(start_time=..., end_time=..., text=...)
# new_interval to new_tier
new_tier.add_interval(new_interval)
```


## remove_tags funtion
### remove target
The field of tags defined by "()", "{}" or "<>". 
xxx is some words
- (? xxx)
- (cough xxx)
- (N xxx)
- (name xxx)
- {laugh}
- {cough}
- {breath}
- \<P>
### how to remove
1. ゴリ押し  
{laugh},{couth},{breath}はstr.replace("")で無くす．
(tag xxx)は"(tag"と")"を無くす



## How to use
### 全体概要
最終目標はタグの付いたコーパスファイルから，コーパス全体とSLのみの極性の偏りを調べることである．そのため手順として，
1. タグやインターバルが区切れているコーパスのファイルをSLのタグの見つけたファイルへ変換する
1. SLのタグのみついた文から，発話のみと文を先頭の文字から0,1,2と数えたSLの出現位置のデータを取得する
1. MeCabによる形態素にかけ，コーパス全体とSLのみのデータを取得する

### 現在のコードでの流れ
1. SLタグのみ付いたtxtを作成
2. そこから，文とSLの出現位置だけ保存したcsvを作成\
sentence_sl_list.py -> sentence_sl_list.csv
3. 発話だけとSL出現位置から形態素解析結果とその単語の文字にSLが含まれているかのcsvを作成\
morpheme.py -> morpheme_with_sl.csv

4. 発話全体とSLのみの辞書をmorpheme.csvから作成\
辞書に存在するならvalue+=1, ないなら追加
SL出現文字数を見て，SL辞書に追加

5. 評価極性辞書と辞書でポジティブネガティブを計算\
それぞれ[名詞，極性，単語出現数]で作る，


### プログラム実行手順
1. preprocessing.py\
出力: sentence_with_sl_pos.csv: テキストとSLの場所を対応付け
1. sentence_sl_list.pyはpreprocesing.pyで作成したcsvを作るのと同じことをしている
1. morpheme_with_sl.pyで形態素解析しその結果を出力\
出力: morheme_with_sl.csv: 形態素とSLの対応づけ(SL出現文字数が0以上なら含まれている)
1. noun.pyで日本語評価極性辞書のcsvデータを作成
出力: noun.csv
1. make_corpus_dict.pyで，morpheme_with_sl.csvとnoun.csvを用いて分析