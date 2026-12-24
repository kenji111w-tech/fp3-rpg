# 「正解だけ長い」の直し：{問題ID: [不正解を元の順に]} の JSON を tools/*.py の問題の元に当てる。
# 問題文の先頭40字（改行まで）が出てくる場所を順に見て、その後ろ1500字の中に元の不正解がすべてそろう場所だけを書きかえる。
import json, sys, glob
NEW = json.load(open(sys.argv[1]))
Q = {q['id']: q for q in json.load(open('data/questions.json'))['questions']}
files = {f: open(f).read() for f in glob.glob('tools/*.py')}
for qid, newd in NEW.items():
    q = Q[qid]; key = q['question'][:40].split('\n')[0]
    olds = [c for i, c in enumerate(q['choices']) if i != q['answer']]
    assert len(olds) == len(newd), qid
    done = False
    for f, t in files.items():
        pos = t.find(key)
        while pos >= 0 and not done:
            seg = t[pos:pos + 1500]
            if all(("'" + o + "'") in seg or ('"' + o + '"') in seg for o in olds):
                for o, n in zip(olds, newd):
                    qt = "'" if ("'" + o + "'") in seg else '"'
                    seg = seg.replace(qt + o + qt, qt + n + qt, 1)
                files[f] = t[:pos] + seg + t[pos + 1500:]; done = True
            pos = t.find(key, pos + 1)
        if done: break
    if not done: print('NOTFOUND', qid)
for f, t in files.items(): open(f, 'w').write(t)
