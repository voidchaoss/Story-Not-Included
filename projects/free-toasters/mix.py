"""Sound of The Four-Toaster Family. Run with: python soundmix.py PROJECT. One line per sound, each with its reason.
Clips are cut in clips.py. The red line always sounds like the same marker, the toaster always like a toaster, every place has its own air."""
import json, os
from soundstage import *

DUR = 257.66; N = int(DUR * SR)
ROOMS = dict(hall=room(2.0, 200, 5000, .022, ((.031, .4), (.052, .28)), seed=2), marble=room(1.3, 220, 6500, .012, ((.014, .5), (.027, .35)), seed=3), small=room(.28, 220, 7500, .003, ((.005, .5), (.011, .35)), seed=4), street=room(.6, 300, 5200, .02, ((.045, .35), (.09, .2)), seed=5),
             dome=room(4.2, 160, 4200, .035, ((.05, .35), (.085, .3)), seed=6), kitchen=room(.45, 250, 7000, .005, ((.008, .5), (.016, .4)), seed=7), vault=room(1.7, 120, 3800, .008, ((.01, .55), (.021, .45)), seed=8), dark=room(2.6, 90, 2600, .03, seed=9))
S = SoundStage(DUR, "audio/sfx", ROOMS); S.solo = []
def P(name, at, g, **k): S.play(name, at, g, **{"hp": 65, "lp": 12500, **k}) if any(os.path.exists(f"audio/sfx/{name}{e}") for e in (".flac", ".wav")) else print("NO SOUND YET:", name, "at", at)
def bed(name, a, b, g, *k, **o): P(name, a, g, sync=0, loop=True, dur=b - a, fi=o.pop("fi", .6), fo=o.pop("fo", .6), gain=keys(*k) if k else None, bus="bed", **{"hp": 110, "lp": 9000, **o})
def stroke(name, at, g, **o): P(name, at, g, sync=swell(S.clip(name), o.get("semi", 0)), fi=o.pop("fi", .08), fo=o.pop("fo", .12), **o) if any(os.path.exists(f"audio/sfx/{name}{e}") for e in (".flac", ".wav")) else print("NO SOUND YET:", name, "at", at)
def line(name, t0, dur, g, a=-.6, b=.6, **o): P(name, t0, g - 1.5, sync=0, dur=dur, fi=.03, fo=.08, lp=6200, gain=lambda t: .35 + .65 * GLIDE.speed((t - t0) / dur) ** .7, pan=glide(t0, dur, a, b, GLIDE), **{"room": "small", "wet": .25, **o})      # the red marker: as loud as the hand is fast

# ---------- 1. The committee room, the counter, the gift (0-16.7) ----------
bed("hearing", 0, 6.9, -5, (0, .7), (1.2, 1), (6.0, 1), (6.9, 0), room="hall", wet=.2)                      # 200 people waiting
P("toastpop_a", .14, 3, room="small", pan=-.1)                                                                # first thing in the film: it pops
P("gavel_a", .52, 1, room="hall", wet=.5, pan=.15)                                                          # 1979: the hearing opens
P("toastpop_b", 4.97, -3, room="hall", pan=.35); P("toastpop_c", 5.32, -3, room="hall", pan=.45)              # the other toasters answer
bed("bankhall", 5.9, 12.4, -7, (5.9, 0), (7, 1), (11.8, 1), (12.4, 0))                                        # marble and distant steps
P("steps", 6.35, -5, room="marble", sync=0, dur=2.0, pan=glide(6.3, 1.9, -.5, .2), fo=.5)                       # we walk up to the window
for at, n, m, pan, pop in ((9.05, "pensign_a", "metalset_a", 0, "toastpop_d"), (10.36, "slip_a", "metalset_b", .5, "toastpop_e"), (11.12, "slip_b", "metalset_c", -.5, "toastpop_f")):
    P(n, at - .62, -4, room="marble", pan=pan * .4, sync=0, dur=.75, fo=.15); P(m, at + .30, -1, room="marble", wet=.35, pan=pan); P(pop, at + .56, -5, room="marble", pan=pan)      # the slip is signed, a toaster lands and pops
stroke("ribbon_a", 13.95, -1, room="small", pan=.3)                                                           # the bow comes off
stroke("bigpage_a", 14.0, 0, room="small", pan=glide(13.4, 1.2, -.4, .4))                                     # the rule book rises behind it
P("toastdown_a", 16.42, 4, room="dark", wet=.35)                                                              # the lever goes down, we fall into the slot

# ---------- 2. 1933 (16.7-52) ----------
bed("crowd33", 16.3, 23.4, -3, (16.3, 0), (18.2, 1), (22.6, .9), (23.4, 0), room="street", wet=.2)                # people at a closed bank
P("gate", 20.0, 0, sync=.1, hp=45, room="marble", wet=.5, pan=.3)                                                             # "failed": the bank door shuts
bed("street20", 22.7, 30.4, -9, (22.7, 0), (24, 1), (29.6, 1), (30.4, 0))                                     # the street of the banks
stroke("stoneslide_a", 23.65, -3, room="street", pan=glide(23.1, 1.4, -.7, -.25)); stroke("stoneslide_b", 25.95, -1, room="street", pan=glide(25.5, .95, .8, .4)); stroke("stoneslide_c", 26.75, 0, semi=-2, room="street", pan=0)    # three bank fronts push in
P("tagslap_a", 26.0, -4, room="street", pan=-.4); P("tagslap_b", 26.45, -4, room="street", pan=.4); P("tagslap_c", 26.95, -2, room="street")      # three promises go up
stroke("strain", 28.75, -5, room="street", pan=.1)                                                             # they lean, stone under strain
stroke("rumble", 30.4, 2, hp=35, room="dark", wet=.4)                                                               # down below the street
bed("crowd33", 30.0, 32.6, -4, (30.0, 0), (31, 1), (32.0, 1), (32.6, 0), lp=900, room="dark", wet=.5)            # the same crowd, heard from below
bed("plaza", 31.9, 39.6, -7, (31.9, 0), (33, 1), (39.0, 1), (39.6, 0))                                        # wind and a flag rope on Capitol Hill
stroke("bigpage_b", 34.1, -2, room="small", pan=glide(33.7, 1.1, .3, -.1))                                     # the Act slides in
P("stamp_a", 34.92, 2, room="small", wet=.4)                                                                  # "banned"
stroke("billriffle_a", 37.35, -1, room="small", pan=.1)                                                       # money rises
line("line_a", 37.45, .95, 2)                                                                              # the red line is drawn for the first time
P("tagslap_d", 38.32, -4, room="small", pan=.1)                                                               # "savings"
bed("papers", 39.0, 44.2, -17, (39.0, 0), (40, 1), (43.6, 1), (44.2, 0))                                       # an archive, almost silent
stroke("bigpage_c", 39.4, -1, room="small", rev=False)                                                        # the camera goes through the page
line("line_b", 40.3, .75, 0, -.4, .4); line("line_c", 41.95, .8, 0, -.4, .3)                                # two lines underlined
P("tagslap_e", 42.72, 0, room="small")                                                                       # "3 %"
bed("street20", 43.5, 52.2, -8, (43.5, 0), (45, 1), (46.4, .75), (51.2, .75), (52.2, 0), room="street", wet=.2)   # Wall Street in the twenties
P("horn20", 44.35, -6, room="street", wet=.5, pan=-.6); P("hooves", 44.8, -7, sync=0, dur=5.5, fi=.6, fo=2.0, room="street", pan=glide(44.8, 5.5, .7, -.7, SOFT))      # what drove there

# ---------- 3. The ceiling breaks, two banks, the gifts (52-73.4) ----------
bed("dome", 51.4, 60.7, -5, (51.4, 0), (53, 1), (59.8, 1), (60.7, 0))                                         # air under the glass
line("line_d", 52.5, 1.0, -3, -.7, -.5, room="dome", wet=.35)                                               # the ceiling starts
P("chalk_a", 53.4, -5, sync=0, dur=2.4, fi=.1, fo=.3, pan=glide(53.4, 2.5, -.6, 0, SOFT), room="dome", wet=.35)      # the market crawls along under it
P("chalk_b", 57.25, -5, sync=0, dur=1.45, fi=.05, fo=.05, pan=glide(57.2, 2, 0, .6, SOFT), semi=2, room="dome", wet=.35)     # and climbs
P("glass", 58.78, 4, room="dome", wet=.4, pan=.4)                                                            # through the ceiling
bed("street60", 59.8, 67.0, -7, (59.8, 0), (61.2, 1), (66.2, 1), (67.0, 0))                                    # one street
stroke("stoneslide_d", 60.75, -1, room="street", pan=-.5); stroke("stoneslide_e", 61.1, -2, room="street", pan=.5)      # two banks take their places
P("stamp_b", 63.2, -1, room="street", pan=-.4); P("stamp_c", 63.5, -1, room="street", pan=.4); line("line_a", 63.25, .9, -1, semi=-1)       # the same maximum on both
P("coinflip", 64.78, 1, room="street", wet=.3); P("coinflip", 65.38, -3, off=.6, room="street"); P("coindrop", 66.32, -2, room="marble", wet=.4, sync=0, dur=1.6, fo=.5)      # a penny up, against the line, and down
bed("bankhall", 66.2, 73.8, -7, (66.2, 0), (67.4, 1), (73, 1), (73.8, 0), off=9)
P("umbrella", 68.62, 2, room="marble", wet=.35, pan=-.4)                                                       # umbrellas
P("suitcase", 69.72, 1, room="marble", wet=.35, pan=.5)                                                       # luggage
P("metalset_d", 70.4, -8, semi=-4, room="marble", pan=-.4); P("tvon", 70.8, -4, room="marble", pan=-.4, sync=0, dur=1.6, fo=.8)      # a television, switched on
P("metalset_e", 71.98, 1, room="marble", wet=.35, pan=.2); P("toastpop_g", 72.18, 0, room="marble", pan=.2)         # and the toaster

# ---------- 4. Five dollars (73.4-94.4) ----------
bed("office", 73.0, 80.2, -7, (73, 0), (74, .7), (76, 1), (79.6, 1), (80.2, 0))                                # an office in 1970
stroke("bigpage_d", 73.6, -3, room="small", pan=glide(73.2, 1, .5, 0)); stroke("ribbon_b", 76.5, -4, room="small")      # the memo, and the gift taken off it
P("typewriter", 76.5, -4, sync=0, dur=1.05, room="small", pan=-.2); P("stamp_d", 77.0, 0, room="small", pan=-.2)            # it is dated
line("line_b", 77.75, 1.55, 1, -.5, .5, semi=1); P("carriage", 79.55, -2, room="small", pan=.3, sync=0, dur=1.0, fo=.4)        # one sentence, end of the line
bed("fridge", 79.4, 90.0, -8, (79.4, 0), (80.6, 1), (89.4, 1), (90, 0))                                         # a kitchen
P("metalset_f", 80.42, -3, room="kitchen"); P("tagswing_a", 80.75, -2, room="kitchen", pan=.4)                    # the toaster and its tag
line("line_c", 81.5, 1.0, -1, room="kitchen", semi=1); stroke("cardeal_a", 82.6, -3, room="kitchen", pan=-.2)            # the limit, and the deposit fanned out
P("twang", 87.15, 1, room="kitchen", wet=.35); P("cardflip_a", 87.25, -1, room="kitchen", pan=.4)                 # one cent too much, through the line
P("register", 88.32, -3, room="kitchen", wet=.3, sync=0, dur=1.6, fo=.6)                                        # now it counts as interest
bed("night", 89.3, 95.4, -6, (89.3, 0), (90.4, 1), (94.6, .7), (95.4, 0))                                     # outside, late
P("v8start", 90.2, -2, sync=0, dur=7.2, fi=.3, fo=1.2, room="street", wet=.25, gain=keys((90.2, .7), (91.2, .9), (94.6, 1), (96.6, .55), (97.4, 0)))      # something big starts up
P("switch_a", 91.42, 3, room="street", pan=-.4); P("switch_b", 91.62, 3, room="street", pan=.4)                    # two headlights

# ---------- 5. The free Cadillac (94.4-119.4) ----------
bed("nightcity", 95.0, 103.2, -7, (95, 0), (96.6, 1), (98.3, .8), (102.6, .8), (103.2, 0))                    # State Street
P("neonon", 96.3, 3, sync=0, dur=2.4, fo=1.2, room="street", pan=0)                                           # the sign comes on at "Chicago"
stroke("tires", 96.0, -2, room="street", pan=0); P("tagslap_g", 97.38, 1, room="street")                          # it rolls up, and it is free
P("cashdrop_a", 99.15, -1, room="street", wet=.2); P("powerdown", 98.55, -4, room="street", wet=.3)               # the money goes down, the lights with it
bed("papers", 102.6, 112.3, -15, (102.6, 0), (103.6, 1), (111.6, 1), (112.3, 0))                             # a desk at a magazine
stroke("carpass", 103.0, -3, room="small", pan=glide(102.2, 1.6, -.7, -.3)); line("line_d", 104.4, .9, -1, room="small", semi=-1)         # the car, and its price as a line
P("addmachine", 104.95, -2, sync=0, dur=3.55, fo=.1, room="small", pan=-.2); stroke("billcount_a", 106.6, -4, room="small", pan=.4)      # the sum is added up while the pile grows
P("ding_a", 108.62, 0, room="small", wet=.4)                                                                 # total
P("cardflip_b", 109.95, 0, room="small", pan=.4)                                                              # 187 more
bed("nightcity", 111.6, 119.8, -9, (111.6, 0), (112.8, 1), (119, 1), (119.8, 0), off=10)
P("cardoor_a", 112.98, -1, room="street", pan=-.3); P("cardoor_b", 113.62, -2, room="street", pan=.35)               # two people got in
stroke("peel", 115.1, 1, room="street", wet=.15)                                                             # the label FREE comes off
P("tagslap_h", 116.56, 2, room="street"); P("suspension", 116.62, -2, room="street"); P("keys", 117.55, -3, room="street", pan=.2)      # BOUGHT goes on, the car takes it, the keys

# ---------- 6. The savers (119.4-164.4) ----------
bed("emptyhall", 119.0, 129.9, -5, (119, 0), (120.4, 1), (129, 1), (129.9, 0))                                  # a bank hall with nobody in it
P("clock", 119.9, -5, sync=0, dur=9.6, fi=.8, fo=.8, room="marble", wet=.4, pan=-.3)                              # time passes
stroke("billriffle_b", 124.15, 0, room="marble"); P("stamp_e", 127.95, 0, room="marble", pan=.1)                   # the deposit, the stamp in the passbook
bed("market", 128.9, 141.2, -2, (128.9, 0), (129.9, 1), (140.4, .9), (141.2, 0))                                # the same money in a shop
stroke("cart", 131.0, -4, room="marble", wet=.15, pan=glide(129.6, 3.4, .7, -.5, SOFT)); P("tillkeys", 130.1, -5, sync=0, dur=2.7, fo=.2, room="small", pan=.3)        # a cart goes by, the amount climbs
P("tagslap_i", 134.95, -2, room="marble", semi=-3)         # prices doubled
stroke("papertear", 138.5, 3, room="small", pan=.3)                                                          # a piece of the bill is gone
bed("vaultair", 140.5, 149.8, -6, (140.5, 0), (141.6, 1), (145.2, 1), (147, .6), (149.2, .6), (149.8, 0), room="vault", wet=.4)
P("bolts", 140.98, -3, sync=0, dur=3.4, room="vault", wet=.45, pan=-.3); stroke("vaultopen", 142.75, -9, room="vault", wet=.45, pan=glide(141.8, 3, -.3, .3))      # bolts, and the door
P("tagslap_j", 141.98, -4, room="vault", pan=-.1); P("tagslap_k", 146.25, -4, room="vault")
P("metalset_g", 147.5, -1, room="vault", wet=.45); P("toastpop_h", 147.82, 0, room="vault", wet=.4)                 # no vault for this one: a toaster
bed("meeting", 149.0, 160.0, -5, (149, 0), (150.2, 1), (159.2, .8), (160, 0))                                   # people round a table
P("markerwrite_a", 150.4, -2, sync=0, dur=1.9, fo=.3, room="small", pan=-.4)                                     # signs being written
P("cardboard", 154.62, -3, hp=110, room="small"); line("line_a", 154.9, 1.2, 0, room="small", semi=2); P("markerwrite_b", 155.85, -3, sync=0, dur=.8, fo=.2, room="small")       # the empty sheet, its border, its first word
bed("hearing", 159.4, 164.9, -5, (159.4, 0), (160.6, 1), (164.1, 1), (164.9, 0), room="hall", wet=.2, off=8)
P("gavel_b", 160.35, -2, room="hall", wet=.55, pan=.15)                                                       # the hearing from the beginning
P("toastpop_i", 162.58, -2, room="hall", pan=-.1); P("toastpop_j", 162.78, -4, room="hall", pan=.4); P("toastpop_k", 162.98, -3, room="hall", pan=.5)

# ---------- 7. 1980 (164.4-180) ----------
bed("birds", 164.0, 171.7, -7, (164, 0), (165.4, 1), (171, 1), (171.7, 0))                                     # spring in Washington
line("line_b", 165.0, .9, -1, room="street", semi=-2); stroke("rope", 167.75, -3, lp=8000, room="street", pan=glide(166.7, 2.2, -.3, .3, SOFT))        # the line, and then its tension goes
P("flagrope", 166.0, -6, room="street", pan=.5, sync=0, dur=3.2, fo=1.0)
stroke("stoneslide_f", 169.4, -3, semi=2, room="street", pan=0)                                              # the banks come up under it
bed("bankhall", 170.9, 180.3, -7, (170.9, 0), (172, 1), (179.6, 1), (180.3, 0), off=16)
for i, n in enumerate(("tagswing_b", "tagswing_c", "tagswing_d")): P(n, 172.36 + .22 * i, -7, sync=0, fi=.05, room="marble", pan=(-.5, 0, .5)[i])      # a price tag on each gift
P("stamp_f", 174.6, 2, room="marble", wet=.4)                                                                # a ban on free gifts
P("stopwatch", 175.9, -5, sync=0, dur=3.9, fi=.4, fo=.3, room="small", pan=.1)                                   # the examiners' time
for at, n, a, b in ((176.1, "glassslide_a", .9, .3), (177.55, "glassslide_b", .3, 0), (178.75, "glassslide_c", 0, -.4)): stroke(n, at, 2, room="marble", pan=glide(at - .5, 1.0, a, b))      # the glass goes from gift to gift

# ---------- 8. The toy dog (180-202) ----------
bed("emptyhall", 179.5, 197.0, -7, (179.5, 0), (181, 1), (189.4, 1), (190.4, .5), (196, .5), (197, 0), room="hall", wet=.3, off=12)
P("chair", 180.7, -1, room="hall", pan=-.4)                                                                  # the chairman leans forward
P("plush", 182.72, -3, hp=90, room="hall", pan=.4); P("squeak", 182.86, -5, room="hall", wet=.35, pan=.4)                   # the dog is put on the desk
P("tagswing_e", 188.5, -2, room="hall", pan=.2)                                                              # its label
stroke("umbrella", 194.75, -4, semi=-2, room="hall", pan=.4); P("metalset_h", 195.1, -3, room="hall", pan=-.4); P("cardboard", 195.3, -9, hp=110, room="hall", pan=.4, semi=3)
P("toastpop_l", 195.66, 0, room="hall")                                                                      # other ways to compete, all at once
P("switch_c", 196.95, 2, room="hall", wet=.6)                                                                # one lamp stays on
P("cardflip_c", 200.02, 3, room="hall", wet=.4)                                                              # the label turns over
stroke("laugh", 200.95, -4, room="hall", wet=.4, fi=.15, fo=.7)                                                  # the transcript notes it: laughter

# ---------- 9. Something better (202-230) ----------
bed("fridge", 201.6, 206.8, -10, (201.6, 0), (202.6, 1), (206.2, 1), (206.8, 0), off=14)
P("ratchet", 205.0, 0, sync=0, dur=.95, fo=.1, room="kitchen", pan=0); P("cardflip_d", 205.35, -1, room="kitchen", pan=.4)      # the line is cranked up, the tag turns
bed("hum", 206.0, 208.62, -5, (206, 0), (207, 1), (208.6, 1), (208.62, 0), fo=.02)                              # the socket hums
P("toasthum", 206.4, -5, sync=0, dur=2.3, fi=.4, fo=.08, room="kitchen", pan=-.1)                               # the toaster is hot
P("unplug", 208.5, 0, hp=80, room="kitchen", pan=.1); P("spark", 208.56, -3, room="kitchen", pan=.1); P("cord", 209.05, -1, room="kitchen", pan=.4)      # out, and everything goes quiet
bed("dome", 209.4, 214.6, -9, (209.4, 0), (210.6, 1), (213.8, 1), (214.6, 0), off=7)
P("notesfly", 210.6, -1, sync=0, dur=3.7, fi=.8, fo=.7, room="dome", wet=.3, gain=keys((210.6, .3), (212.0, 1), (213.4, .8), (214.3, .2))); stroke("cablezip", 212.2, 1, room="dome", wet=.4)      # money goes up, the line is gone
bed("papers", 213.8, 220.3, -15, (213.8, 0), (214.8, 1), (219.6, 1), (220.3, 0))
stroke("cardeal_b", 214.7, -2, room="small", pan=-.45); stroke("billcount_b", 217.75, 0, room="small", pan=.4); P("cashdrop_b", 218.75, -1, room="small", pan=.4)        # eleven, then seventy-five
bed("street60", 219.5, 230.2, -7, (219.5, 0), (221, 1), (229.4, 1), (230.2, 0), off=10)
P("rope_b", 220.9, -9, room="street", sync=0, dur=1.8, fi=.3, fo=.4) ; P("snap", 223.04, 1, hp=80, room="street", wet=.4); P("ropefall", 224.05, -1, room="street", wet=.3)         # the old line hangs, breaks, falls
P("metalset_i", 225.05, -1, room="street"); stroke("marbleslide", 228.0, -1, room="street", pan=glide(227.75, .8, 0, .9))              # the toaster has to make room
P("banner_a", 228.2, 1, room="street", pan=-.4); P("banner_b", 228.38, 0, room="street", pan=.4)                  # INTEREST, twice

# ---------- 10. Was it ever free (230-257.7) ----------
P("tagswing_f", 231.5, -4, room="small", pan=.3)
bed("boston", 232.4, 236.4, -8, (232.4, 0), (233.4, 1), (235.7, 1), (236.4, 0)); P("bells", 232.9, -8, sync=0, dur=3.4, fi=.8, fo=1.0, room="street", pan=-.3)      # a savings bank in Boston
stroke("billriffle_c", 236.2, -3, room="small"); line("line_c", 238.0, .7, 0, 0, 0, semi=2); P("trimmer", 238.72, 0, hp=80, room="small", wet=.3)      # one dollar, one line, one cut
P("doorbell", 241.95, -4, room="small", wet=.4, pan=-.4); P("ding_b", 243.02, -4, room="small", wet=.4, pan=.4); stroke("wrap", 244.15, -1, room="small", pan=-.2)       # a branch, a service, a gift
P("toastdown_b", 245.55, 2, room="dark", wet=.3)                                                             # the lever, once more
bed("toasthum", 245.7, 256.9, -3, (245.7, 0), (247.4, 1), (252, .7), (255.8, .5), (256.9, 0), room="small", wet=.2)      # it glows
P("toastpop_a", 248.76, 5, room="dark", wet=.3); P("spring", 248.85, -6, room="dark", wet=.4)                        # two slices of a dollar
P("cord_b", 251.35, -1, room="small", pan=.3); P("plugclink_a", 252.1, 0, room="small", pan=.1)                       # the cord runs out, the plug swings
P("switch_d", 256.45, -4, room="dark", wet=.4)                                                                # off

# ---------- the score: the user's track, shaped by hand ----------
# The track is one long groove. Every 12 to 16 seconds the bass stops for a bar, a short riff plays, and the kick comes back. Those returns are put on the turns of the story.
V = voice_chain(read("voice.wav"), N); act = speaking(V); t = np.arange(N) / SR
T = level(read("music.flac"), -20); BE = np.array(json.load(open("music.json"))["beats"]); LOW = np.abs(smooth(band(T.mean(1), 35, 110), 30))
def kick(bar):
    """Track time at which the kick returns after the riff that starts in this bar."""
    a = int((BE[4 * bar] + 1.1) * SR); w = LOW[a:a + int(.7 * SR)]; return (a + int(np.argmax(w > .3 * w.max()))) / SR
def beat(bar, b=3): return float(BE[4 * bar + b])                                                             # beat 3 is where this track counts "one"
def part(a, b, film, track, fi=.02, fo=.03, tail=.0, wet=.5):
    """The track from film second a to b, laid so that `track` sounds at `film`. tail: seconds of room that ring on after a stop."""
    i, n = int(round((a - film + track) * SR)), int((b - a) * SR); x = T[max(i, 0):i + n].copy(); k = max(2, int(fi * SR)); x[:k] *= (.5 - .5 * np.cos(np.pi * np.arange(k) / k))[:, None]; k = max(2, int(fo * SR)); x[-k:] *= (.5 + .5 * np.cos(np.pi * np.arange(k) / k))[:, None]
    o = np.zeros((N, 2)); j = int(a * SR); e = min(N, j + len(x)); o[j:e] = x[:e - j]
    if tail: q = int(.35 * SR); y = np.vstack([x[-q:] * np.linspace(0, 1, q)[:, None], np.zeros((int(tail * SR), 2))]); y = conv(y, room(tail, 160, 4200, .008, seed=11)) * wet; m = max(j, e - q); f = min(N, m + len(y)); o[m:f] += y[:f - m]
    return o
CUES = [part(0, 16.6, 4.96, kick(22), fo=.12),                                      # groove at once, the return on the toasters
        part(17.3, 46.5, 32.44, kick(30), fi=.5, fo=.7),                           # 1933 from far away, back in full when Congress acts
        part(46.0, 65.36, 58.78, kick(50), fi=.7, fo=.02, tail=.7),               # hardly there under the quote, opens with the curve, returns on the glass, stops on the penny
        part(65.94, 79.7, 71.98, kick(58), fi=.03, fo=.25, tail=.6),              # returns on the toaster
        part(80.35, 91.4, 88.32, kick(64), fi=.25, fo=.5),                         # returns on "interest"
        part(94.6, 114.92, 96.5, kick(70), fi=.12, fo=.02, tail=.9),              # returns when the neon comes on, and again on the total
        part(116.55, 119.9, 116.56, beat(78), fi=.004, fo=.9),                    # "bought"
        part(151.0, 158.3, 162.62, kick(96), fi=1.2, fo=.03, tail=.7), part(159.75, 188.72, 162.62, kick(96), fi=.3, fo=.05, tail=1.1),      # tiptoe with the Gray Panthers, breath, the lawyer again, the ban on gifts
        part(190.4, 196.94, 195.66, kick(110), fi=1.0, fo=.02, tail=1.4),         # a pulse under the quote, opens for the gifts, off with the lamp
        part(202.3, 209.3, 205.05, beat(112), fi=.4, fo=.1),                       # thin, until somebody pulls the plug
        part(209.95, 219.93, 213.06, kick(116), fi=.5, fo=.02), part(219.92, 245.0, 223.04, kick(122), fi=.02, fo=.8),      # rises with the money, returns on the market rates and on the snap
        part(248.70, 256.6, 252.42, 297.21, fi=.05, fo=.5)]                       # the last two bars and the last note, on the last word
M = sum(CUES)
#        second, level dB, low-pass Hz, share of the bass
SHAPE = [(0, 1, 23000, 1), (15.4, 1, 23000, 1), (16.5, -3, 220, 1), (17.2, -4, 220, 1), (29.7, -4, 260, 1), (32.3, -1, 4000, 1), (32.5, 1, 23000, 1), (38.9, 0, 23000, 1), (39.5, -5, 1400, .55), (43.6, -4, 1800, .6), (44.4, -2, 9000, 1), (46.0, -5, 700, .8), (46.8, -9, 180, 1), (50.8, -8, 180, 1),
         (52.4, -4, 420, 1), (57.2, -1, 9000, 1), (58.8, 1.5, 23000, 1), (63, 0, 23000, 1), (65.9, -1, 23000, .8), (71.9, 1, 23000, 1), (73.2, 0, 23000, 1), (74.2, -5, 7000, .15), (79.5, -5, 9000, .1), (80.4, -6, 1500, .5), (86.8, -2, 12000, .8), (88.3, 1, 23000, 1), (89.6, 0, 23000, 1), (90.4, -4, 260, 1),
         (94.5, 0, 23000, 1), (96.5, 2, 23000, 1), (102.5, 1, 23000, 1), (103.2, -4, 9000, .25), (106.4, -3, 12000, .4), (108.3, 1, 23000, 1), (112, 0, 23000, 1), (116.5, 2, 23000, 1), (118.8, 1, 23000, 1), (119.8, -8, 200, 1),
         (151, -6, 5000, .1), (156, -3, 12000, .3), (159.8, -3, 14000, .5), (162.6, 1, 23000, 1), (164.4, 0, 23000, 1), (166.6, -1, 23000, 1), (168.2, -4, 3500, .6), (170.0, -1, 23000, 1), (174.6, 1, 23000, 1), (175.4, -4, 14000, .12), (179.5, -4, 14000, .12), (180.6, -3, 9000, .5), (186, -4, 9000, .4), (188.7, -6, 5000, .3),
         (190.4, -8, 170, 1), (194.0, -7, 220, 1), (195.6, 0, 23000, 1), (197, 0, 23000, 1), (202.3, -6, 6000, .15), (205, -4, 9000, .3), (208.4, -2, 14000, .7), (209.95, -6, 300, 1), (211.6, -1, 12000, 1), (213.06, 2, 23000, 1), (214.4, 0, 23000, .8), (219.9, 1, 23000, 1), (223.04, 2, 23000, 1), (228.5, 1.5, 23000, 1), (230.2, -5, 2200, .3), (232.6, -7, 900, .4),
         (235.5, -6, 1400, .5), (238.7, -9, 260, .9), (244.2, -12, 200, .8), (248.6, -3, 9000, .8), (252.3, 1, 23000, 1), (258, 1, 23000, 1)]
q = np.array(SHAPE, float); g = db(np.interp(t, q[:, 0], q[:, 1])); fc = np.exp(np.interp(t, q[:, 0], np.log(q[:, 2]))); lowshare = np.interp(t, q[:, 0], q[:, 3])
M = tape_stop(M, 208.5, 209.3); L = np.stack([smooth(smooth(M[:, c], 230), 230) for c in (0, 1)], 1); M = sweep_lp((M - L) + L * lowshare[:, None], fc) * g[:, None]
SHOP = part(129.7, 138.06, 134.95, kick(90), fi=.8, fo=.01); SHOP = warm(flt(np.repeat(SHOP.mean(1, keepdims=True), 2, 1), 420, 3600, 3) * 2, 1.6) * .5; SHOP = (SHOP * .5 + conv(SHOP, ROOMS["marble"]) * .55) * db(-6)      # the same tune from the loudspeaker of the supermarket, until the bill tears
VAULT = part(141.0, 149.6, 147.82, kick(84), fi=1.0, fo=.8); VAULT = conv(sweep_lp(VAULT, np.exp(np.interp(t, (141, 146.5, 147.9, 149.6), np.log((150, 150, 420, 300))))), ROOMS["vault"]) * db(-7)      # and through a steel door
music = M + SHOP + VAULT

# ---------- mix ----------
master(dict(voice=.50 * V, music=.55 * make_way(music, act, .58, .40), beds=.62 * make_way(S.render("bed"), act, .6, .25), foley=.76 * make_way(S.render("fx"), act, .55, .22)), "mix.wav", ".mix", solo=S.solo)
