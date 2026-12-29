from NumberTable import NumberTable
from SouatariResult import SouatariResult

# <summary>
# 総当たりで問題を解く。
# </summary>
class BruteForceRecursive:

    def __init__(self):
        self.limitCount: int = 100

        self.count: int

    # <summary>
    # 総当たりで問題を解く。
    # </summary>
    # <param name="table">対象テーブル</param>
    # <returns>解いた結果</returns>
    def ResolveAll(self, table: NumberTable) -> SouatariResult:
        self.count = 0

        return SouatariResult(SetRecursiveAll(table, 0), self.count)

    # <summary>
    # 総当たりで問題を解く。
    # </summary>
    # <param name="table">対象テーブル</param>
    # <returns>解いた結果</returns>
    def Resolve(self, table: NumberTable) -> SouatariResult:
        self.count = 0

        availCount = [[0, 0] for i in range(NumberTable.tableSize.Width * NumberTable.tableSize.Height)]

        for i in range(NumberTable.tableSize.Width * NumberTable.tableSize.Height):
            availCount[i][0] = i

            available: list[bool] = table.GetAvailNumbers(i % NumberTable.tableSize.Width, i // NumberTable.tableSize.Height)

            for j in range(len(available)):
                if (available[j]):
                    # その数字は置ける。

                    availCount[i][1] += 1

        availCount = sort(availCount, key=lambda count: count[1])

        for i in range(NumberTable.tableSize.Width * NumberTable.tableSize.Height):
            print(f"{availCount[i][0]}:{availCount[i][1]}")

        results: list[NumberTable] = []
        results.append(SetRecursive(table, availCount, 0))
        return SouatariResult(results, self.count)

    # <summary>
    # 再帰呼び出しにて総当たりで問題を解く。
    # </summary>
    # <param name="table">対象テーブル</param>
    # <param name="position">座標</param>
    # <returns>全部埋まった数字テーブルの配列</returns>
    def SetRecursiveAll(self, table: NumberTable, position: int) -> list[NumberTable]:
        self.count += 1

        if (position < NumberTable.tableSize.Width * NumberTable.tableSize.Height):
            # 途中。

            ret: list[NumberTable] = []

            x: int = position % NumberTable.tableSize.Width
            y: int = position // NumberTable.tableSize.Width

            if (table[x][y] == 0):
                # 空欄である。

                availables: list[bool] = table.GetAvailNumbers(x, y)

                for i in range(len(availables)):
                    n: int = i + 1

                    if (availables[i]):
                        # 有効である。

                        num: int = table[x][y]

                        table[x][y] = n

                        ret2: list[NumberTable] = SetRecursiveAll(table, position + 1)

                        if (ret2 is not None):
                            # 有効な回答が得られた。

                            for table2 in ret2:
                                ret.append(table2)

                            if (len(ret) > limitCount):
                                # リミットを越えた。

                                break

                        table[x][y] = num
            else:
                # すでに埋まっている。

                ret2: list[NumberTable] = SetRecursiveAll(table, position + 1)

                if (ret2 is not None):
                    # 有効な回答が得られた。

                    for table2 in ret2:
                        ret.append(table2)

            return ret
        else:
            # 全部埋まった。

            ret2: list[NumberTable] = []

            ret2.append(NumberTable(table))

            return ret2

    # <summary>
    # 再帰呼び出しにて総当たりで問題を解く。
    # </summary>
    # <param name="table">対象テーブル</param>
    # <param name="availCount">置ける個数が少ない順のマスのインデックス</param>
    # <param name="position">座標</param>
    # <returns>全部埋まった数字テーブルの配列</returns>
    def SetRecursive (self, table: NumberTable, availCount: list[list[int]], position: int) -> NumberTable:
        self.count += 1

        if (position < NumberTable.tableSize.Width * NumberTable.tableSize.Height):
            # 途中。

            x: int = availCount[position][0] % NumberTable.tableSize.Width
            y: int = availCount[position][0] // NumberTable.tableSize.Width

            if (table[x][y] == 0):
                # 空欄である。

                availables: list[bool] = table.GetAvailNumbers(x, y)

                for i in range(len(availables)):
                    n: int = i + 1

                    if (availables[i]):
                        # 有効である。

                        num: int = table[x][y]

                        table[x][y] = n

                        ret2: NumberTable = SetRecursive(table, availCount, position + 1)

                        if (ret2 is not None):
                            # 有効な回答が得られた。

                            return ret2

                        table[x][y] = num
            else:
                # すでに埋まっている。

                ret2: NumberTable = SetRecursive(table, availCount, position + 1)

                if (ret2 is not None):
                    # 有効な回答が得られた。

                    return ret2

            return None
        else:
            # 全部埋まった。

            return NumberTable(table)
