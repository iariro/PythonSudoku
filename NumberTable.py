from __future__ import annotations
from SudokuStatus import SudokuStatus
from Size import Size

# <summary>
# 数値のテーブル。
# </summary>
class NumberTable:

    tableSize: Size = Size(9, 9)

    # <summary>
    # オブジェクトの構築とともにテーブルを初期化。
    # </summary>
    def __init__(self):

        # <summary>
        # 数値のテーブル。
        # 0は未設定
        # </summary>
        self.table: list[list[int]] = [[0 for i in range(self.tableSize.Height)] for j in range(self.tableSize.Width)]

        # <summary>
        # 固定か否かを保持するテーブル。
        # </summary>
        self.fix: list[list[bool]]
     
        # <summary>
        # 数字のカウント配列。0-8で1-9を表現。
        # </summary>
        self.numberCount: list[int]
        self.fix: list[list[bool]] = [[False for i in range(self.tableSize.Height)] for j in range(self.tableSize.Width)]
        self.numberCount: list[int] = [0 for i in range(self.tableSize.Height)]

    def get(self, x: int, y: int):
        return self.table[x][y]

    # <summary>
    # オブジェクトの構築とともにテーブルを初期化し、指定の値をセットする。
    # </summary>
    # <param name="table">コピーする値</param>
    def set_table1(self, table: list[list[int]]):
        self.table = table

    # <summary>
    # 指定のテーブルをコピーしテーブルを構築する。
    # </summary>
    # <param name="table">数字テーブル</param>
    def set_table2(self, table: NumberTable):
        for x in range(self.tableSize.Width):
            for y in range(self.tableSize.Height):
                self.table[x][y] = table.table[x][y]

                if (self.table[x][y] > 0):
                    # 数字あり。

                    self.numberCount[self.table[x][y] - 1] += 1

    # <summary>
    # 数字テーブルへのインデクサ。
    # </summary>
    # <param name="x">X座標</param>
    # <param name="y">Y座標</param>
    # <returns>数字</returns>
    def set(self, x: int , y: int) -> int:
        if (value > 0):
            # 数字を置く。

            self.numberCount[value - 1] += 1
        else:
            # 空白にする。

            self.numberCount[table[x][y] - 1] -= 1

        self.table[x][y] = value

    def get(self, x: int , y: int) -> int:
        return self.table[x][y]

    # <summary>
    # 数字カウントを取得。
    # </summary>
    # <param name="number">数字</param>
    # <returns>カウント</returns>
    def GetNumberCount(self, number: int) -> int:
        return self.numberCount[number - 1]

    # <summary>
    # 固定か否かを取得。
    # </summary>
    # <param name="x">X座標</param>
    # <param name="y">Y座標</param>
    # <returns>true=固定／false=固定ではない</returns>
    def IsFixed(self, x: int, y: int) -> bool:
        return self.fix[x][y]

    # <summary>
    # 固定か否かを設定。
    # </summary>
    # <param name="x">X座標</param>
    # <param name="y">Y座標</param>
    # <param name="value">true=固定／false=固定ではない</param>
    def SetFixed(self, x: int, y: int, value: bool):
        self.fix[x][y] = value

    # <summary>
    # 固定の値を配置。
    # </summary>
    # <param name="x">X座標</param>
    # <param name="y">Y座標</param>
    # <param name="value">値</param>
    def SetFixedNum(self, x: int, y: int, value: int):
        self.table[x][y] = value
        self.fix[x][ y] = value > 0
        self.numberCount[value - 1] += 1

    # <summary>
    # 指定座標に有効な数値フラグを取得。
    # </summary>
    # <param name="x">調べる座標X</param>
    # <param name="y">調べる座標Y</param>
    # <returns>指定座標に有効な数値を表すフラグ配列</returns>
    def GetAvailNumbers(self, x: int, y: int) -> list[bool]:
        ret: list[bool] = [False for i in range(9)]

        if (self.table[x][y] == 0):
            # 数字は置かれていない。

            for i in range(len(ret)):
                ret[i] = True

            for i in range(9):
                if (self.table[x][i] > 0):
                    # 数字はある。

                    ret[self.table[x][i] - 1] = False

            for i in range(9):
                if (self.table[i][y] > 0):
                    # 数字はある。

                    ret[self.table[i][y] - 1] = False

            for i in range(3):
                for j in range(3):
                    if (self.table[(x // 3)*3 + i][(y // 3)*3 + j] > 0):
                        # 数字はある。

                        ret[self.table[(x // 3)*3 + i][(y // 3)*3 + j] - 1] = False

        return ret

    # <summary>
    # 指定の数値テーブルの指定の範囲の数値をビット列にて取得する。
    # </summary>
    # <param name="left">左</param>
    # <param name="top">上</param>
    # <param name="right">右</param>
    # <param name="bottom">下</param>
    # <returns>ビット列</returns>
    def GetUseNumber(self, left: int, top: int, right: int, bottom: int) -> int:
        ret: int = 0

        for x in range(left, right):
            for y in range(top, bottom):
                if (self.table[x][y] > 0):
                    # 数字がある。

                    if ((ret & 1 << (self.table[x][y] - 1)) <= 0):
                        # ビットはoffつまり未使用の数。

                        ret |= 1 << (self.table[x][y] - 1)
                    else:
                        # ビットはonつまり使用済みの数。

                        # 重複を表すビットをonにする。
                        ret |= 0x200

        return ret

    # <summary>
    # テーブルの状態を取得。
    # </summary>状態を取得。
    def getStatus(self) -> SudokuStatus:
        count: int = 0
        unique: bool = True
        puttable: bool = True

        for x in range(self.tableSize.Width):
            for y in range(self.tableSize.Height):
                if self.table[x][y] > 0:
                    # 数字が置かれている。

                    count += 1

                    # 縦方向に重複はない。
                    unique &= self.GetUseNumber(x, 0, 1, self.tableSize.Height) < 0x200

                    # 横方向に重複はない。
                    unique &= self.GetUseNumber(0, y, self.tableSize.Width, 1) < 0x200
                else:
                    # 空白。

                    # 置ける数字があるか。
                    count2: int = 0
                    for b in self.GetAvailNumbers(x, y):
                        if (b):
                            # 置ける。

                            count2 += 1

                    puttable &= count2 > 0

        for x in range(0, self.tableSize.Width, 3):
            for y in range(0, self.tableSize.Height, 3):
                # その区画に重複はない。
                unique &= self.GetUseNumber(x * 3, y * 3, 3, 3) < 0x200

        if (count >= self.tableSize.Width * self.tableSize.Height):
            # 全箇所置いた。

            if (unique):
                # 重複していない。

                return SudokuStatus.Complete
            else:
                # 重複している。

                return SudokuStatus.Duplicate
        else:
            # まだ空きがある。

            if (unique):
                # 重複していない。

                if (puttable):
                    # 空きには全部何か数字が置ける。

                    return SudokuStatus.Continue
                else:
                    # 何も数字が置けないますがある。

                    return SudokuStatus.NotPuttable
            else:
                # 重複している。

                return SudokuStatus.Duplicate

    # <summary>
    # 指定のテーブルと内容を比較。
    # </summary>
    # <param name="table">比較対象となるテーブル</param>
    # <returns>true=一致／false=一致しない</returns>
    def Compare(self, table: NumberTable) -> bool:
        for x in range(self.tableSize.Width):
            for y in range(self.tableSize.Height):
                if (table.table[x][y] > 0):
                    # 数字が置かれている。

                    if (self.table[x][y] != table.table[x][y]):
                        # 一致しない。

                        return False

        return True

    # <summary>
    # 内容をデバッグ出力にダンプ。
    # </summary>
    def Dump(self):
        for y in range(9):
            for x in range(9):
                if (self.table[x][y] != 0):
                    # 数字はある。

                    print(self.table[x][y], end='')
                else:
                    # 数字はない。

                    print(" ", end='')

                if (x % 3 == 3 - 1):
                    # 区切り位置である。

                    print("|", end='')
            print()

    # <summary>
    # 置ける数を含め一覧
    # </summary>
    def DumpWithAvailableNumber(self):
        for y1 in range(9):
            avail: list[list[bool]] = [None for i in range(9)]
            for x1 in range(9):
                avail[x1] = self.GetAvailNumbers(x1, y1)

            print(('-' if y1 % 3 > 0 else '=') * 6 * 9)
            for y2 in range(3):
                for x1 in range(9):
                    print(' ', end='')
                    for x2 in range(3):
                        if self.table[x1][y1] > 0:
                            print(self.table[x1][y1], end='')
                        else:
                            if avail[x1][y2 * 3 + x2]:
                                print(y2 * 3 + x2 + 1, end='')
                            else:
                                print(' ', end='')
                    print(' ', end='')
                    print(':' if x1 % 3 < 2 else '|', end='')
                print()
        print('=' * 6 * 9)

    # <summary>
    # 内容を文字列化。
    # </summary>
    # <returns></returns>
    def ToString(self) -> str:
        ret: str = ''

        for y in range(9):
            for x in range(9):
                if (table[x][y] != 0):
                    # 数字はある。

                    ret += table[x][y]
                else:
                    # 数字はない。

                    ret += " "

                if (x < 8 and x % 3 == 3 - 1):
                    # 横の区切り位置である。

                    ret += "|"

            ret += "¥r¥n"

            if (y < 8 and y % 3 == 3 - 1):
                # 縦の区切り位置である。

                ret += "---+---+---¥r¥n"

        return ret
