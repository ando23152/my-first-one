# Five new free tools for printing & branding customers. Each: form + output + explain + inline script.
# Every tool keeps its inputs in the URL (?a=..&b=..) so a result can be shared or bookmarked.

SHARE_JS = r"""
function tpfQS(ids){var p=new URLSearchParams(location.search);ids.forEach(function(id){var e=document.getElementById(id);if(e&&p.has(id))e.value=p.get(id)})}
function tpfSave(ids){var p=new URLSearchParams();ids.forEach(function(id){var e=document.getElementById(id);if(e&&e.value!=='')p.set(id,e.value)});try{history.replaceState(null,'',location.pathname+(p.toString()?'?'+p:''))}catch(e){}}
function tpfCopy(btn){btn.addEventListener('click',function(){var u=location.href;(navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(function(){btn.textContent='Link copied'},function(){prompt('Copy this link:',u)});setTimeout(function(){btn.textContent='Copy link to this result'},2500)})}
function tpfNum(id){var v=parseFloat((document.getElementById(id).value||'').replace(',','.'));return isFinite(v)?v:NaN}
function f2(x){return (Math.round(x*100)/100).toFixed(2)}
"""

TOOLS = {
"tools/tumbler-wrap-calculator/": dict(
    name="Tumbler wrap calculator", crumb="Tumbler wrap calculator",
    title="Tumbler Wrap Size Calculator | True Part Fabrication",
    desc="Free tumbler wrap calculator. Enter top and bottom diameter and height to get the exact wrap width, or the arc template for a tapered tumbler, in inches and mm.",
    h1="Tumbler wrap size calculator",
    lead="Measure your tumbler, enter the diameters and the printable height, and get the exact wrap size for UV printing or sublimation, including the curved template for tapered tumblers.",
    body="""<form class="xform" id="tw" data-nodraft onsubmit="return false" style="max-width:820px">
<label for="tw-u">Units<select id="tw-u"><option value="in">Inches</option><option value="mm">Millimeters</option></select></label>
<label for="tw-g">Gap at the seam<input id="tw-g" inputmode="decimal" autocomplete="off" value="0.125"></label>
<label for="tw-t">Top diameter (printable area)<input id="tw-t" inputmode="decimal" autocomplete="off" placeholder="3.4"></label>
<label for="tw-b">Bottom diameter (printable area)<input id="tw-b" inputmode="decimal" autocomplete="off" placeholder="3.4"></label>
<label for="tw-h">Printable height<input id="tw-h" inputmode="decimal" autocomplete="off" placeholder="8.0"></label>
<div class="full tool-out" id="tw-out" role="status" aria-live="polite">Enter the top and bottom diameters and the height.</div>
<div class="full acts2"><button type="button" class="tbtn" id="tw-copy">Copy link to this result</button><button type="button" class="tbtn" data-print>Print</button><a class="tbtn" href="{R}quote/?type=uv">Quote a tumbler run</a></div>
</form>
<div class="tw-fig" id="tw-fig" aria-hidden="true"></div>""",
    explain=[("How to measure", "Measure across the top and bottom of the area you want printed, not the lip or base. Calipers work best; a tape around the tumbler divided by 3.1416 also gives the diameter."),
             ("Straight or tapered?", "If the two diameters are within about 1/32 in (1 mm), the wrap is a plain rectangle. Otherwise it's a curved arc, and a rectangle would leave a crooked seam."),
             ("Why a seam gap?", "A small gap stops the ends from overlapping as the wrap goes on. Set it to 0 for a butt joint.")],
    js=r"""
var IDS=['tw-u','tw-g','tw-t','tw-b','tw-h'];tpfQS(IDS);tpfCopy(document.getElementById('tw-copy'));
function run(){var u=document.getElementById('tw-u').value,k=u==='mm'?25.4:1,t=tpfNum('tw-t'),b=tpfNum('tw-b'),h=tpfNum('tw-h'),g=tpfNum('tw-g');if(!isFinite(g))g=0;
var o=document.getElementById('tw-out'),fig=document.getElementById('tw-fig');fig.innerHTML='';
if(!(t>0)||!(b>0)||!(h>0)){o.textContent='Enter the top and bottom diameters and the height.';tpfSave(IDS);return}
var other=u==='mm'?'in':'mm',ok=u==='mm'?1/25.4:25.4,big=Math.max(t,b),sm=Math.min(t,b),d=(big-sm);
function both(x){return '<b>'+f2(x)+' '+u+'</b> ('+f2(x*ok)+' '+other+')'}
if(d<=0.03125*k){var w=Math.PI*big-g;o.innerHTML='Straight tumbler. Wrap size: '+both(w)+' wide × '+both(h)+' tall.<br>That is the full circumference ('+f2(Math.PI*big)+' '+u+') minus your '+f2(g)+' '+u+' seam gap.';
fig.innerHTML='<svg viewBox="0 0 300 140" width="300" height="140"><rect x="10" y="10" width="280" height="'+Math.min(120,280*h/w)+'" fill="none" stroke="currentColor" stroke-width="2"/></svg>'}
else{var s=Math.sqrt(h*h+Math.pow(d/2,2)),Ro=s*big/d,Ri=Ro-s,th=Math.PI*big/Ro,deg=th*180/Math.PI,chord=2*Ro*Math.sin(Math.min(th,Math.PI)/2);
o.innerHTML='Tapered tumbler ('+(t>b?'wider at the top':'wider at the bottom')+'). Use an arc template:<br>Outer radius '+both(Ro)+' · inner radius '+both(Ri)+' · arc angle <b>'+f2(deg)+'°</b><br>Outer arc length '+both(Math.PI*big-g)+' · inner arc length '+both(Math.PI*sm-g)+' (after the seam gap)<br>Slanted height '+both(s)+'. A plain rectangle would leave a crooked seam.';
var W=280,sc=W/Math.max(chord,1e-6),R1=Ro*sc,R2=Ri*sc,a0=-th/2-Math.PI/2,a1=th/2-Math.PI/2,cx=150,cy=10+R1;if(th>Math.PI){sc=140/Ro;R1=Ro*sc;R2=Ri*sc;cy=150}
function pt(r,a){return (cx+r*Math.cos(a)).toFixed(1)+' '+(cy+r*Math.sin(a)).toFixed(1)}
var lg=th>Math.PI?1:0,p='M'+pt(R1,a0)+' A'+R1.toFixed(1)+' '+R1.toFixed(1)+' 0 '+lg+' 1 '+pt(R1,a1)+' L'+pt(R2,a1)+' A'+R2.toFixed(1)+' '+R2.toFixed(1)+' 0 '+lg+' 0 '+pt(R2,a0)+' Z';
var vb=th>Math.PI?'0 0 300 300':'0 '+(cy-R1-6).toFixed(0)+' 300 '+(R1-R2*Math.cos(th/2)+16).toFixed(0);
fig.innerHTML='<svg viewBox="'+vb+'" width="300" style="max-height:240px"><path d="'+p+'" fill="none" stroke="currentColor" stroke-width="2"/></svg>';
if(t<b)fig.firstChild.style.transform='scaleY(-1)'}
tpfSave(IDS)}
IDS.forEach(function(id){document.getElementById(id).addEventListener('input',run)});run();"""),

"tools/print-size-guide/": dict(
    name="Print size guide", crumb="Print size guide",
    title="Shirt & Hat Print Size Guide | True Part Fabrication",
    desc="Typical print sizes for left chest, full front, full back, sleeve, and hat logos, for adult and youth sizes, in inches and cm. Free print placement guide.",
    h1="Print size and placement guide for shirts and hats",
    lead="Typical logo sizes for each placement on adult and youth shirts, hoodies, and hats. Pick a placement to see the usual width range and where it sits.",
    body="""<form class="xform" id="ps" data-nodraft onsubmit="return false" style="max-width:820px">
<label for="ps-p">Placement<select id="ps-p"><option value="lc">Left chest</option><option value="ff">Full front</option><option value="fb">Full back</option><option value="yb">Upper back / yoke</option><option value="sl">Sleeve</option><option value="nk">Back of neck</option><option value="ht">Hat front</option></select></label>
<label for="ps-g">Garment<select id="ps-g"><option value="a">Adult S–XL</option><option value="b">Adult 2XL and up</option><option value="y">Youth</option></select></label>
<div class="full tool-out" id="ps-out" role="status" aria-live="polite"></div>
<div class="full acts2"><button type="button" class="tbtn" id="ps-copy">Copy link to this result</button><a class="tbtn" href="{R}quote/?type=dtf">Quote shirts or hats</a></div>
</form>
<section style="margin-top:34px"><h2>Typical print sizes</h2><div class="ftable" tabindex="0" role="region" aria-label="Typical print sizes table"><table class="ptable" style="min-width:560px"><thead><tr><th>Placement</th><th>Adult</th><th>Youth</th><th>Where it sits</th></tr></thead><tbody>
<tr><td>Left chest</td><td>3–4 in wide (8–10 cm)</td><td>2.5–3 in</td><td>Centered about 7–9 in below the left shoulder seam</td></tr>
<tr><td>Full front</td><td>10–12 in wide (25–30 cm)</td><td>7–9 in</td><td>Top about 3 in below the collar</td></tr>
<tr><td>Full back</td><td>12–14 in wide (30–36 cm)</td><td>8–10 in</td><td>Top about 4 in below the collar</td></tr>
<tr><td>Upper back / yoke</td><td>10–12 in wide, 2–4 in tall</td><td>7–9 in</td><td>About 1–2 in below the collar</td></tr>
<tr><td>Sleeve</td><td>2.5–3.5 in wide</td><td>2–2.5 in</td><td>Centered on the outer sleeve</td></tr>
<tr><td>Back of neck</td><td>2–3 in wide</td><td>1.5–2 in</td><td>About 1 in below the collar</td></tr>
<tr><td>Hat front</td><td>4–4.5 in wide, up to 2–2.5 in tall</td><td>3–3.5 in</td><td>Centered on the front panel</td></tr>
</tbody></table></div><p style="color:var(--muted);font-size:.9rem;margin-top:10px">These are common starting points, not rules. We confirm size and placement on a proof before anything is printed.</p></section>""",
    explain=[("2XL and up", "Bigger shirts can take the top of the range, or a little more on full front and back prints. Youth shirts need smaller prints."),
             ("One size for every shirt?", "For mixed size runs, most crews use one print size that fits the smallest shirt in the order, so every shirt matches."),
             ("Have your artwork?", "Check it with the <a href=\"{R}tools/artwork-checker/\">artwork checker</a> to see if it prints sharp at the size you picked.")],
    js=r"""
var IDS=['ps-p','ps-g'];tpfQS(IDS);tpfCopy(document.getElementById('ps-copy'));
var D={lc:['Left chest',[3,4],[3.5,4],[2.5,3],'centered about 7–9 in below the left shoulder seam'],ff:['Full front',[10,12],[11,13],[7,9],'top about 3 in below the collar'],fb:['Full back',[12,14],[13,15],[8,10],'top about 4 in below the collar'],yb:['Upper back / yoke',[10,12],[11,13],[7,9],'about 1–2 in below the collar'],sl:['Sleeve',[2.5,3.5],[3,4],[2,2.5],'centered on the outer sleeve'],nk:['Back of neck',[2,3],[2,3],[1.5,2],'about 1 in below the collar'],ht:['Hat front',[4,4.5],[4,4.5],[3,3.5],'centered on the front panel']};
function run(){var p=document.getElementById('ps-p').value,g=document.getElementById('ps-g').value,d=D[p],r=g==='a'?d[1]:g==='b'?d[2]:d[3];
document.getElementById('ps-out').innerHTML=d[0]+': typically <b>'+r[0]+'–'+r[1]+' in wide</b> ('+Math.round(r[0]*2.54)+'–'+Math.round(r[1]*2.54)+' cm), '+d[4]+'. Your artwork should be about <b>'+Math.round(r[1]*300)+' px wide</b> to print sharp at the top of that range.';
[].forEach.call(document.querySelectorAll('#ps ~ section tbody tr'),function(tr,i){tr.style.background=i===Object.keys(D).indexOf(p)?'var(--surface)':''});tpfSave(IDS)}
IDS.forEach(function(id){document.getElementById(id).addEventListener('change',run)});run();"""),

"tools/artwork-checker/": dict(
    name="Artwork checker", crumb="Artwork checker",
    title="Artwork Resolution Checker | True Part Fabrication",
    desc="Free artwork checker: see your image's DPI at print size, the largest size it prints sharp, and if it has a transparent background. Nothing is uploaded.",
    h1="Artwork checker: will your logo print sharp?",
    lead="Pick your logo or design and the size you want it printed. We'll show its effective DPI, the largest size it prints sharp, and whether the background is transparent. The file is checked on your device and never uploaded.",
    body="""<form class="xform" id="ac" data-nodraft onsubmit="return false" style="max-width:820px">
<label for="ac-f" class="full">Your artwork (PNG, JPG, WebP, GIF, or SVG)<input id="ac-f" type="file" accept="image/png,image/jpeg,image/webp,image/gif,image/svg+xml,.svg"></label>
<label for="ac-w">Print width in inches<input id="ac-w" inputmode="decimal" autocomplete="off" value="4"></label>
<label for="ac-use">What's it for?<select id="ac-use"><option value="300">Shirts, name plates, close-up items</option><option value="150">Signs and banners seen from a distance</option></select></label>
<div class="full tool-out" id="ac-out" role="status" aria-live="polite">Choose an image file to check it.</div>
<div class="full acts2"><a class="tbtn" href="{R}quote/?type=brand">Send it with a quote request</a><a class="tbtn" href="{R}guides/artwork-for-printing/">How to prepare artwork</a></div>
</form>
<div id="ac-prev" style="margin-top:18px;max-width:320px"></div>""",
    explain=[("What DPI do I need?", "About 300 DPI at the final size for shirts and anything seen up close. Signs read from across a room or parking lot can go down to about 150 DPI. See <a href=\"{R}glossary/dpi/\">DPI</a>."),
             ("Vector files", "SVG, PDF, AI, and EPS logos made of shapes scale to any size, so DPI doesn't apply. See <a href=\"{R}glossary/vector-file/\">vector file</a>."),
             ("Private by design", "Your image is read by your browser only. Nothing is uploaded, stored, or sent to us until you attach it to a quote yourself.")],
    js=r"""
var f=document.getElementById('ac-f'),W=document.getElementById('ac-w'),U=document.getElementById('ac-use'),o=document.getElementById('ac-out'),pv=document.getElementById('ac-prev'),img=null,info=null;
function run(){if(!info){o.textContent='Choose an image file to check it.';return}
if(info.svg){o.innerHTML='<b>Vector SVG.</b> It scales to any size without losing sharpness. Make sure text is converted to outlines.';return}
var w=tpfNum('ac-w'),need=+U.value,dpi=w>0?info.w/w:NaN,max=info.w/need;
var r=!(dpi>0)?'Enter a print width.':dpi>=need?'<b>Looks good.</b> '+Math.round(dpi)+' DPI at '+w+' in wide.':dpi>=need*0.66?'<b>Borderline.</b> '+Math.round(dpi)+' DPI at '+w+' in wide. It may look slightly soft up close.':'<b>Too low for this size.</b> '+Math.round(dpi)+' DPI at '+w+' in wide. It will likely print blurry or pixelated.';
o.innerHTML=r+'<br>Image: '+info.w+' × '+info.h+' px'+(info.type?' · '+info.type:'')+'. Largest sharp size: <b>'+f2(max)+' in wide</b> ('+f2(max*2.54)+' cm) at '+need+' DPI.<br>Background: '+(info.alpha==null?'unknown':info.alpha?'transparent areas found. Good for shirts and decals.':'no transparency. The background will print unless you want it to.')+
(dpi<need*0.66?'<br>Fix: send a larger original or a vector file, or we can redraw it for a small art charge.':'')}
f.addEventListener('change',function(){info=null;pv.innerHTML='';var file=f.files&&f.files[0];if(!file){run();return}
var svg=/svg/.test(file.type)||/\.svg$/i.test(file.name),url=URL.createObjectURL(file),im=new Image();
im.onload=function(){info={w:im.naturalWidth,h:im.naturalHeight,type:(file.type||'').replace('image/','').toUpperCase(),svg:svg,alpha:null};
if(!svg){try{var c=document.createElement('canvas'),s=Math.min(1,400/Math.max(info.w,info.h));c.width=Math.max(1,Math.round(info.w*s));c.height=Math.max(1,Math.round(info.h*s));var x=c.getContext('2d');x.drawImage(im,0,0,c.width,c.height);var d=x.getImageData(0,0,c.width,c.height).data,a=false;for(var i=3;i<d.length;i+=4){if(d[i]<250){a=true;break}}info.alpha=a}catch(e){}}
im.alt='Preview of your artwork';im.style.cssText='max-width:100%;height:auto;border:1px solid var(--line);border-radius:8px;background:repeating-conic-gradient(#222 0 25%,#333 0 50%) 0 0/16px 16px';pv.appendChild(im);run()};
im.onerror=function(){o.textContent='That file could not be read as an image. Try PNG, JPG, or SVG.'};im.src=url});
W.addEventListener('input',run);U.addEventListener('change',run);"""),

"tools/sign-letter-height/": dict(
    name="Sign letter height calculator", crumb="Sign letter height",
    title="Sign Letter Height Calculator | True Part Fabrication",
    desc="How big should sign letters be? Enter the viewing distance to get a recommended letter height for best readability, using the common 1 inch per 10 feet rule.",
    h1="Sign letter height calculator",
    lead="How big should the letters on a sign be? Enter how far away people will read it and get the recommended letter height for easy reading and the smallest size that's still readable.",
    body="""<form class="xform" id="sl" data-nodraft onsubmit="return false" style="max-width:820px">
<label for="sl-d">Viewing distance<input id="sl-d" inputmode="decimal" autocomplete="off" placeholder="50"></label>
<label for="sl-u">Units<select id="sl-u"><option value="ft">Feet</option><option value="m">Meters</option></select></label>
<div class="full tool-out" id="sl-out" role="status" aria-live="polite">Enter a viewing distance.</div>
<div class="full acts2"><button type="button" class="tbtn" id="sl-copy">Copy link to this result</button><a class="tbtn" href="{R}quote/?type=uv">Quote a sign</a></div>
</form>
<section style="margin-top:34px"><h2>Quick reference</h2><div class="ftable" tabindex="0" role="region" aria-label="Letter height by distance table"><table class="ptable" style="min-width:480px"><thead><tr><th>Viewing distance</th><th>Best readability</th><th>Smallest readable</th></tr></thead><tbody>
<tr><td>10 ft</td><td>1 in</td><td>about 1/3 in</td></tr><tr><td>25 ft</td><td>2.5 in</td><td>about 1 in</td></tr><tr><td>50 ft</td><td>5 in</td><td>about 1.75 in</td></tr><tr><td>100 ft</td><td>10 in</td><td>about 3.5 in</td></tr><tr><td>200 ft</td><td>20 in</td><td>about 7 in</td></tr>
</tbody></table></div></section>""",
    explain=[("The rule of thumb", "Sign makers commonly use about 1 inch of letter height for every 10 feet of viewing distance for comfortable reading. Letters can be read at about three times that distance, but not at a glance."),
             ("Contrast and font matter", "Bold, simple fonts and strong contrast (white on dark, black on light) read farther than thin or decorative type. Capital-letter height is what we measure."),
             ("Code-required signs", "This is for business, shop, and equipment signs. We don't make ADA, fire, or other code-required signs; those have their own rules.")],
    js=r"""
var IDS=['sl-d','sl-u'];tpfQS(IDS);tpfCopy(document.getElementById('sl-copy'));
function run(){var d=tpfNum('sl-d'),u=document.getElementById('sl-u').value,o=document.getElementById('sl-out');if(!(d>0)){o.textContent='Enter a viewing distance.';tpfSave(IDS);return}
var ft=u==='m'?d*3.28084:d,best=ft/10,min=ft/30;
o.innerHTML='Best readability: <b>'+f2(best)+' in</b> letters ('+f2(best*2.54)+' cm).<br>Smallest still readable: about <b>'+f2(min)+' in</b> ('+f2(min*2.54)+' cm).<br>For a sign read at '+d+' '+u+', a headline in the '+f2(best)+'–'+f2(best*1.5)+' in range is a good start.';tpfSave(IDS)}
document.getElementById('sl-d').addEventListener('input',run);document.getElementById('sl-u').addEventListener('change',run);run();"""),

"tools/gang-sheet-planner/": dict(
    name="Gang sheet planner", crumb="Gang sheet planner",
    title="DTF Gang Sheet Planner | True Part Fabrication",
    desc="Free DTF gang sheet planner: see how many designs fit on a sheet, how many sheets a run needs, and a layout preview. Tries both orientations.",
    h1="DTF gang sheet planner",
    lead="Enter your sheet size and design size to see how many transfers fit on one sheet, how many sheets a run needs, and a layout preview. It tries the design both ways to fit the most.",
    body="""<form class="xform" id="gs" data-nodraft onsubmit="return false" style="max-width:820px">
<label for="gs-sw">Sheet width (in)<input id="gs-sw" inputmode="decimal" autocomplete="off" value="22"></label>
<label for="gs-sl">Sheet length (in)<input id="gs-sl" inputmode="decimal" autocomplete="off" value="24"></label>
<label for="gs-w">Design width (in)<input id="gs-w" inputmode="decimal" autocomplete="off" placeholder="4"></label>
<label for="gs-h">Design height (in)<input id="gs-h" inputmode="decimal" autocomplete="off" placeholder="3"></label>
<label for="gs-sp">Spacing between designs (in)<input id="gs-sp" inputmode="decimal" autocomplete="off" value="0.25"></label>
<label for="gs-q">Quantity needed<input id="gs-q" inputmode="numeric" autocomplete="off" placeholder="48"></label>
<div class="full tool-out" id="gs-out" role="status" aria-live="polite">Enter a design size.</div>
<div class="full acts2"><button type="button" class="tbtn" id="gs-copy">Copy link to this result</button><a class="tbtn" href="{R}quote/?type=dtf">Quote these transfers</a></div>
</form>
<div id="gs-fig" style="margin-top:18px;max-width:420px" aria-hidden="true"></div>""",
    explain=[("Sheet sizes", "DTF film is often 22 in wide and sold by length. Change the width and length to match the sheet you're planning."),
             ("Spacing", "About 1/4 in between designs leaves room to cut them apart cleanly. Keep the same gap at the sheet edges."),
             ("Mixed designs", "Planning a left chest and a full back on one sheet? Plan each one, then tell us both counts in your quote. We lay out the final sheet for you.")],
    js=r"""
var IDS=['gs-sw','gs-sl','gs-w','gs-h','gs-sp','gs-q'];tpfQS(IDS);tpfCopy(document.getElementById('gs-copy'));
function fit(SW,SL,w,h,s){var c=Math.floor((SW-s)/(w+s)),r=Math.floor((SL-s)/(h+s));return {c:Math.max(0,c),r:Math.max(0,r),n:Math.max(0,c)*Math.max(0,r),w:w,h:h}}
function run(){var SW=tpfNum('gs-sw'),SL=tpfNum('gs-sl'),w=tpfNum('gs-w'),h=tpfNum('gs-h'),s=tpfNum('gs-sp'),q=tpfNum('gs-q'),o=document.getElementById('gs-out'),fg=document.getElementById('gs-fig');if(!isFinite(s)||s<0)s=0;fg.innerHTML='';
if(!(SW>0&&SL>0&&w>0&&h>0)){o.textContent='Enter a design size.';tpfSave(IDS);return}
var a=fit(SW,SL,w,h,s),b=fit(SW,SL,h,w,s),best=b.n>a.n?b:a;
if(!best.n){o.innerHTML='<b>The design doesn\'t fit</b> on a '+SW+' × '+SL+' in sheet with '+s+' in spacing.';tpfSave(IDS);return}
var used=best.n*w*h/(SW*SL)*100,t='<b>'+best.n+' designs per sheet</b> ('+best.c+' across × '+best.r+' down'+(best===b&&b.n>a.n?', rotated 90°':'')+'), using about '+Math.round(used)+'% of the sheet.';
if(q>0){var sh=Math.ceil(q/best.n),rows=Math.ceil((q-(sh-1)*best.n)/best.c);t+='<br>For '+q+': <b>'+sh+' sheet'+(sh>1?'s':'')+'</b>'+(sh>1?'':'')+'. The last sheet needs about '+f2(s+rows*(best.h+s))+' in of length if it can be cut short.'}
o.innerHTML=t;var k=400/SW,H=SL*k,svg='<svg viewBox="0 0 400 '+H.toFixed(0)+'" width="400" style="max-width:100%;height:auto"><rect x="0.5" y="0.5" width="399" height="'+(H-1).toFixed(0)+'" fill="none" stroke="currentColor"/>';
for(var i=0;i<best.c;i++)for(var j=0;j<best.r;j++)svg+='<rect x="'+((s+i*(best.w+s))*k).toFixed(1)+'" y="'+((s+j*(best.h+s))*k).toFixed(1)+'" width="'+(best.w*k).toFixed(1)+'" height="'+(best.h*k).toFixed(1)+'" fill="#e3262f" fill-opacity=".55"/>';
fg.innerHTML=svg+'</svg>';tpfSave(IDS)}
IDS.forEach(function(id){document.getElementById(id).addEventListener('input',run)});run();"""),
}

TOOL_CSS = """
/* imp-1224: new tools, tools hub, print */
.tool-out{font-size:1.05rem;color:var(--muted);padding:12px 0;line-height:1.7}.tool-out b{color:var(--ink)}
.tw-fig svg,#gs-fig svg{color:var(--muted)}
.xform .full{grid-column:1/-1}
@media print{.skip,.bm-hint,noscript,.tool-out+.acts2,.acts2 .tbtn{display:none!important}.tool-out{color:#000!important}.tool-out b{color:#000!important}#gs-fig rect[fill]{fill:#999!important}}
"""
