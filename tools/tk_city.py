# こもれび市の地図（世界地図）を作る。記号：~ 川  . 原っぱ（魔物が出る）  T 木・林（通れない）  = 道  B 橋
# 北西＝商店街（ライフプラン・リスク管理）、北東＝駅前の金融街（金融・税金）、南西＝住宅地（不動産）、南東＝古い屋敷町（相続）
W, H = 32, 28
# 地区（町）の入り口の位置
CITY = dict(
    hq=(6, 5), A2=(3, 3), B1=(10, 2), B2=(13, 5),
    C1=(19, 3), C2=(23, 2), D1=(28, 3), D2=(23, 9),
    E1=(4, 18), E2=(9, 21),
    F1=(20, 19), F2=(27, 24),
)
# 道（つなぐ順の点のリスト）
ROADS = [
    [(1, 6), (30, 6)],            # 北の大通り（東西）
    [(1, 15), (30, 15)],          # 川ぞいの通り（東西）
    [(16, 1), (16, 26)],          # 中央通り（南北）
    [(6, 6), (6, 15)], [(3, 6), (3, 3)], [(10, 6), (10, 2)], [(13, 6), (13, 5)],
    [(19, 6), (19, 3)], [(23, 6), (23, 2)], [(28, 6), (28, 3)], [(23, 6), (23, 9)],
    [(6, 15), (6, 21)], [(6, 18), (4, 18)], [(6, 21), (9, 21)],
    [(16, 19), (20, 19)], [(16, 22), (27, 22)], [(27, 22), (27, 24)],
]
RIVER_Y = 16  # 川（東西）。道が横切るところは橋
REST = [(8, 13), (21, 13), (11, 18), (22, 25)]  # ベンチ（ひと休み）


def build():
    g = [['.'] * W for _ in range(H)]
    for x in range(W): g[0][x] = g[H - 1][x] = 'T'
    for y in range(H): g[y][0] = g[y][W - 1] = 'T'
    # 林（決まった模様）
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if (x * 7 + y * 11) % 13 == 0: g[y][x] = 'T'
    for x in range(W): g[RIVER_Y][x] = '~'
    def line(a, b):
        (x0, y0), (x1, y1) = a, b
        x, y = x0, y0
        pts = [(x, y)]
        while x != x1: x += 1 if x1 > x else -1; pts.append((x, y))
        while y != y1: y += 1 if y1 > y else -1; pts.append((x, y))
        return pts
    for r in ROADS:
        for a, b in zip(r, r[1:]):
            for x, y in line(a, b): g[y][x] = 'B' if g[y][x] == '~' else '='
    # 道ぞいに家（R：通れない建物）を建てて、町らしくする
    for y in range(2, H - 2):
        for x in range(2, W - 2):
            if g[y][x] == '.' and (x * 3 + y * 5) % 4 == 0 and any(g[y + b][x + a] == '=' for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                g[y][x] = 'R'
    for x, y in list(CITY.values()) + REST:
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                if g[y + dy][x + dx] in 'TR': g[y + dy][x + dx] = '.'
    return g


if __name__ == '__main__':
    g = build()
    for k, (x, y) in CITY.items(): g[y][x] = '@'
    for x, y in REST: g[y][x] = 's'
    print('\n'.join(''.join(r) for r in g))
