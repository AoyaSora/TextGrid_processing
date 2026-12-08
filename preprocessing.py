"""
Preprocessing functions for Japanese text.
これはTextGridをMeCabで形態素解析するための前処理関数群です．

function: marge_SL_utterance(textGrid)
argument: textGrid: tgt.TextGrid: tgtライブラリで読み込んだTextGridオブジェクト
process : 発話とSLのインターバルが隣接している箇所を結合する．
return  : tgt.TextGrid: tgtライブラリで読み込んだTextGridオブジェクト

function: TextGird_to_sentence_list(textGrid)
argument: textGrid: tgt.TextGrid: tgtライブラリで読み込んだTextGridオブジェクト
process : 発話が書かれているutterance層のインターバルを1つずつ取り出し，そのテキストをsentence_listに格納する．
return  : sentence_list

function: remove_tags_exclusive_sl(sentence)
argument: sentence: str: すべてのタグを含む文字列
process : 正規表現を用いて，sentenceからSL以外のタグを削除する
return  : sentence_with_sl: str: sentenceからSL以外のタグを削除した発話

# 一旦1文で関数を作っておく sl_numは文の何文字目にSLがあるかを示す．
function: get_overall_sentence_and_sl_num(sentence)
argument: sentence: str: SLタグを含む文字列
process : sentenceを1文字ごと走査し，タグを含まない文字列を作るとともに，SLタグの位置を記録する．
return  : overall_sentence: str: タグを含まない文字列
          sl_num[]: int: 文の何文字目にSLがあるかを示す
"""

# 発話とSLのインターバルが隣接している箇所を結合する
# 引数をuttrance_textGridと削除タグにする?
def marge_SL_utterance(utterance_tier, remove_tag_start, remove_tag_end):
    # textGridのutterance層をutterance_tierで取得
    # remove_tag_startでどの文字列から削除したいタグが始まるか
    # remove_tag_endでどの文字列で削除したいタグが終わるか

    # 文字列判定
    # text.startWith(remove_tag_start)
    # text.endWith(remove_tag_end)

    # 発話とSL(SLと発話)連続判定
    # first_interval.start_time == next_inerval.end_time
    # 結合のために同じ長さのTextGridを作成
    # 名前はutterance
    # 長さは，元のTextGridと同じ
    # 結合時にstart_time(first_interval.start_time)とend_time(next_interval.end_time)
    # 中のテキストを変える

    # return用のTextGridを作成
    marged_textGrid = tgt.core.IntervalTier(start_time=utterance_tier.start_time, end_time=utterance_tier.end_time, name="utterance")

    # # TEST 次の層を取る方法
    # for i,interval in enumerate(utterance_tier):
    #     if i + 1 < len(utterance_tier):
    #         next_interval = utterance_tier[i + 1]
    #         print(f"now_interval:{interval},  next_interval:{next_interval}")
    #     else:
    #         print(f"There no next interval. now_interval:{interval}")


    for i,interval in enumerate(utterance_tier):
            # 最後のインターバル以外
            if i + 1 < len(utterance_tier):
                # intervalのテキストを取得 ""のときにNoneとしてSLが含まれているかどうかの判定でFalseを出力したい
                if interval.text != "":
                     interval_text = interval.text
                else:
                     interval_text = None
                # interval_text = interval.text if interval.text else None
                # 次のintervalを取得
                next_interval = utterance_tier[i + 1]
                if next_interval.text != "":
                     next_interval_text = next_interval.text
                else:
                     next_interval_text = None
                # next_interval_text = next_interval.text if next_interval.text else None
                print(interval_text)
                print(next_interval_text)
                # intervalまたは，next_intervalにSLタグが含まれている場合，intervalとnext_intervalを結合する
                if ((interval_text and next_interval_text.startswith(remove_tag_start)) or (interval_text.startswith(remove_tag_start) and next_interval_text)):
                    # # テキストの処理
                    # # remove_tag_startとremove_tag_endの長さを取得
                    # remove_head = len(remove_tag_start)
                    # remove_tail = -len(remove_tag_end)
                    # # SLで始まるテキストの{SL:}を削除する
                    # if next_interval_text.startswith(remove_tag_start):
                    #     first_text = interval_text
                    #     next_text = next_interval_text[remove_head:remove_tail] # ここの文字列をremove_tag_startのlenから撮ってやる
                    # else:
                    #     first_text = interval_text[remove_head:remove_tail]
                    #     next_text = next_interval_text
                    # marged_text = first_text + next_text
                    marged_text = interval_text + next_interval_text
                    print("marged:",marged_text)
                    # marged_textGridにテキスト，start_time, end_timeを指定してintervalを追加
                    new_interval = tgt.core.Interval(start_time=interval.start_time, end_time=next_interval.end_time, text=f"{marged_text}")
                    # intervalを追加
                    marged_textGrid.add_interval(new_interval)
                # print(f"now_interval:{interval},  next_interval:{next_interval}")
                else:
                    marged_textGrid.add_interval(interval)
                    # print(f"There no next interval. now_interval:{interval}")
    # # 発話とSLを結合したtextGrid層を返す
    return marged_textGrid
        
# main関数
if __name__ == '__main__':
    import tgt
    import re
    filename = "./test_SL_merge.TextGrid"
    tier_name = "laugh"
    # 結合するため，include_empty_interval=Trueで空のインターバルを取得する
    textGrid = tgt.io.read_textgrid(filename=filename,encoding='utf-8', include_empty_intervals=True)
    marged_tier = marge_SL_utterance(utterance_tier=textGrid.get_tier_by_name(name=tier_name), remove_tag_start="{SL:", remove_tag_end="}")
    print(marged_tier)


# issue