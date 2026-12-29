from Point import Point

# <summary>
# 座標と数値のコレクションとメッセージ情報。
# </summary>
class PointNumberCollectionAndMessage:
    def __init__(self, pointNumberCollection: dict[Point, int] = {}, message: str = ''):
        self.pointNumberCollection: dict[Point, int] = pointNumberCollection
        self.message = message

    def count(self):
        return len(self.pointNumberCollection)
