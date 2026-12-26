# Downloads the CC0 effects used by mix.py from one fixed version of a public library into sfx/ ; hashes.txt (git blob hash) checks them
import hashlib,os,urllib.parse,urllib.request,subprocess
from concurrent.futures import ThreadPoolExecutor
A=os.path.dirname(os.path.abspath(__file__))+'/'; BASE='https://raw.githubusercontent.com/Robj1925/free-sfx-library/813cc8a0956de622a273504a2d173e1462894e3b/sounds/'
L='lavender-cc0-sounds/'; F=['sfx-kit/cinematic-hits/cinematic-slam-massive.wav','sfx-kit/cinematic-hits/cinematic-slam-big.wav','sfx-kit/booms-and-bass/boom-hit-strong.wav','sfx-kit/booms-and-bass/boom-hit-medium.wav','sfx-kit/booms-and-bass/boom-drop-strong.wav','sfx-kit/booms-and-bass/bass-rumble-long.wav','sfx-kit/booms-and-bass/bass-rumble-medium.wav','sfx-kit/booms-and-bass/bass-sub-drop-long.wav',
 'sfx-kit/reverse-whooshes/reverse-whoosh-long-strong.wav','sfx-kit/reverse-whooshes/reverse-whoosh-medium-strong.wav','sfx-kit/reverse-whooshes/reverse-whoosh-short-strong.wav','sfx-kit/whooshes/whoosh-fast-hard.wav','sfx-kit/whooshes/whoosh-fast-medium.wav','sfx-kit/whooshes/whoosh-medium-hard.wav','sfx-kit/whooshes/whoosh-slow-hard.wav','sfx-kit/whooshes/whoosh-slow-medium.wav','sfx-kit/risers-and-fallers/faller-2s-strong.wav']
F+=['plinkfx/'+x+'.ogg' for x in('horror/dread-drone-1','horror/dread-drone-2','horror/chains-rattle-1','horror/chains-rattle-2','magic/lightning-1','magic/lightning-2','magic/portal-1','magic/sparkle-1','magic/sparkle-2','magic/enchant-1','magic/summon-1','magic/magic-missile-1','magic/teleport-1','nature/thunder-crack-1','nature/thunder-crack-2','nature/thunder-far-1','hit/sword-draw-1','hit/sword-draw-2','hit/sword-draw-3','hit/sword-clash-1','hit/sword-clash-2','hit/arrow-hit-1','ui/page-turn-1','ui/page-turn-2','ui/page-turn-3','ui/page-turn-4','world/rock-crumble-1','world/rock-crumble-2','world/rock-crumble-3','world/whoosh-1','world/whoosh-2','alert/heartbeat-1','footstep/step-stone-1','footstep/step-stone-2','footstep/step-stone-3','footstep/step-stone-4','footstep/step-grass-1','footstep/step-grass-2','footstep/step-grass-3','footstep/step-grass-4')]
F+=[L+x+'.ogg' for x in('75-cc0-breaking-falling-hit-sfx/bfh1_rock_breaking_01','75-cc0-breaking-falling-hit-sfx/bfh1_rock_breaking_02','75-cc0-breaking-falling-hit-sfx/bfh1_rock_breaking_03','75-cc0-breaking-falling-hit-sfx/bfh1_rock_falling_01','75-cc0-breaking-falling-hit-sfx/bfh1_rock_falling_03','75-cc0-breaking-falling-hit-sfx/bfh1_rock_falling_05','75-cc0-breaking-falling-hit-sfx/bfh1_rock_hit_01','75-cc0-breaking-falling-hit-sfx/bfh1_metal_hit_01','100-CC0-wood-metal-SFX/metal_slam_01','100-CC0-wood-metal-SFX/metal_hit_01','80-CC0-RPG-SFX/creature_roar_01','80-CC0-RPG-SFX/creature_roar_02','80-CC0-RPG-SFX/creature_roar_03','80-CC0-RPG-SFX/book_01','80-CC0-RPG-SFX/book_02','80-CC0-RPG-SFX/blade_01','80-CC0-RPG-SFX/blade_02','80-CC0-RPG-SFX/stones_01','100-CC0-SFX/slam_02','100-CC0-SFX/slam_07','warfork-cc0/sounds/players/female/gasp')]
F+=['redeclipse-ambience/eerie_wind.ogg','redeclipse-ambience/ominous.ogg']
os.makedirs(A+'sfx',exist_ok=True); H=dict(l.split()[::-1] for l in open(A+'hashes.txt')) if os.path.exists(A+'hashes.txt') else {}
def get(p):
    n=os.path.basename(p); d=A+'sfx/'+n
    if not os.path.exists(d):
        b=urllib.request.urlopen(BASE+urllib.parse.quote(p),timeout=60).read(); h=hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
        if H.get(n,h)!=h: raise SystemExit('unexpected content: '+n)
        open(d,'wb').write(b)
    b=open(d,'rb').read(); return n,hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
def one(p):
    try: return get(p)
    except urllib.error.HTTPError as e: print('missing',p,e.code)
with ThreadPoolExecutor(8) as ex: r=[x for x in ex.map(one,F) if x]
if not H: open(A+'hashes.txt','w').write('\n'.join(h+' '+n for n,h in r)+'\n')
print(len(r),'sounds')
