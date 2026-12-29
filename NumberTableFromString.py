from NumberTable import NumberTable

# <summary>
# 文字列から構築可能なNumberTable。テストコード用。
# </summary>
class NumberTableFromString(NumberTable):

    # <summary>
    # 文字列からNumberTableを構築。
    # </summary>
    # <param name="numberString">文字列表現による数字テーブル</param>
    def __init__(self, numberString: list[str]):
        super().__init__()

        for y in range(self.tableSize.Height):
            x: int = 0

            for i in range(len(numberString[y])):
                if (numberString[y][i] == ' '):
                    self.table[x][y] = 0
                    self.fix[x][y] = False
                    x += 1

                elif (numberString[y][i] in ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9')):
                    self.table[x][y] = ord(numberString[y][i]) - ord('0')
                    self.fix[x][y] = True
                    x += 1
