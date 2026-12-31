from enum import Enum, auto

# <summary>
# 問題レベル列挙型。
# </summary>
class MondaiLevel(Enum):
    無効 = auto(),
    低 = auto(),
    中 = auto(),
    高 = auto()
