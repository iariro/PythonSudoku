from NumberTable import NumberTable
from Point import Point
from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage

# <summary>
# |　　　|８３　|　　　|
# |　　　|　４　|　　　|
# |　　　|　２　|　　　|
# |　　　|△□　|　　　|
# |７２４|▲９　|５６　|
# |　　　|△□　|　　　|
# |　　　|　５　|　　　|
# |　　　|　７　|　　　|
# |　　　|　　１|　　　|
#
# ２つの□がある縦の列には必ずどちらかに１が入る。
# ということは同じ区画の△▲には１が入らないことになる。
# 候補が１と３のみの▲から１を除くと３のみになる。
# </summary>
class BlockVHExcludePointNumberCollection(PointNumberCollectionAndMessage):
    # <summary>
    # 候補１個のみとなり区画縦横除外確定される座標と値のリストを構築する。
    # </summary>
    # <param name="numberTable">対象のテーブル</param>
    def __init__(self, table: NumberTable):
        super().__init__()

        self.pointNumberCollection = {}

        avail: list[list[list[bool]]] = [[None for i in range(NumberTable.tableSize.Width)] for j in range(NumberTable.tableSize.Height)]

        for x in range(NumberTable.tableSize.Width):
            for y in range(NumberTable.tableSize.Height):
                avail[x][y] = table.GetAvailNumbers(x, y)

        for x1 in range(3):
            for y1 in range(3):
                # ブロックのループ。

                # 縦のループ。
                for x2 in range(3):
                    blockAvail: list[list[list[bool]]] = [[None for i in range(3)] for j in range(3)]

                    for x3 in range(3):
                        for y3 in range(3):
                            blockAvail[x3][y3] = table.GetAvailNumbers (x1 * 3 + x3, y1 * 3 + y3)

                    inBlock: list[bool] = [False for i in range(9)]
                    outBlock: list[bool] = [False for i in range(9)]

                    # 候補がブロックの中だけの数字を探す。
                    for y2 in range(NumberTable.tableSize.Height):
                        for n in range(9):
                            if (avail[x1 * 3 + x2][y2][n]):
                                # 置ける。

                                if (y2 // 3 == y1):
                                    # ブロックの中。

                                    inBlock[n] = avail[x1 * 3 + x2][y2][n]
                                else:
                                    # ブロックの外。

                                    outBlock[n] = avail[x1 * 3 + x2][y2][n]

                    for n in range(9):
                        if (inBlock[n] and outBlock[n] == False):
                            # ブロックの中のみ。

                            for x3 in range(3):
                                for y3 in range(3):
                                    if (x3 != x2):
                                        # 別の列。

                                        # 除外。
                                        blockAvail[x3][y3][n] = False

                                        count: int = 0
                                        num: int = 0

                                        for n2 in range(9):
                                            if (blockAvail[x3][y3][n2]):
                                                # 置ける。

                                                count += 1
                                                num = n2 + 1

                                        if (count == 1):
                                            # 数字１個に限られる。

                                            self.message += f"{x1 * 3},{y1 * 3}に{n + 1}が{x1 * 3 + x2}の列に限定され{x1 * 3 + x3},{y1 * 3 + y3}は{num}に確定"

                                            self.pointNumberCollection[Point(x1 * 3 + x3, y1 * 3 + y3)] = num

                # 横のループ。
                for y2 in range(3):
                    blockAvail: list[list[list[bool]]] = [[None for i in range(3)] for j in range(3)]

                    for x3 in range(3):
                        for y3 in range(3):
                            blockAvail[x3][y3] = table.GetAvailNumbers(x1 * 3 + x3, y1 * 3 + y3)

                    inBlock: list[bool] = [False for i in range(9)]
                    outBlock: list[bool] = [False for i in range(9)]

                    # 候補がブロックの中だけの数字を探す。
                    for x2 in range(NumberTable.tableSize.Height):
                        for n in range(9):
                            if (avail[x2][y1 * 3 + y2][n]):
                                # 置ける。

                                if (x2 // 3 == x1):
                                    # ブロックの中。

                                    inBlock[n] = avail[x2][y1 * 3 + y2][n]
                                else:
                                    # ブロックの外。

                                    outBlock[n] = avail[x2][y1 * 3 + y2][n]

                    for n in range(9):
                        if (inBlock[n] and outBlock[n] == False):
                            # ブロックの中のみ。

                            for x3 in range(3):
                                for y3 in range(3):
                                    if (y3 != y2):
                                        # 別の行。

                                        # 除外。
                                        blockAvail[x3][y3][n] = False

                                        count: int = 0
                                        num: int = 0

                                        for n2 in range(9):
                                            if (blockAvail[x3][y3][n2]):
                                                # 置ける。

                                                count += 1
                                                num = n2 + 1

                                        if (count == 1):
                                            # 数字１個に限られる。

                                            self.message += f"{x1 * 3},{y1 * 3}に{n + 1}が{y1 * 3 + y2}の行に限定され{x1 * 3 + x3},{y1 * 3 + y3}は{num}に確定"

                                            self.pointNumberCollection[Point(x1 * 3 + x3, y1 * 3 + y3)] = num
