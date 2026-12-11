import sys,re,pathlib
from playwright.sync_api import sync_playwright
src=pathlib.Path(sys.argv[1]).resolve(); out=pathlib.Path(sys.argv[2]); 
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1120,"height":900},device_scale_factor=2)
    pg.goto(src.as_uri()); pg.click("#btn-zh"); pg.wait_for_timeout(600)
    pg.add_style_tag(content=".toc{display:none!important} details{display:none!important} html{scroll-behavior:auto!important}")
    pg.evaluate("document.getElementById('btn-zh').parentElement.style.display='none'")
    pg.wait_for_timeout(300)
    info=pg.evaluate("""()=>{
      const els=[...document.querySelectorAll('.wrap .part, .wrap h2')]; const res=[]; let pend=null;
      const Y=e=>e.getBoundingClientRect().top+window.scrollY;
      for(const e of els){ if(e.className==='part'){pend=Y(e);continue;}
        const n=e.querySelector('.n'); if(!n) continue;
        res.push({n:n.textContent,t:e.querySelector('.zh').textContent,y:(pend!==null?pend:Y(e)),hy:Y(e)}); pend=null;}
      return {secs:res,H:document.documentElement.scrollHeight,W:document.documentElement.clientWidth}; }""")
    secs=info["secs"]; H=info["H"]
    for i,s in enumerate(secs):
        y0=0 if i==0 else s["y"]-18; y1=(secs[i+1]["y"]-18) if i+1<len(secs) else H
        name="%s-%s.png"%(s["n"],re.sub(r'[\\/:*?"<>|\s]+','',s["t"]))
        pg.screenshot(path=str(out/name),full_page=True,clip={"x":0,"y":max(0,y0),"width":info["W"],"height":y1-max(0,y0)})
        print(name,int(y1-y0))
    b.close()
