#!/usr/bin/env python3
"""게임 밸런스 계산 도구 (표준 라이브러리만 사용).

  balance.py mix 상성표.csv            가위바위보식 상성의 최적 사용 비율
  balance.py curve 요소.csv            비용 대비 효용이 튀는 요소 찾기
  balance.py winrate 이긴판 전체판      승률이 기대값과 다른지, 판 수가 충분한지
"""
import argparse
import csv
from fractions import Fraction
from math import sqrt
from statistics import median


def optimal_mix(payoff):
    """내가 얻는 점수표(행=내 선택, 열=상대 선택, 제로섬)의 최적 비율과 기대 점수."""
    shift = 1 - min(min(row) for row in payoff)
    rows, cols = len(payoff), len(payoff[0])
    table = [
        [Fraction(v) + Fraction(shift) for v in row]
        + [Fraction(int(i == j)) for j in range(rows)]
        + [Fraction(1)]
        for i, row in enumerate(payoff)
    ]
    goal = [Fraction(-1)] * cols + [Fraction(0)] * (rows + 1)
    basis = [cols + i for i in range(rows)]
    while any(v < 0 for v in goal[:-1]):
        enter = next(j for j, v in enumerate(goal[:-1]) if v < 0)
        leave = min(
            (i for i in range(rows) if table[i][enter] > 0),
            key=lambda i: (table[i][-1] / table[i][enter], basis[i]),
        )
        pivot = table[leave][enter]
        table[leave] = [v / pivot for v in table[leave]]
        for i in range(rows):
            if i != leave:
                table[i] = _eliminate(table[i], table[leave], enter)
        goal = _eliminate(goal, table[leave], enter)
        basis[leave] = enter
    total = goal[-1]
    return [v / total for v in goal[cols:cols + rows]], 1 / total - Fraction(shift)


def _eliminate(row, pivot_row, column):
    factor = row[column]
    return [v - factor * p for v, p in zip(row, pivot_row)]


def cost_curve(items, tolerance=0.2):
    """(이름, 비용, 효용) 목록 → (이름, 중앙값 대비 비율, 판정). 선형 비용 곡선을 가정한다."""
    for name, cost, benefit in items:
        if cost <= 0 or benefit <= 0:
            raise ValueError(f"{name}: 비용과 효용은 0보다 커야 합니다")
    middle = median(benefit / cost for _, cost, benefit in items)
    result = []
    for name, cost, benefit in items:
        relative = benefit / cost / middle
        verdict = "강함" if relative > 1 + tolerance else "약함" if relative < 1 - tolerance else "비슷함"
        result.append((name, relative, verdict))
    return result


def win_rate(wins, games, expected=0.5):
    """승률의 95% 구간(윌슨 방식)과 판정. 비긴 판은 빼고 센다."""
    if games <= 0 or not 0 <= wins <= games:
        raise ValueError("0 ≤ 이긴 판 ≤ 전체 판이고, 전체 판은 1 이상이어야 합니다")
    z, rate = 1.96, wins / games
    scale = 1 + z * z / games
    center = (rate + z * z / (2 * games)) / scale
    margin = z * sqrt(rate * (1 - rate) / games + z * z / (4 * games * games)) / scale
    low, high = center - margin, center + margin
    verdict = "기대보다 높음" if low > expected else "기대보다 낮음" if high < expected else "판단 불가"
    return low, high, verdict


def _read_csv(path):
    with open(path, encoding="utf-8-sig", newline="") as file:
        return [row for row in csv.reader(file) if row][1:]


def main(argv=None):
    parser = argparse.ArgumentParser(description="게임 밸런스 계산 도구")
    commands = parser.add_subparsers(dest="command", required=True)
    mix = commands.add_parser("mix", help="상성표의 최적 사용 비율")
    mix.add_argument("csv", help="첫 행은 상대 선택, 첫 열은 내 선택, 칸은 내가 얻는 점수")
    curve = commands.add_parser("curve", help="비용 대비 효용 비교")
    curve.add_argument("csv", help="열: 이름,비용,효용")
    curve.add_argument("--tolerance", type=float, default=0.2, help="비슷하다고 볼 범위 (기본 0.2)")
    rate = commands.add_parser("winrate", help="승률 판정")
    rate.add_argument("wins", type=int)
    rate.add_argument("games", type=int, help="비긴 판은 뺀 전체 판 수")
    rate.add_argument("--expected", type=float, default=0.5, help="기대 승률 (4인전이면 0.25)")
    args = parser.parse_args(argv)
    try:
        _run(args)
    except (OSError, ValueError) as error:
        parser.error(str(error))


def _run(args):
    if args.command == "mix":
        rows = _read_csv(args.csv)
        shares, value = optimal_mix([[Fraction(v) for v in row[1:]] for row in rows])
        for row, share in zip(rows, shares):
            note = "" if share else "  ← 최적 플레이에서 쓰이지 않음"
            print(f"{row[0]}: {float(share):.1%}{note}")
        print(f"기대 점수: {float(value):.3f}")
    elif args.command == "curve":
        items = [(name, float(cost), float(benefit)) for name, cost, benefit in _read_csv(args.csv)]
        for name, relative, verdict in cost_curve(items, args.tolerance):
            print(f"{name}: 중앙값의 {relative:.2f}배  {verdict}")
    else:
        low, high, verdict = win_rate(args.wins, args.games, args.expected)
        print(f"승률 {args.wins / args.games:.1%} (95% 구간 {low:.1%}~{high:.1%}), 기대 {args.expected:.1%}: {verdict}")


if __name__ == "__main__":
    main()
