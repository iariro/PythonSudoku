from Point import Point
from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage
from NumberTable import NumberTable

# <summary>
# 縦軸・横軸ごとで残り１か所のみとなる場所とその値からなるリスト。
# </summary>
class VHExcludePointNumberCollection(PointNumberCollectionAndMessage):
    # <summary>
    # 縦軸・横軸ごとで残り１カ所のみとなる場所とその値からなるリストを構築
    # する。
    # </summary>
    # <param name="numberTable">対象のテーブル</param>
    def __init__(self, numberTable: NumberTable):
        super().__init__()

        self.pointNumberCollection = {}

        find: bool = False

        self.message = ''

        # 縦。
        for x in range(9):
            for n in range(1, 9 + 1):
                pointAndNumberCollection: dict[Point, int] = {}

                for y in range(9):
                    available: list[bool] = numberTable.GetAvailNumbers(x, y)

                    if (available[n - 1]):
                        # その数字は置ける。

                        pointAndNumberCollection[Point(x, y)] = n

                if (len(pointAndNumberCollection) == 1):
                    # その数字を置ける場所は１箇所のみ。

                    for point, value in pointAndNumberCollection.items():
                        self.pointNumberCollection[point] = value

                        self.message += f"X={x}の縦のラインに{value}が入るのはここだけ"

                    find = True

        # 横。
        for y in range(9):
            for n in range(1, 9 + 1):
                pointAndNumberCollection: dict[Point, int] = {}

                for x in range(9):
                    available: list[bool] = numberTable.GetAvailNumbers(x, y)

                    if (available[n - 1]):
                        # その数字は置ける。

                        pointAndNumberCollection[Point(x, y)] = n

                if (len(pointAndNumberCollection) == 1):
                    # その数字を置ける場所は１箇所のみ。

                    for point, value in pointAndNumberCollection.items():
                        self.pointNumberCollection[point] = value

                        self.message += f"Y={y}の横のラインに{value}が入るのはここだけ"

                    find = True
