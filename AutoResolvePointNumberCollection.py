using System.Drawing;
using System.Collections.Generic;

namespace Sudoku.Logic
{
	/// <summary>
	/// ありとあらゆる手で次の手を決める。
	/// </summary>
	public class AutoResolvePointNumberCollection
	{
		/// <summary>
		/// ありとあらゆる手で次の１手を求める。
		/// </summary>
		/// <param name="numberTable">対象のテーブル</param>
		/// <return>次の手の配列</return>
		public AutoSpecifyData Get(NumberTable table)
		{
			PointNumberCollectionAndMessage pointNumberCollectionAndMessage =
				new 単純確定PointNumberCollection(table);

			if (pointNumberCollectionAndMessage.Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.単純確定,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 縦横消去法確定PointNumberCollection(table);

			if (pointNumberCollectionAndMessage.Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.縦横消去法確定,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 区画消去法確定PointNumberCollection(table);

			if (pointNumberCollectionAndMessage.Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.区画消去法確定,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 区画２ペア除外確定PointNumberCollection(table);

			if (pointNumberCollectionAndMessage .Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.区画２ペア除外確定,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 二箇所置ける除外PointNumberCollection(
					new 縦二箇所置けるPointNumberCollection(table),
					new 縦二箇所置けるPointNumberCollection(table));

			if (pointNumberCollectionAndMessage.Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.二箇所置ける除外,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 二箇所置ける除外PointNumberCollection(
					new 横二箇所置けるPointNumberCollection(table),
					new 横二箇所置けるPointNumberCollection(table));

			if (pointNumberCollectionAndMessage.Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.二箇所置ける除外,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 二箇所置ける除外PointNumberCollection(
					new 縦二箇所置けるPointNumberCollection(table),
					new 横二箇所置けるPointNumberCollection(table));

			if (pointNumberCollectionAndMessage.Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.二箇所置ける除外,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 二箇所置ける除外PointNumberCollection(
					new 横二箇所置けるPointNumberCollection(table),
					new 縦二箇所置けるPointNumberCollection(table));

			if (pointNumberCollectionAndMessage.Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.二箇所置ける除外,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 二箇所置ける除外PointNumberCollection(
					new 区画二箇所置けるPointNumberCollection(table));

			if (pointNumberCollectionAndMessage.Count > 0)
			{
				// 決定できる箇所がある。

				return
					new AutoSpecifyData(
						SpecifyType.二箇所置ける除外,
						pointNumberCollectionAndMessage,
						pointNumberCollectionAndMessage.message);
			}

			pointNumberCollectionAndMessage =
				new 区画縦横除外確定PointNumberCollection(table);

			return
				new AutoSpecifyData(
					SpecifyType.区画縦横除外確定,
					pointNumberCollectionAndMessage,
					pointNumberCollectionAndMessage.message);
		}
	}
}
