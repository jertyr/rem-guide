"""Rebuild the sidebar nav in every page that has one. Usage: nav.py <repo dir>
Edit NAV below, run, done. Keeps each page's active item (child printables keep their parent)."""
import re,sys,glob,os
NAV=[("about.html","Home"),("pre-construction.html","Site Setup"),("jobsite-protection.html","Jobsite Protection"),("safety.html","Safety"),
("excavation.html","Excavation"),("footings.html","Footings"),("foundations.html","Foundations"),("backfill-and-final-grade.html","Backfill & Grade"),("flatwork-concrete.html","Flatwork"),
("demolition.html","Demolition"),("hazardous-materials.html","Hazardous Materials"),("remediation.html","Remediation"),("framing.html","Framing"),
("decks.html","Decks"),("fireblocking-and-draftstopping.html","Fireblocking"),("windows.html","Windows"),("exterior-doors.html","Exterior Doors"),
("roofing.html","Roofing"),("masonry.html","Masonry"),("siding-and-trim.html","Siding & Trim"),("gutters.html","Gutters"),("pre-trade-checklist.html","Pre-Trade"),
("mechanical-rough-install.html","HVAC"),("plumbing-rough-install.html","Plumbing"),("electrical-rough-install.html","Electrical"),
("air-sealing.html","Air Sealing"),("insulation.html","Insulation"),("drywall.html","Drywall"),("flooring.html","Flooring"),("tile.html","Tile"),
("cabinets.html","Cabinets"),("countertops.html","Countertops"),("painting.html","Painting"),("interior-trim.html","Interior Trim"),("stairs.html","Stairs"),("appliances.html","Appliances"),
("trade-finishes.html","Trade Finishes"),("shower-glass.html","Shower Glass"),("closeout.html","Closeout"),
("resources.html","Resources"),("products.html","Products"),("wage-calculator.html","Wage Calculator")]
# pages with no active item in their own nav: say which nav item they belong under
PARENT={"decks.html":"decks.html","trade-inspection-checklist.html":"pre-trade-checklist.html","stair-parts-order-sheet.html":"stairs.html"}
def render(active,indent):
    out=["<nav>",indent+"    <ul>"]
    for href,label in NAV:
        label=label.replace("&","&amp;")
        if href==active: out.append(indent+'        <li class="nav-item active-section"><a href="%s" class="active">%s</a></li>'%(href,label))
        else: out.append(indent+'        <li class="nav-item"><a href="%s">%s</a></li>'%(href,label))
    out+= [indent+"    </ul>",indent+"</nav>"]
    return "\n".join(out)
def fix(path):
    s=open(path,encoding="utf-8").read()
    m=re.search(r'([ \t]*)<nav>(.*?)</nav>',s,re.S)
    if not m: return False
    a=re.search(r'<a href="([^"]+)" class="active">',m.group(2))
    base=os.path.basename(path)
    active=a.group(1) if a else PARENT.get(base,base)
    if base in PARENT: active=PARENT[base]
    new=m.group(1)+render(active,m.group(1))
    s2=s[:m.start()]+new+s[m.end():]
    if s2!=s: open(path,"w",encoding="utf-8").write(s2)
    return True
if __name__=="__main__":
    n=0
    for f in sorted(glob.glob(os.path.join(sys.argv[1],"*.html"))): n+=fix(f)
    print("nav rebuilt in",n,"files")
