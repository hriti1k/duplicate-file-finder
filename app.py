import argparse,hashlib,os,json
from pathlib import Path
from collections import defaultdict

def digest(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
def find(root):
    sizes=defaultdict(list);groups=defaultdict(list)
    for directory,_,files in os.walk(root,followlinks=False):
        for n in files:
            p=Path(directory)/n
            if p.is_symlink() or not p.is_file():continue
            try:sizes[p.stat().st_size].append(p)
            except OSError:continue
    for same in sizes.values():
        if len(same)<2:continue
        for p in same:
            try:groups[digest(p)].append(str(p))
            except OSError:continue
    return sorted([sorted(g) for g in groups.values() if len(g)>1])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder');a=p.parse_args();print(json.dumps(find(a.folder),indent=2))
