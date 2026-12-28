"""Recompute the marker table from displayed values using Python 3."""
import csv
from math import log10, isclose
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'

def derive(db, z, z0=50):
    mag = 10 ** (db / 20)
    if not 0 <= mag < 1:
        raise ValueError('Expected passive, finite VSWR')
    # The impedance is rounded on the instrument, so this is a check, not a replacement.
    check = 20 * log10(abs((z - z0) / (z + z0)))
    return mag, (1 + mag) / (1 - mag), 100 * mag**2, check

def main():
    with (DATA / 'markers.csv').open(encoding='utf-8') as f:
        readings = list(csv.DictReader(f))
    assert len({(r['photo'],r['marker']) for r in readings}) == len(readings) == 16
    samples = [r for r in readings if r['photo'] == '21']
    assert len(samples) == 4
    with (DATA / 'derived.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['marker','mhz','s11_db','gamma_abs','vswr','reflected_pct','s11_from_z_db',
                    'lowest_display_db','highest_display_db'])
        for r in samples:
            db = float(r['s11_db'])
            z = complex(float(r['r_ohm']),float(r['x_ohm']))
            mag, vswr, ref, check = derive(db,z)
            assert isclose(db,check,abs_tol=0.02), (r, check)
            group = [float(a['s11_db']) for a in readings if a['mhz']==r['mhz']]
            assert len(group)==4
            w.writerow([r['marker'],r['mhz'],r['s11_db'],f'{mag:.5f}',f'{vswr:.2f}',f'{ref:.2f}',
                        f'{check:.3f}',f'{min(group):.2f}',f'{max(group):.2f}'])
    print((DATA / 'derived.csv').read_text(encoding='utf-8'), end='')

if __name__ == '__main__':
    main()
