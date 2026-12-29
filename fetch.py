import urllib.request, json, os, sys
from fontTools.ttLib import TTFont
FAM = ["poppins/Poppins-Regular.ttf","poppins/Poppins-Bold.ttf","roboto/Roboto%5Bwdth,wght%5D.ttf","oswald/Oswald%5Bwght%5D.ttf",
"playfairdisplay/PlayfairDisplay%5Bwght%5D.ttf","raleway/Raleway%5Bwght%5D.ttf","lora/Lora%5Bwght%5D.ttf","merriweather/Merriweather%5Bopsz,wdth,wght%5D.ttf",
"nunito/Nunito%5Bwght%5D.ttf","quicksand/Quicksand%5Bwght%5D.ttf","orbitron/Orbitron%5Bwght%5D.ttf","russoone/RussoOne-Regular.ttf",
"righteous/Righteous-Regular.ttf","teko/Teko%5Bwght%5D.ttf","kanit/Kanit-Regular.ttf","kanit/Kanit-Bold.ttf","firasans/FiraSans-Regular.ttf",
"josefinsans/JosefinSans%5Bwght%5D.ttf","comfortaa/Comfortaa%5Bwght%5D.ttf","fredoka/Fredoka%5Bwdth,wght%5D.ttf","titanone/TitanOne-Regular.ttf",
"specialelite/SpecialElite-Regular.ttf","pressstart2p/PressStart2P-Regular.ttf","vt323/VT323-Regular.ttf","greatvibes/GreatVibes-Regular.ttf",
"dancingscript/DancingScript%5Bwght%5D.ttf","kaushanscript/KaushanScript-Regular.ttf","satisfy/Satisfy-Regular.ttf","shrikhand/Shrikhand-Regular.ttf",
"cinzel/Cinzel%5Bwght%5D.ttf","alfaslabone/AlfaSlabOne-Regular.ttf","ultra/Ultra-Regular.ttf","monoton/Monoton-Regular.ttf",
"bungee/Bungee-Regular.ttf","bungeeinline/BungeeInline-Regular.ttf","squadaone/SquadaOne-Regular.ttf","luckiestguy/LuckiestGuy-Regular.ttf",
"caveat/Caveat%5Bwght%5D.ttf","patrickhand/PatrickHand-Regular.ttf","chewy/Chewy-Regular.ttf","sigmarone/SigmarOne-Regular.ttf",
"paytoneone/PaytoneOne-Regular.ttf","antonio/Antonio%5Bwght%5D.ttf","barlow/Barlow-Regular.ttf","barlow/Barlow-Bold.ttf","inter/Inter%5Bopsz,wght%5D.ttf"]
os.makedirs("files", exist_ok=True)
out=[]
for f in FAM:
    name=f.split("/")[1].replace("%5B","-").replace("%5D","").replace("%5B","")
    name=urllib.parse.unquote(f.split("/")[1]) if False else name
    dest="files/"+name
    if not os.path.exists(dest):
        try:
            urllib.request.urlretrieve("https://raw.githubusercontent.com/google/fonts/main/ofl/"+f, dest)
        except Exception as e:
            print("FAIL",f,e); continue
    try:
        t=TTFont(dest, fontNumber=0)
        n={x.nameID:x.toUnicode() for x in t['name'].names if x.platformID==3}
        fam=n.get(16) or n.get(1)
        out.append({"family":fam,"file":name})
    except Exception as e: print("BAD",name,e)
import urllib.parse
seen=set(); res=[]
for o in out:
    if o["family"] in seen: continue
    seen.add(o["family"]); res.append(o)
res.sort(key=lambda o:o["family"])
json.dump(res,open("families.json","w"),indent=1,ensure_ascii=False)
print(len(res)); print(", ".join(o["family"] for o in res))
