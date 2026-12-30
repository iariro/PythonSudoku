from xml.dom import minidom
import xml.etree.ElementTree as ET
from NumberTable import NumberTable 
from PointAndNumberCollection import PointAndNumberCollection

# <summary>
# 数独データ用XMLドキュメント。
# </summary>
class SudokuDocument:
    # <summary>
    # 空の状態のXMLドキュメントを構築する。
    # </summary>
    def __init__(self):
        self.document = None

    def fromstring(self, xml: str):
        self.document = ET.fromstring(xml)

    def load_file(self, file_path: str):
        tree = ET.parse(file_path)
        self.document = tree.getroot()

    def tostring(self) -> str:
        return ET.tostring(self.document, encoding="utf-8").decode()

    # <summary>
    # 指定の値を内容とするXMLドキュメントを構築する。
    # </summary>
    # <param name="table">内容とする値</param>
    # <param name="kaitou">回答となる座標と数字のコレクション</param>
    # <param name="title">問題タイトル</param>
    def construct(self, table: NumberTable, kaitou: PointAndNumberCollection, title: str):
        self.document = ET.Element('sudoku')
        mondai = ET.SubElement(self.document, 'mondai')
        mondai.set("title", title)

        for y in range(9):
            line: str  = ''

            for x in range(9):
                if table.table[x][y] > 0 and table.IsFixed(x, y):
                    # 固定の数値である。

                    line += f'{table.table[x][y]}'
                else: # 空きまたは固定の数値ではない。

                    line += " "

            lineElement = ET.SubElement(mondai, 'line')
            lineElement.text = line

        if kaitou:
            # 解答は指定されている。

            kaitouElement = ET.SubElement(self.document, 'kaitou')

            for i in range(len(kaitou.pointAndNumber)):
                put = ET.SubElement(kaitouElement, 'put')

                put.set("x", f'{kaitou.pointAndNumber[i].x}')
                put.set("y", f'{kaitou.pointAndNumber[i].y}')
                put.set("number", f'{kaitou.pointAndNumber[i].number}')

    # <summary>
    # ドキュメント内の数字テーブルを取得する。
    # </summary>
    def getNumberTable(self) -> NumberTable: 
        table: NumberTable = None

        if self.document.tag == "sudokuTable":
            # 旧仕様。

            table = NumberTable()

            for number in document:
                x: int = int(number.get("x"))
                y: int = int(number.get("y"))
                n: int = int(number.get("number"))

                table.SetFixedNum(x, y, n)

        else:
            # 新仕様。

            table: NumberTable = NumberTable()
            lines = self.document.findall(".//line")
            for y in range(len(lines)):
                line: str = lines[y]
                if len(line.text) == 9:
                    # 要素内容は所定の長さである。

                    for x in range(9):
                        if line.text[x] >= '1' and line.text[x] <= '9':
                        # 数字である。

                            table.SetFixedNum(x, y, ord(line.text[x]) - ord('0'))

        return table

    # <summary>
    # 解答部を取得。
    # </summary>
    def getKaitou(self) -> PointAndNumberCollection:
        kaitou: PointAndNumberCollection  = PointAndNumberCollection()

        if (self.document.name == "sudoku"):
            # 新仕様。

            lines = self.SelectNodes("/sudoku/kaitou/put")

            for i in range(len(lines)):
                kaitou.append(PointAndNumber(int(lines[i].get("x")), int(lines[i].get("y")), int(lines[i].get("number"))))

        return kaitou

    # <summary>
    # タイトルを取得。
    # </summary>
    def getTitle(self) -> str:
        getmondai = self.document.SelectSingleNode("/sudoku/mondai")

        if (mondai is not None):
            # 問題要素はある。

            attribute = mondai.get('title')

            if (attribute != Null):
                # 属性はある。

                return attribute.Value

        return None

if __name__ == '__main__':
    doc = SudokuDocument()
    doc.construct(NumberTable(), PointAndNumberCollection(), 'test')
    print(doc.tostring())
