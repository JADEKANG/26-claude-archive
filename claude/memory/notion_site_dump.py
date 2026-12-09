import json,urllib.request,sys
U="https://bronze-yarrow-a6c.notion.site/api/v3/loadPageChunk"
root=sys.argv[1]
blocks={}
cursor={"stack":[]};n=0
while True:
    body=json.dumps({"pageId":root,"limit":300,"cursor":cursor,"chunkNumber":n,"verticalColumns":False}).encode()
    import subprocess; r=json.loads(subprocess.run(["curl","-s","-X","POST",U,"-H","content-type: application/json","--data-binary","@-"],input=body,capture_output=True).stdout)
    for k,v in r["recordMap"].get("block",{}).items():
        val=v.get("value",{}); val=val.get("value",val)
        blocks[k]=val
    cursor=r["cursor"]; n+=1
    if not cursor["stack"] or n>30: break
def txt(b):
    t=b.get("properties",{}).get("title",[])
    return "".join(x[0] for x in t)
missing=[]
def walk(i,d=0):
    b=blocks.get(i)
    if not b: missing.append(i); return
    t=b.get("type"); s=txt(b)
    if t=="code":
        lang=b.get("properties",{}).get("language",[["" ]])[0][0]
        print("```"+lang); print(s); print("```")
    elif t=="page" and d>0: print("  "*d+f"[subpage] {s} ({i})"); return
    else:
        pre={"header":"# ","sub_header":"## ","sub_sub_header":"### ","bulleted_list":"- ","numbered_list":"1. ","to_do":"[ ] ","toggle":"> ","callout":"💡 ","quote":"| "}.get(t,"")
        if s or t not in ("text",): print("  "*d+pre+s if s else "  "*d+f"<{t}>")
    for c in b.get("content",[]) or []: walk(c,d+1 if t not in ("page","column_list","column") else d)
walk(root)
print("MISSING",len(missing),missing[:20],file=sys.stderr)
