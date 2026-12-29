from NumberTable import NumberTable
from Point import Point
from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage

# <summary>
# 単純確定される座標と値のリスト。
# </summary>
class NormalDecidePointNumberCollection(PointNumberCollectionAndMessage):
    # <summary>
    # 候補１個のみとなり単純確定される座標と値のリストを構築する。
    # </summary>
    # <param name="numberTable">対象のテーブル</param>
    def __init__(self, numberTable: NumberTable):
        super().__init__()

        self.message = ''

        for x in range(NumberTable.tableSize.Width):
            for y in range(NumberTable.tableSize.Height):
                if (numberTable.get(x, y) == 0):
                    # スペースである。

                    available: list[bool] = numberTable.GetAvailNumbers(x, y)

                    count: int = 0

                    for i in range(len(available)):
                        if (available[i]):
                            # 置ける数である。

                            count += 1

                    if (count == 1):
                        # 候補は１個のみ。

                        for i in range(len(available)):
                            if (available[i]):
                                # 置ける数である。

                                self.pointNumberCollection[Point(x, y)] = i + 1

                                self.message = "ここにはこれしか入らない"
