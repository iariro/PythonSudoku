from __future__ import annotations

# <summary>
# 数値のコレクション。
# NumberCollection同士の引き算、数値の検索をサポートする。
# </summary>
class NumberCollection:

    # <summary>
    # 既定のコンストラクタ。
    # </summary>

    # <summary>
    # 指定のフラグ配列から数値コレクションを生成。
    # </summary>
    # <param name="flags">フラグ配列</param>
    def __init__(self, flags: list[bool] = []):
        self.number_list: list[int] = []
        for i in range(len(flags)):
            if (flags[i]):
                # 有効。

                self.number_list.append(i + 1)

    # <summary>
    # 重複の存在を取得。
    # </summary>
    def isUnique(self) -> bool:
        ret: bool = True

        for i in range(len(self.number_list)-1):
            for j in range(i+1, len(self.number_list)):
                ret &= self.number_list[i] != self.number_list[j]

                if not ret:
                    # 重複を発見。

                    print(f'{self.number_list[i]}が重複')

        return ret

    # <summary>
    # 数字を追加。
    # </summary>
    # <param name="n">追加する数字</param>
    def Add(self, n: int):
        self.number_list.append(n)

    # <summary>
    # 全要素の比較。順番も一致していることを条件とする。
    # </summary>
    # <param name="numbers2">比較するコレクション</param>
    # <returns>true=一致する／false=しない</returns>
    def EqualsAll(self, numbers2: NumberCollection) -> bool:
        ret: bool

        if (len(self.number_list) == len(numbers2.number_list)):
            # 要素数は同じ。

            ret = True
            for i in range(len(self.number_list)):
                ret &= self.number_list[i] == numbers2.number_list[i]
        else:
            # 要素数からして違う。

            ret = False

        return ret

    # <summary>
    # NumberCollection 同士の引き算。
    # numbers1からnumbers2に含まれるものを除く。
    # </summary>
    # <param name="numbers1">引かれる値</param>
    # <param name="numbers2">引く値</param>
    # <returns>引かれた値</returns>
    def minus(self, numbers2: NumberCollection) -> NumberCollection:
        ret: NumberCollection = NumberCollection()
    
        for i in self.number_list:
            ret.number_list.append(i)
    
        for i in numbers2.number_list:
            if i in ret.number_list:
                ret.number_list.remove(i)
    
        return ret
