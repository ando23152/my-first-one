# Content for improve2_pass.py (Dec 25, 2026). {R} = relative root.

UPDATED = ("2026-12-25", "Dec 25, 2026")

# ---- tap drill & clearance hole chart (typical published shop values) ----
TAP_INCH = [  # size, tpi, tap drill, decimal, close clearance, free clearance
    ("#2", "56", "#50", 0.0700, "#43 (0.0890)", "#41 (0.0960)"),
    ("#4", "40", "#43", 0.0890, "#32 (0.1160)", "#30 (0.1285)"),
    ("#6", "32", "#36", 0.1065, "#27 (0.1440)", "#25 (0.1495)"),
    ("#8", "32", "#29", 0.1360, "#18 (0.1695)", "#16 (0.1770)"),
    ("#10", "24", "#25", 0.1495, "#9 (0.1960)", "#7 (0.2010)"),
    ("#10", "32", "#21", 0.1590, "#9 (0.1960)", "#7 (0.2010)"),
    ("1/4", "20", "#7", 0.2010, "F (0.2570)", "H (0.2660)"),
    ("1/4", "28", "#3", 0.2130, "F (0.2570)", "H (0.2660)"),
    ("5/16", "18", "F", 0.2570, "P (0.3230)", "Q (0.3320)"),
    ("5/16", "24", "I", 0.2720, "P (0.3230)", "Q (0.3320)"),
    ("3/8", "16", "5/16", 0.3125, "W (0.3860)", "X (0.3970)"),
    ("3/8", "24", "Q", 0.3320, "W (0.3860)", "X (0.3970)"),
    ("1/2", "13", "27/64", 0.4219, "33/64 (0.5156)", "17/32 (0.5312)"),
    ("1/2", "20", "29/64", 0.4531, "33/64 (0.5156)", "17/32 (0.5312)"),
]
TAP_METRIC = [  # size, pitch, tap drill mm, close, medium, free (ISO 273)
    ("M2", "0.4", 1.6, 2.2, 2.4, 2.6), ("M2.5", "0.45", 2.05, 2.7, 2.9, 3.1), ("M3", "0.5", 2.5, 3.2, 3.4, 3.6),
    ("M4", "0.7", 3.3, 4.3, 4.5, 4.8), ("M5", "0.8", 4.2, 5.3, 5.5, 5.8), ("M6", "1.0", 5.0, 6.4, 6.6, 7.0),
    ("M8", "1.25", 6.8, 8.4, 9.0, 10.0), ("M10", "1.5", 8.5, 10.5, 11.0, 12.0), ("M12", "1.75", 10.2, 13.0, 13.5, 14.5),
]
# ---- sheet metal gauge (inches): steel = manufacturers' standard, aluminum = Brown & Sharpe ----
GAUGE = [  # gauge, steel, galvanized, stainless, aluminum
    (7, .1793, None, .1875, .1443), (8, .1644, .1681, .1719, .1285), (10, .1345, .1382, .1406, .1019), (11, .1196, .1233, .1250, .0907),
    (12, .1046, .1084, .1094, .0808), (13, .0897, .0934, .0937, .0720), (14, .0747, .0785, .0781, .0641), (16, .0598, .0635, .0625, .0508),
    (18, .0478, .0516, .0500, .0403), (20, .0359, .0396, .0375, .0320), (22, .0299, .0336, .0312, .0253), (24, .0239, .0276, .0250, .0201),
    (26, .0179, .0217, .0187, .0159),
]

GLOSSARY3 = [
    ("tap-drill", "Tap drill", "The drill size used to make a hole before cutting threads in it with a tap. For a 1/4-20 screw it's a #7 drill; for M6 it's 5 mm.",
     ["The tap drill leaves enough material for the tap to form about 75% of a full thread, which is strong enough for almost all uses and much easier to tap than a full thread.",
      "Too big a drill gives weak, shallow threads. Too small and the tap can bind and snap."],
     "If a part needs threaded holes, tell us the screw size. We size the holes for it.", "tools/tap-drill-chart/", "Tap drill chart"),
    ("clearance-hole", "Clearance hole", "A hole a little bigger than a screw so it passes through without threading. Close fit locates parts accurately; free fit is easier to line up.",
     ["A 1/4 in screw uses about a 0.257 in close-fit hole or a 0.266 in free-fit hole. An M6 screw uses about 6.4 mm close or 6.6 mm medium.",
      "Use free fit when several holes have to line up across two parts. Use close fit when the screw also locates the part."],
     "Tell us whether the holes in your part must line up with existing holes. We pick the fit to match.", "tools/tap-drill-chart/", "Clearance hole chart"),
    ("sheet-metal-gauge", "Sheet metal gauge", "A number for sheet thickness where a bigger number means thinner sheet. 16 gauge steel is about 0.060 in (1.5 mm).",
     ["The same gauge number means different thicknesses for steel, galvanized steel, stainless, and aluminum. 16 gauge aluminum is about 0.051 in, thinner than 16 gauge steel.",
      "To avoid mix-ups, give thickness in inches or millimeters along with the gauge."],
     "Not sure what you have? Measure the sheet with calipers and look it up in our gauge chart.", "tools/sheet-metal-gauge-chart/", "Sheet metal gauge chart"),
    ("screen-printing", "Screen printing", "Pushing ink through a stencil screen onto fabric or a flat surface, one screen per color. Cheapest for big runs of simple designs.",
     ["Each color needs its own screen and setup, so screen printing pays off at higher quantities with few colors.",
      "For small runs, full-color logos, or many different designs, DTF transfers or direct-to-garment printing usually cost less."],
     "For crew shirts in small runs, see DTF transfers. Our comparison guide shows which method fits your order.", "guides/printing-methods-compared/", "Printing methods compared"),
]

COMPARE = {
    "title": "UV vs DTF vs DTG vs Sublimation vs Screen Printing | TPF",
    "desc": "Compare UV printing, DTF transfers, DTG, sublimation, screen printing, and heat transfer vinyl: what each prints on, durability, small runs, and full color.",
    "name": "Printing methods compared", "crumb": "Printing methods compared",
    "h1": "Printing methods compared: which one fits your order?",
    "lead": "UV, DTF, DTG, sublimation, screen printing, and vinyl side by side: what each prints on, how long it lasts, and when it's the best choice.",
    "quick": "For small runs of full-color logos on shirts, DTF is usually the best fit. For signs, name plates, and tumblers, UV printing. For polyester and coated items like mouse pads, sublimation. Screen printing wins on big runs of one or two colors.",
    "rows": [  # method, prints on, full color, small runs, durability, best for
        ("UV printing", "Acrylic, wood, metal, glass, plastics, tumblers", "Yes", "Excellent", "Very good indoors; good outdoors", "Signs, name plates, awards, drinkware"),
        ("DTF transfers", "Cotton, polyester, blends, bags, hats", "Yes", "Excellent", "Very good with proper care", "Crew shirts, mixed fabrics, small runs"),
        ("DTG (direct to garment)", "Cotton and cotton-rich fabric", "Yes", "Good", "Good; softest feel", "Soft prints on cotton tees"),
        ("Sublimation", "Polyester and poly-coated items only", "Yes", "Excellent", "Excellent; ink becomes part of the surface", "Mouse pads, polyester shirts, coated blanks"),
        ("Screen printing", "Most fabrics and flat surfaces", "Limited (per color)", "Poor (setup per color)", "Excellent", "Large runs of simple designs"),
        ("Heat transfer vinyl", "Most fabrics", "Mostly 1–2 colors", "Good", "Good", "Names, numbers, simple text"),
    ],
    "sections": [
        ("Shirts and apparel", "DTF works on almost any fabric and handles full-color logos in any quantity. DTG feels softest on cotton. Screen printing becomes the cheapest option once a simple design runs into the hundreds."),
        ("Signs, plates, and hard goods", "UV printing puts full color straight onto acrylic, wood, metal, and plastic, with a white layer for clear or dark materials. It's the go-to for business signs, equipment tags, and awards."),
        ("Mouse pads, polyester, and coated items", "Sublimation turns ink into a gas that bonds into polyester, so the print can't peel or crack. It only works on white or light polyester and poly-coated surfaces."),
        ("Still not sure?", "Tell us the item, quantity, and where it'll be used. We'll recommend the method and send a proof before anything is printed."),
    ],
    "faq": [("Which lasts longest on shirts?", "Screen printing and sublimation (on polyester) last the longest. DTF lasts very well when washed inside out and dried on low."),
            ("What's best for a small run of logo shirts?", "DTF transfers. There's no per-color setup, so 12 shirts cost far less per shirt than screen printing."),
            ("Can you print on dark shirts?", "Yes. DTF and DTG both use a white underbase so colors stay bright on dark fabric.")],
}

CHEAT = {
    "title": "Printing & Branding Cheat Sheet | True Part Fabrication",
    "desc": "One-page printable reference: shirt and hat print sizes, DPI rules, sign letter heights, artwork file types, and DTF care. Free for your shop or office.",
    "h1": "Printing and branding cheat sheet",
    "lead": "Everything you need to plan a print job on one printable page: placement sizes, resolution, sign letter heights, file types, and care instructions.",
}

QUICK = {  # answer-first summaries shown at the top of each guide
    "guides/how-to-measure-a-part/": "Photograph the part on a plain background with a ruler in the shot, then measure every surface that touches another part three times and average it. Measure holes center to center, and note the make and model it came from.",
    "guides/replacing-a-discontinued-plastic-part/": "Find the exact part number, check for a newer superseded part, look for used or surplus stock, consider a compatible aftermarket part, and if none exist, have it remade from the original.",
    "guides/shop-vac-hose-sizes/": "Most wet/dry vacs use 1-1/4 in, 1-7/8 in, or 2-1/2 in nominal hoses; dust collectors use 4 in. Sizes are nominal, so real diameters vary by brand. Check your exact model in the size finder.",
    "guides/vacuum-adapter-fit-problems/": "Loose fits mean the male end is too small; tight fits mean real diameters differ despite the same nominal size. Measure OD and ID at both ends. Brands use different locking ends, so same-size parts may not lock.",
    "guides/artwork-for-printing/": "Send a vector file (SVG, PDF, AI, EPS) if you have one. Otherwise send the largest PNG you have, at about 300 DPI at print size. Give the finished size and placement, name exact colors, and approve the proof.",
    "guides/dtf-care-instructions/": "Wait 24 hours, wash inside out in cool to warm water, skip bleach and softener, tumble dry low or hang dry, and never iron the print directly.",
    "guides/printing-methods-compared/": COMPARE["quick"],
}

TOOL_FAQ = {
    "tools/tumbler-wrap-calculator/": [("How do I calculate a tumbler wrap size?", "Multiply the diameter by 3.1416 to get the wrap width, minus a small seam gap. The height is the printable height. Tapered tumblers need a curved arc template instead of a rectangle."),
                                       ("Why does my wrap look crooked on a tapered tumbler?", "A rectangle can't wrap a cone evenly. Use the arc template this calculator gives for tapered tumblers.")],
    "tools/print-size-guide/": [("What size is a left chest logo?", "Typically 3 to 4 inches wide on adult shirts and 2.5 to 3 inches on youth shirts."),
                                ("How big should a full back print be?", "Typically 12 to 14 inches wide on adult shirts, with the top about 4 inches below the collar.")],
    "tools/artwork-checker/": [("What resolution do I need for printing?", "About 300 DPI at the final print size for shirts and close-up items, and about 150 DPI for signs viewed from a distance."),
                               ("Is my image uploaded?", "No. The checker reads your image in your browser only. Nothing is sent anywhere.")],
    "tools/sign-letter-height/": [("How tall should letters be on a sign?", "About 1 inch of letter height for every 10 feet of viewing distance for easy reading."),
                                  ("What's the farthest a sign can be read?", "Roughly 30 feet per inch of letter height, but not at a glance. Bold fonts and strong contrast help.")],
    "tools/gang-sheet-planner/": [("What is a DTF gang sheet?", "One transfer sheet filled with many designs, or many copies of one design, printed together to lower the cost per transfer."),
                                  ("How much space between designs?", "About 1/4 inch, so the transfers can be cut apart cleanly.")],
    "tools/tap-drill-chart/": [("What size drill for a 1/4-20 tap?", "A #7 drill (0.201 in). For 1/4-28, a #3 drill (0.213 in)."),
                               ("What size drill for an M6 tap?", "5.0 mm for standard M6 x 1.0 threads. Clearance holes are about 6.4 mm close fit or 6.6 mm medium fit.")],
    "tools/sheet-metal-gauge-chart/": [("How thick is 16 gauge steel?", "About 0.0598 in (1.52 mm). 16 gauge aluminum is thinner, about 0.0508 in (1.29 mm)."),
                                       ("Why does gauge go down as metal gets thicker?", "Gauge numbers come from old wire-drawing practice; a higher number meant more drawing passes and thinner material.")],
}

BEST_ANSWERS = [  # for llms.txt: question -> best page
    ("What size is my shop vac hose?", "tools/hose-size-finder/"), ("Which adapter connects two vacuum hose sizes?", "tools/will-it-fit/"),
    ("How do I measure a part for a replacement?", "guides/how-to-measure-a-part/"), ("How do I replace a discontinued plastic part?", "guides/replacing-a-discontinued-plastic-part/"),
    ("What size tap drill or clearance hole do I need?", "tools/tap-drill-chart/"), ("How thick is a sheet metal gauge?", "tools/sheet-metal-gauge-chart/"),
    ("How do I size a tumbler wrap?", "tools/tumbler-wrap-calculator/"), ("What size should a shirt logo be?", "tools/print-size-guide/"),
    ("Will my logo print sharp?", "tools/artwork-checker/"), ("How tall should sign letters be?", "tools/sign-letter-height/"),
    ("How many DTF transfers fit on a gang sheet?", "tools/gang-sheet-planner/"), ("UV vs DTF vs sublimation: which printing method?", "guides/printing-methods-compared/"),
    ("How do I wash DTF-printed shirts?", "guides/dtf-care-instructions/"), ("Which plastic should my part be made from?", "tools/material-picker/"),
    ("Who makes custom replacement parts in Modesto, CA?", "services/replacement-parts/"), ("Who does custom logo printing in Modesto?", "services/custom-printing-branding/"),
]

TRADECRAFT = [  # (find, replace): keep how-we-make-it details off the site
    ("a precision partner shop cuts and bends it", "it's cut and formed to the drawing"),
    ("send the flat pattern to a precision partner shop for laser cutting and bending, and deliver", "have it laser cut and formed to the drawing, and deliver"),
    ("steel, stainless, and aluminum sheet through a partner shop", "steel, stainless, and aluminum sheet"),
    ("Sheet metal parts are laser cut and formed by a precision partner shop;", "Sheet metal parts are laser cut and formed;"),
    ("All of our parts are made with FDM printers", "Our printed parts are made with FDM"),
    ("We print it in enclosed printers for consistent results", "We make it under controlled conditions for consistent results"),
    ("UV-stable (ASA); printed in an enclosed printer", "UV-stable (ASA)"),
    ("Models parts in CAD, runs the printers, and checks every part for fit", "Models parts in CAD, runs production, and checks every part for fit"),
]
