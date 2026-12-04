import json, math, os, statistics as st


def slope(ys):
    n = len(ys)
    if n < 3:
        return 0.0
    mx = (n - 1) / 2
    my = sum(ys) / n
    den = sum((i - mx) ** 2 for i in range(n))
    if not den:
        return 0.0
    return sum((i - mx) * (y - my) for i, y in enumerate(ys)) / den


def score_game(g, rf):
    d = g["daily_visits"]
    v = g["visits"]
    age = g["days_since_release"]
    seg = d[-14:] if age > 14 else [x for x in d if x > 0] or [0]
    tf = slope([math.log(x + 5) for x in seg])
    tr = slope([math.log(x + 5) for x in d[-7:]])
    base = st.median(d[-5:]) if age > 7 else sum(d[-3:]) / 3
    peak = max(d[-6:])
    decay = d[-1] / peak if peak else 1.0
    mom = (d[-1] + d[-2]) / (d[-4] + d[-3] + 1)
    fav = g["favorites"] / max(v, 1)
    ses = g["avg_session_min"]
    stay = (0.35 + fav * 9.0) * (0.55 + ses / 28.0)
    stay = min(max(stay, 0.2), 2.2)
    if decay < 0.55:
        return -1.0
    if tr < -0.03:
        return -1.0
    if tf < 0.015 and age > 7:
        return -1.0
    if age <= 7 and mom < 0.92:
        return -1.0
    ge = min(max(tf, 0.0), 0.17) * 0.62 * rf
    if ge < 0.004:
        proj = base * 30
    else:
        proj = base * (((1 + ge) ** 30 - 1) / ge)
    need = 100000 - v
    return proj * stay * min(mom, 1.25) / need


def rank(games):
    n = max((len(g["daily_visits"]) for g in games), default=0)
    if not games or n < 4:
        return []
    tot = [sum(g["daily_visits"][k] for g in games if len(g["daily_visits"]) > k) for k in range(n)]
    drift = (sum(tot[-3:]) / 3) / max(sum(tot[:3]) / 3, 1)
    if drift < 1.08:
        cap, thr, rf = 2, 2.6, 0.35
    elif drift < 1.28:
        cap, thr, rf = 4, 0.42, 0.7
    elif drift < 1.55:
        cap, thr, rf = 8, 0.6, 1.0
    else:
        cap, thr, rf = 10, 0.4, 1.25
    cand = sorted(
        ((score_game(g, rf), g["id"]) for g in games if g["visits"] < 25000),
        reverse=True,
    )
    return [i for s, i in cand if s >= thr][:cap]


def main():
    indir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    for name in sorted(os.listdir(indir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(indir, name), "rb") as f:
            snap = json.loads(f.read().decode("utf-8-sig"))
        picks = rank(snap.get("games", []))
        out = json.dumps({"ranked": picks}, separators=(",", ":")).encode()
        with open(os.path.join(outdir, name[:-3] + ".out"), "wb") as f:
            f.write(out)


if __name__ == "__main__":
    main()
