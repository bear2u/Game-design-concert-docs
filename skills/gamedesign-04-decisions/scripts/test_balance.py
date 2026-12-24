"""balance.py 테스트. 실행: python3 -B -m unittest test_balance (이 폴더에서)"""
import contextlib
import io
import tempfile
import unittest
from fractions import Fraction as F
from pathlib import Path

import balance


class OptimalMixTest(unittest.TestCase):
    def test_weighted_rock_paper_scissors_matches_lesson_16(self):
        # 바위로 이기면 3점, 보 2점, 가위 1점 → 바위 1 : 보 3 : 가위 2
        mix, value = balance.optimal_mix([[0, -2, 3], [2, 0, -1], [-3, 1, 0]])
        self.assertEqual(mix, [F(1, 6), F(1, 2), F(1, 3)])
        self.assertEqual(value, 0)

    def test_dominant_option_takes_everything(self):
        mix, value = balance.optimal_mix([[1, 2], [0, 1]])
        self.assertEqual(mix, [1, 0])
        self.assertEqual(value, 1)


class CostCurveTest(unittest.TestCase):
    def test_flags_items_far_from_median_ratio(self):
        items = [("검", 10, 10), ("창", 20, 20), ("도끼", 10, 15), ("단검", 10, 5)]
        verdicts = {name: verdict for name, _, verdict in balance.cost_curve(items)}
        self.assertEqual(verdicts, {"검": "비슷함", "창": "비슷함", "도끼": "강함", "단검": "약함"})

    def test_rejects_free_items(self):
        with self.assertRaisesRegex(ValueError, "공짜"):
            balance.cost_curve([("공짜", 0, 3)])


class WinRateTest(unittest.TestCase):
    def test_small_sample_is_undecided(self):
        low, high, verdict = balance.win_rate(7, 10)
        self.assertLess(low, 0.5)
        self.assertGreater(high, 0.5)
        self.assertEqual(verdict, "판단 불가")

    def test_large_sample_reveals_imbalance(self):
        self.assertEqual(balance.win_rate(700, 1000)[2], "기대보다 높음")
        self.assertEqual(balance.win_rate(300, 1000)[2], "기대보다 낮음")

    def test_rejects_impossible_counts(self):
        for wins, games in [(1, 0), (5, 3), (-1, 3)]:
            with self.assertRaises(ValueError):
                balance.win_rate(wins, games)


class CommandLineTest(unittest.TestCase):
    def run_cli(self, *args, csv_text=None):
        with tempfile.TemporaryDirectory() as folder:
            if csv_text is not None:
                path = Path(folder, "input.csv")
                path.write_text(csv_text, encoding="utf-8")
                args = (*args, str(path))
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                balance.main(list(args))
            return out.getvalue()

    def test_mix_prints_ratio_and_unused_options(self):
        text = self.run_cli("mix", csv_text="나\\상대,A,B\nA,1,2\nB,0,1\n")
        self.assertIn("A: 100.0%", text)
        self.assertIn("B: 0.0%  ← 최적 플레이에서 쓰이지 않음", text)

    def test_curve_reads_csv(self):
        text = self.run_cli("curve", csv_text="이름,비용,효용\n검,10,10\n창,10,10\n도끼,10,15\n")
        self.assertIn("도끼: 중앙값의 1.50배  강함", text)

    def test_winrate_prints_interval(self):
        self.assertIn("판단 불가", self.run_cli("winrate", "7", "10"))
