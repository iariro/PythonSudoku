from enum import Enum, auto
from AutoResolvePointNumberCollection import AutoResolvePointNumberCollection
from NumberTable import NumberTable
from SpecifyType import SpecifyType
from SudokuStatus import SudokuStatus
from TypeAndCount import TypeAndCount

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

        while loop and numberTable.getStatus() == SudokuStatus.Continue:
            data: AutoSpecifyData = auto.Get(numberTable)

            pointAndNumberCollection: dict[Point, int] = data.point_and_numbers

            if len(pointAndNumberCollection) <= 0:
                # １箇所も置ける所がなかった。

                loop = False
            else:
                # １箇所でも置ける所がある。

                for pointAndNumber, value in pointAndNumberCollection.items():
                    if numberTable.table[pointAndNumber.x][pointAndNumber.y] == 0:
                        numberTable.table[pointAndNumber.x][pointAndNumber.y] = value

                        count += 1

                if data.specify_type in types:
                    # 既出。

                    types[data.specify_type] += len(pointAndNumberCollection)
                else:
                    # １個目。

                    types[data.specify_type] = len(pointAndNumberCollection)

        print(count, self.unfixedCount)
        if count == self.unfixedCount:
            # 空欄はすべて埋まる。

            self.mondaiLevel = MondaiLevel.低

            for key, value in types.items():
                self.results.append(TypeAndCount(key, value))

            self.results = sorted(self.results, key=lambda r: r.count, reverse=True)

            if any([typeAndCount.type == SpecifyType.二箇所置ける除外 or typeAndCount.type == SpecifyType.区画縦横除外確定 for typeAndCount in self.results]):
                # 二箇所置ける除外or区画縦横除外確定の回答がある。

                self.mondaiLevel = MondaiLevel.高;
            else:
                # 二箇所置ける除外の回答はない。

                if SpecifyType.縦横消去法確定 in types:
                    # 縦横消去法確定の回答が１個でもある。

                    if (types[SpecifyType.縦横消去法確定] * 100 / self.unfixedCount) >= 20:
                        # 縦横消去法確定の回答が２割を超える。

                        self.mondaiLevel = MondaiLevel.中
        else:
            # 空欄はすべて埋まらない。

            self.mondaiLevel = MondaiLevel.無効;
