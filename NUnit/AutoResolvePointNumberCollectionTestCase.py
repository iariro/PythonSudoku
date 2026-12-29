using System.Collections.Generic;
using System.Drawing;
using NUnit.Framework;
using Sudoku.Logic;

namespace Sudoku.Logic.NUnit
{
	[TestFixture]
	public class AutoResolvePointNumberCollectionTest
	{
		/**
		 *	６は■の２カ所にしか入らない。
		 *
		 *	|　　　|　　６|　　　|
		 *	|　　　|　　　|　　　|
		 *	|　　　|　　　|　　　|
		 *	|　　　|　６　|　　　|
		 *	|　　　|　　　|　　　|
		 *	|　　　|　　　|　　　|
		 *	|　　　|■　３|　　　|
		 *	|　　　|■　　|　　　|
		 *	|　　　|９　　|　　　|
		 *
		 *	また、□の２カ所には２か４が入りうる。
		 *
		 *	|　　　|□□３|　　　|
		 *	|　４　|　　　|２　　|
		 *	|２　　|９　　|　　４|
		 *
		 *	□のいずれかに２か４が入らなければならないということは、これに重なる
		 *	■に６が入ることはありえない、つまり、□に重ならない方の■に６が確定
		 *	と判断する。
		 */
		[Test]
		public void Test二箇所置ける除外_縦横()
		{
			NumberTable table =
				new NumberTableFromString(
					new string []
					{
						"   |  6|   ",
						"   |   |   ",
						"   |   |   ",

						"   | 6 |   ",
						"   |   |   ",
						"   |   |   ",

						"   |  3|   ",
						" 4 |   |2  ",
						"2  |9  |  4"
					});

			AutoSpecifyData autoSpecifyData =
				new AutoResolvePointNumberCollection().Get(table);
			Dictionary<Point, int> pointNumberCollection =
				autoSpecifyData.pointAndNumbers;

			Assert.AreEqual(1, pointNumberCollection.Count);

			foreach (KeyValuePair<Point, int> entry in pointNumberCollection)
			{
				Assert.AreEqual(6, (int)entry.Value);
				Assert.AreEqual(3, entry.Key.X);
				Assert.AreEqual(7, entry.Key.Y);
			}
		}

		// 朝日新聞2008/06/07
		[Test]
		public void test朝日新聞20080607_1()
		{
			NumberTable answer =
				new NumberTableFromString(
					new string []
					{
						"527|836|149",
						"693|124|587",
						"814|597|623",

						"189|762|435",
						"462|358|971",
						"735|419|862",

						"958|243|716",
						"341|675|298",
						"276|981|354"
					});

			NumberTable table =
				new NumberTableFromString(
					new string []
					{
						"5  |  6|  9",
						"  3|   | 8 ",
						" 1 |5  |   ",

						"  9| 6 |  5",
						" 6 |3 8| 7 ",
						"7  | 1 |8  ",

						"   |  3| 1 ",
						" 4 |   |2  ",
						"2  |9  |  4"
					});

			Dictionary<Point, int> pointNumberCollection;

			bool loop = true;

			int count = 0;

			do
			{
				AutoSpecifyData autoSpecifyData =
					new AutoResolvePointNumberCollection().Get(table);
				pointNumberCollection = autoSpecifyData.pointAndNumbers;

				if (pointNumberCollection.Count > 0)
				{
					foreach (Point point in pointNumberCollection.Keys)
					{
						count++;
						table[point.X, point.Y] = pointNumberCollection[point];
					}

					if (! answer.Compare(table))
					{
						table.Dump();
						Assert.Fail("間違い");
					}
				}
				else
				{
					loop = false;
				}
			}
			while (loop && table.Status == SudokuStatus.Continue);

			table.Dump();

			Assert.AreEqual(57, count);
			Assert.AreEqual(SudokuStatus.Complete, table.Status);
		}

		[Test]
		public void test100yen_20140614_752()
		{
			NumberTable answer =
				new NumberTableFromString(
					new string []
					{
						"318|256|497",
						"267|349|185",
						"495|781|236",

						"152|497|368",
						"973|618|524",
						"684|532|719",

						"739|825|641",
						"521|964|873",
						"846|173|952"
					});

			NumberTable table =
				new NumberTableFromString(
					new string []
					{
						" 1 2   97",
						"2   4  8 ",
						"  5 8    ",
						"1  4    8",
						" 73 1 52 ",
						"     2  9",
						"    2 6  ",
						"52  6    ",
						"8  1 3  2"
					});

			Dictionary<Point, int> pointNumberCollection;

			bool loop = true;

			int count = 0;

			do
			{
				AutoSpecifyData autoSpecifyData =
					new AutoResolvePointNumberCollection().Get(table);
				pointNumberCollection = autoSpecifyData.pointAndNumbers;

				if (pointNumberCollection.Count > 0)
				{
					foreach (Point point in pointNumberCollection.Keys)
					{
						count++;
						table[point.X, point.Y] = pointNumberCollection[point];
					}

					if (! answer.Compare(table))
					{
						table.Dump();
						Assert.Fail("間違い");
					}
				}
				else
				{
					loop = false;
				}
			}
			while (loop && table.Status == SudokuStatus.Continue);

			table.Dump();

			Assert.AreEqual(53, count);
			Assert.AreEqual(SudokuStatus.Complete, table.Status);
		}

		[Test]
		public void testGendai_20140816_23()
		{
			NumberTable answer =
				new NumberTableFromString(
					new string []
					{
						"175|839|246",
						"238|546|197",
						"496|127|385",

						"951|762|438",
						"724|398|561",
						"683|415|972",

						"817|954|623",
						"569|273|814",
						"342|681|759"
					});

			NumberTable table0 =
				new NumberTableFromString(
					new string []
					{
						"1 5|839|  6|",
						"2  | 4 | 9 |",
						"   | 27|   |",
						"   |   | 3 |",
						"724| 9 |56 |",
						" 83|   |   |",
						"   |95 |6  |",
						" 6 | 7 |  4|",
						"3  |  1|7 9|"
					});

			Dictionary<Point, int> pointNumberCollection;

			bool loop = true;

			int count = 0;

			for (int i=0 ; i<81 ; i++)
			{
			NumberTable table = new NumberTable(table0);

			if (table[i / 9, i % 9] == 0)
			{
			table[i / 9, i % 9] = answer[i / 9, i % 9];

			for (int j=i+1 ; j<81 ; j++)
			{
			if (table[j / 9, j % 9] == 0)
			{
			table[j / 9, j % 9] = answer[j / 9, j % 9];

			do
			{
				AutoSpecifyData autoSpecifyData =
					new AutoResolvePointNumberCollection().Get(table);
				pointNumberCollection = autoSpecifyData.pointAndNumbers;

				if (pointNumberCollection.Count > 0)
				{
					foreach (Point point in pointNumberCollection.Keys)
					{
						count++;
						table[point.X, point.Y] = pointNumberCollection[point];
					}

					if (! answer.Compare(table))
					{
						table.Dump();
						Assert.Fail("間違い");
					}
				}
				else
				{
					loop = false;
				}
			}
			while (loop && table.Status == SudokuStatus.Continue);

			if (SudokuStatus.Complete == table.Status)
			{
				System.Diagnostics.Debug.WriteLine(
					string.Format(
						"{0}:{1} {2}:{3}",
						i,
						table[i / 9, i % 9],
						j,
						table[j / 9, j % 9]));

			//table.Dump();
			}

			table[j / 9, j % 9] = 0;
			}
			}
			table[i / 9, i % 9] = 0;
			}
			}
		}
	}
}
