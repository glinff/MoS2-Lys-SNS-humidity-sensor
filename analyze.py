"""Extract optics.zip beside this file and run python analyze.py (Python 3.9+)."""
import csv
from bisect import bisect_left
from math import log10
from pathlib import Path
from statistics import mean, stdev

DATA = Path(__file__).resolve().parent / "optics"
RH = list(range(30, 100, 10))


def rows(pattern):
    file, = DATA.glob(pattern + ".csv")
    with file.open(encoding="utf-8-sig", newline="") as f:
        data = csv.reader(f)
        next(data)
        return [[float(v) if v else None for v in row] for row in data]


def readout(pattern, wavelength=1533.08):
    scan = rows(pattern)
    wl = [r[0] for r in scan]
    if not (wl[0] <= wavelength <= wl[-1]):
        raise ValueError("Readout wavelength outside measured band")
    i = bisect_left(wl, wavelength)
    if wl[i] == wavelength:
        return scan[i][1:]
    w = (wavelength - wl[i-1]) / (wl[i] - wl[i-1])
    return [x + w*(y-x) for x,y in zip(scan[i-1][1:], scan[i][1:])]


def models(transmission_db, g=60, signal_efficiency=0.8088, reference=0.788):
    # Net power transmissions t and reference include the respective detector losses.
    t = signal_efficiency * 10**(transmission_db/10)
    z = 1-t
    eq6 = (2*g*(g-1)*z*z - g*z + 1) / (2*g - 1 - g*z)
    dual = 1 + 2*(g-1)*(g*(t-reference)**2-reference**2)/(g*t+(g-1)*reference)
    return z, 10*log10(eq6), 10*log10(dual)


def main():
    cycles = {key: [readout(f"Fig05*_{key}_cycle{i}_*") for i in (1,2,3)]
              for key in ("up", "down")}
    print("Fig. 5 / Table S1: RH(%), mean up, sample SD, mean down, sample SD, up-down (dB)")
    for k, rh in enumerate(RH):
        up, down = ([s[k] for s in cycles[key]] for key in ("up","down"))
        print(rh, *(f"{v:.5f}" for v in (mean(up),stdev(up),mean(down),stdev(down),mean(up)-mean(down))))
    print("Fig. S10 / Tables S4, S6: sweep, RH(%), signal loss fraction, Eq. 6 (dB), two-arm model (dB)")
    for j, scan in enumerate(cycles["up"], 1):
        for rh, trans in zip(RH, scan):
            print(j, rh, *(f"{v:.6f}" for v in models(trans)))
    print("Figs. 7 and 8: noise-power changes (dB) along the measured RH direction")
    for panel, start, end in (("07a",80,90),("07b",90,80),("08a",80,90),("08b",90,80)):
        points = {rh: vals for rh,*vals in rows("Fig"+panel+"*")}
        changes = [points[end][i]-points[start][i] for i in (0,1)]
        print(panel, start, end, "twin %.4f, classical %.4f" % tuple(changes))
        if panel.startswith("07"):
            assert all(abs(a-b-dids)<1e-7 for a,b,dids in points.values())
        # With fixed attenuation the source difference is not the measured DIDS.
    _, diff, sql, _ = zip(*rows("FigS06c*"))
    def mw(dbm):
        return mean(10**(p/10) for p in dbm)
    print("Fig. S6c: ratio of mean linear powers (dB):",round(10*log10(mw(diff)/mw(sql)),4))
    x,y = zip(*rows("FigS06d*"))
    xm,ym = mean(x),mean(y)
    sxx = sum((v-xm)**2 for v in x)
    a = sum((u-xm)*(v-ym) for u,v in zip(x,y))/sxx
    b = ym-a*xm
    residual = sum((a*u+b-v)**2 for u,v in zip(x,y))
    r2 = 1-residual/sum((v-ym)**2 for v in y)
    print(f"Fig. S6d: slope {a:.7g} mW/uW, intercept {b:.7g} mW, R^2 {r2:.6f}")
    print("Fig. S7: day and 80%-30% RH transmission span (dB)")
    for day, wl, first, *rest in rows("FigS07*"):
        print(int(day),round(rest[-1]-first,4))
    print("Fig. S11: inlet setting, transmission at 22, 30, 35, 40 C (dB)")
    for inlet in ("WD","WC","WG"):
        print(inlet, *(readout(f"FigS11_{inlet}_*_{t}C")[0] for t in (22,30,35,40)))


if __name__ == "__main__":
    main()
