"""Every sound in the film: name = (Freesound id, from second, to second[, noise reduction in dB]). All CC0.
python sfx.py get IDS --out sounds | python sfx.py cut clips.py --in sounds --out audio/sfx | python sfx.py credits clips.py --out audio/CREDITS.md"""
CLIPS = dict(
    # toasters: seven real ones
    toastpop_a=(444430, .02, .80), toastpop_b=(344410, .36, .95), toastpop_c=(272232, 25.08, 26.1), toastpop_d=(546884, 4.94, 5.6), toastpop_e=(503574, 7.08, 8.0), toastpop_f=(56268, 0, .26), toastpop_g=(272232, 0, .7), toastpop_h=(197897, 2.72, 3.3), toastpop_i=(144196, .06, .25), toastpop_j=(197897, 8.86, 9.5), toastpop_k=(197897, 7.05, 7.7), toastpop_l=(272232, 3.76, 4.6),
    toastdown_a=(503574, 1.02, 2.6), toastdown_b=(272232, 5.72, 6.9), toasthum=(272232, 7.2, 22.0),
    metalset_a=(197897, .42, 1.0), metalset_b=(197897, 2.15, 2.7), metalset_c=(197897, 4.45, 5.02), metalset_d=(197897, 6.32, 6.95), metalset_e=(353502, 2.38, 2.95), metalset_f=(353502, 4.74, 5.1), metalset_g=(197897, 8.42, 8.86), metalset_h=(272232, 1.8, 2.7), metalset_i=(546884, .3, .95),
    # places
    hearing=(196099, 4, 20), bankhall=(490219, 8, 34), crowd33=(405308, .3, 14), street20=(237471, .5, 18.5), plaza=(216907, 1, 12), papers=(135097, 5, 19), dome=(557380, 4, 22), street60=(457617, 14, 36), office=(480780, 3, 14), fridge=(215144, 1, 24), night=(427841, 6, 15), nightcity=(372084, 40, 62),
    emptyhall=(241658, 2, 34), market=(370969, 7, 21), vaultair=(472678, 1, 10), meeting=(205174, 2, 15), birds=(563547, 1, 15), boston=(138248, .5, 9.6), hum=(107216, 2, 7), stopwatch=(508859, 0, 6),
    # paper, pen and stamp
    line_a=(377124, .36, 1.75), line_b=(377124, 3.1, 5.12), line_c=(377124, 6.25, 7.62), line_d=(377124, 8.72, 10.35), pensign_a=(326961, 1.15, 2.5), slip_a=(147283, 0, 1.12), slip_b=(444431, .25, .95), bigpage_a=(164806, .5, 1.4), bigpage_b=(164806, 2.1, 2.95), bigpage_c=(332110, 1.2, 2.45), bigpage_d=(460103, 1.4, 2.1),
    stamp_a=(461888, .05, .5), stamp_b=(461888, .7, 1.1), stamp_c=(461888, 3.18, 3.7), stamp_d=(461875, 4.5, 5.1), stamp_e=(461888, 6.1, 6.6), stamp_f=(362624, .03, .28), typewriter=(388496, 3.88, 6.0), carriage=(345955, 0, 2.8), markerwrite_a=(119926, 2.75, 5.4), markerwrite_b=(467201, 4.0, 5.2),
    tagslap_a=(131334, 0, .3), tagslap_b=(131335, 0, .3), tagslap_c=(125783, .34, .75), tagslap_d=(131337, 0, .19), tagslap_e=(125783, 3.12, 3.6), tagslap_f=(121188, 0, .28), tagslap_g=(125783, 5.76, 6.2), tagslap_h=(125783, 7.78, 8.25), tagslap_i=(125783, 1.85, 2.3), tagslap_j=(125783, 4.55, 4.9), tagslap_k=(125783, 9.72, 10.1), cardboard=(121188, 0, .32),
    tagswing_a=(481851, 2.2, 3.4), tagswing_b=(339015, 1.45, 2.35), tagswing_c=(481851, 5.1, 5.9), tagswing_d=(481851, 11.3, 12.2), tagswing_e=(481851, 6.2, 7.3), tagswing_f=(481851, 3.0, 3.7), cardflip_a=(84322, .24, .8), cardflip_b=(507214, 1.5, 1.85), cardflip_c=(507214, 5.42, 5.95), cardflip_d=(507214, 2.42, 3.2),
    papertear=(543250, 2.28, 3.65), wrap=(173939, 2.2, 4.6), peel=(444366, .38, 1.12), trimmer=(352316, 1.95, 2.75), notesfly=(320913, 4.8, 9.0),
    # money
    billriffle_a=(419942, 1.3, 2.1), billriffle_b=(118255, 1.2, 3.5), billriffle_c=(407138, .8, 1.35), cardeal_a=(423768, .95, 1.35), cardeal_b=(256508, 3.1, 3.8), billcount_a=(178097, 0, 3.1), billcount_b=(40952, 2.4, 4.1), cashdrop_a=(496448, .92, 1.3), cashdrop_b=(517723, .03, .5), addmachine=(396467, 0, 3.55), cart=(232515, .3, 3.5), tillkeys=(584168, 1.48, 4.45), register=(351304, .48, 2.5),
    coinflip=(551308, .03, .8), coindrop=(386452, 11.15, 13.8), ding_a=(398281, 0, 3.0), ding_b=(549207, 6.4, 8.6),
    # stone, metal, wood, glass
    gate=(426617, 5.62, 7.1), stoneslide_a=(567395, 0, .88), stoneslide_b=(567395, 1.75, 2.78), stoneslide_c=(567395, 3.2, 4.25), stoneslide_d=(567395, 4.9, 6.0), stoneslide_e=(567395, 6.4, 7.45), stoneslide_f=(567395, 7.85, 8.75), strain=(218163, 3.7, 6.8), rumble=(381645, .25, 3.8),
    glass=(341070, .16, 1.0), vaultopen=(445099, .03, 2.6), bolts=(394894, .3, 3.9), glassslide_a=(489755, .3, 1.3), glassslide_b=(505965, 1.9, 3.5), glassslide_c=(505965, 3.75, 6.0), marbleslide=(391789, 2.05, 3.05), ratchet=(85722, .2, 1.5), chalk_a=(440442, .1, 3.9), chalk_b=(440441, .1, 2.2),
    # objects and people
    gavel_a=(80448, .86, 1.7), gavel_b=(80447, .7, 1.4), steps=(633292, 3.6, 7.4), ribbon_a=(318773, .98, 1.95), ribbon_b=(318773, 2.35, 2.85), umbrella=(235494, .15, 1.1), suitcase=(85699, .15, 1.1), tvon=(50760, .1, 2.2), twang=(440701, 9.2, 10.4), horn20=(480002, .5, 2.4), hooves=(388391, 0, 5.3), chair=(452578, .3, 2.6), plush=(627330, 12.9, 13.4), squeak=(464744, 3.85, 4.25), laugh=(17121, 0, 2.8), clock=(35687, 1.0, 12.0, 10),
    v8start=(511766, 4.6, 14.0), switch_a=(383842, .25, .6), switch_b=(383842, 1.68, 2.1), switch_c=(139970, 1.3, 2.3), switch_d=(383842, 4.55, 4.95), neonon=(500693, .2, 5.0), tires=(66048, 5.0, 9.0), powerdown=(629932, .05, .5), carpass=(233689, 6.0, 11.0), cardoor_a=(419577, 6.3, 7.2), cardoor_b=(123017, .15, .95), suspension=(86234, .8, 1.7), keys=(68139, .1, 1.7),
    rope=(231438, 9.3, 12.8), rope_b=(231438, 14.4, 17.4), flagrope=(216907, 22.7, 27.5), snap=(537084, 15.45, 16.8), ropefall=(556503, 2.68, 3.6), cablezip=(610180, .78, 1.12), banner_a=(389170, .08, .5), banner_b=(517723, .03, .6), unplug=(209016, 3.32, 3.8), spark=(189630, .01, .16), cord=(556503, 6.6, 7.4), cord_b=(556503, 13.9, 14.7), plugclink_a=(543237, 3.24, 3.7),
    doorbell=(494565, .25, 2.2), bells=(390120, 0, 5), spring=(245819, .03, 1.8),
)
