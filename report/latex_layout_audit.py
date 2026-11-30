#!/usr/bin/env python3
"""Geometric layout audit of a compiled PDF. Exit 1 if any ERROR remains.
Usage: python3 latex_layout_audit.py doc.pdf [--log doc.log] [--json out.json]"""
import argparse, json, re, subprocess, sys, xml.etree.ElementTree as ET
from collections import Counter, defaultdict

def page_boxes(pdf):
    raw = subprocess.run(["pdftohtml","-xml","-i","-nodrm","-stdout",pdf],
                         capture_output=True).stdout
    xml = raw.decode("utf-8", errors="replace")
    xml = re.sub(r"&(?!(amp|lt|gt|quot|apos);)", "&amp;", xml)
    root = ET.fromstring(xml); fonts = {}; pages = []
    for pg in root.iter("page"):
        for fs in pg.iter("fontspec"):
            fonts[fs.get("id")] = {"size": float(fs.get("size",0)),
                "family": re.sub(r"^[A-Z]{6}\+", "", fs.get("family","")),
                "color": fs.get("color","#000000")}
        items = []
        for tx in pg.iter("text"):
            txt = "".join(tx.itertext()).strip()
            if not txt: continue
            f = fonts.get(tx.get("font"), {"size":0,"family":"","color":"#000000"})
            items.append({"top":float(tx.get("top")), "left":float(tx.get("left")),
                "w":float(tx.get("width")), "h":float(tx.get("height")),
                "bold": tx.find("b") is not None, "text": txt, **f})
        items.sort(key=lambda i:(i["top"], i["left"]))
        pages.append({"num":int(pg.get("number")), "h":float(pg.get("height")),
                      "w":float(pg.get("width")), "items":items})
    return pages

def classify(pages):
    fam=Counter(); col=Counter(); size=Counter()
    for p in pages:
        for i in p["items"]:
            fam[i["family"]]+=len(i["text"]); col[i["color"]]+=len(i["text"])
            size[round(i["size"])]+=len(i["text"])
    body_family=fam.most_common(1)[0][0]; body_size=size.most_common(1)[0][0]
    body_color=col.most_common(1)[0][0]
    # Running head/foot: extreme top or bottom strip of the PAGE, plus visually
    # distinct or repeated. NEVER by y-recurrence alone -- section headings
    # recur at similar heights and would be swallowed.
    page_h=max(p["h"] for p in pages)
    top_strip, bot_strip = 0.055*page_h, 0.93*page_h
    texts=defaultdict(set)
    for p in pages:
        for i in p["items"]: texts[i["text"]].add(p["num"])
    repeated={t for t,pg in texts.items() if len(pg)>=max(3,len(pages)*0.6)}
    def is_chrome(it):
        if not (it["top"]<top_strip or it["top"]>bot_strip): return False
        return (it["color"]!=body_color or it["text"] in repeated
                or re.fullmatch(r"[ivxlcdm\d]+", it["text"].lower()) is not None)
    tops=[];bots=[];lefts=[]
    for p in pages:
        for i in p["items"]:
            if is_chrome(i): continue
            tops.append(i["top"]); bots.append(i["top"]+i["h"]); lefts.append(i["left"])
    block={"top":min(tops),"bottom":max(bots),"left":min(lefts)}
    block["height"]=block["bottom"]-block["top"]
    return {"body_family":body_family,"body_size":body_size,
            "body_color":body_color,"is_chrome":is_chrome,"block":block}

def is_heading(it, meta):
    if meta["is_chrome"](it): return False
    diff = meta["body_family"].lower() not in it["family"].lower()
    bigger = it["size"] > meta["body_size"]+0.5
    return (diff and it["bold"]) or (it["bold"] and bigger)

def audit(pdf, logfile=None, bottom_band=0.80, min_lines_after=2,
          max_bottom_gap=0.14, widow_ratio=0.55):
    pages=page_boxes(pdf); meta=classify(pages); blk=meta["block"]; out=[]
    def add(lvl,code,pg,msg,hint=""):
        out.append({"level":lvl,"code":code,"page":pg,"message":msg,"hint":hint})
    widths=[i["w"] for p in pages for i in p["items"]
            if not meta["is_chrome"](i) and not is_heading(i,meta)]
    maxw=max(widths) if widths else 1
    for pi,p in enumerate(pages):
        body=[i for i in p["items"] if not meta["is_chrome"](i)]
        if not body: continue
        last_page = (pi==len(pages)-1)
        for idx,it in enumerate(body):
            if not is_heading(it,meta): continue
            rel=(it["top"]-blk["top"])/blk["height"]
            after=[b for b in body[idx+1:] if not is_heading(b,meta)]
            if len(after)<min_lines_after:
                add("ERROR","HEADING_STRANDED",p["num"],
                    f'heading "{it["text"][:58]}" has only {len(after)} line(s) under '
                    f'it ({rel:.0%} down)', "nobottomtitles*, or \\needspace")
            elif rel>=bottom_band and len(after)<min_lines_after+2:
                add("WARN","HEADING_LOW",p["num"],
                    f'heading "{it["text"][:58]}" sits {rel:.0%} down with '
                    f'{len(after)} line(s) under it', "raise \\bottomtitlespace")
        used=max(i["top"]+i["h"] for i in body)
        gap=(blk["bottom"]-used)/blk["height"]
        if not last_page and gap>max_bottom_gap:
            add("ERROR" if gap>max_bottom_gap+0.08 else "WARN", "SHORT_PAGE",
                p["num"], f"page ends {gap:.0%} above the bottom margin",
                "make the table breakable (xltabular) or let it float")
        if pi>0:
            first=body[0]
            bullet=first["text"][:1] in "•●▪"
            urlish="://" in first["text"] or first["text"].count("/")>=2
            if (not is_heading(first,meta) and not bullet and not urlish
                    and first["w"]<widow_ratio*maxw):
                nxt=body[1] if len(body)>1 else None
                if nxt is None or is_heading(nxt,meta) or nxt["top"]-first["top"]>1.6*first["h"]:
                    add("WARN","WIDOW",p["num"],
                        f'page opens with a short final line: "{first["text"][:55]}"',
                        "\\widowpenalty=10000")
        if not last_page and len(body)>=2:
            last,prev=body[-1],body[-2]
            if not is_heading(last,meta) and not is_heading(prev,meta):
                indent=last["left"]-blk["left"]
                prev_short=(prev["left"]+prev["w"])<blk["left"]+0.92*maxw
                skip=(last["text"][:1] in "•-–—"
                      or "://" in last["text"] or last["text"].count("/")>=2)
                if 8<=indent<=34 and prev_short and not skip:
                    add("WARN","ORPHAN",p["num"],
                        f'page closes with a paragraph opening line: "{last["text"][:55]}"',
                        "\\clubpenalty=10000")
        if last_page and len(pages)>1:
            fill=(used-blk["top"])/blk["height"]
            if fill<0.25:
                add("INFO","SPARSE_LAST_PAGE",p["num"],f"final page only {fill:.0%} full")
    if logfile:
        try: log=open(logfile,encoding="utf-8",errors="ignore").read()
        except OSError: log=""
        for m in re.finditer(r"Overfull \\hbox \(([\d.]+)pt too wide\)", log):
            if float(m.group(1))>2.0:
                add("WARN","OVERFULL",None,f"overfull hbox {m.group(1)}pt")
        if re.search(r"Missing character", log):
            add("ERROR","MISSING_GLYPH",None,"font lacks a character",
                "use a font with the glyph, or map it via newunicodechar")
        for m in re.finditer(r"Overfull \\vbox \(([\d.]+)pt too high\)", log):
            add("ERROR","OVERFULL_VBOX",None,f"overfull vbox {m.group(1)}pt")
    rank={"ERROR":0,"WARN":1,"INFO":2}
    out.sort(key=lambda f:(rank[f["level"]], f["page"] or 0))
    return out, meta, len(pages)

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("pdf"); ap.add_argument("--log")
    ap.add_argument("--json"); ap.add_argument("--bottom-band",type=float,default=0.80)
    ap.add_argument("--min-lines-after",type=int,default=2)
    ap.add_argument("--max-bottom-gap",type=float,default=0.14)
    a=ap.parse_args()
    f,meta,n=audit(a.pdf,a.log,a.bottom_band,a.min_lines_after,a.max_bottom_gap)
    c=Counter(x["level"] for x in f)
    print(f"{a.pdf}: {n} pages | body {meta['body_family']} {meta['body_size']}pt")
    print(f"ERROR {c['ERROR']}  WARN {c['WARN']}  INFO {c['INFO']}\n")
    for x in f:
        print(f"  [{x['level']:5s}] {('p%s'%x['page']) if x['page'] else 'log':>4s} "
              f"{x['code']}: {x['message']}")
        if x["hint"]: print(f"                 fix: {x['hint']}")
    if a.json: json.dump(f, open(a.json,"w"), indent=2)
    sys.exit(1 if c["ERROR"] else 0)

if __name__=="__main__": main()
