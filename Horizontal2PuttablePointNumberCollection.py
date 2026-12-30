from NumberTable import NumberTable
from Point import Point
from NumberAndPoints import NumberAndPoints

# <summary>
# 横軸に対して２カ所候補がある数字とその候補座標のリスト。
# 二箇所置ける除外PointNumberCollectionに対して使用する。
# </summary>
class Horizontal2PuttablePointNumberCollection:
    # <summary>
    # 横の列において、２か所に配置可能な数字のコレクションを構築する。
    # </summary>
    def __init__(self, numberTable: NumberTable):
        self.number_points_list: list[NumberAndPoints] = []

        # 横。
        for y in range(9):
            for n in range(9):
                pointAndNumberCollection: dict[Point, int] = {}

                for x in range(9):
                    available: list[bool] = numberTable.GetAvailNumbers(x, y)

                    if (available[n - 1]):
                        # その数字は置ける。

                        pointAndNumberCollection[Point(x, y)] = n

                if len(pointAndNumberCollection) == 2:
                    # その数字を置ける場所は２箇所のみ。

                    numberAndPoints: NumberAndPoints = NumberAndPoints(n)

                    for point, num in pointAndNumberCollection.items():
                        numberAndPoints.Add(point)

                    self.number_points_list.append(numberAndPoints)
