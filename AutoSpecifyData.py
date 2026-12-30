from SpecifyType import SpecifyType
from Point import Point

# <summary>
# 数字確定データ。
# </summary>
class AutoSpecifyData:
    # <summary>
    # 指定の値をメンバーに割り当てる。
    # </summary>
    # <param name="type">確定タイプ</param>
    # <param name="pointAndNumbers">座標と数字のコレクション</param>
    # <param name="message">メッセージ</param>
    def __init__(self, specify_type: SpecifyType, point_and_numbers: dict[Point, int], message: str):
        self.specify_type: SpecifyType = specify_type
        self.point_and_numbers: dict[Point, int] = point_and_numbers
        self.message: str = message

    def __str__(self):
        return f'{self.specify_type} {[f"{k}, {v}" for k, v in self.point_and_numbers.items()]} {self.message}'
