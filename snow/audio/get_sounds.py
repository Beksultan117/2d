# Downloads the music and sound effects that mix.py uses, from fixed versions of public GitHub repositories, into
# ../mus/dl and ../sfxsrc/dl. Files that are already there are skipped; each one is checked against its git hash.
# They are not stored in this repository: authors and licences are in ../SOURCES.md
import hashlib,os,urllib.parse,urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO={
    'xsb': 'mayerwin/christmas-soundboard/1bd26197656a51cde20e49914a98248be55f1515',
    'bng': 'SlowSnakPierre/bingo-app/1b021de65bd10c04992362a685dee6b4b5c2c5c7',
    'lib': 'Robj1925/free-sfx-library/813cc8a0956de622a273504a2d173e1462894e3b',
    'meta': 'facebookincubator/Meta-open-sound/a35af6ccc89efbb119778d41d12db03ecafb3889',
}
# file in this project | repository | path there | git hash
FILES='''
mus/dl/christmas-magic-bell.mp3 | xsb | src/sounds/sfx/magic/christmas-magic-bell.mp3 | 9f4d6b4bbb31e8094f23fc28d710ca43f88a3351
mus/dl/crunching-a-carrot.mp3 | xsb | src/sounds/sfx/saint-nicolas/crunching-a-carrot.mp3 | 3f1b2910c3590864d891c07688337ff942c4d42b
mus/dl/dance-of-the-sugar-plum-fairy-orchestra.mp3 | xsb | src/sounds/music/dance-of-the-sugar-plum-fairy-orchestra.mp3 | 0274aab85a28e947962a1c0c2ef441fdd0ab364c
mus/dl/fairy-dust.mp3 | xsb | src/sounds/sfx/magic/fairy-dust.mp3 | 928afdf6c6809fe2204a29c1c502af18abf734c5
mus/dl/fire-crackling-and-popping.mp3 | xsb | src/sounds/sfx/fireside/fire-crackling-and-popping.mp3 | fa11be98b4833fb41ef6c1543b5d46c069d50438
mus/dl/front-door-opening-and-closing.mp3 | xsb | src/sounds/sfx/door/front-door-opening-and-closing.mp3 | abf1bcd7f3530ac27a41c3ff571ade7157b70a4b
mus/dl/harp-glissando-up.mp3 | xsb | src/sounds/sfx/magic/harp-glissando-up.mp3 | f5a00bfb413d2f43045b3042a84f7f7c8ccdfb28
mus/dl/icy-magic-whoosh.mp3 | xsb | src/sounds/sfx/magic/icy-magic-whoosh.mp3 | 57217fe7446f6f34acb5c107ae4d87e6cb924150
mus/dl/kid-giggling.mp3 | xsb | src/sounds/sfx/kids/kid-giggling.mp3 | 917e2c5b651bde271ea137bceac6ee8c2ac7c749
mus/dl/kids-going-wow.mp3 | xsb | src/sounds/sfx/presents/kids-going-wow.mp3 | 4c24cc9783745d38fec583a4a3b2604085a8a176
mus/dl/marine-trepak.mp3 | bng | public/music/marine-trepak.mp3 | 0e21c7266bcce498eb66d58941f727ba1fbc139e
mus/dl/small-bell-single-ping.mp3 | xsb | src/sounds/sfx/bells/small-bell-single-ping.mp3 | ed8a18b5f80a0cae3cf517308777f794633333ac
mus/dl/waltz-of-the-flowers-nutcracker.mp3 | xsb | src/sounds/music/waltz-of-the-flowers-nutcracker.mp3 | b4a67d6102a9f6823c6df27f5c79cf33fa6abc3e
mus/dl/winter-night-wind-in-icy-branches-light-snow-falling.mp3 | xsb | src/sounds/music/winter-night-wind-in-icy-branches-light-snow-falling.mp3 | d459ff9b15d7bb527e257e118c9a22b46f9dbfca
sfxsrc/dl/2022-12-14_Missed_Calls_-_Sigh.wav | lib | sounds/lavender-cc0-sounds/BB_2HTC Samples Vol 4/Weird/2022-12-14 Missed Calls - Sigh.wav | 7c3a0402b9f756fad84006290c2b4cac9115a2ab
sfxsrc/dl/DOORKnck_OfficeDoorKnock_OS_01.ogg | meta | corpora/oculus-audio-pack/ogg/DOORKnck_OfficeDoorKnock_OS_01.ogg | 34c964594cf5e3121bdf04b26041abcde22f1f78
sfxsrc/dl/DOORMetl_HatchClose_OS_01.ogg | meta | corpora/oculus-audio-pack/ogg/DOORMetl_HatchClose_OS_01.ogg | 8347f0e48913bb019dd627d35bbbec5eb4f6df5c
sfxsrc/dl/HMNBrth_FemaleBreathing_OS_01.ogg | meta | corpora/oculus-audio-pack/ogg/HMNBrth_FemaleBreathing_OS_01.ogg | 328f743b1a7388403f7d84e46fad1c6328370246
sfxsrc/dl/Plastic_Rattle_2.wav | lib | sounds/lavender-cc0-sounds/BB_Retail Therapy Sample Pack/Plastic Rattle 2.wav | 96c20c63c7132b4f61b348abbfe4d5e8268d4fef
sfxsrc/dl/Plastic_Rattle_3.wav | lib | sounds/lavender-cc0-sounds/BB_Retail Therapy Sample Pack/Plastic Rattle 3.wav | 900745c97b7dc7d70b879604b9142c7b985bf7ae
sfxsrc/dl/Refridgerator.wav | lib | sounds/lavender-cc0-sounds/bb - Fans and Drones (Jul 2021)/Refridgerator.wav | be35b29ac927563b847378190143206933d8a2d0
sfxsrc/dl/SW_Fast_Drop_2.wav | lib | sounds/lavender-cc0-sounds/bb - Slide Whistle (Aug 2021)/Fast Drop 2.wav | 3f9cae7bd8b51699a4da3465b99e3f6b7936cdcf
sfxsrc/dl/breath-whoosh.wav | lib | sounds/soundkit/sfx/breath-whoosh.wav | 32f3762a007f624e32bb4239cdf6f14dc5f2240e
sfxsrc/dl/cartoon-pop-up-appearance.wav | lib | sounds/soundkit/sfx/cartoon-pop-up-appearance.wav | 017d0a3439167eaf4d9817373303c762691d2b39
sfxsrc/dl/cinematic-slam-big.wav | lib | sounds/sfx-kit/cinematic-hits/cinematic-slam-big.wav | fea3e93cd2707f3017720eece71a1ed2b25f676f
sfxsrc/dl/gasp.ogg | lib | sounds/lavender-cc0-sounds/warfork-cc0/sounds/players/female/gasp.ogg | 51ccdc8a4cafa8fba721175dda480aff0ff0ad36
sfxsrc/dl/glass_02.ogg | lib | sounds/lavender-cc0-sounds/100-CC0-SFX/glass_02.ogg | cf0341c0ef5deaeab6e6f94d5a16ae90f6342da7
sfxsrc/dl/light-switch-click.wav | lib | sounds/soundkit/sfx/light-switch-click.wav | 50164d5253289e48ce70d5a859763c8dd4be22a5
sfxsrc/dl/magic-shimmer-burst.wav | lib | sounds/soundkit/sfx/magic-shimmer-burst.wav | 108391e6fc77521fc5433c708265327f8af0da9a
sfxsrc/dl/metal_slam_01.ogg | lib | sounds/lavender-cc0-sounds/100-CC0-wood-metal-SFX/metal_slam_01.ogg | cc4911674f580ab35f65a221fd0aadde7b521fb0
sfxsrc/dl/microwave_door_open.ogg | lib | sounds/lavender-cc0-sounds/100-CC0-SFX/microwave_door_open.ogg | dba89575e3e2c2cfaf0a59ab08b870ee3a5da34e
sfxsrc/dl/plop-2.wav | lib | sounds/soundkit/sfx/plop-2.wav | fd098791f3b9c5520ad9afb96dfa886e1bcc9f86
sfxsrc/dl/popping-squeak.wav | lib | sounds/soundkit/sfx/popping-squeak.wav | 53012acc915cb1d7b907be4a23c1312899b6b4d8
sfxsrc/dl/props-drip.wav | lib | sounds/sfx-kit/everyday-props/props-drip.wav | 952697e01561bafd17f6cae8687d83f6e70d2955
sfxsrc/dl/reverse-whoosh-medium-strong.wav | lib | sounds/sfx-kit/reverse-whooshes/reverse-whoosh-medium-strong.wav | b823c9958579d2d22380956c3661b1090b1a96f4
sfxsrc/dl/slam_02.ogg | lib | sounds/lavender-cc0-sounds/100-CC0-SFX/slam_02.ogg | b868f3e93267c27ec9a8d2e4d99cd120acc6c68b
sfxsrc/dl/slam_07.ogg | lib | sounds/lavender-cc0-sounds/100-CC0-SFX/slam_07.ogg | 459077ab80db08c037be5bfc12e745d924038121
sfxsrc/dl/slide-1.wav | lib | sounds/plinkfx/jump/slide-1.wav | aeb9493ce556d3e400dd509a56dbb09defb36729
sfxsrc/dl/slime-blob-1.wav | lib | sounds/plinkfx/creature/slime-blob-1.wav | 963c0bf49ca022c022322c817048d085f10a793d
sfxsrc/dl/slime-blob-2.wav | lib | sounds/plinkfx/creature/slime-blob-2.wav | ee933fd22cc24f1e65b352547538541f04366087
sfxsrc/dl/slime-blob-3.wav | lib | sounds/plinkfx/creature/slime-blob-3.wav | 987c5b03ec5ec50eb9af79980423c2a031ce737e
sfxsrc/dl/slime-blob-4.wav | lib | sounds/plinkfx/creature/slime-blob-4.wav | 7cf0a796c76b885388e040ea0b1d14f68f833509
sfxsrc/dl/squish-1.wav | lib | sounds/plinkfx/hit/squish-1.wav | c99535c1b3bfa10d9a0c9d69db86febd1e979d31
sfxsrc/dl/squish-2.wav | lib | sounds/plinkfx/hit/squish-2.wav | 5893251aa50e9eb739b12aba668f2d97ba456427
sfxsrc/dl/squish-3.wav | lib | sounds/plinkfx/hit/squish-3.wav | 87159862b774fa566b17a9fab1dc117c57d3af06
sfxsrc/dl/step-snow-1.wav | lib | sounds/plinkfx/footstep/step-snow-1.wav | c8e948568163235968029ef6023aa0f83da10b01
sfxsrc/dl/step-wood-1.wav | lib | sounds/plinkfx/footstep/step-wood-1.wav | f5323eaa102bebebba635408e6961a40aa384281
sfxsrc/dl/step-wood-2.wav | lib | sounds/plinkfx/footstep/step-wood-2.wav | 159b6504bb497f812e1a44a285edff51faa92460
sfxsrc/dl/step-wood-3.wav | lib | sounds/plinkfx/footstep/step-wood-3.wav | 547f0b00a98c48357bbf34c0deccb56be0b53924
sfxsrc/dl/step-wood-4.wav | lib | sounds/plinkfx/footstep/step-wood-4.wav | 7150f40f051b83dd883d9d59f38f086696e0e31c
sfxsrc/dl/whoosh-fast-hard.wav | lib | sounds/sfx-kit/whooshes/whoosh-fast-hard.wav | 516458db25e1a6066ad1cc6b2a93e9fd7872591e
sfxsrc/dl/whoosh-fast-medium.wav | lib | sounds/sfx-kit/whooshes/whoosh-fast-medium.wav | 19547e7ed84426997f9e33e195cec26122593b67
sfxsrc/dl/whoosh-medium-hard.wav | lib | sounds/sfx-kit/whooshes/whoosh-medium-hard.wav | e43f79ad950cf7b1f47937e318c5ec405df653f2
sfxsrc/dl/whoosh-slow-hard.wav | lib | sounds/sfx-kit/whooshes/whoosh-slow-hard.wav | bb049c31c79d717bb60be35aa5ac763bc38dba8f
sfxsrc/dl/whoosh-slow-medium.wav | lib | sounds/sfx-kit/whooshes/whoosh-slow-medium.wav | dd15985076a1888ab561c553baa36e5aa30a1497
sfxsrc/dl/wind-loop-1.wav | lib | sounds/plinkfx/nature/wind-loop-1.wav | 5fe1fb00175d4c5883f021a4b91cb284d54d091c
'''
def get(l):
    dest,repo,path,want=[x.strip() for x in l.split(' | ')]; dest=os.path.join(ROOT,dest)
    sha=lambda b:hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest()
    if os.path.exists(dest) and sha(open(dest,'rb').read())==want: return 'have'
    b=urllib.request.urlopen('https://raw.githubusercontent.com/'+REPO[repo]+'/'+urllib.parse.quote(path),timeout=60).read()
    if sha(b)!=want: raise SystemExit('unexpected content: '+dest)
    os.makedirs(os.path.dirname(dest),exist_ok=True); open(dest,'wb').write(b); return 'downloaded'
with ThreadPoolExecutor(6) as ex: r=list(ex.map(get,FILES.strip().splitlines()))
print(r.count('downloaded'),'downloaded,',r.count('have'),'already there')
