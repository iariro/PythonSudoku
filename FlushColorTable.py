from SpecifyType import SpecifyType

# <summary>
# フラッシュ表示用色テーブル。
# </summary>
FlushColorTable: dict[SpecifyType, str] = {SpecifyType.単純確定: 'LightBlue',
    SpecifyType.二箇所置ける除外: 'LightGreen',
    SpecifyType.縦横消去法確定: 'Pink',
    SpecifyType.区画消去法確定: 'Blue',
    SpecifyType.区画２ペア除外確定: 'Red',
    SpecifyType.区画縦横除外確定: 'Purple'}
