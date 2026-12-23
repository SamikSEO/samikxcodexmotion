"""Rank Lemo style data locally. No project text leaves the machine."""
from integrate import HOME, ROOT, SOURCES, ALL
import argparse, json, re, sys
from set_catalog import select, CARDS, LOOKS

# These lighting and staging suggestions are original Samik direction.
PROFILES = {
"paper-lantern": ("snow winter cold frost christmas train farewell station candle candlelight lamp lantern night village", "Contrast small warm practicals with cool ambient fill. Separate the foreground sill, acting plane and distant street.", "Muffled wind, one close practical sound."),
"urban-sketch": ("street town alley rain rainy market architecture courtyard townscape shop exterior", "Use a soft side key, muted masonry and one wet highlight. Keep a clear route from the doorway to the foreground.", "Distant steps and water off a gutter."),
"ink-wash": ("mountain mist river fog lake solitude peaceful meditation quiet", "Layer low-contrast ridges behind a dark foreground edge. Reserve the strongest value change for the eyes.", "Wind in reeds, long pockets of quiet."),
"city-symphony": ("crowd rush traffic urban city subway metro neon commute cityscape", "Use receding pools of street light and layered crossings. Hold the actor against a quieter midtone.", "Pass-by sound crossing a continuous city bed."),
"firefly-pointillism": ("forest stars fireflies wonder magic enchanted woods night garden", "Keep tree trunks dark against soft depth haze. Motivate isolated glints and a restrained rim on the face.", "Leaves at different distances and a single insect pulse."),
"backrooms": ("horror dread uncanny eerie corridor abandoned thriller fear isolation", "Let a practical fall off into an empty doorway. Frame negative space beyond the subject and retain eye detail.", "A steady mechanical hum interrupted by a single footstep."),
"watercolor": ("morning family childhood home spring gentle tender hopeful mother daughter memory countryside", "Use diffuse window light, warm reflected fill and a clear silhouette against a softly receding background.", "Close fabric, a quiet room and a distant bird."),
"impasto": ("workshop carpenter wood carpenter artisan bread bakery moral poverty sacrifice guilt regret historical repair craftsman", "Rake a soft window key across worn surfaces. Preserve knuckle shape and skin detail with reflected fill. Put the consequential prop on a clear work plane.", "Room tone, tool contact and a pause before the decision."),
"shadow-puppet": ("secret betrayal suspense lie hidden mystery silhouette", "Use a motivated backlight and a narrow eye reflection. Reveal the cause of a shadow within the shot.", "A faint movement beyond the frame and close breathing."),
"double-exposure": ("loss grief memories dream dreams flashback nostalgia", "Repeat one location from the same axis. Change reflected colour and focus distance to distinguish memory.", "Carry one familiar sound across the transition."),
"precise-mechanism": ("watch gear machine clock mechanism engineering product macro", "Set a grazing strip reflection on machined edges. Show contact and clearance along the moving axis.", "Distinct mechanical onset and a short decay."),
"cel-anime-80s": ("science spaceship futuristic robot future space cyberpunk", "Balance a cold distant source with local instrument spill. Keep an unobstructed horizon and readable hands.", "Filtered ventilation and sparse instrument ticks.")
}
def words(s):
    return set(re.findall(r"[a-z0-9]+",s.lower()))-set("a an and or with of on in the for to from by his her is as it at into".split())

def choose(brief, preferred=None, place=None, look=None):
    cards=json.loads((ROOT/"assets/lemo/catalogue.json").read_text("utf8"))
    tokens=words(brief)
    scored=[]
    for card in cards:
        slug=card["slug"]
        if slug=="living-screencast":
            continue
        tags,light,sound=PROFILES.get(slug,("","",""))
        direct=tokens & words(tags)
        title=tokens & words(card["en"]+" "+slug)
        extras=tokens & words(" ".join(card["uses"])+" "+card["line"])
        score=5*len(direct)+2*len(title)+min(3,len(extras))
        if preferred==slug:
            score+=1000
        scored.append((score,slug,card,sorted(direct|title|extras)))
    if preferred and not any(r[1]==preferred for r in scored):
        raise ValueError("Unknown or excluded style slug")
    scored.sort(key=lambda r:(-r[0],r[1]))
    if scored[0][0]==0:
        scored=[next(r for r in scored if r[1]==s) for s in ("impasto","watercolor","urban-sketch")]
    mood=next((r[1] for r in scored if r[1] in PROFILES and r[0]>0),"impasto")
    out=[]
    for score,slug,card,hits in scored[:3]:
        local=HOME/"lemo-opuscar/styles"/slug/"poster.jpg"
        rev=SOURCES["lemo-opuscar"][1]
        out.append(dict(style=slug,title=card["en"],matches=hits,scene=card["line"],
                        reference=str(local) if local.is_file() else
                        f"https://github.com/lemomo-ai/lemo-opuscar/blob/{rev}/styles/{slug}/poster.jpg"))
    return dict(source="Lemo-Opuscar style.json metadata, Lemomo (LemoLab)",candidates=out,
                physical_set=select(brief,place,look),
                ambience_anchor=mood,lighting_and_blocking=PROFILES[mood][1],sound=PROFILES[mood][2],
                fallback=scored[0][0]==0,review="Inspect fit and rights. Preserve the requested geography, time, weather, cast and 3D medium.")
if __name__=="__main__":
    if hasattr(sys.stdout,"reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("brief",help="English story, place, time, mood and physical cues")
    ap.add_argument("--style",help="Approved Lemo slug")
    ap.add_argument("--place",choices=sorted(CARDS))
    ap.add_argument("--look",choices=LOOKS)
    ap.add_argument("--need",nargs="+",choices=ALL,default=[])
    a=ap.parse_args()
    result=choose(a.brief,a.style,a.place,a.look)
    # Only explicit technical requirements should select production runtimes.
    result["production_tools"]=list(dict.fromkeys(["shots","opus",*a.need]))
    result["after_upload"]=["scripts/fallback.py",*result["production_tools"]]
    print(json.dumps(result,ensure_ascii=False,indent=2))
