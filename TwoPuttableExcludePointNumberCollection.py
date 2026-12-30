from PointNumberCollectionAndMessage import PointNumberCollectionAndMessage
from NumberAndPoints import NumberAndPoints
from NumberPointPair import NumberPointPair

# <summary>
# ２カ所の候補を持つ２つの数との重複により候補を１個に絞り込める数とその
# 座標のリスト。
#
# ６は■の２カ所にしか入らない。
# |　　　|　　６|　　　|
# |　　　|　　　|　　　|
# |　　　|　　　|　　　|
# |　　　|　６　|　　　|
# |　　　|　　　|　　　|
# |　　　|　　　|　　　|
# |　　　|■　３|　　　|
# |　４　|■　　|２　　|
# |２　　|９　　|　　４|
#
# また、□の２カ所には２か４が入りうる。
# |　　　|□□３|　　　|
# |　４　|　　　|２　　|
# |２　　|９　　|　　４|
# □のいずれかに２か４が入らなければならないということは、これに重なる
# ■に６が入ることはありえない、つまり、□に重ならない方の■に６が確定
# と判断する。
# </summary>
class TwoPuttableExcludePointNumberCollection(PointNumberCollectionAndMessage):

    # <summary>
    # 指定の座標データ同士を突き合わせて座標リストを構築する。
    # </summary>
    # <param name="collection1">座標データ１</param>
    # <param name="collection2">座標データ２</param>
    def __init__(self, collection1: list[NumberAndPoints], collection2: list[NumberAndPoints]):
        super().__init__()
        duplicates: list[NumberPointPair] = []

        self.pointNumberCollection = {}
        self.message = ''

        for i in range(len(collection2) - 1):
            for j in range(i + 1, len(collection2)):
                if (collection2[i].point_list[0].Equals(collection2[j].point_list[0]) and collection2[i].point_list[1].Equals(collection2[j].point_list[1])):
                    # 両方一致。

                    numberPointPair: NumberPointPair = NumberPointPair(collection2[i], collection2[j])

                    duplicates.append(numberPointPair)

                    self.message += f"({numberPointPair.point1.x},{numberPointPair.point1.y})と({numberPointPair.point2.x},{numberPointPair.point2.y})の{numberPointPair.number1}と{numberPointPair.number2} "

        candidates: list[NumberAndPoints] = []

        for numberAndPoints in collection1:
            # 座標２つ。

            copy: list[Point] = []

            # コピーを作成。
            for point in numberAndPoints.point_list:
                copy.append(point)

            for i in range(len(copy)):
                # 座標１個１個。

                ii: int = len(numberAndPoints.point_list) - i - 1
                remove: bool = False

                for duplicate in duplicates:
                    # 比較する方の要素。

                    if (duplicate.IsDiffNumAndPointIsSame(numberAndPoints.number, copy[ii])):
                        #  指定の数字は異なり、座標はいずれか一致する。

                        remove = True

                if (remove):
                    #  指定の数字は異なり、座標はいずれか一致するものがあった。

                    del copy[ii]

            if len(copy) == 1:
                # 残りは１個である。

                for point in copy:
                    numberAndPoints2: NumberAndPoints = NumberAndPoints(numberAndPoints.number)

                    numberAndPoints2.Add(point)

                    candidates.append(numberAndPoints2)

        # 重複チェック。
        enable: list[bool] = [True for i in range(len(candidates))]

        for i in range(len(candidates) - 1):
            if (enable[i]):
                # まだ有効である。

                for j in range(i + 1, len(candidates)):
                    if (candidates[i].number == candidates[j].number or candidates[i].point_list[0] == candidates[j].point_list[0]):
                        # 数字または座標が一致。

                        enable[i] = False
                        enable[j] = False

        for i in range(len(candidates)):
            if (enable[i]):
                # 有効である。

                self.pointNumberCollection[candidates[i].point_list[0]] = candidates[i].number
                self.message += f"で除外され{candidates[i].number}確定"
