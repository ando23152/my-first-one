# SEO content for True Part Fabrication pages. {R} = relative path to the site root.
# Facts only from the site itself: written quotes, $75-$800+ typical business jobs, free reprint fit guarantee,
# PETG/ASA/TPU/carbon-fiber nylon/PLA, 300 mm largest single part, on-site measuring nearby, ships nationwide,
# models kept on file, no molds or large minimums, opening January 1, 2027, excluded part types.

AREA = ("Modesto, Ceres, Turlock, Manteca, Tracy, and Stockton")

PAGES = {

"services/replacement-parts/": {
 "title": "3D Printed Replacement Parts & Plastic Parts | Modesto, CA",
 "desc": "Discontinued or hard-to-find plastic part? We measure it, model it, and make a replacement in Modesto, CA. Written quote first, free reprint if it doesn't fit.",
 "sections": [
  ("Replacement plastic parts, made from your broken original",
   "<p>When a clip, cover, knob, roller, or adapter breaks and the manufacturer no longer sells it, the usual answer is to replace the whole machine. We make the part instead. Send us the original, even in pieces, and we measure it with calipers, model it in CAD, and manufacture a replacement in an engineering-grade material chosen for where the part lives.</p>"
   "<p>Most replacement work is for plastic parts on shop vacuums, dust collection, tools, equipment, and fixtures. If the original failed at a thin wall or a stress point, we can thicken that spot so the new part outlasts the old one. Parts with a published size, like hose adapters, are listed in our <a href=\"{R}parts/\">compatible parts catalog</a>; everything else is made to order.</p>"),
  ("What a replacement part costs and how long it takes",
   "<p>Every job starts with a written quote that names the material, the price, and the turnaround before anything is made. Small single parts are at the low end; most business jobs run from about $75 to $800 or more, depending on size, material, and quantity. See <a href=\"{R}pricing/\">how pricing works</a>.</p>"
   "<p>Turnaround depends on whether the part has to be measured and modeled from scratch. Once your model is on file, reorders are faster and match the first part exactly. If a part doesn't fit, we reprint it free.</p>"),
 ],
 "faq": [
  ("Can you replace a discontinued plastic part?", "Usually, if it's plastic and not safety-critical. Send the original part, even broken, or clear photos with a ruler and the equipment's model number. We measure it, model it, and make a new one. Our guide to <a href=\"{R}guides/replacing-a-discontinued-plastic-part/\">replacing a discontinued plastic part</a> covers your other options too."),
  ("Are 3D printed replacement parts as strong as the original?", "Often, and sometimes stronger, when the material and print orientation are right. We use materials like PETG, ASA, and carbon-fiber nylon, and we'll tell you honestly if a printed part isn't right for your use."),
  ("What replacement parts won't you make?", "Nothing where a failure could hurt someone: safety-critical, load-bearing, pressurized, electrical, braking or steering, child-safety, medical, pool-safety, or code-compliance parts, and no food-contact parts."),
  ("Do you only work locally?", f"We're in Modesto and serve {AREA}, with on-site measuring for parts that can't come off the machine. We also ship finished parts anywhere in the United States."),
 ]},

"services/custom-fabrication/": {
 "title": "Custom Brackets, Jigs & Fixtures, Prototypes | Modesto, CA",
 "desc": "Custom brackets, mounts, jigs, fixtures, organizers, and prototypes, modeled in CAD from your sketch, sample, or measurements and made in Modesto, CA.",
 "sections": [
  ("Custom brackets, mounts, jigs, and fixtures for your shop",
   "<p>Custom fabrication is for parts that don't exist yet: a bracket that holds a sensor where your line needs it, a drilling jig that makes every hole land in the same spot, a fixture that holds a part steady during assembly, or a tray cut to the exact shape of your tools. You bring the problem; we design the part in CAD, review it with you, and manufacture it in our Modesto shop.</p>"
   "<p>Send a sketch, a drawing, a STEP or STL file, a sample, or just the key measurements. We'll recommend a material for the conditions, from PETG for everyday shop parts to ASA for heat and sun and carbon-fiber nylon for stiff, strong parts. The largest single printed part is 300 mm on a side; bigger parts can be made in sections, and metal brackets and plates come from our <a href=\"{R}services/sheet-metal-parts/\">sheet metal parts</a> service.</p>"),
  ("Prototypes before you commit to production",
   "<p>Rapid prototyping lets you test fit and function before paying for tooling or a large order. We make a prototype, you try it on the real equipment, and we adjust the model until it's right. When it works, the same model becomes your <a href=\"{R}services/small-batch-manufacturing/\">small-batch production run</a>.</p>"),
 ],
 "faq": [
  ("What file types do you accept for custom parts?", "STEP and STL are best, and most CAD formats work. A dimensioned sketch or a sample part is fine too; we'll model it."),
  ("Can I design a bracket myself?", "Yes. The free <a href=\"{R}tools/part-builder/\">part builder</a> lets you start from a template or describe the part, see it in 3D, download DXF or STL, and request a quote."),
  ("How much does a custom jig or fixture cost?", "It depends on size, material, and quantity. Most business jobs run from about $75 to $800 or more, and you get a written quote before anything is made."),
  ("Do you keep my design private?", "Yes. Your drawings and models are used only for your job, and we keep the model on file so you can reorder."),
 ]},

"services/electronics-enclosures/": {
 "title": "Custom 3D Printed Enclosures & Electronics | Modesto, CA",
 "desc": "Custom enclosures for circuit boards, sensors, and low-voltage devices, plus PCB-based products, designed and made in Modesto, CA. Written quote first.",
 "sections": [
  ("Custom enclosures that fit your board",
   "<p>An off-the-shelf project box rarely fits a real product: the connectors land in the wrong place, the mounting holes don't line up, and there's no room for the cable. We design enclosures around your board and your parts, with standoffs at your hole pattern, cutouts for every connector, vents where heat builds up, and a lid that closes cleanly.</p>"
   "<p>Send the board's dimensions or CAD model, the connector locations, and where the device will live. For outdoor and hot locations we use ASA, which resists sun and heat; PETG works well indoors. Short runs of the same enclosure are made from one model, so every unit matches.</p>"),
  ("Low-voltage devices and PCB-based products",
   "<p>Beyond the housing, we develop practical low-voltage electronic devices and circuit-board products. Each product is subject to appropriate testing and compliance for its use, and we'll tell you up front what that involves. We don't make parts for mains-voltage or safety-critical electrical systems.</p>"),
 ],
 "faq": [
  ("Can you make an enclosure for my circuit board?", "Yes. Send the board dimensions or a CAD file, plus connector and mounting-hole locations, and we'll design the enclosure around it."),
  ("What material is best for an outdoor enclosure?", "ASA, because it holds up to UV and heat. See the <a href=\"{R}materials/\">materials page</a> for a comparison."),
  ("Can you make several of the same enclosure?", "Yes. We keep the model on file and make <a href=\"{R}services/small-batch-manufacturing/\">small batches</a> without molds or large minimums."),
 ]},

"services/small-batch-manufacturing/": {
 "title": "Small Batch & Low Volume Manufacturing | Modesto, CA",
 "desc": "Small batch and low volume manufacturing in Modesto, CA: five to five hundred parts, no molds, no large minimums, and every run matches the first.",
 "sections": [
  ("Low volume manufacturing without tooling",
   "<p>Injection molding makes sense at tens of thousands of parts. Below that, the mold costs more than the parts. Small-batch manufacturing fills the gap: we make five, fifty, or five hundred of the same part straight from the CAD model, with no mold to pay for and no 1,000-unit minimum.</p>"
   "<p>It suits spare parts you need on the shelf, brackets and fixtures for several stations, product runs for a small launch, and parts that change often enough that tooling would be wasted. Change the design between runs and the next batch simply uses the new model.</p>"),
  ("Repeat orders that match the first run",
   "<p>We keep your part's model and material on file. When you need more, send one message, or use the <a href=\"{R}reorder/\">reorder page</a>, and the next run matches the last. Every batch is checked against the model before it ships, and our fit guarantee covers every part.</p>"),
 ],
 "faq": [
  ("What's the smallest batch you'll make?", "There's no large minimum. A batch can be as small as a few parts."),
  ("How many parts can you make in one run?", "Up to a few hundred is typical. Your written quote states the price per part and the turnaround for the quantity you need."),
  ("When should I switch to injection molding?", "When you need many thousands of the same part and the design won't change. Until then, small-batch runs usually cost less overall."),
 ]},

"services/": {
 "title": "Custom Manufacturing Services in Modesto, CA",
 "desc": "Replacement parts, custom fabrication, enclosures, small-batch runs, sheet metal parts, and custom printing for Central Valley businesses, from Modesto, CA.",
 "h1": "Custom manufacturing services <em class=\"s\">in Modesto, CA.</em>",
 "sections": [
  ("One shop for the part, the bracket, and the logo",
   "<p>True Part Fabrication designs and manufactures parts for businesses and households across the Central Valley. Most jobs start with a broken or missing part: we measure it, model it in CAD, and make it in an engineering-grade material. Others start with an idea, a drawing, or a production need that doesn't justify a mold.</p>"
   f"<p>We serve {AREA}, with on-site measuring for parts that can't come off the machine, and we ship anywhere in the United States. Every job gets a written quote first, and if a part doesn't fit, we reprint it free.</p>"),
 ],
 "faq": [
  ("How do I get a quote?", "Use the <a href=\"{R}quote/\">quote form</a>. Describe the part, attach photos or files, and we'll reply with questions or a written quote."),
  ("How much do services cost?", "Most business jobs run from about $75 to $800 or more, depending on size, material, and quantity. See <a href=\"{R}pricing/\">how pricing works</a>."),
  ("When do you open?", "January 1, 2027. You can send quote requests now so your job is ready to start."),
 ]},

"industries/food-processing/": {
 "title": "Custom Parts for Food Processing Plants | Modesto, CA",
 "desc": "Sensor mounts, brackets, guides, and line-side holders for Central Valley food processing plants, made in Modesto. Non-food-contact parts only.",
 "sections": [
  ("Keep the line moving when a plastic part breaks",
   "<p>A cracked sensor bracket or a worn guide can stop a packing line, and the replacement is often backordered, discontinued, or sold only in bulk. We measure the broken part, on site if it can't come off the machine, model it, and make a replacement, often improved where the original failed.</p>"
   "<p>Typical parts include sensor and scanner mounts, photo-eye brackets, cable and hose guides, line-side holders for tools and labels, covers, and spacers. We make non-food-contact parts only, and we'll recommend a material for washdown areas, cold rooms, or heat.</p>"),
 ],
 "faq": [
  ("Do you make food-contact parts?", "No. We make non-food-contact parts only, such as mounts, guides, holders, and covers away from product."),
  ("Can you measure a part on the machine?", f"Yes. We offer on-site measuring for plants in {AREA}."),
  ("Can you keep spares on file?", "Yes. We keep every model on file, so you can reorder spares that match the original."),
 ]},

"industries/agriculture/": {
 "title": "Custom Parts for Farms & Ag Equipment | Modesto, CA",
 "desc": "Clips, covers, spacers, and mounts for growers, packers, and equipment dealers in the Central Valley, measured and made in Modesto, CA.",
 "sections": [
  ("Hard-to-find plastic parts for ag equipment",
   "<p>Older equipment keeps running long after its plastic parts go out of stock. We make replacement clips, covers, knobs, spacers, non-safety covers, and mounts for growers, packers, and equipment dealers across Stanislaus and San Joaquin counties.</p>"
   "<p>For parts in the sun and heat, we use ASA, which holds its shape and color outdoors. Send the original part or photos with a ruler, plus the equipment's make and model, and we'll reply with a written quote. Parts we make stay on file for the next season.</p>"),
 ],
 "faq": [
  ("What material holds up outdoors on farm equipment?", "ASA is our usual choice for sun and heat. Carbon-fiber nylon works for stiff, strong parts. See the <a href=\"{R}tools/material-picker/\">material picker</a>."),
  ("Can dealers order parts for customers?", "Yes. Equipment dealers can order one-off replacements or small batches of a part they keep running out of."),
  ("Do you make safety guards or load-bearing parts?", "No. We don't make parts where a failure could hurt someone."),
 ]},

"industries/warehouse-cold-storage/": {
 "title": "Custom Parts for Warehouses & Cold Storage | Modesto",
 "desc": "Label holders, scanner mounts, cable guides, and organizers in cold-rated materials for Central Valley warehouses and cold storage, made in Modesto.",
 "sections": [
  ("Parts that hold up in the cold",
   "<p>Ordinary plastics turn brittle in a freezer. For cold storage we choose materials that stay tough at low temperatures, and we design parts with thicker walls where they take knocks from pallets and carts. Common jobs include rack label holders, scanner and tablet mounts, cable guides, charger holders, and organizers for workstations.</p>"
   "<p>Because every part is made from a model, you can order one to test and then a batch for every aisle or dock door, with no mold and no large minimum.</p>"),
 ],
 "faq": [
  ("What material works in a freezer?", "We pick a cold-tolerant material for freezer use and will tell you its limits in the quote. PLA isn't used for cold storage parts."),
  ("Can you make the same holder for every aisle?", "Yes. That's a <a href=\"{R}services/small-batch-manufacturing/\">small-batch run</a> from one model, and every piece matches."),
 ]},

"industries/industrial-shops/": {
 "title": "Jigs, Fixtures & Parts for Industrial Shops | Modesto",
 "desc": "Jigs, fixtures, dust collection fittings, and workflow aids built to your drawings for Central Valley machine, fabrication, and woodworking shops.",
 "sections": [
  ("Jigs, fixtures, and dust collection fittings",
   "<p>Shop-made jigs and fixtures cut setup time and make every part come out the same. We design them from your drawing or your part: drill guides, assembly fixtures, holding nests, router and saw jigs, and setup blocks. We also make dust collection fittings between hose, blast gate, and tool port sizes, using the measurements in our <a href=\"{R}sizes/\">hose and port size chart</a>.</p>"
   "<p>Metal brackets, plates, and covers come from our <a href=\"{R}services/sheet-metal-parts/\">sheet metal parts</a> service, so printed and metal parts can be designed together.</p>"),
 ],
 "faq": [
  ("Can you make a dust collection adapter between two sizes?", "Yes, including 1-1/4, 1-7/8, 2-1/2, and 4 inch and common metric sizes. Try the <a href=\"{R}tools/adapter-builder/\">adapter builder</a>."),
  ("Do you work from my drawings?", "Yes. Send a dimensioned drawing, a STEP file, or a sample part."),
 ]},

"business/": {
 "title": "Custom Parts for Businesses in the Central Valley",
 "h1": "Custom parts for business. <em class=\"s\">Parts that keep the line running.</em>",
 "sections": [
  ("A local parts shop for Central Valley businesses",
   "<p>When a plastic part breaks, the options are usually bad: wait weeks for a backorder, buy a 500-pack to get one, or replace a working machine. We give you another option. We measure the part, on site if it can't come off the machine, model it, and make it in Modesto, with a written quote before work starts.</p>"
   f"<p>We work with food processors, growers and equipment dealers, warehouses and cold storage, and industrial and fabrication shops in {AREA}. Your models stay on file, so spares and repeat orders match the first part, and small batches need no molds or large minimums.</p>"),
 ],
 "faq": [
  ("Can you invoice our business?", "Yes. Every job gets a written quote, and business customers can reorder parts kept on file."),
  ("How fast can you replace a part?", "Turnaround depends on whether the part needs to be measured and modeled. Your quote states it before work starts, and reorders are faster."),
  ("What parts won't you make?", "Safety-critical, load-bearing, pressurized, electrical, braking or steering, child-safety, medical, pool-safety, code-compliance, and food-contact parts."),
 ]},

"process/": {
 "title": "How It Works: From Broken Part to Perfect Fit",
 "h1": "How custom parts get made: <em class=\"s\">from broken to built.</em>",
 "sections": [
  ("What happens after you send a part",
   "<p>Every job follows the same path. You describe the part and send the original, photos with a ruler, or a file. We measure it with calipers, or on site if it can't come off the machine, and model it in CAD. You get a written quote with the material, price, and turnaround, and nothing is made until you approve it.</p>"
   "<p>We then manufacture the part and check it against the model before it ships or is ready for pickup in Modesto. If it doesn't fit, we adjust the model and reprint it free. The model stays on file, so a reorder takes one message.</p>"),
 ],
 "faq": [
  ("Do I have to send the original part?", "It's the best reference, even broken. Clear photos with a ruler and the equipment's model number work for many parts. See <a href=\"{R}guides/how-to-measure-a-part/\">how to measure a part</a>."),
  ("Is there a charge before I approve the quote?", "No. You see the material, price, and turnaround in writing before anything is made."),
 ]},

"materials/": {
 "title": "Materials We Use: PLA, PETG, ASA, Nylon & TPU Parts",
 "h1": "Part materials, <em class=\"s\">matched to where it lives.</em>",
 "sections": [
  ("How we choose a material for your part",
   "<p>The right material depends on where the part lives. PETG is our everyday choice: tough, a little flexible, and resistant to many shop chemicals. ASA handles sun and heat, so it's used for outdoor and engine-bay parts. TPU is rubber-like, for bumpers, seals, and grips. Carbon-fiber nylon is stiff and strong for brackets and fixtures. PLA is reserved for prototypes and indoor, low-heat parts.</p>"
   "<p>Tell us about heat, cold, sunlight, chemicals, and how much the part flexes or carries, and we'll recommend a material in your written quote. The <a href=\"{R}tools/material-picker/\">material picker</a> walks through the same questions.</p>"),
  ("Two materials in one part",
   "<p>Some parts need a rigid body and a flexible edge. We can combine up to four materials or colors in one print, such as a PETG adapter with a built-in TPU seal, or TPU grips in hardnesses from 85A to 95A on a firm handle. See <a href=\"{R}services/multi-material-parts/\">multi-material parts</a>.</p>"),
 ],
 "faq": [
  ("What is the strongest material you use?", "Carbon-fiber nylon is the stiffest and strongest for brackets and fixtures. The best choice still depends on heat and chemicals."),
  ("Which material is best outdoors?", "ASA, because it resists UV and heat."),
  ("Is PLA good for replacement parts?", "Only for indoor, low-heat parts and prototypes. It softens in a hot car or near equipment."),
 ]},
}

NEW_PAGES = {
"services/sheet-metal-parts/": {
 "name": "Sheet metal parts", "tag": "Cut, bent, and ready to bolt on.",
 "title": "Laser Cut Sheet Metal Parts & Brackets | Modesto, CA",
 "desc": "Custom laser-cut and formed steel, stainless, and aluminum brackets, plates, panels, and covers, designed in Modesto and paired with printed parts.",
 "lead": "Laser-cut and formed steel, stainless, and aluminum brackets, plates, panels, and covers. We design the part in CAD, a precision partner shop cuts and bends it, and we can pair it with printed components. Non-load-rated, non-safety-critical parts only.",
 "cards": [("What we make", ["Mounting brackets and angle brackets", "Flat plates, gussets, and spacers", "Panels and covers with cutouts", "Metal bases paired with printed parts"]),
           ("What to send", ["A sketch, drawing, DXF, or STEP file", "Material and thickness, if you know them", "Hole sizes and bend dimensions", "How many you need"]),
           ("Good to know", ["Design it yourself in the <a href=\"{R}tools/part-builder/\">part builder</a>", "Steel, stainless, and aluminum", "No load-rated or safety-critical parts"])],
 "sections": [
  ("Custom sheet metal brackets without a minimum order",
   "<p>Some parts need metal: a bracket that sits near heat, a plate that has to stay perfectly flat, or a cover that takes abuse. We design custom sheet metal parts in CAD from your sketch or measurements, send the flat pattern to a precision partner shop for laser cutting and bending, and deliver the finished part with any printed components it works with.</p>"
   "<p>You can also design simple brackets, plates, washers, gussets, and spacers yourself in the free <a href=\"{R}tools/part-builder/\">part builder</a>, see them in 3D, download a DXF, and send it for a quote.</p>"),
 ],
 "faq": [
  ("What metals can you supply?", "Steel, stainless steel, and aluminum in common sheet thicknesses. Your quote lists the material and thickness."),
  ("Can I send my own DXF file?", "Yes. A DXF flat pattern or a STEP model is ideal. A dimensioned sketch works too."),
  ("Do you make structural or load-rated metal parts?", "No. We don't make load-rated or safety-critical parts."),
 ]},
"services/custom-printing-branding/": {
 "name": "Custom printing & branding", "tag": "Your logo, on your gear.",
 "title": "Custom Logo Shirts, Mouse Pads & Promo Items | Modesto",
 "desc": "Custom logo shirts for your crew, branded mouse pads, and promo items in small runs, pressed in our Modesto, CA shop. No large minimums.",
 "lead": "Logo shirts for your crew, branded mouse pads, and promo items in small runs, pressed in our Modesto shop. No large minimums.",
 "cards": [("What we make", ["Logo shirts for crews and staff", "Custom mouse pads with your logo or photo", "Promo and giveaway items", "Matching sets for a team or event"]),
           ("What to send", ["Your logo file (vector or high-resolution image)", "Item, sizes, and colors", "How many you need", "Your date, if there is one"]),
           ("Good to know", ["Small runs, no large minimums", "Pressed in our shop in Modesto", "A proof to approve before we print"])],
 "sections": [
  ("Custom logo shirts and mouse pads in small runs",
   "<p>Most print shops want a large order before they'll put your logo on anything. We print small runs for local businesses: shirts for a crew of eight, custom mouse pads for the front office, or a batch of promo items for a trade show. Send your logo, and we'll send a proof to approve before anything is pressed.</p>"
   f"<p>Orders are pressed in our Modesto shop, ready for pickup in {AREA}, or shipped anywhere in the United States. Pair branded gear with parts from the same shop: the part, the bracket it mounts to, and the logo on the crew's shirts.</p>"),
 ],
 "faq": [
  ("What is the minimum order for custom shirts?", "There's no large minimum. Small runs for a crew or office are what we're set up for."),
  ("Can you print a photo on a mouse pad?", "Yes. Send a high-resolution image and we'll send a proof first."),
  ("What logo file should I send?", "A vector file (SVG, PDF, or AI) is best. A high-resolution PNG works for most items."),
 ]},
}

TITLES = {  # path -> (title, description) for small fixes
 "": ("True Part Fabrication | Custom Manufacturing, Modesto CA", None),
 "cart/": ("Your Cart and Quote Requests | True Part Fabrication", "Your cart at True Part Fabrication: buy priced compatible parts online, or send everything else as one quote request for a written quote."),
 "request-list/": ("Request List: Parts & Quote Requests | True Part Fabrication", "Your saved parts and quote requests at True Part Fabrication. Buy priced compatible parts online or send the rest in one quote request."),
 "tools/part-builder/": ("Part Builder: Design Brackets & Plates in 3D | Free Tool", "Design a custom bracket, plate, gusset, or spacer in your browser, see it in 3D, download DXF or STL, and get a quote for sheet metal or printed parts."),
 "search/": (None, "Search the True Part Fabrication site for parts, brands, hose sizes, guides, glossary terms, and services in Modesto, CA."),
 "order/cancelled/": (None, "Your checkout was cancelled and you weren't charged. Your cart is saved, so you can try again or send it as a quote request."),
 "order/success/": (None, "Thanks for your order from True Part Fabrication. Your confirmation and receipt are on the way by email, with shipping or pickup details."),
 "glossary/oem-part/": (None, "OEM part: a part made by or for the original equipment manufacturer. How OEM, aftermarket, and compatible parts differ, and when each makes sense."),
 "projects/": ("Custom Part Projects | True Part Fabrication", None),
 "quote/": ("Request a Quote for a Custom Part | True Part Fabrication", None),
}
H1 = {
 "": "Custom parts that fit. <em class=\"s\">Designed and made in Modesto.</em>",
 "quote/": "Request a quote. <em class=\"s\">Tell us what broke.</em>",
 "projects/": "Custom part projects",
}

NEW_PAGES["services/custom-printing-branding/"] = {
 "name": "Custom printing & branding", "tag": "Your logo, on your gear.",
 "title": "Custom Logo Shirts, Mouse Pads & Promo Items | Modesto",
 "desc": "Logo shirts, DTF transfers, UV-printed signs and tumblers, custom mouse pads, and promo items in small runs, printed and pressed in Modesto, CA.",
 "lead": "Logo shirts for your crew, DTF transfers, UV-printed signs, name plates and tumblers, custom mouse pads, and promo items in small runs, printed and pressed in our Modesto shop. No large minimums.",
 "cards": [("What we print", ["Logo shirts, hats, and bags for your crew", "<a href=\"{R}services/dtf-transfers/\">DTF transfers</a> and direct-to-garment prints", "<a href=\"{R}services/uv-printing/\">UV-printed</a> signs, name plates, and awards", "Tumblers, mugs, and bottles on the rotary", "Custom mouse pads and coasters"]),
           ("What to send", ["Your logo file (vector or high-resolution image)", "Item, sizes, colors, and quantity", "Where the logo goes and how big", "Your date, if there is one"]),
           ("Good to know", ["Small runs, no large minimums", "A proof to approve before we print", "Printed and pressed in Modesto", "Pair it with parts from the same shop"])],
 "sections": [
  ("Custom printing for local businesses, in small runs",
   "<p>Most print shops want a large order before they'll put your logo on anything. We print small runs for local businesses: shirts for a crew of eight, custom mouse pads for the front office, name plates for every machine, or a batch of tumblers for a trade show. Send your logo, and we'll send a proof to approve before anything is printed.</p>"
   "<p>We print four ways, and we pick the one that suits the item: <a href=\"{R}services/dtf-transfers/\">DTF transfers</a> for shirts, hats, and bags in cotton, polyester, and blends; direct-to-garment printing for soft prints on cotton; <a href=\"{R}services/uv-printing/\">UV printing</a> straight onto acrylic, wood, metal, glass, leather, and ceramic, including tumblers and mugs on a rotary attachment; and dye sublimation for mouse pads, coasters, and polyester items, pressed on a 15 by 15 inch heat press.</p>"),
  ("Promo items and branded gear in one place",
   f"<p>Orders are printed and pressed in our Modesto shop, ready for pickup in {AREA}, or shipped anywhere in the United States. Because we also make parts, one shop can handle the bracket, the label on the machine, and the logo on the crew's shirts.</p>"),
 ],
 "faq": [
  ("What is the minimum order for custom shirts?", "There's no large minimum. Small runs for a crew or office are what we're set up for."),
  ("Which printing method is best for my shirts?", "DTF transfers work on cotton, polyester, and blends and hold fine detail. Direct-to-garment gives the softest feel on cotton. We'll recommend one in your quote."),
  ("Can you print a photo on a mouse pad?", "Yes. Send a high-resolution image and we'll send a proof first."),
  ("What logo file should I send?", "A vector file (SVG, PDF, or AI) is best. A high-resolution PNG works for most items."),
 ]}

NEW_PAGES["services/uv-printing/"] = {
 "name": "UV printing", "tag": "Full color on hard goods.",
 "title": "UV Printing: Custom Signs, Name Plates & Tumblers | Modesto",
 "desc": "Full-color UV printing on acrylic, wood, metal, glass, leather, and ceramic: custom signs, name plates, awards, and tumblers in small runs, in Modesto, CA.",
 "lead": "Full-color UV printing straight onto acrylic, wood, metal, glass, leather, and ceramic, plus tumblers, mugs, and bottles on a rotary attachment. Custom signs, name plates, labels, and awards in small runs.",
 "cards": [("What we print", ["Custom acrylic and metal signs", "Name plates, door plates, and equipment tags", "Awards, plaques, and desk signs", "Tumblers, mugs, and bottles", "Branded promo items and gifts"]),
           ("What to send", ["Your artwork or logo (vector is best)", "The item, or its material and size", "Quantity, and one-off names if each is different", "Indoor or outdoor use"]),
           ("Good to know", ["Gloss and matte varnish finishes", "White ink for dark and clear materials", "A proof before every run", "Facility and safety signs welcome"])],
 "sections": [
  ("UV printing service for signs, name plates, and promo items",
   "<p>A UV printer jets ink onto the item itself and cures it instantly with ultraviolet light, so the print sits on the surface in sharp, full color, with no transfer, no screen, and no setup charge per color. It works on flat items like acrylic and aluminum signs, wood plaques, and leather patches, and, with a rotary attachment, on round items like tumblers, mugs, and bottles.</p>"
   "<p>White ink lets a design stand out on dark and clear materials, and gloss or matte varnish adds a finish you can see and feel. Because every piece prints from a file, a run of name plates can carry a different name or number on each one.</p>"),
  ("Signs and labels for your shop and facility",
   "<p>Businesses use UV printing for door and office signs, equipment and machine tags, facility and safety signs, control-panel labels, and branded displays. Pair a printed sign with a <a href=\"{R}services/custom-fabrication/\">custom bracket or mount</a> or a <a href=\"{R}services/sheet-metal-parts/\">sheet metal plate</a> from the same shop.</p>"),
 ],
 "faq": [
  ("What materials can you UV print on?", "Acrylic, wood, metal, glass, leather, and ceramic, plus many plastics. Round items like tumblers, mugs, and bottles print on the rotary attachment."),
  ("Is UV printing durable?", "UV ink cures hard on contact and holds up well indoors. For outdoor signs, we'll recommend the material and finish in your quote."),
  ("Can each name plate have a different name?", "Yes. Send a list of names or numbers and we'll set up a proof for the run."),
  ("Do you print on tumblers I already have?", "Often, yes. Most common tumbler and mug sizes fit the rotary. Tell us the brand and size in your quote request."),
 ]}

NEW_PAGES["services/dtf-transfers/"] = {
 "name": "DTF transfers & apparel", "tag": "Logos that wash and wear.",
 "title": "Custom DTF Transfers & Direct-to-Garment Printing | Modesto",
 "desc": "Custom DTF transfers and direct-to-garment printing for crew shirts, hats, and bags in cotton, polyester, and blends. Small runs, printed in Modesto, CA.",
 "lead": "Full-color DTF transfers and direct-to-garment printing for crew shirts, hoodies, hats, and bags. Works on cotton, polyester, and blends. Pressed for you, or ready for you to press.",
 "cards": [("What we print", ["Crew and company shirts", "Hoodies and jackets with your logo", "Hats, bags, and aprons", "Ready-to-press DTF transfers", "Event and team shirts"]),
           ("What to send", ["Your logo or artwork (vector or high-resolution)", "Garment, colors, and sizes", "Print placement and size", "Quantity and your date"]),
           ("Good to know", ["No large minimums", "White ink built in for dark fabrics", "Pressed on a commercial heat press", "A proof before we print"])],
 "sections": [
  ("Custom DTF transfers for shirts, hats, and bags",
   "<p>DTF, short for direct-to-film, prints your design in full color onto a special film, bonds it with an adhesive powder, and heat-presses it onto the garment. It works on cotton, polyester, nylon, and blends, holds fine detail and small text, and has white ink built into every transfer, so logos stay bright on black and dark shirts without pretreatment.</p>"
   "<p>We press the transfers onto your shirts, or supply ready-to-press transfers if you'd rather apply them yourself. For the softest feel on cotton, direct-to-garment printing puts the ink straight into the fabric instead.</p>"),
  ("Crew shirts and company apparel in small runs",
   f"<p>Whether it's eight shirts for a new crew or a mix of sizes and colors for the whole company, there's no large minimum. Orders are pressed in Modesto, ready for pickup in {AREA}, or shipped anywhere in the United States. See all <a href=\"{{R}}services/custom-printing-branding/\">custom printing and branding</a> options.</p>"),
 ],
 "faq": [
  ("What's the difference between DTF and DTG?", "DTF prints onto film and is heat-pressed onto the garment; it works on almost any fabric. DTG prints straight into the fabric and gives the softest feel on cotton."),
  ("How long do DTF transfers last?", "A well-pressed DTF transfer holds up to regular washing when the care instructions are followed: wash inside out and skip high dryer heat."),
  ("Can I buy transfers and press them myself?", "Yes. We supply ready-to-press transfers with pressing instructions."),
  ("Is there a minimum order?", "No large minimum. Small runs are what we're set up for."),
 ]}

NEW_PAGES["services/multi-material-parts/"] = {
 "name": "Multi-material parts", "tag": "Rigid and flexible, in one part.",
 "title": "Multi-Material Parts: Rigid & Flexible in One | Modesto",
 "desc": "Parts that combine rigid and flexible materials or up to four colors in one print: built-in seals, soft grips, bumpers, and color-coded parts, made in Modesto.",
 "lead": "Parts made from up to four materials or colors in one print: a rigid body with a built-in flexible seal, soft-touch grips, bumpers and feet, and color-coded or labeled parts. No glue, no assembly.",
 "cards": [("What we make", ["Adapters and cups with built-in soft seals", "Handles and knobs with soft-touch grips", "Housings with flexible bumpers and feet", "Color-coded parts by line, size, or station", "Parts with raised labels or part numbers in a second color"]),
           ("Materials", ["PETG, PCTG, and PLA for rigid sections", "TPU from 85A (soft) to 95A (firm) for flexible sections", "Carbon- and glass-fiber filled materials", "Up to four materials or colors per part"]),
           ("Good to know", ["Largest multi-material part: 260 mm on a side", "No glue lines to fail", "Non-pressure seals only", "Written quote first, free reprint if it doesn't fit"])],
 "sections": [
  ("Multi-material and multi-color parts in one print",
   "<p>Some parts need to be two things at once: stiff enough to hold their shape and soft enough to seal, grip, or cushion. Multi-material printing builds both into one part. A dust collection cup can have a rigid PETG body and a soft TPU sealing lip; a tool handle can have a firm core with a rubber-like grip; an enclosure can have flexible feet that don't slide.</p>"
   "<p>We can combine up to four materials or colors in a single part, switching between them layer by layer, including TPU in hardnesses from a soft 85A to a firm 95A. Because the materials bond as the part is built, there's no glue line to fail and no assembly step.</p>"),
  ("Color-coded and labeled parts",
   "<p>Color does real work in a shop: a red fitting for one line and a blue one for another, size labels you can read at a glance, or a part number printed into the part in a contrasting color so it never wears off. Multi-color parts make that possible on <a href=\"{R}services/small-batch-manufacturing/\">small batches</a> without paint or stickers.</p>"),
 ],
 "faq": [
  ("Can you make a part that's rigid and flexible?", "Yes. We print the rigid and flexible sections in one part, for example a PETG adapter with a TPU seal, so there's nothing to glue."),
  ("How soft can the flexible sections be?", "TPU from 85A, a soft, rubbery feel, to 95A, about as firm as a skateboard wheel."),
  ("Do you make gaskets and seals?", "Yes, for non-pressure uses like dust seals, cushions, and bumpers. We don't make seals for pressurized systems."),
  ("How many colors can one part have?", "Up to four materials or colors in a single part."),
 ]}

GLOSSARY = [
 ("uv-printing", "UV printing", "Printing straight onto hard items with ink that cures instantly under ultraviolet light.",
  ["A UV printer jets ink onto the item itself, then cures it in place with ultraviolet light, so the print sits on the surface in sharp, full color.",
   "It works on acrylic, wood, metal, glass, leather, and ceramic. A rotary attachment turns round items like tumblers and mugs under the print head.",
   "White ink and clear varnish let a design stand out on dark or clear materials and add a gloss or matte finish."],
  "If you need a sign, name plate, label, or branded item, UV printing puts your artwork on it in full color with no setup per color.", "services/uv-printing/"),
 ("dtf-transfer", "DTF transfer (direct-to-film)", "A full-color print on film that is heat-pressed onto a garment.",
  ["DTF prints the design onto a special film, coats it with adhesive powder, cures it, and heat-presses it onto fabric.",
   "It works on cotton, polyester, nylon, and blends, and white ink is built into every transfer, so dark fabrics need no pretreatment."],
  "For crew shirts, hats, and bags in mixed fabrics, DTF is usually the most flexible choice.", "services/dtf-transfers/"),
 ("dtg-printing", "DTG printing (direct-to-garment)", "Printing ink straight into the fabric of a garment.",
  ["DTG works like an inkjet printer for shirts: the ink soaks into the fibers rather than sitting on top.",
   "It gives the softest feel and works best on cotton and other natural fibers. Dark garments need a pretreatment first."],
  "Choose DTG when a soft feel on cotton matters most; choose DTF for blends and synthetics.", "services/dtf-transfers/"),
 ("sublimation", "Dye sublimation", "A heat-press process that turns ink into a gas that bonds with polyester or coated items.",
  ["The design is printed on transfer paper with sublimation ink, then heat-pressed. Heat turns the ink into a gas that bonds into polyester fibers or a polymer coating.",
   "Because the ink becomes part of the surface, prints don't crack or peel. It's the usual method for mouse pads, coasters, and polyester shirts."],
  "Sublimation suits light-colored polyester items and coated blanks like mouse pads; it doesn't work on cotton.", "services/custom-printing-branding/"),
 ("multi-material-printing", "Multi-material printing", "Building one part from two or more materials or colors in a single print.",
  ["The printer switches between materials as it builds, so a rigid body and a flexible seal, or several colors, end up fused in one part.",
   "Common combinations are PETG with TPU for built-in seals and grips, or two colors for labels and color coding."],
  "If a part needs to seal, grip, or cushion as well as hold its shape, a multi-material part avoids glue and assembly.", "services/multi-material-parts/"),
]
