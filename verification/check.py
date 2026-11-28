"""Fast exact enumeration and independent check of the recorded outputs."""
from ast import literal_eval
from pathlib import Path
import re

from columns import count as column_count
from planes import count as plane_count

ROOT = Path(__file__).resolve().parents[1]
ORDERS = range(1, 6)
EXPECTED = [1, 2, 35, 62858, 431712278366]


def check():
    column_receipt = (ROOT / 'receipts/columns.txt').read_text().splitlines()
    if column_receipt != [*map(str, EXPECTED), 'PASS']:
        raise ValueError('column receipt differs')
    plane_receipt = (ROOT / 'receipts/planes.txt').read_text().splitlines()
    threshold_receipt = (ROOT / 'receipts/thresholds.txt').read_text().splitlines()
    if len(plane_receipt) != 5 or len(threshold_receipt) != 5:
        raise ValueError('incomplete receipt')
    for n, expected in zip(ORDERS, EXPECTED):
        observed, layers = plane_count(n)
        order, total, layer_text = plane_receipt[n-1].split(' ', 2)
        if (int(order), int(total), literal_eval(layer_text)) != (n, observed, layers):
            raise ValueError(f'plane receipt differs at {n}')
        if observed != expected or column_count(n) != expected:
            raise ValueError(f'enumeration differs at {n}')
        line = threshold_receipt[n-1]
        fields = re.fullmatch(r'(\d+) (\d+) (\d+) CacheInfo\(.*\)', line)
        if not fields or list(map(int, fields.groups())) != [n, [0,1,8,36,112][n-1], expected]:
            raise ValueError(f'threshold receipt differs at {n}')
        print(f'order {n}: {observed:,}', flush=True)


if __name__ == '__main__':
    check()
