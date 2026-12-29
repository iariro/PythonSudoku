from NumberAndPoints import NumberAndPoints
from NumberTable import NumberTable
from Point import Point

# <summary>
# ３×３の区画に対して２カ所候補がある数字とその候補座標のリスト。
# 二箇所置ける除外PointNumberCollectionに対して使用する。
# </summary>
class Block2PuttablePointNumberCollection:
    # <summary>
    # 区画に対して、２カ所候補がある数字とその候補座標のリストを構築する。
    # </summary>
    # <param name="numberTable">対象のテーブル</param>
    def __init__(self, numberTable: NumberTable):
        self.numberAndPointsList: list[NumberAndPoints] = []

        for x1 in range(3):
            for y1 in range(3):
                for n in range(1, 9 + 1):
                    pointAndNumberCollection: dict[Point, int] = {}

                    for x2 in range(3):
                        for y2 in range(3):
                            avaliable: list[bool] = numberTable.GetAvailNumbers(x1 * 3 + x2, y1 * 3 + y2)

                            if (avaliable[n - 1]):
                                # その数字は置ける。

                                pointAndNumberCollection[Point(x1 * 3 + x2, y1 * 3 + y2)] = n

                    if (len(pointAndNumberCollection) == 2):
                        # その数字を置ける場所は２箇所。

                        numberAndPoints: NumberAndPoints = NumberAndPoints(n)

                        for point, value in pointAndNumberCollection.items():
                            numberAndPoints.point_list.append(point)

                        self.numberAndPointsList.append(numberAndPoints)
