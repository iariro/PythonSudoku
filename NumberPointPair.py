from NumberAndPoints import NumberAndPoints
from Point import Point

# <summary>
# 数字２つと座標２つの対。
# </summary>
class NumberPointPair:

    # <summary>
    # 指定の値をメンバーに割り当てる。
    # </summary>
    # <param name="numberAndPoints1">数字と座標のコレクション１</param>
    # <param name="numberAndPoints2">数字と座標のコレクション２</param>
    def __init__(self, numberAndPoints1: NumberAndPoints, numberAndPoints2: NumberAndPoints):
        self.number1: int = numberAndPoints1.getNumber()
        self.number2: int = numberAndPoints2.getNumber()

        self.point1: Point = numberAndPoints1.point_list[0]
        self.point2: Point = numberAndPoints1.point_list[1]

    # <summary>
    # 指定の数字は異なり、座標はいずれか一致するものがあるかをチェック。
    # </summary>
    # <param name="number">数字</param>
    # <param name="point">座標</param>
    # <returns>true=合致するものがある／false=ない</returns>
    def IsDiffNumAndPointIsSame(self, number: int, point: Point) -> bool:
        ret: bool = False

        if (number != self.number1 and number != self.number2):
            # 違う数字。

            if (point.Equals(self.point1) or point.Equals(self.point2)):
                # どちらかの座標に一致する。

                ret = True

        return ret
