import sys
from NumberTable import NumberTable
from SudokuDocument import SudokuDocument
from TypeAndCount import TypeAndCount
from AutoResolvePointNumberCollection import AutoResolvePointNumberCollection
from SudokuStatus import SudokuStatus

# <summary>
# 自動で解くスレッド。
# </summary>
class AutoResolveThread:

    # <summary>
    # 指定のオブジェクトをメンバーに割り当てる。
    # </summary>
    # <param name="numberTable">数字テーブル</param>
    # <param name="control">コントロール</param>
    # <param name="putNumbers">数字配置関数</param>
    # <param name="displayMessage">メッセージ表示関数</param>
    # <param name="displayAutoThreadResult">結果表示関数</param>
    def __init__(self, numberTable: NumberTable):

        self.loop: bool
        self.numberTable: NumberTable = numberTable

    def sort_key(a: TypeAndCount, b: TypeAndCount):
        if (a.count < b.count):
            # カウントが小さい。

            return 1
        elif (a.count > b.count):
            # カウントが大きい。

            return -1
        else:
            # 同じ。

            return 0

    # <summary>
    # スレッド処理。
    # </summary>
    def Run(self):
        auto: AutoResolvePointNumberCollection = AutoResolvePointNumberCollection()

        self.loop = True

        types: dict[SpecifyType, int] = {}

        count: int = 0
        while (self.loop and self.numberTable.getStatus() == SudokuStatus.Continue):
            data: AutoSpecifyData = auto.Get(self.numberTable)

            pointAndNumberCollection: dict[Point, int] = data.point_and_numbers

            if (self.loop):
                # 中止が入った。

                for point, value in pointAndNumberCollection.items():
                    print(f"{count} {point.x},{point.y}={value} by {data.specify_type}")
                    if table.table[point.x][point.y] == 0:
                        table.table[point.x][point.y] = value
                        table.Dump()
                    count += 1

                # print(pointAndNumberCollection, data.specify_type, data.message)
                # control.Invoke (PutNumbers, pointAndNumberCollection, data.type)
                # control.Invoke (DisplayMessage, data.message)
                if count > 81:
                    break

            if (len(pointAndNumberCollection) <= 0):
                # １箇所も置ける所がなかった。

                self.loop = False
            else:
                # １箇所でも置ける所がある。

                if data.specify_type in types:
                    # 既出。

                    types[data.specify_type] += len(pointAndNumberCollection)
                else:
                    # １個目。

                    types[data.specify_type] = len(pointAndNumberCollection)

        results: list[TypeAndCount] = []

        for specifyType, count in types.items():
            results.append(TypeAndCount(specifyType, count))

        results = sorted(results, key=lambda x: x.count)

        # control.Invoke(displayAutoThreadResult, results)

if __name__ == '__main__':
    doc: SudokuDocument = SudokuDocument()
    doc.load_file(sys.argv[1])
    table: NumberTable = doc.getNumberTable()
    AutoResolveThread(table).Run()

    if table.getStatus() == SudokuStatus.Complete:
        print('クリア')
    else:
        print(table.getStatus())
        table.DumpWithAvailableNumber()
