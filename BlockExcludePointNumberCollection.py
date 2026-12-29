from NumberTable import NumberTable
from Point import Point
from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage

# <summary>
# 区画消去法確定による座標・数字コレクション。
# </summary>
class BlockExcludePointNumberCollection(PointNumberCollectionAndMessage):
    # <summary>
    # ３×３の区画において、１か所しか置くところがない数字を見つけ、座標・
    # 数字コレクションを構築する。
    # </summary>
    def __init__(self, numberTable: NumberTable):
        super().__init__()

        message = ''

        find: bool = False

        for x1 in range(0, 3):
            for y1 in range(0, 3):
                for n in range(1, 9 + 1):
                    pointAndNumberCollection: dict[Point, int] = {}

                    for x2 in range(0, 3):
                        for y2 in range(0, 3):
                            available: list[bool] = numberTable.GetAvailNumbers(x1 * 3 + x2, y1 * 3 + y2)

                            if (available[n - 1]):
                                # 有効。

                                pointAndNumberCollection[Point(x1 * 3 + x2, y1 * 3 + y2)] = n

                    if len(pointAndNumberCollection) == 1:
                        # その数字を置ける場所は１箇所のみ。

                        for point, value in pointAndNumberCollection.items():
                            self.pointNumberCollection[point] = value

                            message += "{point.x},{point.y}に{n}が入るのはこの区画ではここだけ"

                        find = True

                    if find:
                        break
                if find:
                    break
            if find:
                break
