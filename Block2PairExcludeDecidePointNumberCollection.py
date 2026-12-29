from Point import Point
from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage
from NumberCollection import NumberCollection
from NumberTable import NumberTable

# <summary>
# 区画２ペア除外確定による座標・数字コレクション。
# 区画ごとで２カ所の候補を持つ２つの数との重複により候補を１個に絞り込める
# 数とその座標のリスト。
#
# |　　９|７６□|　　５|
# |　　　|３■８|９　　|
# |　　　|□１　|８　　|
#
# □：２，４のみ置ける。
# ■：２，４，５のみ置ける。
#
# □のいずれかに２か４が入らなければならないということは、■に２，４が入る
# ことはありえない、つまり■に５が確定と判断する。
# </summary>
class Block2PairExcludeDecidePointNumberCollection(PointNumberCollectionAndMessage):
    # <summary>
    # 区画ごとで２カ所の候補を持つ２つの数との重複により候補を１個に絞り込
    # める数とその座標のリストを構築する。
    # </summary>
    # <param name="numberTable">対象のテーブル</param>
    def __init__(self, numberTable: NumberTable):
        super().__init__()

        for x1 in range(3):
            for y1 in range(3):
                numberCollections1: list[NumberCollection] = []
                numberCollections2: list[NumberCollection] = []

                for x2 in range(3):
                    for y2 in range(3):
                        if (numberTable.get(x1 * 3 + x2, y1 * 3 + y2) == 0):
                            # スペースである。

                            available: list[bool] = numberTable.GetAvailNumbers(x1 * 3 + x2, y1 * 3 + y2)

                            numberCollection: NumberCollection = NumberCollection(available)

                            if len(numberCollection.number_list) == 2:
                                # 候補は２個。

                                for i in range(len(numberCollections1)):
                                    if (numberCollections1[i].EqualsAll(numberCollection)):
                                        # 一致するものがあった。

                                        numberCollections2.append(numberCollection)

                                numberCollections1.append(numberCollection)

                if (len(numberCollections2) > 0):
                    # 一致する候補２個同士があった。

                    for x2 in range(3):
                        for y2 in range(3):
                            if (numberTable.get(x1 * 3 + x2, y1 * 3 + y2) == 0):
                                # スペースである。

                                numberCollection2: NumberCollection = NumberCollection(numberTable.GetAvailNumbers(x1 * 3 + x2, y1 * 3 + y2));

                                message2: str = ''

                                for i in range(len(numberCollections2)):
                                    for j in range(len(numberCollections2[i].number_list)):
                                        if (len(message2) > 0):
                                            message2 += ","
                                        message2 += f'{numberCollections2[i].number_list[j]}'

                                message3: str = ''

                                for i in range(len(numberCollection2.number_list)):
                                    if (len(message3) > 0):
                                        message3 += ",";
                                    message3 += f'{numberCollection2.number_list[i]}'

                                for i in range(len(numberCollections2)):
                                    numberCollection2 = numberCollection2.minus(numberCollections2[i])

                                if (len(numberCollection2.number_list) == 1):
                                    # 候補は１個のみ。

                                    self.pointNumberCollection[Point(x1 * 3 + x2, y1 * 3 + y2)] = numberCollection2.number_list[0]

                                    self.message += f"この区画内で{message3}-{message2}={numberCollection2.number_list[0]}となり{numberCollection2.number_list[0]}確定"
