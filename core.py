"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math,statistics

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)


def frame_rows(rows, size=None, limit=1800):
    rows=sequence(rows,limit)
    if not rows: raise ValueError("empty frames")
    if not isinstance(rows[0],list): raise ValueError("invalid frame")
    n=len(rows[0]) if size is None else size
    if not 1<=n<=65536: raise ValueError("invalid frame size")
    if n*len(rows)>2000000: raise ValueError("too many pixels")
    for f in rows:
        if not isinstance(f,list) or len(f)!=n or any(type(x) is not int or not 0<=x<=255 for x in f):
            raise ValueError("invalid pixels")
    return rows

def pcm(s):
    if not isinstance(s,list) or not 1<=len(s)<=1440000 or any(type(x) is not int or not -32768<=x<=32767 for x in s):
        raise ValueError("invalid PCM")
    return s
def audit(d):
    w=integer(d["width"],1,20000); h=integer(d["height"],1,20000)
    sw=integer(d["sample_width"],2,256); sh=integer(d["sample_height"],2,256)
    p=frame_rows([d["pixels"]],sw*sh)[0]
    edges=[abs(p[y*sw+x]-p[y*sw+x-1]) for y in range(sh) for x in range(1,sw)]
    edges += [abs(p[y*sw+x]-p[(y-1)*sw+x]) for y in range(1,sh) for x in range(sw)]
    spread=statistics.pstdev(p); contrast=statistics.fmean(edges)
    issues=[]
    if w<1280 or h<720: issues.append("below_configured_hd_target")
    if abs(w/h-16/9)>0.03: issues.append("aspect_ratio")
    if spread<20: issues.append("low_luminance_spread")
    if contrast<5: issues.append("low_edge_contrast")
    return {"needs_review":bool(issues),"issues":issues,"luminance_std":spread,"edge_contrast":contrast}

from media_io import decode_frames,decode_audio,probe,ffjson,local_file

def from_media(path,reference=None):
    info=probe(path)
    v=next(x for x in info["streams"] if x.get("codec_type")=="video")
    f=decode_frames(path,96,54,max_frames=1)[0]
    return {"width":v["width"],"height":v["height"],"sample_width":96,"sample_height":54,"pixels":f}
