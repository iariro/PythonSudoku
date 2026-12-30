from NumberTable import NumberTable
from NumberAndPoints import NumberAndPoints
from Point import Point

# <summary>
# 縦軸に対して２カ所候補がある数字とその候補座標のリスト。
# 二箇所置ける除外PointNumberCollectionに対して使用する。
# </summary>
class Vertical2PuttablePointNumberCollection:
    # <summary>
    # 縦軸に対して、２カ所候補がある数字とその候補座標のリストを構築する。
    # </summary>
    # <param name="numberTable">対象のテーブル</param>
    def __init__(self, numberTable: NumberTable):
        self.number_points_list = []

        # 縦。
        for x in range(9):
            for n in range(1, 9 + 1):
                pointAndNumberCollection: dict[Point, int] = {}

                for y in range(9):
                    available: list[bool] = numberTable.GetAvailNumbers(x, y)

                    if (available[n - 1]):
                        # その数字は置ける。

                        pointAndNumberCollection[Point(x, y)] = n

                if (len(pointAndNumberCollection) == 2):
                    # その数字を置ける場所は２箇所のみ。

                    numberAndPoints: NumberAndPoints = NumberAndPoints(n)

                    for point, value in pointAndNumberCollection.items():
                        numberAndPoints.point_list.append(point)

                    self.number_points_list.append(numberAndPoints)
