# """迷你CSV摘要程序: 读CSV, 统计行数和一列数据, 输出JSON与屏幕结果。"""
# import csv
# import json
# import sys

# CSV_PATH = "sales.csv"
# JSON_PATH = "summary.json"
# TARGET_COLUMN = "salary"

# def summarize(path, column):
#     """返回(总行数, 数据行数, 列之和, 列计数, 跳过行错误列表)。"""
#     with open(path, newline="", encoding="utf-8") as f:
#         reader = csv.DictReader(f)
#         if reader.fieldnames is None or column not in reader.fieldnames:
#             raise ValueError(
#                 f"表头缺失目标列 '{column}', 实际表头为{reader.fieldnames}"
#             )

#         total_lines = 0
#         data_rows = 0
#         col_sum = 0.0
#         col_count = 0
#         errors = []

#         for lineno, row in enumerate(reader, start=2):
#             data_rows += 1
#             raw = row.get(column)
#             try:
#                 value = float(raw)
#             except (TypeError, ValueError):
#                 errors.append(f"第{lineno}行: '{column}'不是数字 -> {raw!r}")
#                 continue

#             col_sum += value
#             col_count += 1

#         total_lines = data_rows + 1
#     return total_lines, data_rows, col_sum, col_count, errors

# def main(CSV_PATH="sales.csv", JSON_PATH="summary.json", column="salary"):
#     try:
#         total_lines, data_rows, col_sum, col_count, errors = summarize(
#             CSV_PATH, TARGET_COLUMN
#         )
    
#     except FileNotFoundError:
#         print(f"[错误] 找不到文件: {CSV_PATH}(请放在脚本同目录下运行)")
#         return 1
#     except ValueError as e:
#         print(f"[错误] 数据格式有问题: {e}")
#         return 1

#     if errors:
#         print(f"[提示] 有{len(errors)}行格式不对, 已跳过: ")
#         for msg in errors:
#             print("  -", msg)

#     summary = {
#         "source": CSV_PATH,
#         "column": TARGET_COLUMN,
#         "total_lines": total_lines,
#         "data_rows": data_rows,
#         "column_sum":round(col_sum, 2),
#         "column_count": col_count,
#         "skipped_rows": len(errors),
#     }
    
#     with open(JSON_PATH, "a", encoding="utf-8") as f:
#         json.dump(summary, f, ensure_ascii=False, indent=2)

#     print(f"\n[结果] 已写入 {JSON_PATH}，内容如下：")
#     print(json.dumps(summary, ensure_ascii=False, indent=2))
#     return 0


# if __name__ == "__main__":
#     sys.exit(main(CSV_PATH="D:/work/sample-simple.csv", JSON_PATH="D:/work/111.json"))


import csv
import json
import sys

CSV_PATH = "salary.csv"
JSON_PATH = "summary.json"
T_C = "salary"

def summairze(path, column):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or column  not in reader.fieldnames:
            raise ValueError(
                f"表头缺失 '{column}' 行, 实际表头为{reader.fieldnames}"
            )

        total_lines = 0
        data_rows = 0
        col_sum = 0.0
        col_count = 0
        errors = []

        for lineno, row in enumerate(reader, start=2):
            data_rows += 1
            raw = row.get(column)

            try:
                value = float(raw)
            except (TypeError, ValueError):
                errors.append(
                    f"第{lineno}行: '{column}' 不是数字 ->{raw!r}"
                )
                continue

            col_sum += value
            col_count += 1

        total_lines = data_rows + 1

        return total_lines, data_rows, col_sum, col_count, errors

def main(csv_path = None, json_path = None, column = None):
        csv_path = csv_path if csv_path is not None else CSV_PATH
        json_path = json_path if json_path is not None else JSON_PATH
        column = column if column is not None else T_C
        try:
            (total_lines, data_rows, col_sum, col_count, errors) = summairze(csv_path, column)

        except FileNotFoundError:
            print(f"[错误] 文件: {csv_path}未找到, 请确认路径是否正确")
            return 1 

        except ValueError as e:
            print(f"[错误] 数据格式错误: {e}")
            return 1

        if errors:
            print(f"[提示] 有{len(errors)}行数据错误, 已跳过: ")
            for msg in errors:
                print("  -", msg)

        summary = {
            "source": csv_path,
            "column": column,
            "total_lines": total_lines,
            "data_rows": data_rows,
            "column_sum":round(col_sum, 2),
            "column_count": col_count,
            "skipped_rows": len(errors),
        }

        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(summary, f, ensure_ascii=False, indent=2)

        print(f"\n[结果] 已写入 {json_path}，内容如下：")
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0


if __name__ == "__main__":
    sys.exit(main(csv_path="D:/work/sample-simple.csv", json_path="D:/work/111.json"))