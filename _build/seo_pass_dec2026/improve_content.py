# Content for improve_pass.py (Dec 24, 2026). {R} = relative root.

QUOTE_TYPES = [  # (key, option text) added to the quote form's job-type list
    ("multi", "Multi-material part"),
    ("uv", "UV printing (signs, plates, tumblers)"),
    ("dtf", "DTF transfers & apparel"),
    ("brand", "Custom printing & branding"),
]
TYPE_KEYS = {"replace": "Replacement part", "custom": "Custom part or prototype", "sheet": "Sheet metal part",
             "enclosure": "Electronics / enclosure", "batch": "Small-batch production", **dict(QUOTE_TYPES)}
SERVICE_TYPE = {"replacement-parts": "replace", "custom-fabrication": "custom", "electronics-enclosures": "enclosure",
                "small-batch-manufacturing": "batch", "sheet-metal-parts": "sheet", "multi-material-parts": "multi",
                "uv-printing": "uv", "dtf-transfers": "dtf", "custom-printing-branding": "brand"}
TYPE_HINTS = {
    "Replacement part": "Tell us the make and model, what broke, and attach photos with a ruler in the shot.",
    "Custom part or prototype": "Attach a sketch, drawing, or CAD/STL file, and the key dimensions that have to be right.",
    "Sheet metal part": "Give the material and thickness if you know them, overall size, hole sizes, and bend locations.",
    "Electronics / enclosure": "List the board size, connectors and cutouts, mounting method, and indoor or outdoor use.",
    "Small-batch production": "Give the quantity, how often you reorder, and attach a sample or file of the part.",
    "Multi-material part": "Say which areas need to be rigid and which flexible (seals, grips, bumpers), or which colors go where.",
    "UV printing (signs, plates, tumblers)": "Say what we print on (acrylic, wood, metal, tumbler), the size, quantity, and attach your artwork.",
    "DTF transfers & apparel": "List garments, colors, sizes and quantities per size, print placement, and attach your logo.",
    "Custom printing & branding": "Tell us the items (shirts, signs, mouse pads, labels), quantities, and attach your logo.",
    "Not sure yet": "Describe the problem you're trying to solve. We'll suggest the right process.",
}

GLOSSARY2 = [
    ("shore-hardness", "Shore hardness (Shore A)",
     "A scale for how soft or firm a flexible material is. Lower numbers are softer; 85A feels like a firm rubber, about like a shoe sole.",
     ["Flexible printing materials like TPU are rated on the Shore A scale. A Shore 95A TPU bends but holds its shape, good for bumpers and covers. A Shore 85A TPU is softer and grips better, good for seals, feet, and soft-touch grips.",
      "Hardness is one number, not the whole story. Wall thickness and infill change how soft a printed part feels, so we tune the design as well as the material."],
     "Tell us how the part should feel (stiff, bendy, or squishy) and what it presses against. We pick the hardness and wall thickness to match.",
     "services/multi-material-parts/", "Multi-material parts"),
    ("dpi", "DPI (print resolution)",
     "Dots per inch: how many image pixels land in each inch of the printed result. 300 DPI at the final print size is the usual target for sharp prints.",
     ["An image that looks sharp on screen can print blurry if it's stretched too far. A 1200 x 1200 pixel logo prints sharp at 4 inches (300 DPI) but soft at 12 inches (100 DPI).",
      "DPI only matters for photos and pixel images like PNG and JPG. Vector files (SVG, PDF, AI, EPS) don't have a DPI. They scale to any size."],
     "Send your logo as a vector file if you have one. If not, use our free artwork checker to see how big your image will print sharp.",
     "tools/artwork-checker/", "Artwork checker"),
    ("vector-file", "Vector file (SVG, PDF, AI, EPS)",
     "Artwork made of shapes and paths instead of pixels, so it stays sharp at any size. The best format for logos, signs, and cut or engraved work.",
     ["Common vector formats are SVG, PDF, AI (Adobe Illustrator), and EPS. A PNG or JPG saved inside a PDF is still a pixel image, not a vector.",
      "If you only have a pixel logo, we can redraw it as a vector for a small art charge, quoted up front."],
     "Ask whoever designed your logo for the vector file. It's the one file that works for shirts, signs, and everything else.",
     "guides/artwork-for-printing/", "Artwork guide"),
    ("white-underbase", "White underbase",
     "A layer of white ink printed under the colors so they stay bright on dark shirts, clear acrylic, or colored surfaces.",
     ["Color inks are slightly see-through. On a black shirt or clear acrylic they'd look dull without white underneath. DTF transfers, DTG on dark garments, and UV printing on clear or dark materials all use a white layer.",
      "On clear acrylic we can print white only behind the artwork, so the rest stays clear, or flood the whole area for a solid look."],
     "You don't need to add the white layer to your file. We build it from your artwork and show it on the proof when it matters.",
     "services/uv-printing/", "UV printing"),
    ("gang-sheet", "Gang sheet",
     "One transfer sheet filled with many designs, or many copies of one design, printed together to cut cost per transfer.",
     ["DTF transfers are often printed on a roll a set width wide, like 22 inches, and sold by length. Fitting left-chest logos, back prints, and sleeve prints on one sheet uses all of the film.",
      "Spacing matters: designs need a small gap, usually about a quarter inch, so they can be cut apart cleanly."],
     "Use our gang sheet planner to see how many of your designs fit on a sheet, then send the numbers with your quote.",
     "tools/gang-sheet-planner/", "Gang sheet planner"),
]

GUIDES = {
    "guides/artwork-for-printing/": {
        "title": "How to prepare artwork for printing | True Part Fabrication",
        "desc": "File types, resolution, sizing, colors, and fonts: how to send logo artwork for shirts, signs, tumblers, and name plates so it prints right the first time.",
        "name": "How to prepare artwork for printing", "crumb": "Artwork for printing",
        "h1": "How to prepare artwork for printing",
        "lead": "Six steps to send a logo or design for shirts, signs, tumblers, and name plates so it prints sharp, in the right colors, at the right size.",
        "steps": [
            ("Send the best file you have", "<p>Vector files print sharpest at any size: SVG, PDF, AI, or EPS. If you only have a pixel image, send the largest PNG you have, ideally with a transparent background. Avoid screenshots and images copied from websites or social media.</p>"),
            ("Check the resolution at print size", "<p>Pixel images should be about 300 DPI at the final print size. A 3,000-pixel-wide image prints sharp up to about 10 inches wide. Check yours in seconds with the <a href=\"{R}tools/artwork-checker/\">artwork checker</a>.</p>"),
            ("Tell us the size and placement", "<p>Give the finished width in inches and where it goes: left chest, full back, the front of a sign, around a tumbler. The <a href=\"{R}tools/print-size-guide/\">print size guide</a> lists typical sizes for shirts and hats, and the <a href=\"{R}tools/tumbler-wrap-calculator/\">tumbler wrap calculator</a> gives the exact wrap size.</p>"),
            ("Name your colors", "<p>If your brand has exact colors, send the Pantone, hex, or RGB values. Screens show color differently, so for a close match we'll print a test or show a proof photo before the run.</p>"),
            ("Outline or include fonts", "<p>In vector files, convert text to outlines (curves) so the font can't swap. Otherwise, tell us the font names. Keep small text at least about 6 pt, and thin lines at least 0.5 pt, so they print cleanly.</p>"),
            ("Approve the proof", "<p>We send a proof with the size, placement, and colors before anything is printed. Check spelling, phone numbers, and sizes carefully. After approval, the run is made exactly to the proof.</p>"),
        ],
        "after": "<div class=\"explain\" style=\"max-width:900px\"><div><h3>No vector logo?</h3><p>We can redraw a pixel logo as a <a href=\"{R}glossary/vector-file/\" style=\"color:var(--ink)\">vector file</a> for a small art charge, quoted up front.</p></div><div><h3>Dark shirts or clear acrylic?</h3><p>We add a <a href=\"{R}glossary/white-underbase/\" style=\"color:var(--ink)\">white underbase</a> for you. You don't need to build it into the file.</p></div><div><h3>Ready to order?</h3><p>See <a href=\"{R}services/custom-printing-branding/\" style=\"color:var(--ink)\">custom printing &amp; branding</a> or <a href=\"{R}quote/?type=brand\" style=\"color:var(--ink)\">request a quote</a>.</p></div></div>",
        "cta": ("Have your artwork ready?", "Attach it to a quote request with sizes and quantities. We reply with questions or a written quote.", "quote/?type=brand"),
        "related": [("tools/artwork-checker/", "Artwork checker"), ("tools/print-size-guide/", "Print size guide"), ("glossary/dpi/", "What is DPI?")],
    },
    "guides/dtf-care-instructions/": {
        "title": "DTF Shirt Care Instructions | True Part Fabrication",
        "desc": "How to wash, dry, and iron shirts with DTF transfers so the print lasts: inside out, cool to warm water, no bleach, low heat. Printable care card included.",
        "name": "DTF transfer care instructions", "crumb": "DTF care instructions",
        "h1": "How to wash and care for DTF-printed shirts",
        "lead": "DTF prints are made to wash and wear. Six simple habits keep them bright and crack-free for the life of the shirt. Print this page as a care card for your crew.",
        "steps": [
            ("Wait before the first wash", "<p>Give a new print at least 24 hours before washing so the adhesive finishes setting.</p>"),
            ("Turn it inside out", "<p>Washing inside out keeps the print from rubbing against zippers, buttons, and rough fabrics.</p>"),
            ("Use cool to warm water", "<p>Cold or warm water and a gentle or normal cycle are best. Avoid hot washes.</p>"),
            ("Skip bleach and fabric softener", "<p>Use a regular detergent. Bleach and softener can weaken the print's bond over time.</p>"),
            ("Dry on low or hang dry", "<p>Tumble dry on low heat, or hang to dry. High dryer heat is the main thing that shortens print life.</p>"),
            ("Never iron the print directly", "<p>Iron inside out, or put a cloth or parchment paper over the print. Don't dry clean.</p>"),
        ],
        "after": "<div class=\"explain\" style=\"max-width:900px\"><div><h3>Print a care card</h3><p><button type=\"button\" class=\"tbtn\" data-print>Print this page</button> and tuck it in with crew shirts or uniforms.</p></div><div><h3>What is DTF?</h3><p>Direct-to-film printing. See the <a href=\"{R}glossary/dtf-transfer/\" style=\"color:var(--ink)\">glossary</a> and our <a href=\"{R}services/dtf-transfers/\" style=\"color:var(--ink)\">DTF transfers &amp; apparel</a> service.</p></div><div><h3>Print peeling?</h3><p>If a print we made lifts at the edges under normal care, <a href=\"{R}quote/\" style=\"color:var(--ink)\">tell us</a> and we'll make it right.</p></div></div>",
        "cta": ("Need shirts for your crew?", "Tell us garments, sizes, and quantities, and attach your logo. We reply with a written quote.", "quote/?type=dtf"),
        "related": [("services/dtf-transfers/", "DTF transfers & apparel"), ("tools/print-size-guide/", "Print size guide"), ("tools/gang-sheet-planner/", "Gang sheet planner")],
    },
}

FAQ_NEW = [
    ("What file types do you accept for printing?", "Vector files are best: SVG, PDF, AI, or EPS. We also accept high-resolution PNG and JPG. Check an image with our free <a href=\"../tools/artwork-checker/\">artwork checker</a>, and see <a href=\"../guides/artwork-for-printing/\">how to prepare artwork</a>."),
    ("Can I supply my own shirts, tumblers, or blanks?", "Usually, yes. Tell us what you have when you request a quote. We'll confirm the material will take the print before we start, or we can source the blanks for you."),
    ("Will I see a proof before you print?", "Yes. Every printing job gets a proof with the size, placement, and colors, and nothing is printed until you approve it."),
    ("How do I wash shirts with DTF transfers?", "Wait 24 hours, wash inside out in cool to warm water, skip bleach and softener, and tumble dry low or hang dry. See the full <a href=\"../guides/dtf-care-instructions/\">DTF care instructions</a>."),
]

PRICING_SEC = ("Printing &amp; branding jobs", "What sets the price <em class=\"s\">for printing.</em>", [
    ("Quantity", "Setup is shared across the run, so the price per piece drops as quantity goes up."),
    ("Print size and placement", "Bigger prints and extra placements (front, back, sleeve) use more ink, film, and press time."),
    ("Who supplies the item", "You can supply shirts, tumblers, or blanks, or we source them. Sourced items are quoted at our cost plus handling."),
    ("Artwork", "Print-ready vector files cost nothing extra. Redrawing a low-resolution logo is a small art charge, quoted up front."),
])
PROCESS_SEC = ("Printing jobs", "Proof first, <em class=\"s\">then print.</em>", [
    ("01 Send artwork", "Attach your logo or design with sizes, items, and quantities. <a href=\"{R}guides/artwork-for-printing/\">How to prepare artwork</a>."),
    ("02 Get a proof", "We send a proof showing size, placement, and colors, plus a written quote."),
    ("03 Approve", "Nothing is printed until you approve the proof in writing."),
    ("04 Print and pack", "We print, check every piece against the proof, and pack for pickup or shipping."),
])
MATERIALS_SEC = ("Printing surfaces", "What we print on, <em class=\"s\">besides parts.</em>", [
    ("Acrylic", "Clear or colored acrylic signs, name plates, and awards, printed front or reverse, with a white layer behind the art when needed."),
    ("Wood and MDF", "Signs, plaques, coasters, and display pieces."),
    ("Coated metal and aluminum", "Name plates, equipment tags, and signs."),
    ("Tumblers, glass, and ceramic", "Logos and full wraps on drinkware. Use the <a href=\"{R}tools/tumbler-wrap-calculator/\">tumbler wrap calculator</a> to size a wrap."),
    ("Apparel and fabric", "Cotton, polyester, and blends with DTF transfers; cotton with direct-to-garment printing."),
    ("Mouse pads and soft goods", "Full-color custom mouse pads and promo items in small runs."),
])
