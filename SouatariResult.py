from NumberTable import NumberTable

class SouatariResult:

	# <summary>
	# 指定の値をメンバーに割り当てる。
	# </summary>
	# <param name="numberTable">数字テーブル</param>
	# <param name="count">再帰呼び出し実行回数</param>
	def __init__(self, numberTable: list[NumberTable], count: int):
		self.numberTable = numberTable
		self.count = count
