
# <summary>
# 総当たりで解くロジック。再帰呼び出しを使用しない版。
# </summary>
class BruteForceNoRecursive:

    # <summary>
    # 総当たりで解くロジック。再帰呼び出しを使用しない版。
    # </summary>
    # <param name="table">数値テーブル</param>
    # <returns>解答数値テーブル</returns>
    def Resolve(self, table: list[list[int]]) -> list[list[int]]:
        self.table2: list[list[int]] = [[0 for j in range(9)] for i in range(9)]
        self.avail: list[list[int]] = [[0 for j in range(9)] for i in range(9 * 9)]
        self.index: list[int] = [0 for i in range(9 * 9)]

        for i in range(9):
            for j in range(9):
                self.table2[i][j] = table[i][j]

        xy: int = 0

        while True:
            x: int = xy % 9
            y: int = xy // 9

            if (self.index[xy] < 9):
                # まだ試すべき分岐がある。

                if (table[x][y] <= 0):
                    # 固定枠ではない。

                    if (self.table2[x][y] <= 0):
                        # 空欄。

                        for j in range(9):
                            self.avail[xy][j] = 1

                        for j in range(9):
                            if (self.table2[j][y] > 0):
                                # 数字あり。

                                self.avail[xy][self.table2[j][y] - 1] = 0

                            if (self.table2[x][j] > 0):
                                # 数字あり。

                                self.avail[xy][self.table2[x][j] - 1] = 0

                        for j in range(3):
                            for k in range(3):
                                n: int = self.table2[(x // 3) * 3 + j][(y // 3) * 3 + k]

                                if (n > 0):
                                    # 数字あり。

                                    self.avail[xy][n - 1] = 0
                    else:
                        # 数字あり。

                        self.index[xy] += 1

                    while (self.index[xy] < 9 and (self.avail[xy][self.index[xy]] == 0)):
                        self.index[xy] += 1

                    if (self.index[xy] < 9):
                        # 範囲内。

                        self.table2[x][y] = self.index[xy] + 1

                        if (xy < 9 * 9 - 1):
                            # 終端ではない。

                            xy += 1
                            self.index[xy] = 0
                        else:
                            # 終端。

                            return self.table2
                else:
                    # 固定の数字

                    self.index[xy] = 9
                    xy += 1
                    self.index[xy] = 0
            else:
                # 全部試した

                if (table[x][y] <= 0):
                    # 固定枠ではない。

                    self.table2[x][y] = 0
                xy -= 1
