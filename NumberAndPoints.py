from Point import Point

# <summary>
# 数字１個と座標複数。
# </summary>
class NumberAndPoints:
    def __init__(self, number: int):
        self.number: int = number
        self.point_list: list[Point] = []

    def __str__(self):
        return f"{self.number} {' '.join([str(p) for p in self.point_list])}"

    def count(self) -> int:
         return len(self.point_list)

    def get(self, index: int) -> Point:
         return self.point_list[index]

    # <summary>
    # 数字を取得。
    # </summary>
    def getNumber(self) -> int:
         return self.number

    def Add(self, number: int):
        self.point_list.append(number)

    # <summary>
    # 内容を文字列化。
    # </summary>
    # <returns>文字列化した内容</returns>
    def ToString(self) -> str:
        string: str = ''

        for i in range(len(self.point_list)):
            if (i > 0):
                # ２個目以降。

                string += "/"

            string += f"{self.point_list[i].x},{self.point_list[i].y}={self.getNumber()}"
        return string
