"""
Preprocessing functions for Japanese text.
これはTextGridをMeCabで形態素解析するための前処理関数群です．

function: remove_tags(textGrid)
argument: textGrid: str: すべてのタグを含むtextGrid
process : 正規表現を用いて，sentenceからSL以外のタグを削除する．
return  : textgrid_with_sl: str: textGridからSL以外のタグを削除した発話

function: marge_SL_utterance(textGrid)
argument: textGrid: tgt.TextGrid: tgtライブラリで読み込んだTextGridオブジェクト
process : 発話とSLのインターバルが隣接している箇所を結合する．
return  : tgt.TextGrid: tgtライブラリで読み込んだTextGridオブジェクト

function: TextGird_to_sentence_list(textGrid)
argument: textGrid: tgt.TextGrid: tgtライブラリで読み込んだTextGridオブジェクト
process : 発話が書かれているutterance層のインターバルを1つずつ取り出し，そのテキストをsentence_listに格納する．
return  : sentence_list


# 一旦1文で関数を作っておく sl_numは文の何文字目にSLがあるかを示す．
function: get_overall_sentence_and_sl_num(sentence)
argument: sentence: str: SLタグを含む文字列
process : sentenceを1文字ごと走査し，タグを含まない文字列を作るとともに，SLタグの位置を記録する．
return  : overall_sentence: str: タグを含まない文字列
          sl_num[]: int: 文の何文字目にSLがあるかを示す
"""

# 発話とSLのインターバルが隣接している箇所を結合する
# 引数をutterance_textGridと削除タグにする?
def marge_SL_utterance(utterance_tier, marge_tag_start, marge_tag_end):
    
    # 再帰的に結合を繰り返す
    target_tier = utterance_tier
    is_marged_flag = True
    j = 0

    each_loop_textgrid = tgt.core.TextGrid()

    while is_marged_flag:
        # print(j)
        if j != 0:
            target_tier = marged_tier
        marged_tier = tgt.core.IntervalTier(start_time=utterance_tier.start_time, end_time=utterance_tier.end_time, name="utterance")
        
        is_marged_flag = False
        i = 0
        # print(f"length of target: {len(target_tier)}")
        while i < len(target_tier):
            # print(f"i: {i}")
            # 最後のインターバル以外
            if i + 1 < len(target_tier):
                # interval
                interval  = target_tier[i]
                interval_text = interval.text
                # next interal
                next_interval = target_tier[i + 1]
                next_interval_text = next_interval.text

                # intervalまたは，next_intervalにSLタグが含まれている場合，intervalとnext_intervalを結合する
                if ((interval_text != "" and next_interval_text.startswith(marge_tag_start)) or (interval_text.startswith(marge_tag_start) and next_interval_text != "")):
                    marged_text = interval_text + next_interval_text
                    # marged_tierにテキスト，start_time, end_timeを指定してintervalを追加
                    new_interval = tgt.core.Interval(start_time=interval.start_time, end_time=next_interval.end_time, text=f"{marged_text}")
                    # intervalを追加
                    marged_tier.add_interval(new_interval)
                    i += 1
                    is_marged_flag = True
                else:
                    marged_tier.add_interval(interval)
            else:
                # There is the end of interval
                marged_tier.add_interval(target_tier[i])
            i += 1
        each_loop_textgrid.add_tier(marged_tier)

        j += 1
    # # 発話とSLを結合したtextGrid層を返す
    return marged_tier,each_loop_textgrid

def remove_tags(textgrid, target_tier_name, simple_tags, complex_tags):
    original_tier = textgrid.get_tier_by_name(name=target_tier_name)
    # make a new tier 
    removed_tags_tier = tgt.core.IntervalTier(start_time=original_tier.start_time, end_time=original_tier.end_time, name=target_tier_name)
    for interval in original_tier:
        text = interval.text
        # 再帰的にやらなきゃいけない?(ex.(? (name ))があった場合の処理)
        # remove simple tags by .replace("") function
        for tag in simple_tags:
        # print(f"original:{text}")
            text = text.replace(tag,"") 
        # remove complex_tags what text is in the tag
        for tag in complex_tags:
            text = text.replace(tag[0],"")
            text = text.replace(tag[1],"")

        # specify the interval's text
        new_interval = tgt.core.Interval(start_time=interval.start_time, end_time=interval.end_time, text=text)
        # print(new_interval)
        removed_tags_tier.add_interval(new_interval)

    # return
    return removed_tags_tier

def TextGrid_to_sentence_list(textGrid, taget_tier):
    # return list
    sentence_list = []
    intervals = textGrid.get_tier_by_name(name=taget_tier)
    for interval in intervals:
        text = interval.text
        if text != "":
            # print(text)
            sentence_list.append(text)
    return sentence_list


def get_overall_sentence_and_sl_num(sentence_list):
    # make sentence file and sl numbers of word
    # plan_sentences = []
    plan_sentences = [[] for _ in range(len(sentence_list))]
    sl_appear_num = [[] for _ in range(len(sentence_list))]

    # SLの情報をどう保持するか．
    # 1.一文字ずつ保持．1,2,3,6,7,8,10みたいな
    # 問題点: 連続しているのを保持するのがだるい．1-3, 6-8みたいなので保持した方がいい?
    # 一旦何文字目にSLが含まれているかを1文字ずつ保持
    for j,sentence in enumerate(sentence_list):
        print(f"j:{j}")
        print(f"sentence:{sentence}")
        # i = 0
        plan_i = 0
        buf = ""
        # 1 sentence
        for i in range(len(sentence)):
            c = sentence[i]
            # print(f"c:{c}")
            if c in ["{","S","L",":"]:
                buf += c
                # print(f"buf:{buf}")
                # in SL tag
                if buf == "{SL:":
                    i += 1
                    c = sentence[i]
                    while c != "}":
                        "".join([plan_sentences[j], c])
                        # print(f"sentence:{sentence}")
                        # print(f"SLの単語:{c}")
                        sl_appear_num[j].append(plan_i)
                        plan_i += 1
                        i += 1
                        # after process
                        c = sentence[i]
                        print(f"c:{c}, i:{i}, plan_i:{plan_i}")
                    buf = ""
                    # "}"の分
                    i += 1
            else:
                print(f"plan_setence[j]:{plan_sentences[j]}")
                "".join([plan_sentences[j], c])
                print(f"plan_sentences:{plan_sentences[j]}")
                # print(f"plan_iが増える時:{c}")
                plan_i += 1
            # end of sl tag           
            i += 1
            print(f"plan_i:{plan_i}")
    return plan_sentences, sl_appear_num

# main関数
if __name__ == '__main__':
    import tgt
    import re

    # --------------- remove tags --------------- #
    """
    # marge_SL function
    filename = "./test_SL_merge.TextGrid"
    tier_name = "utterance"

    # # 結合するため，include_empty_interval=Trueで空のインターバルを取得する
    original_textgrid = tgt.io.read_textgrid(filename=filename,encoding='utf-8', include_empty_intervals=True)

    # remove tags function
    remove_simple_tags = ["<P>","{laugh}","{cough}","{breath}"]
    remove_complex_tags = (["(? ", ")"], ["(name ", ")"], ["(cough ", ")"], ["(N ", ")"])
    remove_tag_tier = remove_tags(textgrid=original_textgrid, target_tier_name=tier_name, simple_tags=remove_simple_tags, complex_tags=remove_complex_tags)
    remove_textGrid = tgt.core.TextGrid()
    remove_textGrid.add_tier(remove_tag_tier)
    tgt.io.write_to_file(remove_textGrid, f"./remove_tags_test.TextGrid")
    

    # --------------- marge SL interval --------------- #
    
    # marge SL tier
    filename = "./remove_tags_test.TextGrid"
    tier_name = "utterance"
    remove_textGrid = tgt.io.read_textgrid(filename=filename, encoding='utf-8', include_empty_intervals=True)
    marged_tier, each_loop_Grid = marge_SL_utterance(utterance_tier=remove_textGrid.get_tier_by_name(name=tier_name), marge_tag_start="{SL:", marge_tag_end="}")
    marge_sl_textGrid = tgt.core.TextGrid()
    marge_sl_textGrid.add_tier(marged_tier)
    tgt.io.write_to_file(marge_sl_textGrid, f"./marge_SL_utterance_result.TextGrid")
    # tgt.io.write_to_file(each_loop_Grid, f"./margeå_SL_utterance_test.TextGrid")


    # ---------------  TextGrid to sentence --------------- #

    filename = "./marge_SL_utterance_result.TextGrid"
    tier_name = "utterance"
    sl_marged_textGrid = tgt.io.read_textgrid(filename=filename, encoding='utf-8', include_empty_intervals=True)
    setence_list = TextGrid_to_sentence_list(textGrid=sl_marged_textGrid, taget_tier=tier_name)

    with open("test_sentences.txt","w", encoding="utf-8") as f:
        for line in setence_list:
            f.write(line + "\n")

    # --------------- make full sentence and sl exitst number in sentence --------------- # 
    """
    test_sentence = ["こんにちは,{SL:slのタグのみ}あるよ","ふたつめの文だよ{SL:途中に一つ}，その後に{SL:二つ目}あるよ"]
    plane, sl_pos = get_overall_sentence_and_sl_num(test_sentence)
    # print(f"plane:{plane}")
    # print(f"sl_pos:{sl_pos}")
    