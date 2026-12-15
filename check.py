"""Verify the frozen baseline from the repository root without editing tracked files."""
from pathlib import Path
import csv, gzip, hashlib, json, shutil, subprocess, sys, tempfile
if not __debug__:
    raise SystemExit("Run without -O so scientific assertions stay on.")
root=Path(__file__).resolve().parent
src=root/'benchmark'
def rows(file):
    with file.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
combo=(src/'Inspect.html').exists()
with tempfile.TemporaryDirectory(prefix='mlm3-') as tmp:
    staged=Path(tmp)/'benchmark'
    shutil.copytree(src,staged)
    if combo:
        table=staged/'evidence/atoms/results/ladder/predictions.csv'
        with gzip.open(str(table)+'.gz','rb') as stored,table.open('xb') as f:
            shutil.copyfileobj(stored,f)
        expected=json.loads((staged/'Files.json').read_bytes())[table.relative_to(staged).as_posix()]
        assert digest(table)==expected
        frames=rows(staged/'evidence/atoms/results/experimental/frames.csv')
        r=next(v for v in frames if v['image_id'].endswith('00003-original'))
        assert round(float(r['f1']),3)==.899
        assert int(r['raw_edges'])-int(r['shared_edges'])==7
        assert len(frames)==10 and sum(int(v['raw_edges'])-int(v['shared_edges'])for v in frames)==32
        print('Frame 03: 7 of 47 original spacings lost. Ten frames: 32 losses.',flush=True)
    else:
        results=rows(staged/'Paired outcomes.csv')
        for mode in ('open','clamp'):
            for baseline in ('actor','retry'):
                r=[x for x in results if x['condition']==mode and x['compared_to']==baseline]
                assert len(r)==len({(x['volume_id'],x['start_iz'],x['start_ix'],x['start_iy'])for x in r})==512
                left=sum(x['baseline_result']=='success'for x in r)
                right=sum(x['reversal_result']=='success'for x in r)
                assert left==(350 if mode=='clamp'and baseline=='actor'else 429)
                assert right==(434 if mode=='clamp'else 429)
                if mode=='open':assert all(x['baseline_result']==x['reversal_result']for x in r)
        print('512 starts: 350/429/434 correct under clamp and 429 for each under margin.',flush=True)
    subprocess.run([sys.executable,'-I','-B','-X','utf8','verify.py'],cwd=staged,check=True)
print('Verified the archived benchmark in a temporary working copy.')
