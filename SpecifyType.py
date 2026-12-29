from enum import Enum, auto

# <summary>
# 確定タイプ。
# </summary>
class SpecifyType(Enum):
    単純確定 = auto()
    二箇所置ける除外 = auto()
    縦横消去法確定 = auto()
    区画消去法確定 = auto()
    区画２ペア除外確定 = auto()
    区画縦横除外確定 = auto()
