from enum import Enum, auto

# <summary>
# 数字テーブルのステータス。
# </summary>
class SudokuStatus(Enum):
    Continue = auto()
    Complete = auto()
    Duplicate = auto()
    NotPuttable = auto()
