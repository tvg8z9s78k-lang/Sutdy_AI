"""CSV迷你CSV摘要程序(OOP分层模式): 读CSV, 统计行数和一列数据, 输出JSON与屏幕结果。"""

import csv
import json
import sys

class CsvSummaryError(Exception):
    """本程序自定义基类异常, 便于调用方精准捕获。"""

class FileNotFoundSummaryError(CsvSummaryError):
    """文件不存在。"""

class HeaderError(CsvSummaryError):
    """表头缺失目标列 / 空文件。"""

class CsvSummary:
    """CSV 摘要计算器: 持有配置与结果, 负责读取和统计。"""

    def __init__(self, path: str, column: str):
        self.path = path
        self.column = column
        # 结果字段, 构造时给默认值, 避免"没算就访问"报错
        self.total_lines = 0
        self.data_rows = 0
        self.col_sum = 0.0
        self.col_count = 0
        self.errors:list[str] = []

    def run(self)  ->"CsvSummary":
        """执行读取与统计, 返回自身以便链式调用。"""
        self._read_and_aggregate()
        return self

    def to_dict(self) -> dict:
        """把结果组装成可 JSON 序列化的字典"""
        return{
            "source": self.path,
            "column": self.column,
            "total_lines": self.total_lines,
            "data_rows": self.data_rows,
            "column_sum": round(self.col_sum, 2),
            "column_count": self.col_count,
            "skipped_rows": len(self.errors),
        }

    def _read_and_aggregate(self) -> None:
        try:
            with open(self.path, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                self._check_header(reader.fieldnames)

                for lineno, row in enumerate(reader, start=2):
                    self.data_rows += 1
                    raw = row.get(self.column)

                    try:
                        value = float(raw)
                    except(TypeError, ValueError):
                        self.errors.append(f"第{lineno}行: '{self.column}'不是数字 ->{raw!r}")
                        continue
                    self.col_sum += value
                    self.col_count += 1

            self.total_lines = self.data_rows + 1

        except FileNotFoundError as e:
            raise FileNotFoundSummaryError(f"找不到文件: {self.path}") from e
        except OSError as e:
            raise CsvSummaryError(f"无法读取文件: {e}") from e

    def _check_header(self, fieldnames) -> None:
        if fieldnames is None or self.column not in fieldnames:
            raise HeaderError(
                f"表头缺少目标列 '{self.column}', 实际表头为{fieldnames}"
            )

#---------展示层（与计算解耦）---------
def print_errors(errors: list[str]):
    if not errors:
        return
    else:
        print(f"[提示] 有{len(errors)}行格式不对, 已跳过: ")
        for msg in errors:
            print("  -", msg)

def write_json(path: str, data: dict) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def main(csv_path=None, json_path=None, column=None) -> int:

    try:
        summary = CsvSummary(csv_path, column).run()
    except FileNotFoundSummaryError as e:
        print(f"[错误] {e} (请放在脚本同目录下运行)")
        return 1
    
    except HeaderError as e:
        print(f"[错误] 数据格式有问题: {e}")
        return 1

    except CsvSummaryError as e:
        print(f"[错误] {e}")
        return 1

    print_errors(summary.errors)

    data = summary.to_dict()

    try:
        write_json(json_path, data)
    except OSError as e:
        print(f"[错误] 写入 JSON 失败 {e}")
        return 1

    print(f"\n [结果] 已写入 {json_path}, 内容如下: ")
    print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(csv_path="D:/work/sample-simple.csv", json_path="D:/work/222.json", column="salary"))


