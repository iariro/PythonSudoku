
# <summary>
# 座標と数字。
# </summary>
class PointAndNumber:

    # <summary>
    # 指定の値をメンバーに割り当てる。
    # </summary>
    # <param name="x">X座標</param>
    # <param name="y">Y座標</param>
    # <param name="number">数字</param>
    def __init__(self, x, y, number):
        self.x = x
        self.y = y
        self.number = number

    # <summary>
    # 内容の比較。
    # </summary>
    # <param name="obj">比較対象</param>
    # <returns>true=一致／false=不一致</returns>
    def Equals(self, value) -> bool:
        return self.x == value.x and self.y == value.y and self.number == value.number

    # <summary>
    # ハッシュ値取得。
    # </summary>
    # <returns>ハッシュ値</returns>
    def GetHashCode(self):
        return self.GetHashCode()
