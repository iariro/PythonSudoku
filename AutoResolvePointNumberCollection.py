import sys
from AutoSpecifyData import AutoSpecifyData
from Block2PuttablePointNumberCollection import Block2PuttablePointNumberCollection
from Block2PairExcludeDecidePointNumberCollection import Block2PairExcludeDecidePointNumberCollection
from BlockExcludePointNumberCollection import BlockExcludePointNumberCollection
from BlockVHExcludePointNumberCollection import BlockVHExcludePointNumberCollection
from Horizontal2PuttablePointNumberCollection import Horizontal2PuttablePointNumberCollection
from NormalDecidePointNumberCollection import NormalDecidePointNumberCollection
from NumberTable import NumberTable
from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage
from SpecifyType import SpecifyType
from SudokuDocument import SudokuDocument
from SudokuStatus import SudokuStatus
from TwoPuttableExcludePointNumberCollection import TwoPuttableExcludePointNumberCollection
from Vertical2PuttablePointNumberCollection import Vertical2PuttablePointNumberCollection
from VHExcludePointNumberCollection import VHExcludePointNumberCollection

# <summary>
# ありとあらゆる手で次の手を決める。
# </summary>
class AutoResolvePointNumberCollection:
    # <summary>
    # ありとあらゆる手で次の１手を求める。
    # </summary>
    # <param name="numberTable">対象のテーブル</param>
    # <return>次の手の配列</return>
    def Get(self, table: NumberTable) -> AutoSpecifyData:
        (pointNumberCollection, message) = NormalDecidePointNumberCollection(table)
        if (len(pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.単純確定, pointNumberCollection, message)

        (pointNumberCollection, message) = VHExcludePointNumberCollection(table)
        if (len(pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.縦横消去法確定, pointNumberCollection, message)

        (pointNumberCollection, message) = BlockExcludePointNumberCollection(table)
        if (len(pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.区画消去法確定, pointNumberCollection, message)

        pointNumberCollectionAndMessage = Block2PairExcludeDecidePointNumberCollection(table)
        if (len(pointNumberCollectionAndMessage.pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.区画２ペア除外確定, pointNumberCollectionAndMessage.pointNumberCollection, pointNumberCollectionAndMessage.message)

        pointNumberCollectionAndMessage = TwoPuttableExcludePointNumberCollection(Vertical2PuttablePointNumberCollection(table).number_points_list, Vertical2PuttablePointNumberCollection(table).number_points_list)
        if (len(pointNumberCollectionAndMessage.pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.二箇所置ける除外, pointNumberCollectionAndMessage.pointNumberCollection, pointNumberCollectionAndMessage.message)

        pointNumberCollectionAndMessage = TwoPuttableExcludePointNumberCollection(Horizontal2PuttablePointNumberCollection(table).number_points_list, Horizontal2PuttablePointNumberCollection(table).number_points_list)
        if (len(pointNumberCollectionAndMessage.pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.二箇所置ける除外, pointNumberCollectionAndMessage.pointNumberCollection, pointNumberCollectionAndMessage.message)

        pointNumberCollectionAndMessage = TwoPuttableExcludePointNumberCollection(Vertical2PuttablePointNumberCollection(table).number_points_list, Horizontal2PuttablePointNumberCollection(table).number_points_list)
        if (len(pointNumberCollectionAndMessage.pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.二箇所置ける除外, pointNumberCollectionAndMessage.pointNumberCollection, pointNumberCollectionAndMessage.message)

        pointNumberCollectionAndMessage = TwoPuttableExcludePointNumberCollection(Horizontal2PuttablePointNumberCollection(table).number_points_list, Vertical2PuttablePointNumberCollection(table).number_points_list)
        if (len(pointNumberCollectionAndMessage.pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.二箇所置ける除外, pointNumberCollectionAndMessage.pointNumberCollection, pointNumberCollectionAndMessage.message)

        pointNumberCollectionAndMessage = TwoPuttableExcludePointNumberCollection(Block2PuttablePointNumberCollection(table).number_points_list, Block2PuttablePointNumberCollection(table).number_points_list)
        if (len(pointNumberCollectionAndMessage.pointNumberCollection) > 0):
            # 決定できる箇所がある。
            return AutoSpecifyData(SpecifyType.二箇所置ける除外, pointNumberCollectionAndMessage.pointNumberCollection, pointNumberCollectionAndMessage.message)

        pointNumberCollectionAndMessage = BlockVHExcludePointNumberCollection(table)
        return AutoSpecifyData(SpecifyType.区画縦横除外確定, pointNumberCollectionAndMessage.pointNumberCollection, pointNumberCollectionAndMessage.message)

if __name__ == '__main__':
    doc: SudokuDocument = SudokuDocument()
    doc.load_file(sys.argv[1])
    table: NumberTable = doc.getNumberTable()
    table.Dump()

    loop: bool = True
    count: int = 0 
    while (loop and table.getStatus() == SudokuStatus.Continue):
        autoSpecifyData: AutoSpecifyData = AutoResolvePointNumberCollection().Get(table)
        print(autoSpecifyData)
        pointNumberCollection = autoSpecifyData.point_and_numbers

        if (len(pointNumberCollection) > 0): 
            for point in pointNumberCollection:
                if table.table[point.x][point.y] == 0:
                    count += 1
                    table.table[point.x][point.y] = pointNumberCollection[point]
                    table.Dump()
                    print()
        else:
            loop = False

    table.DumpWithAvailableNumber()
