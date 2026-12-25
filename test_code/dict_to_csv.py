import csv
from pathlib import Path

def make_csv_by_dict(output, data, head_name):
    if not Path(output).is_file():
        # 作成
        with open(output, mode="w", encoding="utf-8", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(head_name)
        f.close()
    # 追加
    with open(output, mode="a", newline="") as f:
        writer = csv.writer(f)
        # for sentence,sl in zip(plane,sl_pos):
        #     writer.writerow([sentence, sl])
        for key,value in data.items():
            writer.writerow([key, value])
    f.close()
    return 1

if __name__ == '__main__':
    import csv
    from pathlib import Path

    data = {
        "単語1": ["属性", 1],
        "単語2": ["属性", 2],
        "単語3": ["属性", 3],
    }
    # ----- csvファイル作成 -----
    # sentence_with_sl file name
    output = "./test_code/output.csv"
    # fileとheader作成
    header = ["word", "result"]
    make_csv_by_dict(output, data, header)