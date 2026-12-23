"""The sound of the film. One line per cue, each with its reason. Run with: python soundmix.py PROJECT
Idea: everything is paper, metal and people. The coffee pot has its own note, a C, like the key of the music. The card reader of today beeps on the same C."""
import json, os
from soundstage import *

DUR = 265.34; N = int(DUR * SR); LN = json.load(open("words.json"))["lines"]
def wt(i, w, k=0): return [q[0] for q in LN[i]["words"] if q[2].strip(".,?!").lower() == w.lower()][k]
ROOMS = dict(desk=room(.22, 220, 7500, .002, ((.004, .5), (.011, .3)), seed=2), shop=room(.75, 200, 6500, .008, ((.009, .4), (.021, .28)), seed=3), store=room(1.5, 180, 5200, .016, ((.019, .3), (.034, .22)), seed=4), dark=room(2.9, 150, 3600, .024, ((.031, .25),), seed=5), street=room(.5, 300, 4000, .03, ((.045, .3), (.083, .2)), seed=6))
S = SoundStage(DUR, "audio/sfx", ROOMS); S.solo = []; C5 = .21                                              # semitones that bring the ring of the pot lid to a clean C
def P(n, at, g, **k): S.play(n, at, g, **k)
def sw(n, semi=0): return swell(S.clip(n), semi)
def bed(n, a, b, g, *k, **o): P(n, a, g, sync=0, loop=True, dur=b - a, fi=o.pop("fi", .6), fo=o.pop("fo", .6), gain=keys(*k) if k else None, bus="bed", **o)
def stroke(n, at, g, **o): P(n, at, g, sync=sw(n, o.get("semi", 0)) - o.get("off", 0), fi=o.pop("fi", .06), fo=o.pop("fo", .12), **o)     # a slide or a pull, loudest at `at`
def tag(n, t0, g=-7, **o): P(n, t0 + .25, g, room=o.pop("room", "desk"), wet=o.pop("wet", .3), **o)               # a paper label lands a quarter of a second after it starts
def ring_(at, g, **o): P("lid_ring", at, g, semi=C5, room=o.pop("room", "dark"), wet=.5, fo=o.pop("fo", 1.5), **o)      # the note of the coffee pot

# ---------- 1. The free pot (0-5.2) ----------
bed("perc", 0, 5.1, -4, (0, 1), (3.6, .9), (5.1, 0), fi=.05, lp=5000)                                           # coffee is coming up inside: the pot is alive
bed("hall", 0, 5.4, -13, lp=1800)                                                                               # air of the gift shop
ring_(.10, -9, fo=2.5)                                                                                          # the pot's own note, on its first picture
tag("tag_a", wt(0, "1966") - .35, pan=-.35)                                                                     # label In 1966
P("lid_a", wt(0, "free") - .28, -9, pan=.05, room="shop")                                                       # FREE rises behind the lid
# ---------- 2. What you had to spend (5.2-13.2) ----------
bed("air_super", 4.7, 13.4, -10, (4.7, 0), (5.5, 1), (12.7, 1), (13.4, 0), lp=4200)                              # inside the supermarket
stroke("cart_a", 5.3, -3, gain=keys((4.5, 0), (5.2, 1), (6.4, .45), (8.4, .3), (9.3, .9), (10.4, .2), (11, 0)), pan=keys((4.6, .7), (6.2, -.2), (8.6, 0), (9.4, .6), (10.4, -.5)), room="store", hp=140)      # the camera rolls along the shelf like a cart, twice
P("keys_4", wt(1, "four") - .35, -7, sync=0, pan=.15, room="desk")                                              # four presses while $480 rolls
stroke("cloth_c", 9.35, -9, pan=glide(8.7, 1.4, .6, -.7), gain=move(8.7, 1.5))                                  # a dark coat passes close to the lens
P("keys_long", wt(2, "five") - .5, -7, sync=.05, pan=-.1, room="desk")                                          # $5,000 needs more keys
# ---------- 3. At the till (13.2-20.6) ----------
P("till_open", 13.02, -7, sync=.23, dur=1.5, fo=.9, lp=8500, gain=keys((12.8, 1), (13.35, 1), (13.7, .22), (14.4, .1)), pan=.25, room="store", wet=.12)                                              # down to the till: the drawer springs open, the bell rings
bed("air_store", 12.8, 20.6, -8, (12.8, 0), (13.8, 1), (18.2, .8), (20.4, 0), lp=3800)                          # the aisles behind her
stroke("note_slide", wt(3, "paid") + .15, -7, pan=glide(wt(3, "paid") - .35, 1.1, -.5, .3))                     # the notes go over the counter
P("till_drawer", 15.45, -8, sync=.72, pan=.25, room="store", wet=.2)                                            # drawer shut, in the pause
P("dime", wt(4, "ten") + .02, -10, lp=8000, pan=-.25, room="desk")                                                        # one dime
P("stamp_tear", wt(4, "one") - .30, -9, pan=.2, room="desk")                                                    # one stamp is torn off the strip
stroke("sheet_b", 20.12, -7, semi=1, gain=move(19.75, .85, GLIDE), room="desk")                                 # the big page comes up behind the stamp
P("lick", wt(5, "licked") + .14, -9, room="desk", wet=.15)                                                      # licked
P("stamp_press", wt(5, "stuck") + .15, -8, room="desk")                                                         # and pressed into the first field
# ---------- 4. One book (20.6-36.5) ----------
bed("hall", 20.2, 36.9, -15, lp=1500)                                                                           # a quiet table
P("riffle_a", 24.42, -8, off=.95, sync=sw("riffle_a") - .95, fi=.25, pan=glide(23.4, 1.2, -.4, .4), room="desk")   # fifty stamps fill the page in a second
P("note_count", wt(6, "twelve") - .1, -12, sync=0, dur=1.15, fo=.25, hp=500)                                    # a counting machine under 1,200
stroke("riffle_b", 25.25, -8, gain=move(24.75, 1.2), room="desk"); P("book_close", 25.82, -5, room="desk")      # the wall of pages closes into one book
tag("tag_b", wt(6, "full") - .2, pan=-.2)                                                                       # label 1 full book
P("crank", wt(7, "hundred") - .1, -6, sync=.55, pan=.1, room="desk")                                            # one pull of the adding machine: $120
tag("tag_c", wt(7, "shopping") - .5, -8, pan=.3)                                                                # label of shopping
P("coin_two", wt(8, "three") - .02, -7, pan=.4, room="desk")                                                    # $3 is this big
tag("tag_d", wt(8, "goods") - .45, -9, pan=.4)                                                                  # label of goods
P("pot_down", 34.12, -6, pan=.1, room="shop"); P("lid_c", 34.22, -13, pan=.15, room="shop")                     # the pot is put down, its lid rattles after it
for i, n in enumerate(("stamp_land_c", "book_two", "stamp_land_d", "stamp_land_b")): P(n, wt(9, "took") + .04 + .2 * i, (-8, -9, -8, -7)[i], pan=-.5 + .13 * i, room="shop")     # four books, four different thumps
tag("tape_a", wt(9, "four") - .3, -8, pan=-.4)                                                                  # red label, torn from the roll
# ---------- 5. The company (36.5-43.2) ----------
stroke("page_c", 36.48, -3, pan=glide(35.9, 1.2, .7, -.7), gain=across(36.5, 1.3), room="desk")                 # a page of stamps passes the lens
bed("office", 36.0, 43.3, -11, (36, 0), (37.3, 1), (42.0, .9), (43.2, 0), cut=keys((36, 3200), (42.2, 3200), (43.1, 250)), semi=-1)     # their offices. The sound goes dull as we dive into the ink of the seal
P("stamp_land_a", 37.05, -7, room="shop")                                                                       # the photograph lands on the pile
tag("tag_e", wt(10, "sperry") - .45, -8)                                                                        # label with the name
stroke("sheet_c", 40.72, -8, lp=8000, pan=glide(40, 1.4, .7, .1), room="desk")                                           # the trademark sheet is pushed in
P("inker", wt(11, "1896") - .1, -5, pan=.1, room="shop")                                                        # an office stamp: registered 1896
# ---------- 6. Three out of five (43.2-56.2) ----------
bed("crowd", 42.2, 51.0, -8, (42.2, 0), (43.3, .8), (44.6, 1), (49.2, 1), (50.8, 0), cut=keys((42.2, 300), (43.3, 1500), (44.4, 5200), (49.3, 5200), (50.6, 700)), room="store", wet=.15)   # out of the ink into the crowd, heard before it is seen. It sinks away when the camera rises
for i, (n, a) in enumerate((("step_a", 43.62), ("scuff_b", 43.98), ("scuff_c", 44.35), ("step_g", 44.62))): P(n, a, (-9, -5, -8, -8)[i], pan=(-.6, .5, -.2, .7)[i], room="store", wet=.35)      # the five step into line
P("crank_b", wt(12, "sixty") - .3, -7, sync=.05, room="desk")                                                   # 60% comes up
tag("tag_f", wt(12, "american") - .4, -9)                                                                       # label of American consumers
for i, n in enumerate(("deal", "tag_g", "tag_h")): P(n, wt(12, "saved") + .0 + .2 * i, -7, pan=(-.4, .05, .5)[i], room="desk")           # three stamps on three people
P("book_down", 50.72, -8, pan=-.1, room="shop")                                                                 # the book again, this time without a price
P("pulley", wt(13, "idea") - .62, -14, sync=0, dur=.75, fo=.3, pan=.2, room="shop"); P("tag_n", wt(13, "idea") - .2, -9, pan=.2, room="desk")    # the empty price tag drops on its cord and swings
bed("hall", 50.2, 56.6, -14, lp=1500)
# ---------- 7. Who paid? (56.2-60.7) ----------
P("chain_on", 56.22, -7, lp=8500, sync=.17, pan=.1, room="dark", wet=.3)                                                 # somebody pulls a lamp chain, the pot stands in the light
ring_(56.62, -8, fo=2)                                                                                          # its note, now alone in a dark room
bed("hall", 56.2, 61.2, -14, (56.2, 1), (59, .8), (59.8, .25), (60.6, .25), (61.2, 0), lp=700)
# (59.0-60.8: the music stops, nothing moves. The question stands in silence.)
# ---------- 8. Backwards (60.7-70.5) ----------
stroke("strip_a", 61.55, -4, gain=move(60.6, 2.3), pan=glide(60.8, 1.8, -.4, .5), room="desk")                  # the strip runs along with the camera
stroke("strip_b", 63.75, -5, gain=move(62.85, 2.1), pan=glide(62.95, 1.9, -.5, .6), room="desk")                # and again, faster, to where it came from
bed("air_deli", 63.0, 70.52, -18, (63, 0), (65, 1), (70.5, 1), lp=3200, fo=.05)                                 # a small grocer
P("key_c", 64.95, -7, pan=0, room="store", wet=.2)                                                              # the till stands still
tag("tag_i", wt(18, "grocer") - .35, -8)                                                                        # label the grocer paid
P("keys_two", wt(18, "two") - .45, -6, sync=.05, room="desk")                                                   # $2.65 is rung up
P("book_a", wt(18, "fill") - .02, -11, room="shop")                                                              # one full book on the counter
# ---------- 9. Hold on (70.5-76.5) ----------
P("drawer", 70.52, -3, sync=.56, pan=-.1, room="shop")                                                          # the till slams shut, music and store stop with it
bed("hall", 70.6, 77.0, -17, lp=900)                                                                            # almost nothing
P("tag_j", 72.45, -7, pan=-.4, room="desk")                                                                     # one price is hung on the cord
P("clatter", wt(20, "you") + .12, -9, pan=.4, room="shop")                                                      # the pot slides in with a clank
P("tape_b", wt(20, "you") + .02, -11, pan=.4, room="desk"); stroke("rope", wt(20, "you") + .3, -13, pan=.1, dur=.9)       # its red price pulls the cord down
# ---------- 10. Wholesale (76.5-86.8) ----------
stroke("jars_slide", 76.6, -4, gain=across(76.5, 1.8), pan=glide(75.8, 1.6, .7, -.5), room="store", wet=.3)     # a box of goods is dragged past
bed("hall", 76.0, 84.0, -8, (76, 0), (77.2, 1), (82.2, .9), (83.8, 0), lp=2600)                                 # the shipping room
tag("tag_k", 76.9, -10, pan=-.2)                                                                                # label S&H shipping room
for i, (n, x) in enumerate((("lid_d", 0), ("teapot", .5), ("clatter_b", -.5))): P(n, wt(21, "bought") + .62 + .17 * i, -9 - i, pan=x, room="store", wet=.3)       # three pots come off the truck
P("ratchet", wt(21, "valued") + .02, -13, sync=0, dur=1.0, fo=.2, pan=-.4, room="desk")                         # the price is cranked up
tag("tag_l", wt(21, "wholesale") - .3, -9, pan=-.2); tag("tape_c", wt(21, "shop") - .35, -8, pan=-.1)          # labels wholesale and shop price
stroke("notes_flip", 82.72, -5, gain=move(81.9, 1.7), pan=glide(82.0, 1.4, -.6, .2), room="desk")              # the money comes first
tag("tag_o", wt(22, "up") - .3, -9, pan=.1)                                                                     # label up front
P("door_in", wt(22, "came") + .1, -8, sync=.62, pan=.3, room="shop")                                            # months later: you come in at the gift shop door
bed("air_store", 84.0, 87.2, -12, lp=2600)
# ---------- 11. One in seven (86.8-94.8) ----------
stroke("papers_flop", 86.98, -5, room="desk")                                                                   # the stamps drop onto the table
stroke("flutter_a", wt(23, "never") + .7, -7, gain=move(wt(23, "never") - .3, 2.2, GLIDE), pan=glide(wt(23, "never"), 1.9, 0, .8))        # one of them flies off for good
tag("tape_e", wt(24, "covered") - .5, -8)                                                                       # label covered
bed("rooftops", 91.4, 95.1, -5, (91.4, 0), (92.8, 1), (94.4, 1), (95.0, 0), lp=1100)                            # the street in front of the old grocery
P("book_d", wt(25, "bill") + .02, -5, pan=-.2, room="street"); P("tag_e", wt(25, "bill") + .02, -8, semi=-2, pan=-.2, room="street")      # THE BILL is slapped on the window
# ---------- 12. Pennies (94.8-111.4) ----------
P("coins_rain", 94.0, -9, lp=7500, sync=0, dur=4.2, fi=.7, fo=1.2, gain=keys((94, 0), (94.8, 1), (95.8, .75), (97.0, .4), (98, 0)), room="desk", wet=.15)       # through the dark window into a heap of pennies
P("coins_dump", 94.95, -10, lp=7500, sync=sw("coins_dump") - 2.2, off=2.2, dur=2.2, fo=.8, room="desk", wet=.15)
stroke("sheet_a", 97.62, -6, gain=move(97.0, 1.5), room="desk")                                                 # the report slides over them
tag("tag_j", wt(27, "five") - .35, -9, semi=-2, pan=-.2)                                                        # label 5 big chains
stroke("marker_a", 100.38, -9, lp=7500, pan=.1, room="desk", wet=.15)                                                    # a pencil ring round the line
stroke("page_a", 101.55, -7, pan=glide(100.9, 1.6, .5, -.6), room="desk")                                       # that page is turned away
P("coins_rain", 103.1, -12, lp=7500, sync=0, off=6, dur=1.7, fi=.2, fo=.35, gain=move(103.0, 1.9), pan=-.4, room="desk")  # a column of pennies grows
stroke("strip_c", wt(29, "stamps") + .3, -6, off=.5, dur=2.2, gain=move(wt(29, "stamps") - .45, 1.8), pan=.4, room="desk")     # the column of stamps passes it
tag("tag_d", 104.2, -7, semi=2, pan=-.4); tag("tag_n", wt(29, "stamps") + .25, -11, semi=-2, pan=.4)           # labels profit and stamps
ring_(108.75, -12)                                                                                              # up to the pot again
P("shutter", 111.36, -8, lp=8000, room="desk")                                                                           # the eye closes
# ---------- 13. Twenty-one cities (111.4-120.9) ----------
P("slide_a", 111.52, -5, sync=.05, room="shop")                                                                 # and opens like the next slide in a projector
bed("office", 111.5, 121.2, -10, lp=2600)                                                                       # the archive
P("inker_b", wt(31, "department") - .16, -9, room="shop")                                                       # an official stamp
stroke("page_d", 115.98, -6, gain=move(115.4, 1.6), room="desk")                                                # down, one page further
for i, (n, s) in enumerate((("type_a", 0), ("type_b", 0), ("type_a", -1.5))): P(n, wt(32, "twenty-one") - .72 + .24 * i, -9, semi=s, room="desk")                # 21 is typed
P("riffle_b", 118.62, -8, sync=sw("riffle_b", 2), semi=2, pan=glide(118.2, .9, -.5, .5), room="desk")           # twenty-one cards are dealt
stroke("riffle_c", 120.02, -9, dur=1.1, pan=glide(119.5, 1.0, -.5, .5), room="desk")                            # a stamp on each: after
# ---------- 14. Prices (120.9-131.9) ----------
stroke("cart_b", 121.0, -5, gain=across(120.9, 1.5), pan=glide(120.2, 1.4, .7, -.6), room="store", hp=150)      # back between the shelves
bed("air_deli", 120.5, 132.3, -18, (120.5, 0), (121.8, 1), (131.4, 1), (132.3, 0), lp=3000)
P("ratchet", 122.25, -13, sync=0, semi=-2, room="desk", pan=glide(122, 1.6, -.5, 0)); P("ratchet_b", 123.75, -12, sync=0, semi=-1, room="desk", pan=glide(123.6, 1.6, 0, .4))      # both prices are cranked up, notch by notch
tag("tag_c", wt(33, "stamps") - .45, -9, semi=-2, pan=-.1); tag("tag_f", wt(33, "stores", 1) - .3, -10, semi=2, pan=.1)      # labels with and without stamps
stroke("page_e", 126.45, -7, pan=glide(125.9, 1.3, .6, 0), room="desk")                                         # the page with the number
stroke("marker_b", 127.38, -8, pan=.15, room="desk", wet=.15)                                                   # ringed
for i, n in enumerate(("key_b", "key_d", "key_a")): P(n, wt(34, "six") + .16 + .24 * i, -9 + i, room="desk")    # 0, 6, percent
P("book_c", 129.72, -9, room="shop")                                                                            # your book
P("splash", wt(35, "seventy") + .02, -10, lp=8000, pan=.1, room="desk")                                                   # small change: 70 cents
# ---------- 15. The receipt (131.9-141.2) ----------
P("step_f", 131.92, -8, pan=.5, room="store", wet=.35); P("step_h", 132.42, -6, pan=.15, room="store", wet=.35)     # she walks up
bed("air_store", 131.4, 141.6, -11, (131.4, 0), (132.8, 1), (140.6, 1), (141.6, 0), lp=2800)
P("printer", 134.28, -10, lp=7000, sync=0, dur=2.05, fo=.25, pan=.2, room="desk")                                         # her receipt is printed
for i, (t0, o) in enumerate(((135.4, .4), (wt(38, "store's") + .2, .75), (wt(39, "down") - .25, .9))): P(("pencil_a", "pencil_a", "pencil_b")[i], t0, (-8, -12, -8)[i], lp=7500, sync=0, off=o, dur=.55, fi=.04, fo=.12, pan=.15, room="desk", wet=.15)     # each payer is underlined
# ---------- 16. The crowd (141.2-149.6) ----------
bed("crowd_hall", 140.5, 148.0, -4, (140.5, 0), (142.2, .5), (144.8, .9), (146.6, 1), (147.35, 0), lp=5500, room="store", wet=.15)     # the crowd comes in and grows
P("tag_m", 141.72, -10, semi=2, room="shop")                                                                     # the stamp that calls them
P("walk", 141.9, -7, sync=0, dur=3.3, fi=.3, fo=.8, pan=glide(141.9, 3, -.6, .4), room="store", wet=.4)        # hurried heels
for i, (n, a) in enumerate((("scuff_a", 142.9), ("step_b", 143.45), ("step_e", 144.15))): P(n, a, (-11, -9, -7)[i], pan=(.6, -.5, -.3)[i], room="store", wet=.35)
P("till_bell", wt(40, "sale") + .05, -9, pan=.3, room="store")                                                  # every sale
tag("tape_f", wt(40, "cheaper") - .35, -9)                                                                      # label cheaper to serve
bed("low_hum", 146.9, 150.0, -6, (146.9, 0), (147.8, 1), (149.3, 1), (150, 0), lp=900)                          # the other store: only the freezers
for i, (n, a) in enumerate((("step_a", 147.62), ("step_c", 148.35), ("step_e", 149.02))): P(n, a, -8 - i, semi=-1, pan=.3 - .25 * i, room="dark", wet=.55)      # and one customer, leaving
stroke("cloth_c", 149.62, -3, semi=-2, gain=across(149.6, 1.5), pan=glide(148.9, 1.6, .8, -.8))                 # someone passes right in front of us
# ---------- 17. Not everywhere (149.6-163) ----------
bed("hall", 149.6, 163.4, -13, lp=1700)
stroke("flutter_b", 150.25, -9, pan=-.1, room="desk")                                                           # the tags still move on their lines
stroke("pulley", 153.75, -11, gain=move(153.0, 1.6), pan=.2, room="shop")                                       # two are hoisted up the line
tag("tape_b", wt(43, "more") - .4, -10, semi=-2)                                                                # label rose more
stroke("papers_drop", wt(44, "eight") + .42, -8, pan=-.1, room="desk")                                          # eight come down
tag("tag_b", wt(44, "fell") - .2, -10, semi=-3, pan=.1)                                                         # label fell
stroke("sheet_d", 160.25, -6, gain=move(159.7, 1.5), room="desk")                                               # the next page of the report
for i, (t0, n, o) in enumerate(((160.65, "pencil_b", .85), (161.2, "pencil_c", .3))): P(n, t0, -10, sync=0, off=o, dur=.6, fi=.04, fo=.12, pan=glide(t0, .6, -.4, .4), room="desk", wet=.15)   # two lines underlined
# ---------- 18. Ahead (163-173.6) ----------
P("bag_down", 163.12, -6, sync=.38, pan=.1, room="shop")                                                        # a bag on the gift counter
bed("air_store", 162.6, 173.2, -11, (162.6, 0), (164, 1), (172.6, .9), (173.1, 0), lp=2800, semi=-1)
for i, n in enumerate(("book_b", "book_d", "book_c", "book_a")): P(n, wt(47, "filled") + .28 + .22 * i, (-12, -10, -11, -12)[i], semi=(0, 2, 1, 3)[i], pan=-.45, room="shop")       # filled books stack up
stroke("page_b", 168.95, -7, pan=glide(168.3, 1.4, .6, -.1), room="desk")                                       # the summary of the report
P("pencil_c", 169.75, -10, sync=0, off=0, dur=.95, fi=.05, fo=.15, pan=glide(169.7, 1, -.2, .4), room="desk", wet=.15)     # the sentence that says it
tag("tag_k", wt(48, "savers") - .3, -10, semi=-2, pan=-.3); tag("tag_l", wt(48, "higher") - .3, -10, semi=2, pan=.3)
P("dime_b", wt(48, "got") + .1, -9, pan=-.3, room="desk"); P("coin_b", wt(48, "prices") + .1, -9, pan=.3, room="desk")       # $3 against 70 cents
P("wall_switch", 173.22, -2, sync=.12, room="dark", wet=.5)                                                     # the store lights go out, and the music with them
# ---------- 19. The line behind you (173.6-195): no music ----------
bed("low_hum", 173.2, 195.3, -8, (173.2, 0), (174.4, 1), (192.6, 1), (193.6, .35), (195.2, 0), lp=520, semi=-2)      # freezers in the dark
bed("tube_hum", 173.6, 193.0, -21, (173.6, 0), (175.5, 1), (188, .8), (192.8, 0), hp=300, lp=4000)              # one tired lamp over the line
for n, a, g, x in (("scuff_a", 176.05, -9, -.3), ("step_c", 177.6, -11, .1), ("scuff_b", 178.75, -11, .4), ("step_g", 180.25, -12, -.4)): P(n, a, g, semi=-1.5, pan=x, room="dark", wet=.6)     # people shuffle forward
for i, (n, s) in enumerate((("tag_g", -3), ("tag_a", -4), ("tag_h", -5), ("tag_d", -4))): tag(n, 177.6 + .55 * i, -15, semi=s, pan=-.3 + .2 * i, room="dark", wet=.4)       # the same price for each, barely heard
for i, n in enumerate(("step_b", "step_d", "step_h", "step_f", "step_a")): P(n, 181.55 + .69 * i, -9 - 2 * i, semi=-1, pan=.1 + .17 * i, room="dark", wet=.55)    # one of them leaves
stroke("sheet_c", 182.05, -13, semi=-2, dur=1.2, pan=-.2, room="dark")                                          # the stamps stay on the counter
stroke("page_f", 183.85, -8, semi=-1, room="dark", wet=.4)                                                      # a page that was never filled
P("key_a", wt(53, "bought") - .02, -11, semi=-3, room="dark", wet=.4); P("till_drawer", wt(53, "bought") + .62, -10, sync=.72, semi=-2, room="dark", wet=.5)       # the till is opened: nothing
ring_(189.35, -11, fo=1.2, dur=3.4)                                                                             # the pot they paid for
P("lid_ring", wt(55, "never") - .02, -11, rev=True, off=5.2, semi=C5, sync=1.5, dur=1.55, fi=.6, fo=.02, room="dark", wet=.15)      # the note runs backwards and is cut off: gone
# ---------- 20. The store across the street (195-206.5) ----------
bed("rooftops", 194.6, 202.9, -8, (194.6, 0), (195.8, 1), (201.8, 1), (202.9, 0), off=20, lp=1500)              # out on the street
P("bell_two", 198.55, -8, pan=-.1, room="street"); P("walk", 198.0, -6, sync=0, off=5, dur=2.0, fi=.3, fo=.5, pan=glide(198, 1.8, .7, 0), room="street", wet=.4)      # door of the first store, and people hurry to it
P("stamp_land_d", wt(57, "stamps") - .1, -7, semi=-3, pan=-.4, room="street"); tag("tape_a", wt(57, "first") - .3, -9, semi=2, pan=.2)       # a stamp on its front, label first
P("stamp_land_c", wt(58, "stamps") - .15, -8, semi=-5, pan=.4, room="street"); P("door_out", wt(58, "stamps") + .35, -11, sync=.45, pan=.2, room="street")      # the neighbour does the same, and its door rings
for i, n in enumerate(("tag_m", "stamp_land_a", "book_down")): P(n, 203.05 + .15 * i, -10, semi=(0, 2, 5)[i], pan=(-.5, 0, .5)[i], room="desk")      # three photographs
for i, n in enumerate(("tag_j", "deal")): P(n, wt(59, "two") + .12 + .3 * i, -10, semi=(3, -3)[i], pan=(-.45, .05)[i], room="desk")       # two of three get a stamp
tag("tag_o", wt(59, "1963") - .4, -10, semi=2, pan=-.3)
# ---------- 21. Everyone, then nobody (206.5-218.7) ----------
stroke("riffle_d", 206.75, -10, off=.7, dur=1.6, pan=glide(206.2, 1.2, .6, -.3), room="desk")                    # stamps everywhere
bed("hall", 206.0, 212.2, -14, lp=1700)
tag("tag_i", wt(60, "nobody") - .3, -10, semi=-2)
stroke("papers_fall", 210.15, -9, gain=move(209.4, 1.9, GLIDE), room="desk")                                    # they all fall
P("book_c", 210.42, -7, semi=-3, room="shop"); P("tag_e", 210.42, -9, semi=-4, room="shop")                     # and the bill is left on the table
bed("concerned", 211.2, 219.2, -11, (211.2, 0), (213, 1), (217.6, 1), (219, 0), lp=3800, room="street", wet=.2)  # 1966, in front of the supermarket: worried voices
bed("women", 212.0, 219.0, -9, (212.5, 0), (215, 1), (217.8, 1), (219, 0), lp=4200, room="street", wet=.2)     # more and more of them
tag("tape_c", wt(62, "boycotting") - .4, -8, semi=-2, pan=-.2); tag("tag_h", wt(62, "cost") - .35, -10, semi=-2, pan=.2)
stroke("marker_c", wt(62, "target") - .05, -7, room="desk", wet=.15)                                            # stamps are ringed as a target
# ---------- 22. The tower (218.7-225) ----------
P("riffle_a", 219.85, -7, sync=sw("riffle_a", -3), semi=-3, gain=keys((218.2, 0), (218.7, .8), (220.2, 1)), pan=-.3, room="shop")     # the tower of books goes up
bed("hall", 218.4, 225.2, -13, lp=1700)
tag("tag_l", wt(63, "1969") - .4, -10, semi=-2, pan=.35)
P("books_fall", wt(64, "fallen") + .42, -5, sync=.66, pan=-.2, room="shop"); P("books_fall_b", wt(64, "fallen") + .75, -4, sync=.1, pan=.1, room="shop"); stroke("papers_drop", wt(64, "fallen") + 1.2, -11, semi=-2, pan=-.1, room="shop")      # two thirds of it come down
P("lid_b", 223.12, -13, semi=-3, pan=.4, room="street")                              # the old sign of the filling station
# ---------- 23. Your wallet (225-235) ----------
stroke("sheet_a", 225.05, -5, semi=2, gain=across(225, 1.5), pan=glide(224.4, 1.4, .7, -.6), room="desk")       # a clean new sheet
stroke("leather", 226.95, -8, gain=move(226.2, 1.6), room="desk")                                               # a wallet opens
stroke("wallet_in", wt(65, "moved") + .32, -6, room="desk")                                                     # the idea slips in
bed("air_today", 228.4, 235.4, -10, (228.4, 0), (230, 1), (231.4, 1), (233, .35), (235.2, 0), lp=6000)          # a shop of today
P("card_in", wt(66, "card") + .12, -5, pan=.15, room="desk", wet=.15)                                           # card in the reader
tt = np.arange(int(.16 * SR)) / SR; beep = (np.sin(2 * np.pi * 2093.0 * tt) * np.minimum(1, np.minimum(tt / .004, (.16 - tt) / .02)))[:, None] * .3
P(beep, wt(66, "card") + .5, -13, sync=0, pan=.15, room="desk", wet=.3)                                         # the reader answers, on the same C as the pot
for i, s in enumerate((0, 3, 5, 7, 10)): P(("coin_a", "coin_b")[i % 2], wt(66, "points") + .1 + .11 * i, -11, semi=s, pan=-.4 + .2 * i, room="desk")     # points drop up the scale
tag("tag_f", wt(67, "shop") - .35, -10, semi=-2, pan=-.1)
P("till_feed", wt(67, "fee") - .1, -11, sync=0, dur=.9, fo=.2, room="desk")                                     # the fee is printed
stroke("strip_b", wt(67, "fee", 1) + .6, -8, semi=3, gain=move(wt(67, "fee", 1) - .1, 1.6, GLIDE), pan=glide(wt(67, "fee", 1), 1.5, .3, -.3), room="desk")     # stamps run from the fee to the points
# ---------- 24. Boston (235-243) ----------
bed("rooftops", 234.5, 239.0, -15, (234.5, 0), (235.5, 1), (238.2, 1), (239, 0), off=36, lp=2600)                # above the city
P("stamp_land_a", 235.95, -8, semi=-2, room="desk"); tag("tag_g", wt(68, "2010") - .4, -11, semi=3, pan=-.3); tag("tag_b", wt(68, "boston") - .35, -11, semi=2, pan=.2)       # a photograph and its labels
P("calc_a", wt(68, "did") - .35, 0, sync=0, dur=1.6, fo=.2, room="desk")                                       # somebody works it out
bed("air_today", 238.2, 243.0, -11, (238.2, 0), (239.4, 1), (242, 1), (243, 0), off=22, lp=6000)
stroke("notes_hand", 239.2, -6, pan=.3, dur=1.4, room="desk")                                                   # cash on the counter
P("note_count", wt(69, "helping") + .75, -10, sync=0, dur=1.7, fi=.1, fo=.4, hp=300, pan=glide(wt(69, "helping"), 2, .3, 0), room="desk")       # it is counted into the card reader
tag("tape_d", wt(69, "pay") - .2, -11, dur=1.0)
for a in (242.36, 242.56): P(beep, a, -13, sync=0, room="desk", wet=.3)                                         # approved
# ---------- 25. The answer (243-265.34) ----------
bed("perc", 242.7, 252.6, -10, (242.7, 0), (243.4, 1), (246, .8), (250.8, .55), (252.4, 0), off=4, lp=5000)     # back to the pot of the first picture, still bubbling
ring_(243.12, -6)                                                                                               # its note
for i, (k, w, n, c) in enumerate(((71, "store", "tag_a", "coin_a"), (72, "shop", "tag_k", "coin_b"), (73, "you", "tag_c", "dime_b"))): tag(n, wt(k, w) - .35, -9, semi=(1, -1, 0)[i], pan=-.3); P(c, wt(k, "little") + .05, -9, semi=(-2, -1, 0)[i], pan=.35, room="desk")      # three names, and each puts a coin down
bed("low_hum", 251.4, 263.9, -10, (251.4, 0), (253.2, 1), (260, .8), (263.6, .5), (263.9, 0), lp=600, semi=-2)  # the dark store again
P("scuff_c", 252.75, -6, semi=-1, pan=.35, room="dark", wet=.5); P("step_c", 253.5, -7, semi=-1, pan=.05, room="dark", wet=.55)      # she is still standing there
stroke("cloth_d", 253.05, -12, pan=.1, room="dark")
P("glass_a", 255.42, -6, pan=-.35, room="shop"); P("glass_c", 255.62, -7, pan=.35, room="shop")                 # two glasses of the same milk
tag("tag_d", wt(75, "same") - .35, -11, semi=-1)
stroke("strip_a", wt(76, "left") + .1, -3, semi=-2, dur=1.0, room="dark")                                      # her stamps, pushed aside
for i, n in enumerate(("step_h", "step_b", "step_f", "step_d", "step_g", "step_a")): P(n, 259.0 + .714 * i, (-9, -10, -12, -9, -15, -17)[i], semi=-1, pan=.05 + .14 * i, room="dark", wet=.6)     # she walks out of the picture
ring_(259.52, -10)                                                                                              # the pot she never had, on the last chord
P("door_out", 262.95, -13, sync=.45, pan=.75, lp=3800, room="dark", wet=.6)                                     # the shop door, far away
P("chain_off", 263.78, -4, sync=.29, pan=.05, room="dark", wet=.4)                                              # and the lamp goes off

# ---------- the music: the user's own track, cut on its beats, never sped up ----------
TR = level(stereo(read("music.wav")), -20); music = np.zeros((N, 2)); HALL = room(4.6, 160, 3800, .01, seed=9)
def play(a, m, b, fi=.02, fo=.05, tail=0):
    """The track from its second m, heard from film second a to b. tail: what sounds at the end rings on in a large room."""
    i, j, n = int(a * SR), int(m * SR), int((b - a) * SR); x = TR[j:j + n].copy(); n = len(x); k = max(1, int(fi * SR)); x[:k] *= np.sin(np.linspace(0, np.pi / 2, k))[:, None]; k = max(1, int(fo * SR)); x[-k:] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None]; music[i:i + n] += x[:N - i]
    if tail: q = x[-int(1.1 * SR):].copy(); q[:int(.5 * SR)] *= np.linspace(0, 1, int(.5 * SR))[:, None]; y = np.vstack([q, np.zeros((int(5 * SR), 2))]); y = conv(y, HALL) * tail; s = i + n - len(q); e = min(N, s + len(y)); music[s:e] += y[:e - s]
play(0, 0, 59.15, fo=.25, tail=.34)                                      # from the first frame to the question. "So who?" is asked into its echo
play(60.85, 60.23, 71.2)                                                 # back on a downbeat, with the first pull of the strip
music = tape_stop(music, 70.42, 71.05); music[int(71.05 * SR):] = 0      # "Hold on": it runs down like a record player whose plug was pulled
play(76.55, 69.82, 173.18, fo=.12, tail=.40)                             # picks up where it was stopped, and goes out with the lights
play(194.92, 160.72, DUR, fi=.06)                                        # after the silence. Set so that its break ends on "The store did" and its last chord falls on the empty counter
t = np.arange(N) / SR
ride = np.interp(t, [0, .5, 4.7, 5.4, 42.6, 44, 55.8, 56.4, 59, 110.2, 111.4, 113, 171.5, 173, 178, 195, 197, 223.5, 225, 239, 246.4, 250, 256.8, 258.5, DUR], [.9, 1, 1, 1, 1, 1, 1, .8, .8, .95, .75, 1, 1, .85, .8, 1, 1, .95, 1, 1.05, .74, .74, .74, .95, 1])
V = voice_chain(read("voice.wav"), N); act = speaking(V)
master(dict(voice=.52 * V, music=.47 * make_way(music * ride[:, None], act, .64, .42), beds=.95 * make_way(S.render("bed"), act, .6, .25), foley=limit(1.2 * make_way(S.render("fx"), act, .55, .15), .55)), "mix.wav", ".mix", solo=S.solo, fade_in=.02, fade_out=.5, peak=-3.0)
