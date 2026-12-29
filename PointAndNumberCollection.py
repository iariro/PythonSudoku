from PointAndNumber import PointAndNumber

# <summary>
# 座標と数字のコレクション。
# </summary>
class PointAndNumberCollection:
    def __init__(self, pointAndNumber: list[PointAndNumber] = []):
        self.pointAndNumber: list[PointAndNumber] = pointAndNumber

    def Add(self, pointAndNumber: PointAndNumber):
        self.pointAndNumber.append(pointAndNumber)

    def get(self, index: int):
        return self.pointAndNumber[index]

    def index(self, pointAndNumber: PointAndNumber):
        for i, p in enumerate(self.pointAndNumber):
            if p.Equals(pointAndNumber):
                return i

    # <summary>
    # 指定の座標分のエントリを削除。
    # </summary>
    # <param name="x">対象X座標</param>
    # <param name="y">対象Y座標</param>
    def RemoveAt(self, x: int, y: int):
        for i in range(len(self.pointAndNumber)):
            if self.pointAndNumber[i].x == x and self.pointAndNumber[i].y == y:
                # 座標は一致する。

                del self.pointAndNumber[i]
                break
