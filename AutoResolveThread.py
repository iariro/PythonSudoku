from NumberTable import NumberTable
from TypeAndCount import TypeAndCount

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
        self.PutNumbers: PutNumbers = putNumbers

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
        while (self.loop and numberTable.Status == SudokuStatus.Continue):
            data: AutoSpecifyData = auto.Get(numberTable)

            pointAndNumberCollection: dict[Point, int] = data.pointAndNumbers

            if (loop):
                # 中止が入った。

                for key, value in pointAndNumberCollection.items():
                    print(f"{count} {key.X},{key.Y}={value} by {data.type}")
                    count += 1

                # control.Invoke (PutNumbers, pointAndNumberCollection, data.type)
                # control.Invoke (DisplayMessage, data.message)

            if (len(pointAndNumberCollection) <= 0):
                # １箇所も置ける所がなかった。

                loop = false
            else:
                # １箇所でも置ける所がある。

                if data.type in types.ContainsKey():
                    # 既出。

                    types[data.type] += pointAndNumberCollection.Count
                else:
                    # １個目。

                    types[data.type] = len(pointAndNumberCollection)

        results: list[TypeAndCount] = []

        for specifyType, count in types:
            results.append(TypeAndCount(specifyType, count))

        results = sorted(results, key=sort_key)

        # control.Invoke(displayAutoThreadResult, results)
