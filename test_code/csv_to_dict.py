import ast
import csv

def make_dict_by_csv(csv_data):
    with open(csv_data, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader) # headerを飛ばしたい場合
        result_dict = {}
        for line in reader:
            print(f"test_line:{line}")
            # keyをline[0]で取得
            key = line[0]
            # astを使ってvalueを配列として取得
            value = ast.literal_eval(line[1])
            # リストに変換
            result_dict[key] = value
    f.close()
    return result_dict


if __name__ == '__main__':
    import ast
    import csv
    import dict_to_csv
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
    dict_to_csv.make_csv_by_dict(output, data, header)
    csv_data = "./test_code/output.csv"
    dic = make_dict_by_csv(csv_data)