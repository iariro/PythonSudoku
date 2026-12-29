from enum import Enum, auto
from NumberTable import NumberTable
from TypeAndCount import TypeAndCount
from AutoResolvePointNumberCollection import AutoResolvePointNumberCollection

# <summary>
# 問題レベル列挙型。
# </summary>
class MondaiLevel(Enum):
    無効 = auto(),
    低 = auto(),
    中 = auto(),
    高 = auto()

# <summary>
# 問題解析情報。
# </summary>
class MondaiStatistics:

    def sort_by_count(a: TypeAndCount, b: TypeAndCount):
        if a.count < b.count:
            # カウントが小さい。

            return 1
        elif a.count > b.count:
            # カウントが大きい。

            return -1
        else:
            # 同じ。

            return 0

    # <summary>
    # 解析を行う。
    # </summary>
    # <param name="numberTable0">解析対象</param>
    def __init__(self, numberTable0: NumberTable):
        self.fixedCount: int = 0
        self.unfixedCount: int = 0
        self.mondaiLevel: MondaiLevel 
        self.results: list[TypeAndCount] = []

        for x in range(NumberTable.tableSize.Width):
            for y in range(NumberTable.tableSize.Height):
                if numberTable0.IsFixed(x, y):
                    # 固定枠である。

                    self.fixedCount += 1
                else:
                    # 固定枠ではない。

                    self.unfixedCount += 1

        numberTable: NumberTable = NumberTable()
        numberTable.set_table2(numberTable0)

        auto: AutoResolvePointNumberCollection = AutoResolvePointNumberCollection()

        loop: bool = True

        types: dict[SpecifyType, int] = {}

        count: int = 0

        while loop and numberTable.Status == SudokuStatus.Continue:
            data: AutoSpecifyData = auto.Get(numberTable)

            pointAndNumberCollection: dict[Point, int] = data.pointAndNumbers

            if len(pointAndNumberCollection) <= 0:
                # １箇所も置ける所がなかった。

                loop = False
            else:
                # １箇所でも置ける所がある。

                for pointAndNumber, value in pointAndNumberCollection.items():
                    numberTable[pointAndNumber.X, pointAndNumber.Y] = value

                count += len(pointAndNumberCollection)

                if data.type in types:
                    # 既出。

                    types[data.type] += len(pointAndNumberCollection)
                else:
                    # １個目。

                    types[data.type] = len(pointAndNumberCollection)

        if count == unfixedCount:
            # 空欄はすべて埋まる。

            mondaiLevel = MondaiLevel.低

            for key, value in types.items():
                results.append(TypeAndCount(key, value))

            results = sorted(results, key=sort_by_count)

            if any([typeAndCount.type == SpecifyType.二箇所置ける除外 or typeAndCount.type == SpecifyType.区画縦横除外確定 for typeAndCount in results]):
                # 二箇所置ける除外or区画縦横除外確定の回答がある。

                mondaiLevel = MondaiLevel.高;
            else:
                # 二箇所置ける除外の回答はない。

                if SpecifyType.縦横消去法確定 in types:
                    # 縦横消去法確定の回答が１個でもある。

                    if (types[SpecifyType.縦横消去法確定] * 100 / unfixedCount) >= 20:
                        # 縦横消去法確定の回答が２割を超える。

                        mondaiLevel = MondaiLevel.中
        else:
            # 空欄はすべて埋まらない。

            mondaiLevel = MondaiLevel.無効;
