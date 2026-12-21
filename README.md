# Airport Distance Calculator

机场直线距离计算器：输入两个机场三字代码，算出大圆距离（公里/英里）。

## Usage

No dependencies; Python 3.10+.

    python3 airport_distance.py HKG MAD
    python3 airport_distance.py MAN PVG

    HKG (Hong Kong) -> MAD (Madrid Barajas)
    Great-circle distance: 10,506 km (6,528 miles)

Includes 24 major airports across China, Europe, the Middle East, Asia,
North America and Australia. Contributions adding more airports are
welcome — coordinates go in the `AIRPORTS` table.

## Tests

    python3 -m unittest test_airport_distance

## License

MIT
