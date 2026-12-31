from SpecifyType import SpecifyType 

# <summary>
# 解答タイプとそのタイプで解いた数字のカウント。
# </summary>
class TypeAndCount:

    # 指定の値をメンバーに割り当てる。
    # </summary>
    # <param name="type">解答タイプ</param>
    # <param name="count">解いた数字のカウント</param>
    def __init__(self, type: SpecifyType , count: int):
        self.type = type
        self.count = count
