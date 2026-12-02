import json,os,datetime,hashlib
SITE="https://roadwisetaxi.co.uk"
NAME="Road Wise Taxi"
TODAY=datetime.date.today().isoformat()
IC={
"send":'<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/>',
"car":'<path d="M3 17h18v-4l-2-6H5l-2 6z"/><path d="M7 17v3M17 17v3"/><circle cx="7.5" cy="13.5" r="1"/><circle cx="16.5" cy="13.5" r="1"/>',
"ring":'<circle cx="9" cy="15" r="5"/><circle cx="15" cy="15" r="5"/><path d="m12 7-1.5-3h3z"/>',
"case":'<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M9 7V5a2 2 0 0 1 2-2h2a2 2 0 0 1 2 2v2"/>',
"hotel":'<path d="M3 20V6M3 14h18v6M21 14v-2a3 3 0 0 0-3-3h-7v5"/><circle cx="7" cy="11" r="1.5"/>',
"train":'<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M8 21l2-4M16 21l-2-4"/>',
"clock":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
"shield":'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="m9 12 2 2 4-4"/>',
"star":'<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
"pin":'<path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
"card":'<rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/>',
"child":'<circle cx="12" cy="7" r="3"/><path d="M6 21v-5a6 6 0 0 1 12 0v5"/>',
"route":'<circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h7a3 3 0 0 0 0-6H9a3 3 0 0 1 0-6h7"/>',
"bag":'<rect x="4" y="8" width="16" height="12" rx="2"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
"check":'<path d="m5 12 5 5 9-10"/>'}
IMG={"send":"plane","car":"taxi","route":"route","ring":"rings","hotel":"hotel","train":"train","clock":"stop","shield":"doc","star":"bell","pin":"pin","card":"ticket","child":"group","bag":"bags"}
def ic(n,c="ic"):
    if c=="ic" and n in IMG:return f'<span class="ic ico" aria-hidden="true"><img src="/assets/icons/{IMG[n]}.webp" alt="" width="72" height="72" loading="lazy" decoding="async"></span>'
    return f'<span class="{c}" aria-hidden="true"><svg viewBox="0 0 24 24">{IC[n]}</svg></span>'
def logo_v(cls="lv"):
    return f'<video class="{cls}" width="140" height="98" autoplay muted loop playsinline preload="auto" poster="/assets/video/logo-poster.webp" aria-label="Road Wise Taxi"><source src="/assets/video/logo-anim.webm" type="video/webm"><source src="/assets/video/logo-anim.mp4" type="video/mp4"></video>'
def logo_t(cls="lt"):
    # transparent animated logo; people who prefer reduced motion get the still frame
    return f'<picture><source srcset="/assets/video/logo-still.webp" media="(prefers-reduced-motion: reduce)"><img class="{cls}" src="/assets/video/logo-anim.webp" width="160" height="112" alt="Road Wise Taxi" decoding="async" fetchpriority="high"></picture>'
def logo_light(cls="lt-light"):
    return f'<picture><source srcset="/assets/video/logo-still-light.webp" media="(prefers-reduced-motion: reduce)"><img class="{cls}" src="/assets/video/logo-anim-light.webp" width="160" height="112" alt="Road Wise Taxi" loading="lazy" decoding="async"></picture>'
SHOW='''<section class="show"><div class="w show-in"><div class="show-v"><video autoplay muted loop playsinline preload="metadata" poster="/assets/video/fleet-poster.webp" aria-label="Road Wise Taxi fleet: standard saloon, MPV and large MPV"><source src="/assets/video/fleet-ad.webm" type="video/webm"><source src="/assets/video/fleet-ad.mp4" type="video/mp4"></video></div><div class="show-tx"><h2>The right ride for every journey</h2><p>From everyday saloons to seven-seat MPVs, every Road Wise journey is pre-booked, quoted up front and confirmed by our team before you travel.</p><ul class="show-ic"><li><img src="/assets/icons/plane.webp" alt="" width="72" height="72" loading="lazy"><span>Airport transfers</span></li><li><img src="/assets/icons/taxi.webp" alt="" width="72" height="72" loading="lazy"><span>Local journeys</span></li><li><img src="/assets/icons/rings.webp" alt="" width="72" height="72" loading="lazy"><span>Weddings and events</span></li><li><img src="/assets/icons/hotel.webp" alt="" width="72" height="72" loading="lazy"><span>Hotel transfers</span></li><li><img src="/assets/icons/train.webp" alt="" width="72" height="72" loading="lazy"><span>Station transfers</span></li><li><img src="/assets/icons/bags.webp" alt="" width="72" height="72" loading="lazy"><span>Luggage friendly</span></li></ul><div class="row"><a class="btn p" href="/our-fleet/">View our fleet</a><a class="btn o d" href="/book-a-ride/">Get a quote</a></div></div></div></section>'''
JT=["Airport transfer","Local taxi journey","Long-distance journey","Wedding or event transport","Hotel transfer","Train station transfer","Business or corporate booking"]
AIRPORTS=["Bristol Airport","Birmingham Airport","Heathrow Airport","Gatwick Airport","London Luton Airport","London Stansted Airport","Manchester Airport","Cardiff Airport"]
AREAS_GL=["Gloucester city centre","Gloucester Quays","Gloucester Railway Station","Quedgeley and Hardwicke","Kingsway and Hunts Grove","Longlevens and Elmbridge","Abbeydale, Abbeymead and Barnwood","Hucclecote and Brockworth","Churchdown and Innsworth","Matson and Tuffley","Upton St Leonards and Painswick Road area","Moreton Valence and nearby villages"]
AREAS_NEAR=["Cheltenham","Stroud and Stonehouse","Tewkesbury","Newent","Dursley","Cirencester","Cinderford","Coleford"]
NAV=[("/","Home"),("/services/","Services"),("/airport-transfers/","Airport Transfers"),("/where-we-go/","Where We Go"),("/our-fleet/","Our Fleet"),("/faqs/","FAQs"),("/contact/","Contact")]
SERV=[("send","Airport transfers","Pre-booked transfers from Gloucester and nearby towns to UK airports, with advance pickup planning and return bookings.","/airport-transfers/"),
("car","Local journeys","Everyday journeys around Gloucester, including shopping, appointments, work and social trips.","/services/#local-taxi"),
("route","Long-distance travel","Pre-booked journeys to destinations across the UK, quoted in advance.","/services/#long-distance"),
("ring","Wedding and events","Guest transport, scheduled pickups and return journeys for weddings and special occasions.","/wedding-event-transport/"),
("hotel","Hotel transfers","Journeys between Gloucester hotels, homes, venues, airports and stations.","/hotel-transfers/"),
("train","Train station transfers","Pickups and drop-offs for Gloucester and other agreed railway stations.","/train-station-transfers/")]
VEH=[("saloon","Standard saloon","Up to 4 passengers","Comfortable everyday journeys for individuals and couples, with room for everyday luggage."),
("mpv","MPV","Up to 6 passengers","Extra seats and extra luggage space for families and small groups."),
("large","Large MPV","Up to 7 passengers","The right choice for larger groups, airport transfers and journeys with plenty of bags.")]
FAQ=[("How do I book a Road Wise Taxi?","Use the online booking form, choose your journey type, and enter your pickup, destination, date and time. Our team then confirms your quote and booking. You can also contact us directly to book."),
("Can I book in advance?","Yes. Road Wise Taxi provides pre-booked journeys, so you can arrange your pickup days or weeks ahead."),
("Can I arrange a return journey?","Yes. Tick “Add a return journey” on the booking form, or tell us the return date and time when you contact us, and we will quote both journeys together."),
("Which areas around Gloucester do you cover?","We cover Gloucester city and surrounding areas, including Quedgeley, Longlevens, Hucclecote, Churchdown and Matson, plus journeys to Cheltenham, Stroud, Tewkesbury and the Forest of Dean. See our Where We Go page, or ask for a quote for anywhere not listed."),
("Do you provide airport transfers?","Yes. We run pre-booked one-way and return airport transfers from Gloucester to major UK airports."),
("Which airports can I travel to?","Bristol, Birmingham, Heathrow, Gatwick, London Luton, London Stansted, Manchester and Cardiff airports. Ask us if you need another airport."),
("How is my airport fare calculated?","Your fare depends on the airport, the pickup address, the vehicle you choose and any extras such as additional stops. We give you a quote before you travel."),
("Are parking, tolls and drop-off charges included?","Any airport parking, drop-off or toll charges are itemised or clearly explained in your quote, so you know what you are paying before you travel."),
("Can I pay by card or contactless?","Yes. We accept card and contactless payment."),
("Do you provide child seats?","Child seats are available on request, subject to availability. Add a child-seat request to your booking so we can arrange it."),
("How much luggage can I bring?","It depends on the vehicle. Tell us your passenger numbers and luggage when you book and we will recommend a suitable vehicle."),
("Can I book a larger vehicle for a group?","Yes. We have vehicle options for individuals, families and groups, including MPVs. Tell us how many people are travelling when you book."),
("What happens if my flight or train is delayed?","Add your flight number or train arrival time and a contact number to your booking. If your plans change, contact us as soon as you can. Our terms explain waiting time and delays."),
("Can I cancel or amend a booking?","Yes, please contact us as soon as possible with your booking details. Our terms and conditions set out the cancellation, no-show and amendment rules."),
("Do you offer business accounts?","Yes. We handle business and corporate bookings. Contact us with your requirements and we will discuss the best arrangement."),
("Can I request an accessible vehicle?","Add your accessibility requirements to the booking form, where supported, and our team will confirm what we can provide before your journey.")]
HOME_FAQ=[0,1,4,8,9,12]
def opt(n,m):return "".join(f"<option>{i+m}</option>" for i in range(n))
def faqs(ix=None):
    it=[FAQ[i] for i in ix] if ix else FAQ
    return '<div class="faq">'+"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in it)+'</div>'
def jopts(sel=None):return "".join(f'<option{" selected" if x==sel else ""}>{x}</option>' for x in JT)
def sec(inner,cls=""):return f'<section class="sec {cls}"><div class="w">{inner}</div></section>'
def head2(h,sub=""):return f'<div class="sh"><h2>{h}</h2>'+(f'<p>{sub}</p>' if sub else '')+'</div>'
def phead(h1,sub,crumb):
    return f'<section class="ph-hero"><div class="w"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Home</a><span>/</span><span aria-current="page">{crumb}</span></nav><h1>{h1}</h1><p>{sub}</p><div class="row"><a class="btn p" href="/book-a-ride/">Get a quote</a><a class="btn o" data-tel href="/contact/">Call us</a></div></div></section>'
def cta(t="Ready to book your Gloucester taxi?",s="Request a quote online in a few minutes, or contact our team to arrange your journey."):
    return f'<section class="cta"><div class="w"><div><h2>{t}</h2><p>{s}</p></div><div class="row"><a class="btn p" href="/book-a-ride/">Get a quote</a><a class="btn o" data-tel href="/contact/">Call us</a></div></div></section>'
def card(i,t,d,href,l="Learn more"):return f'<article class="card">{ic(i)}<h3>{t}</h3><p>{d}</p><a class="more" href="{href}">{l}</a></article>'
def chips(xs,cls=""):return f'<ul class="chips {cls}">'+"".join(f"<li>{x}</li>" for x in xs)+'</ul>'
def ticks(xs):return '<ul class="ticks">'+"".join(f"<li>{ic('check','tk')}<span>{x}</span></li>" for x in xs)+'</ul>'
def vehicle_media(key,name):
    # Uses real photo if assets/fleet/<key>-1200.webp exists (made by make_images.py), else the icon placeholder
    import os
    base=os.path.join(os.path.dirname(os.path.abspath(__file__)),"assets","fleet")
    if os.path.exists(os.path.join(base,key+"-1200.webp")):
        ws=[w for w in (600,900,1200,1600,2400) if os.path.exists(os.path.join(base,f"{key}-{w}.webp"))]
        ss=", ".join(f"/assets/fleet/{key}-{w}.webp {w}w" for w in ws)
        return f'<div class="vp ph"><img src="/assets/fleet/{key}-1200.webp" srcset="{ss}" sizes="(min-width:900px) 380px, (min-width:600px) 45vw, 92vw" width="1200" height="529" alt="{name} used by Road Wise Taxi" loading="lazy" decoding="async"></div>'
    return f'<div class="vp" aria-hidden="true"><svg viewBox="0 0 24 24">{IC["car"]}</svg></div>'
def vehicles():
    return '<div class="g3">'+"".join(f'<article class="card veh">{vehicle_media(v[0],v[1])}<h3>{v[1]}</h3><p class="cap">{v[2]}</p><p>{v[3]}</p><a class="btn p sm" href="/book-a-ride/?v={v[0]}">Book this vehicle</a></article>' for v in VEH)+'</div>'
QLF="".join(f'<option value="{x}">' for x in AREAS_GL+AREAS_NEAR)
QF=f'''<form class="qb" action="/book-a-ride/" method="get" aria-label="Book your ride">
<div class="qb-head"><div class="qb-brand">{logo_t("lt qlogo")}</div><div class="qb-tabs" role="tablist" aria-label="Journey type"><span class="qb-ind" aria-hidden="true"></span><button type="button" role="tab" data-j="Airport transfer" aria-selected="true"><img src="/assets/icons/plane.webp" alt="" width="40" height="40"><span>Airport</span></button><button type="button" role="tab" data-j="Local taxi journey" aria-selected="false"><img src="/assets/icons/taxi.webp" alt="" width="40" height="40"><span>Local</span></button><button type="button" role="tab" data-j="Long-distance journey" aria-selected="false"><img src="/assets/icons/route.webp" alt="" width="40" height="40"><span>Long distance</span></button><button type="button" role="tab" data-j="Wedding or event transport" aria-selected="false"><img src="/assets/icons/rings.webp" alt="" width="40" height="40"><span>Events</span></button></div><label class="qb-ret"><input type="checkbox" name="r" value="1"><span class="qb-sl" aria-hidden="true"></span>Return trip</label><p class="qb-note"><span class="qb-dot" aria-hidden="true"></span>Pre-booked and quoted up front</p></div>
<input type="hidden" name="j" value="Airport transfer">
<div class="qb-row">
<div class="qb-f qb-from"><label for="qa">From</label><input id="qa" name="a" autocomplete="street-address" list="ql-from" placeholder="Address or postcode"></div>
<button type="button" class="qb-sw" aria-label="Swap pickup and destination"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4 3 8l4 4M3 8h14M17 20l4-4-4-4M21 16H7"/></svg></button>
<div class="qb-f qb-to"><label for="qb">To</label><input id="qb" name="b" list="ql-to" autocomplete="off" placeholder="Airport or terminal"></div>
<div class="qb-f qb-date"><label for="qd">Date</label><input id="qd" type="date" name="d"></div>
<div class="qb-f qb-time"><label for="qt">Time</label><input id="qt" type="time" name="t"></div>
<div class="qb-f qb-pax"><label for="qp">Passengers</label><select id="qp" name="p">{opt(8,1)}</select></div>
<button class="btn p qb-go" type="submit"><span>Get a quote</span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/></svg></button>
</div>
<p class="qb-fine" aria-live="polite">Quotes and bookings are confirmed by our team before you travel. Card and contactless accepted.</p><datalist id="ql-from">{QLF}</datalist><datalist id="ql-to"></datalist></form>'''
MQ="".join(f"<span>{t}</span>" for t in ["Pre-booked local and long-distance journeys","Airport transfers","Card and contactless payment","Child seats on request","Vehicles for individuals, families and groups","Gloucester · Cheltenham · Stroud · Tewkesbury · Cirencester","Wedding and event transport","Hotel and train station transfers"])
P={}
P["/"]=("Road Wise Taxi Gloucester | Local, Airport & Long-Distance","Pre-booked taxis in Gloucester: local journeys, airport transfers, long-distance travel, weddings and station transfers. Card accepted. Get a quote.",
f'''<section class="hero"><div class="orbs" aria-hidden="true"><i></i><i></i><i></i></div><div class="w hero-in"><div class="hero-tx"><h1><span class="sr">Your local Gloucester taxi service</span><span class="tw-l" aria-hidden="true">Your local Gloucester taxi for <span class="tw-w"><span class="tw" data-words="airport transfers|station pickups|wedding days|long journeys|everyday trips">airport transfers</span><span class="tw-c"></span></span></span></h1><p class="lead">Reliable journeys, wherever you’re going. Road Wise Taxi provides pre-booked local and long-distance journeys from Gloucester and surrounding areas.</p>
<ul class="hl"><li>{ic("check","tk")}Airport transfers to major UK airports</li><li>{ic("check","tk")}Advance bookings and return journeys</li><li>{ic("check","tk")}Card and contactless payment</li></ul>
<div class="row"><a class="btn p lg" href="/book-a-ride/">Book your journey</a><a class="btn o lg" data-tel href="/contact/">Call our team</a></div></div><div class="hero-art" aria-hidden="true"><svg class="arc" viewBox="0 0 400 320" fill="none"><path d="M40 270C110 60 270 40 360 90" /></svg><span class="gb gb-1"><img src="/assets/icons/plane.webp" alt="" width="192" height="192"></span><span class="gb gb-2"><img src="/assets/icons/taxi.webp" alt="" width="192" height="192"></span><span class="gb gb-3"><img src="/assets/icons/bags.webp" alt="" width="192" height="192"></span></div></div><div class="w qb-wrap">{QF}</div></section>
{SHOW}
<div class="mq" aria-hidden="true"><div class="mq-t">{MQ}{MQ}</div></div>
<section class="strip"><div class="w"><ul>
<li>{ic("clock")}<b>Pre-booked</b><span>Local and long-distance</span></li><li>{ic("send")}<b>Airport transfers</b><span>Eight UK airports</span></li><li>{ic("card")}<b>Card and contactless</b><span>Easy payment</span></li><li>{ic("child")}<b>Child seats</b><span>On request, subject to availability</span></li><li>{ic("car")}<b>Vehicles for groups</b><span>Individuals, families and groups</span></li></ul></div></section>'''
+sec(head2("Taxi services in Gloucester","Whether you need a local pickup, an airport transfer, a station connection, transport for a special occasion or a business journey, we can help.")+'<div class="g3">'+"".join(card(*s) for s in SERV)+'</div>',"")
+f'''<section class="sec dark"><div class="w split"><div><h2>Airport transfers from Gloucester</h2><p>Pre-booked one-way and return transfers to major UK airports, with advance pickup planning. Add your flight number when you book so we can plan your pickup around your flight.</p>{ticks(["Return transfers booked together","Vehicle and luggage selection","Parking, drop-off and toll charges clearly explained"])}<p><a class="btn p" href="/airport-transfers/">View airport transfers</a></p></div><div class="aps"><h3>Airports we serve</h3>{chips(AIRPORTS,"lt")}</div></div></section>'''
+sec(head2("How booking works","A simple, mobile-friendly booking journey from quote to pickup.")+'''<ol class="steps"><li><b>Tell us about your journey</b><span>Choose your journey type, then enter your pickup, destination, date, time, passengers and luggage.</span></li><li><b>Receive your quote and confirmation</b><span>Our team confirms the price and your booking details before you travel.</span></li><li><b>Travel with Road Wise Taxi</b><span>Your driver collects you at the agreed time. Pay by card or contactless.</span></li></ol>''',"alt")
+sec(head2("Where we go","Gloucester and the surrounding area, plus wider Gloucestershire journeys.")+f'<div class="split"><div><h3>Around Gloucester</h3>{chips(AREAS_GL[:8])}</div><div><h3>Nearby towns</h3>{chips(AREAS_NEAR)}</div></div><p class="mt"><a class="more" href="/where-we-go/">See the full area list</a></p>',"")
+sec(head2("Choose the right vehicle","Vehicle options for individuals, families and groups.")+vehicles()+'<p class="mt"><a class="more" href="/our-fleet/">View our fleet</a></p>',"alt")
+sec(f'<div><h2>Weddings, events and business travel</h2><p>Guest transport, scheduled pickups and return journeys for weddings and special occasions, plus business and corporate bookings. For larger bookings we prepare a written itinerary and quotation.</p><p><a class="btn p" href="/wedding-event-transport/">Wedding and event transport</a> <a class="btn o d" href="/services/#business">Business travel</a></p></div>',"")
+sec(head2("Frequently asked questions")+faqs(HOME_FAQ)+'<p class="mt"><a class="more" href="/faqs/">See all FAQs</a></p>',"alt")+cta(),"home")
def bk():
    return f'''<form class="bk" id="bf" novalidate>
<fieldset><legend>1. Your journey</legend><label for="j">Journey type</label><select id="j" name="j">{jopts()}</select>
<div class="two"><div><label for="a">Pickup address and postcode</label><input id="a" name="a" required autocomplete="street-address"><div class="err"></div></div><div><label for="b">Destination address and postcode</label><input id="b" name="b" required><div class="err"></div></div></div>
<div class="two"><div><label for="d">Pickup date</label><input id="d" type="date" name="d" required><div class="err"></div></div><div><label for="t">Pickup time</label><input id="t" type="time" name="t" required><div class="err"></div></div></div>
<div class="two"><div><label for="p">Passengers</label><select id="p" name="p">{opt(8,1)}</select></div><div><label for="l">Luggage (bags)</label><select id="l" name="l">{opt(9,0)}</select></div></div>
<label class="ck"><input type="checkbox" id="r" name="r"> Add a return journey</label>
<div id="ret" hidden class="two"><div><label for="rd">Return date</label><input id="rd" type="date" name="rd"></div><div><label for="rt">Return time</label><input id="rt" type="time" name="rt"></div></div>
<div id="air" hidden class="aibox"><div class="two"><div><label for="ap">Airport</label><select id="ap" name="ap"><option value="">Choose an airport</option>{"".join(f"<option>{x}</option>" for x in AIRPORTS)}<option>Other airport</option></select></div><div><label for="tm">Terminal</label><input id="tm" name="tm"></div></div><label for="f">Flight number</label><input id="f" name="f" placeholder="Optional, helps us plan your pickup"></div>
<label for="s">Additional stops</label><textarea id="s" name="s" rows="2" placeholder="Optional"></textarea></fieldset>
<fieldset><legend>2. Vehicle and extras</legend><div class="seg" id="vs" role="group" aria-label="Vehicle">{"".join(f'<button type="button" data-v="{v[0]}">{v[1]} <small>{v[2].replace("Up to ","")}</small></button>' for v in VEH)}</div>
<label class="ck"><input type="checkbox" id="cs" name="cs"> I need a child seat (subject to availability)</label>
<label for="ac">Accessibility requirements</label><textarea id="ac" name="ac" rows="2" placeholder="Optional. Where supported."></textarea>
<label for="i">Special instructions</label><textarea id="i" name="i" rows="2" placeholder="Optional"></textarea></fieldset>
<fieldset><legend>3. Your details</legend><div class="two"><div><label for="n">Your name</label><input id="n" name="n" required autocomplete="name"><div class="err"></div></div><div><label for="c">Mobile number</label><input id="c" name="c" type="tel" required autocomplete="tel"><div class="err"></div></div></div>
<label for="e">Email (optional)</label><input id="e" name="e" type="email" autocomplete="email">
<p class="fine">We use your details only to quote and manage your journey. See our <a href="/privacy-policy/">privacy policy</a>.</p><button class="btn p lg" type="submit">Request quote and booking</button><p id="bs" role="status" class="fine"></p></fieldset></form>'''
P["/book-a-ride/"]=("Book a Gloucester Taxi | Get a Quote | Road Wise Taxi","Book a pre-booked taxi in Gloucester. Choose airport, local, long-distance, wedding, hotel or station journeys and request your quote online.",
phead("Book a taxi in Gloucester","Choose your journey type, enter your details and request your quote. Our team confirms your booking before you travel.","Book a ride")
+sec(f'<div class="bkgrid">{bk()}<aside class="sum" aria-live="polite"><h2>Booking summary</h2><div id="sm"></div><p class="fine">Your price is confirmed by our team before you travel. Card and contactless payment accepted.</p></aside></div>',""),"bc")
P["/services/"]=("Taxi Services in Gloucester | Airport, Local & Events","Explore Road Wise Taxi services in Gloucester: airport transfers, local journeys, long-distance travel, weddings, hotel and train station transfers.",
phead("Taxi services in Gloucester","Pre-booked journeys for every occasion, from everyday trips to airport runs and wedding days.","Services")
+sec(head2("What we offer")+'<div class="g3">'+"".join(card(*s) for s in SERV)+'</div>',"")
+sec(f'''<div class="split c" id="local-taxi"><div><h2>Local journeys around Gloucester</h2><p>Everyday journeys around Gloucester, including shopping, appointments, work and social trips. Book ahead so your taxi is ready when you are.</p>{ticks(["Pickups across Gloucester and nearby areas","Return journeys booked together","Card and contactless payment"])}<p><a class="btn p" href="/book-a-ride/?j=Local+taxi+journey">Book a local taxi</a></p></div><div class="note">{ic("pin")}<h3>Areas covered</h3><p>Gloucester city centre, Quedgeley, Longlevens, Hucclecote, Churchdown, Matson and more.</p><a class="more" href="/where-we-go/">See where we go</a></div></div>''',"alt")
+sec(f'''<div class="split c" id="long-distance"><div><h2>Long-distance travel</h2><p>Pre-booked journeys to destinations across the UK, quoted in advance. Tell us where you’re going and when, and we’ll confirm your price before you travel.</p>{ticks(["Quoted in advance","Vehicles for individuals, families and groups","Additional stops by arrangement"])}<p><a class="btn p" href="/book-a-ride/?j=Long-distance+journey">Request a long-distance quote</a></p></div><div class="note">{ic("route")}<h3>Anywhere in the UK</h3><p>Not on our area list? Other destinations are available by advance quotation.</p></div></div>''',"")
+sec(f'''<div class="split c" id="business"><div><h2>Business and corporate bookings</h2><p>Reliable transport for business journeys, client pickups and regular bookings. Contact us to discuss a business account.</p>{ticks(["Advance and regular bookings","Airport and station connections","Clear, quoted fares"])}<p><a class="btn p" href="/book-a-ride/?j=Business+or+corporate+booking">Book business travel</a></p></div><div class="note">{ic("case")}<h3>Business accounts</h3><p>Ask our team about a business account for your company.</p><a class="more" href="/contact/">Contact us</a></div></div>''',"alt")
+cta(),"bc")
P["/airport-transfers/"]=("Airport Transfers from Gloucester | Road Wise Taxi","Pre-booked airport taxis from Gloucester to Bristol, Birmingham, Heathrow, Gatwick, Luton, Stansted, Manchester and Cardiff. Get a quote.",
phead("Airport transfers from Gloucester","Pre-booked one-way and return transfers from Gloucester and nearby towns to major UK airports.","Airport transfers")
+sec(head2("Airports we travel to","Choose your airport when you book and we will quote your journey.")+f'<div class="split"><div>{chips(AIRPORTS)}<p class="mt">Need another airport? Ask us and we will quote it in advance.</p></div><div class="note">{ic("send")}<h3>Add your flight details</h3><p>Enter your airport, terminal and flight number when you book. This helps us plan your pickup around your flight.</p><a class="btn p sm" href="/book-a-ride/?j=Airport+transfer">Book an airport transfer</a></div></div>',"")
+sec(head2("What’s included in your airport booking")+'<div class="g3">'+"".join(card(i,t,d,h,l) for i,t,d,h,l in [("route","One-way or return","Book your outward and return transfers together, with your pickup planned in advance.","/book-a-ride/?j=Airport+transfer","Book now"),("bag","Vehicle and luggage","Tell us your passenger numbers and luggage, and choose a vehicle that fits everyone and everything.","/our-fleet/","View vehicles"),("card","Clear pricing","We confirm your quote before you travel. Airport parking, drop-off and toll charges are itemised or clearly explained.","/faqs/","Read the FAQs")])+'</div>',"alt")
+sec(head2("Airport transfer FAQs")+faqs([4,5,6,7,12]),"")+cta("Book your airport transfer","Add your flight details and request your quote online."),"bc")
P["/wedding-event-transport/"]=("Wedding & Event Transport in Gloucester | Road Wise Taxi","Pre-arranged wedding and event transport in Gloucester and Gloucestershire: guest pickups, return journeys and multi-vehicle coordination.",
phead("Wedding and event transport","Pre-arranged transport for wedding guests, family members and event attendees across Gloucestershire.","Wedding and events")
+sec(head2("Transport for your special day")+f'<div class="split"><div>{ticks(["Scheduled pickups for the wedding party","Return journeys at agreed times","Multiple vehicle coordination, subject to fleet availability","A written itinerary and quotation for larger bookings"])}</div><div class="note">{ic("ring")}<h3>Venue areas</h3><p>Gloucester, Cheltenham, the Cotswolds, Stroud Valley and the Forest of Dean.</p></div></div>',"")
+sec(head2("What to tell us when you enquire","The more detail you give, the more accurate your quotation.")+chips(["Event date","Venue","Number of guests","Pickup locations","Schedule","Return requirements"])+'<p class="mt"><a class="btn p" href="/book-a-ride/?j=Wedding+or+event+transport">Request a wedding or event quote</a></p>',"alt")+cta(),"bc")
P["/hotel-transfers/"]=("Hotel Transfers in Gloucester | Road Wise Taxi","Pre-booked hotel transfers in Gloucester: hotel to airport, station, venue and local journeys, with return bookings and early or late pickups.",
phead("Hotel transfers in Gloucester","Journeys between Gloucester hotels, homes, venues, airports and stations for guests and visitors.","Hotel transfers")
+sec(head2("Hotel journeys we arrange")+'<div class="g4">'+"".join(f'<div class="card sm4">{ic(i)}<h3>{t}</h3></div>' for i,t in [("hotel","Hotel to airport"),("train","Hotel to station"),("pin","Hotel to venue"),("car","Local journeys")])+'</div>'+f'<div class="split mt"><div>{ticks(["Advance bookings for guests and visitors","Early-morning and late-night transfers, where available","Return bookings"])}</div><div class="note">{ic("hotel")}<h3>Gloucester hotel areas</h3><p>Gloucester city centre, Gloucester Quays, Barnwood and nearby business and hospitality locations.</p></div></div><p class="mt"><a class="btn p" href="/book-a-ride/?j=Hotel+transfer">Book a hotel transfer</a></p>',"")+cta(),"bc")
P["/train-station-transfers/"]=("Train Station Taxis in Gloucester | Road Wise Taxi","Pre-booked taxi transfers to and from Gloucester Railway Station, Cheltenham Spa, Stroud, Stonehouse, Cam and Dursley. Return trips available.",
phead("Train station transfers","Pickups and drop-offs for Gloucester Railway Station and other agreed railway stations.","Train station transfers")
+sec(head2("Stations we serve")+f'<div class="split"><div><h3>Primary station</h3>{chips(["Gloucester Railway Station"])}<h3 class="mt">Other stations for pre-booked journeys</h3>{chips(["Cheltenham Spa","Stroud","Stonehouse","Cam and Dursley"])}</div><div class="note">{ic("train")}<h3>When you book</h3>{ticks(["Give us your train arrival time","Add a contact number","Book your return trip together"])}<a class="btn p sm" href="/book-a-ride/?j=Train+station+transfer">Book a station transfer</a></div></div>',"")+cta(),"bc")
P["/where-we-go/"]=("Where We Go | Taxi Areas Around Gloucester | Road Wise Taxi","See the Gloucester areas and nearby towns Road Wise Taxi covers, from Quedgeley to Cheltenham and the Forest of Dean. Ask about other locations.",
phead("Where we go","Gloucester, its surrounding areas and wider Gloucestershire journeys.","Where we go")
+sec(f'''<div class="cov"><form id="af" novalidate><h2>Check your area</h2><label for="q">Postcode or town</label><input id="q" name="q" placeholder="e.g. Hucclecote or GL3"><button class="btn p full" type="submit">Check coverage</button><p id="ar" role="status" class="fine"></p></form><div>{head2("Gloucester and surrounding areas")}{chips(AREAS_GL)}</div></div>''',"")
+sec(head2("Nearby towns and wider Gloucestershire")+chips(AREAS_NEAR+["Other destinations by advance quotation"])+'<p class="mt">Don’t see your location? <a href="/contact/">Contact us</a> for an advance quotation.</p>',"alt")
+sec(f'<div class="split"><div><h2>Airports and stations</h2><p>We also run transfers to UK airports and railway stations.</p><p><a class="more" href="/airport-transfers/">Airport transfers</a><br><a class="more" href="/train-station-transfers/">Train station transfers</a></p></div><div class="note">{ic("pin")}<h3>Not listed?</h3><p>Other destinations are available by advance quotation. Tell us your pickup and destination.</p><a class="btn p sm" href="/book-a-ride/">Get a quote</a></div></div>',"")+cta(),"bc")
P["/our-fleet/"]=("Our Fleet | Saloon, MPV & Large MPV | Road Wise Taxi","Choose a standard saloon, MPV or large MPV from Road Wise Taxi in Gloucester. Vehicle options for individuals, families and groups.",
phead("Our fleet","Vehicle options for individuals, families and groups.","Our fleet")
+sec(vehicles()+f'<div class="split mt"><div>{ticks(["Child seats on request, subject to availability","Tell us your luggage so we can match the right vehicle","Accessibility requests considered, where supported"])}</div><div class="note"><h3>Not sure which vehicle?</h3><p>Tell us how many people and bags you have, and we will recommend the right one.</p><a class="more" href="/contact/">Ask our team</a></div></div>',"")+cta(),"bc")
P["/about-us/"]=("About Road Wise Taxi | Gloucester Taxi Service","Road Wise Taxi is a Gloucester taxi service offering pre-booked local and long-distance journeys, airport transfers and event transport.",
phead("About Road Wise Taxi","A local Gloucester taxi service built around reliable, pre-booked journeys.","About us")
+sec(head2("Reliable journeys, wherever you’re going")+'<div class="split"><div><p>Road Wise Taxi is based in Gloucester, Gloucestershire. We provide pre-booked local and long-distance journeys from Gloucester and surrounding areas, including airport transfers, station connections, hotel transfers, weddings and business travel.</p><p>Our aim is simple: a clear quote, a confirmed booking and a driver who arrives when you need them.</p></div><div>'+ticks(["Pre-booked local and long-distance journeys","Airport transfers to major UK airports","Vehicles for individuals, families and groups","Card and contactless payment"])+'</div></div>',"")
+sec(head2("What we stand for")+'<div class="g3">'+"".join(card(i,t,d,h,l) for i,t,d,h,l in [("clock","Punctual","Advance pickup planning and clear timings.","/book-a-ride/","Book now"),("shield","Clear","Quotes confirmed before you travel, with extra charges explained.","/faqs/","Read the FAQs"),("pin","Local","Gloucester based, serving the city and wider Gloucestershire.","/where-we-go/","Where we go")])+'</div>',"alt")+cta(),"bc")
P["/faqs/"]=("FAQs | Gloucester Taxi & Airport Transfers | Road Wise Taxi","Answers about booking a Gloucester taxi: advance bookings, airport fares, child seats, card payments, delays, cancellations and business accounts.",
phead("Frequently asked questions","Quick answers about booking with Road Wise Taxi.","FAQs")+sec(faqs(),"")+cta("Still have a question?","Contact our team and we will be happy to help."),"faq")
P["/contact/"]=("Contact Road Wise Taxi | Gloucester Taxi Bookings","Contact Road Wise Taxi in Gloucester to book a journey, request a quote or ask about airport transfers, weddings and business accounts.",
phead("Contact Road Wise Taxi","Call, message or send an enquiry. We will confirm your quote and booking.","Contact")
+sec(f'''<div class="split"><div class="note"><h2>Road Wise Taxi</h2><p><b>Phone:</b> <span data-phone></span><br><b>Email:</b> <span data-email></span><br><b>Address:</b> <span data-address></span><br><b>Base:</b> Gloucester, Gloucestershire, UK</p><div data-wa></div><p><a class="btn p" href="/book-a-ride/">Request a quote online</a></p></div>
<form class="bk" id="cf" novalidate><h2>Send an enquiry</h2><label for="cn">Full name</label><input id="cn" name="n" required autocomplete="name"><div class="err"></div><label for="ce">Email</label><input id="ce" name="e" type="email" required autocomplete="email"><div class="err"></div><label for="cm">Message</label><textarea id="cm" name="m" rows="4" required></textarea><div class="err"></div><p class="fine">See our <a href="/privacy-policy/">privacy policy</a> to learn how we use your details.</p><button class="btn p" type="submit">Send enquiry</button><p id="cs" role="status" class="fine"></p></form></div>''',""),"bc")
DRAFT=''
P["/privacy-policy/"]=("Privacy Policy | Road Wise Taxi Gloucester","How Road Wise Taxi collects, uses and protects your personal data when you book a taxi, and how to exercise your data protection rights.",
phead("Privacy policy","How we collect, use and protect your personal data.","Privacy policy")
+sec(DRAFT+f'''<div class="legal"><h2>Who we are</h2><p>The data controller is Road Wise Taxi, Gloucester, Gloucestershire. You can contact us using the details on our <a href="/contact/">Contact page</a>.</p>
<h2>What we collect</h2><p>When you book or enquire we collect your name, contact details, pickup and destination addresses, journey details, flight or train information and any notes you give us.</p>
<h2>Why we use it, and our lawful basis</h2><p>We use your data to quote, confirm and carry out your journey (contract), to take payment and keep financial records (legal obligation), and to answer enquiries and improve our service (legitimate interests).</p>
<h2>Who receives your data</h2><p>Your data may be shared with our drivers and dispatch staff, booking platforms, payment providers and other service providers who help us run the service.</p>
<h2>How long we keep it</h2><p>We keep booking and financial records only for as long as needed for the purposes above and to meet our legal, tax and accounting obligations.</p>
<h2>Your rights</h2><p>You can ask to access, correct or delete your data, object to or restrict its use, or request a copy. Contact us to exercise your rights. You can also complain to the Information Commissioner’s Office (ICO) at ico.org.uk.</p>
<h2>Security and breaches</h2><p>We use appropriate measures to protect your data and will handle any breach as the law requires.</p></div>''',""),"bc")
P["/cookie-policy/"]=("Cookie Policy | Road Wise Taxi Gloucester","The cookies and tracking technologies used on the Road Wise Taxi website, and how to control them.",
phead("Cookie policy","The cookies and tracking technologies used on this website.","Cookie policy")
+sec(DRAFT+'''<div class="legal"><h2>Cookies on this website</h2><p>This website does not set advertising or analytics cookies. If that changes, we will update this page.</p>
<h2>Controlling cookies</h2><p>You can block or delete cookies in your browser settings.</p></div>''',""),"bc")
P["/terms-and-conditions/"]=("Terms and Conditions | Road Wise Taxi Gloucester","Road Wise Taxi terms: booking confirmation, payment, waiting time, cancellations, luggage, child seats, accessibility and complaints.",
phead("Terms and conditions","The terms that apply when you book with Road Wise Taxi.","Terms and conditions")
+sec(DRAFT+f'''<div class="legal"><h2>Booking confirmation and fares</h2><p>A booking is confirmed when we confirm it to you. The fare you accept in your confirmation applies to the journey described.</p>
<h2>Payment</h2><p>We accept card and contactless payment. Payment arrangements for your journey are confirmed with your quote.</p>
<h2>Waiting time, delays, parking, tolls and airport charges</h2><p>Charges for waiting time, delays, parking, tolls and airport fees are explained in your quote before you travel.</p>
<h2>Cancellations, no-shows and amendments</h2><p>Please tell us as soon as possible if you need to cancel or change a booking. Any cancellation or amendment charges are confirmed in your quote or booking confirmation.</p>
<h2>Passengers, luggage, child seats and accessibility</h2><p>Tell us your passenger numbers, luggage, child-seat and accessibility needs when you book so we can provide a suitable vehicle, subject to availability.</p>
<h2>Lost property, conduct and damage</h2><p>Please report lost property promptly. Passengers must behave reasonably and may be liable for damage to a vehicle.</p>
<h2>Complaints and applicable law</h2><p>Contact us with any complaint and we will respond. These terms are governed by the law of England and Wales.</p></div>''',""),"bc")
SMP={"/":"Home","/book-a-ride/":"Book a ride","/services/":"Services","/airport-transfers/":"Airport transfers","/wedding-event-transport/":"Wedding and event transport","/hotel-transfers/":"Hotel transfers","/train-station-transfers/":"Train station transfers","/where-we-go/":"Where we go","/our-fleet/":"Our fleet","/about-us/":"About us","/faqs/":"FAQs","/contact/":"Contact","/privacy-policy/":"Privacy policy","/cookie-policy/":"Cookie policy","/terms-and-conditions/":"Terms and conditions","/sitemap/":"Sitemap"}
P["/sitemap/"]=("Sitemap | Road Wise Taxi Gloucester","Every page on the Road Wise Taxi website in one place.",
phead("Sitemap","Every page on our website in one place.","Sitemap")+sec('<ul class="smp">'+"".join(f'<li><a href="{u}">{n}</a></li>' for u,n in SMP.items() if u!="/sitemap/")+'</ul>',""),"bc")
NAMES=SMP
BIZ={"@type":["TaxiService","LocalBusiness"],"@id":SITE+"/#business","name":NAME,"url":SITE+"/","logo":{"@type":"ImageObject","url":SITE+"/assets/logo.png"},"image":SITE+"/assets/og-image.jpg","slogan":"Your local Gloucester taxi service","description":"Pre-booked local and long-distance taxi journeys, airport transfers, wedding and event transport from Gloucester, Gloucestershire.","address":{"@type":"PostalAddress","addressLocality":"Gloucester","addressRegion":"Gloucestershire","addressCountry":"GB"},"areaServed":[{"@type":"City","name":n} for n in ["Gloucester","Cheltenham","Stroud","Tewkesbury","Cirencester"]]+[{"@type":"AdministrativeArea","name":"Gloucestershire"}],"paymentAccepted":"Credit card, contactless","knowsAbout":["Airport transfers","Local taxi","Long-distance taxi","Wedding transport","Hotel transfers","Train station transfers"],"hasOfferCatalog":{"@type":"OfferCatalog","name":"Taxi services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[1],"description":s[2]}} for s in SERV]}}
WS={"@type":"WebSite","@id":SITE+"/#website","url":SITE+"/","name":NAME,"inLanguage":"en-GB","publisher":{"@id":SITE+"/#business"}}
def doc(u,t,d,body,kind):
    url=SITE+u;g=[BIZ,WS]
    g.append({"@type":"WebPage","@id":url+"#webpage","url":url,"name":t,"description":d,"inLanguage":"en-GB","isPartOf":{"@id":SITE+"/#website"},"about":{"@id":SITE+"/#business"},"primaryImageOfPage":{"@type":"ImageObject","url":SITE+"/assets/og-image.jpg"}})
    if u!="/" and u in NAMES:g.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":NAMES[u],"item":url}]})
    if kind=="faq":g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]})
    if kind=="home":g.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":FAQ[i][0],"acceptedAnswer":{"@type":"Answer","text":FAQ[i][1]}} for i in HOME_FAQ]})
    if u in("/airport-transfers/","/wedding-event-transport/","/hotel-transfers/","/train-station-transfers/"):
        g.append({"@type":"Service","name":NAMES[u],"serviceType":NAMES[u],"provider":{"@id":SITE+"/#business"},"areaServed":{"@type":"AdministrativeArea","name":"Gloucestershire"},"url":url,"description":d})
    nav="".join(f'<a href="{h}"{" aria-current=\"page\"" if h==u else ""}>{n}</a>' for h,n in NAV)
    sl="".join(f'<a href="{s[3]}">{s[1]}</a>' for s in SERV)
    co=[("/about-us/","About us"),("/where-we-go/","Where we go"),("/our-fleet/","Our fleet"),("/faqs/","FAQs"),("/contact/","Contact")]
    cl="".join(f'<a href="{h}">{n}</a>' for h,n in co)
    jl=json.dumps({"@context":"https://schema.org","@graph":g},ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="en-GB"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title><meta name="description" content="{d}"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1"><link rel="canonical" href="{url}"><link rel="alternate" hreflang="en-GB" href="{url}"><link rel="alternate" hreflang="x-default" href="{url}">
<meta name="geo.region" content="GB-GLS"><meta name="geo.placename" content="Gloucester">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="en_GB"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/og-image.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Road Wise Taxi logo">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{t}"><meta name="twitter:description" content="{d}"><meta name="twitter:image" content="{SITE}/assets/og-image.jpg">
<meta name="author" content="{NAME}"><meta name="theme-color" content="#0B1F4D"><meta name="format-detection" content="telephone=no"><meta name="application-name" content="{NAME}"><meta name="apple-mobile-web-app-title" content="{NAME}">
<link rel="manifest" href="/site.webmanifest"><link rel="sitemap" type="application/xml" title="Sitemap" href="/sitemap.xml"><link rel="alternate" type="text/plain" title="LLMs" href="/llms.txt">
<link rel="icon" href="/favicon.ico?v=2" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/assets/icon-32.png?v=2"><link rel="icon" type="image/png" sizes="192x192" href="/assets/icon-192.png?v=2"><link rel="apple-touch-icon" sizes="180x180" href="/assets/apple-touch-icon.png?v=1">
<link rel="preload" as="image" href="/assets/video/logo-anim.webp"><link rel="stylesheet" href="/assets/style.css?v=16"><script type="application/ld+json">{jl}</script>
<meta name="google-site-verification" content="SFePCnhdSzjmJQSoylsfzyoGoAcUEY-gOMCkgneuBRs"><!-- Bing Webmaster: add msvalidate.01 meta tag here --><!-- Google Analytics 4: add gtag snippet here (then update the cookie policy and add consent) --></head><body>
<a class="sk" href="#main">Skip to content</a>
<div class="top"><div class="w"><span>Pre-booked taxis in Gloucester. Card and contactless accepted.</span><span><a data-tel href="/contact/">Call us</a> <i></i> <a href="/book-a-ride/">Book online</a></span></div></div>
<header id="hd"><div class="w nv"><a class="logo" href="/" aria-label="Road Wise Taxi home">{logo_t("lt")}</a><nav id="links" aria-label="Main">{nav}</nav><a class="tel" data-tel href="/contact/"></a><a class="btn p sm" href="/book-a-ride/">Book now</a><button class="burger" id="bg" aria-label="Menu" aria-expanded="false" aria-controls="links"><span></span><span></span><span></span></button></div></header>
<main id="main">{body}</main>
<footer class="ft"><div class="w">
<div class="fcols">
<div class="ft-brand"><a href="/" class="ft-logo" aria-label="Road Wise Taxi home">{logo_light()}</a><p>Pre-booked local, airport and long-distance taxis from Gloucester, Cheltenham, Stroud and Tewkesbury. Saloons and MPVs for individuals, families and groups.</p><div class="row"><a class="btn p sm" href="/book-a-ride/">Book now</a><a class="btn o sm" data-tel href="/contact/">Call us</a></div></div>
<nav aria-label="Services"><h3>Services</h3>{sl}</nav>
<nav aria-label="Company"><h3>Company</h3>{cl}</nav>
<div><h3>Areas we cover</h3><ul class="ft-areas"><li>Gloucester</li><li>Cheltenham</li><li>Stroud</li><li>Tewkesbury</li><li>Cirencester</li><li>Forest of Dean</li></ul><a class="ft-more" href="/where-we-go/">See every area</a></div>
<div><h3>Contact</h3><ul class="ft-ct">
<li><span class="ft-i" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/></svg></span><span><small>Phone</small><span data-phone></span></span></li>
<li data-ft-wa hidden><span class="ft-i wa-i" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M3 21l1.7-5A9 9 0 1 1 8 19.3z"/></svg></span><span><small>WhatsApp</small><a data-ft-wa-link href="/contact/">Message us</a></span></li>
<li><span class="ft-i" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg></span><span><small>Email</small><span data-email></span></span></li>
<li><span class="ft-i" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M12 21s-7-6-7-11a7 7 0 0 1 14 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg></span><span><small>Address</small><span data-address></span><span class="ft-city">Gloucester, Gloucestershire</span></span></li>
</ul></div>
</div>
<div class="fbot"><p class="fcopy">© <span data-year>2026</span> Road Wise Taxi. All rights reserved.</p><nav class="flegal" aria-label="Legal"><a href="/privacy-policy/">Privacy</a><a href="/cookie-policy/">Cookies</a><a href="/terms-and-conditions/">Terms</a><a href="/sitemap/">Sitemap</a></nav><button type="button" class="ft-up" aria-label="Back to top"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5M5 12l7-7 7 7"/></svg></button></div>
</div></footer>
<div class="fab"><a class="btn o" data-tel href="/contact/">Call</a><a class="btn p" href="/book-a-ride/">Book now</a></div>
<script src="/assets/config.js"></script><script src="/assets/main.js?v=14" defer></script></body></html>'''
def put(path,txt):
    d=os.path.dirname(path)
    if d:os.makedirs(d,exist_ok=True)
    open(path,"w",encoding="utf-8").write(txt)
for u,(t,d,b,k) in P.items():
    if len(t)>62 or len(d)>165:print("LENGTH WARN",u,len(t),len(d))
    put("index.html" if u=="/" else u.strip("/")+"/index.html",doc(u,t,d,b,k))
put("404.html",doc("/x/","Page not found | Road Wise Taxi","This page could not be found.",'<section class="sec"><div class="w" style="text-align:center;padding:60px 0"><h1>Page not found</h1><p>Sorry, we could not find that page.</p><p><a class="btn p" href="/">Back to home</a> <a class="btn o d" href="/contact/">Contact us</a></p></div></section>',"x").replace('<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">','<meta name="robots" content="noindex,follow">'))
IMP={"/":"1.0","/book-a-ride/":"0.9","/airport-transfers/":"0.9","/services/":"0.9","/where-we-go/":"0.8"}
put("sitemap.xml",'<?xml version="1.0" encoding="UTF-8"?><?xml-stylesheet type="text/xsl" href="/sitemap.xsl"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1" xmlns:xhtml="http://www.w3.org/1999/xhtml">'+"".join(f'<url><loc>{SITE+u}</loc><xhtml:link rel="alternate" hreflang="en-GB" href="{SITE+u}"/><lastmod>{TODAY}</lastmod><changefreq>{"weekly" if u=="/" else "monthly"}</changefreq><priority>{IMP.get(u,"0.6" if "policy" in u or "terms" in u or u=="/sitemap/" else "0.7")}</priority>'+(f'<image:image><image:loc>{SITE}/assets/logo.png</image:loc></image:image>' if u=="/" else "")+'</url>' for u in P)+'</urlset>')
put("sitemap.xsl",'<?xml version="1.0" encoding="UTF-8"?><xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" xmlns:s="http://www.sitemaps.org/schemas/sitemap/0.9"><xsl:output method="html" encoding="UTF-8"/><xsl:template match="/"><html lang="en-GB"><head><meta charset="utf-8"/><meta name="robots" content="noindex"/><title>XML Sitemap | Road Wise Taxi</title><style>body{font:16px/1.6 -apple-system,Segoe UI,Arial,sans-serif;background:#F5F7FB;color:#14213D;margin:0;padding:32px}main{max-width:860px;margin:auto;background:#fff;border-radius:12px;padding:28px}h1{color:#0A1F44;margin-top:0}a{color:#C8192B}li{padding:6px 0;border-bottom:1px solid #E1E6EF}small{color:#5B6781}</style></head><body><main><h1>Road Wise Taxi - XML Sitemap</h1><ul><xsl:for-each select="s:urlset/s:url"><li><a href="{s:loc}"><xsl:value-of select="s:loc"/></a> <small>updated <xsl:value-of select="s:lastmod"/></small></li></xsl:for-each></ul></main></body></html></xsl:template></xsl:stylesheet>')
put("robots.txt","# Road Wise Taxi\nUser-agent: *\nAllow: /\nDisallow: /404.html\n\n"+"".join(f"User-agent: {b}\nAllow: /\n" for b in ["GPTBot","OAI-SearchBot","ClaudeBot","PerplexityBot","Google-Extended"])+f"\nSitemap: {SITE}/sitemap.xml\n")
put("llms.txt",f"# Road Wise Taxi\n> Gloucester taxi service offering pre-booked local and long-distance journeys, airport transfers (Bristol, Birmingham, Heathrow, Gatwick, Luton, Stansted, Manchester, Cardiff), wedding and event transport, hotel and train station transfers. Card and contactless payment. Child seats on request, subject to availability.\n\nBase: Gloucester, Gloucestershire, UK. Contact details: see {SITE}/contact/\n\n## Pages\n"+"".join(f"- [{NAMES[u]}]({SITE+u}): {P[u][1]}\n" for u in P))
put("humans.txt","/* SITE */\nCompany: Road Wise Taxi, Gloucester\nLanguage: English (UK)\n")
put(".well-known/security.txt","Contact: "+SITE+"/contact/\nExpires: 2027-11-30T00:00:00.000Z\nPreferred-Languages: en\nCanonical: "+SITE+"/.well-known/security.txt\n")
KEY=hashlib.md5(b"road-wise-indexnow").hexdigest();put(KEY+".txt",KEY)
put("site.webmanifest",json.dumps({"name":NAME,"short_name":"Road Wise","description":"Pre-booked taxis, airport transfers and long-distance journeys from Gloucester.","start_url":"/","scope":"/","display":"browser","lang":"en-GB","background_color":"#F5F7FB","theme_color":"#0A1F44","icons":[{"src":"/assets/icon-192.png","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"/assets/icon-512.png","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"/assets/icon-maskable-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},indent=1))
OLD={"/book.html":"/book-a-ride/","/services.html":"/services/","/fleet.html":"/our-fleet/","/areas.html":"/where-we-go/","/areas-we-cover/":"/where-we-go/","/reviews.html":"/","/reviews/":"/","/about.html":"/about-us/","/faqs.html":"/faqs/","/contact.html":"/contact/","/sitemap.html":"/sitemap/","/index.html":"/","/home":"/","/home/":"/"}
red=[{"source":s,"destination":d,"permanent":True} for s,d in OLD.items()]
sec_=[("X-Content-Type-Options","nosniff"),("Referrer-Policy","strict-origin-when-cross-origin"),("X-Frame-Options","SAMEORIGIN"),("Permissions-Policy","camera=(), microphone=(), geolocation=(), interest-cohort=()"),("Strict-Transport-Security","max-age=31536000; includeSubDomains; preload"),("Cross-Origin-Opener-Policy","same-origin-allow-popups")]
H=lambda s,*kv:{"source":s,"headers":[{"key":k,"value":v} for k,v in kv]}
put("vercel.json",json.dumps({"$schema":"https://openapi.vercel.sh/vercel.json","cleanUrls":True,"trailingSlash":True,"redirects":red,"headers":[H("/(.*)",*sec_),H("/assets/(.*)",("Cache-Control","public, max-age=31536000, immutable")),H("/sitemap.xml",("Content-Type","application/xml; charset=utf-8"),("Cache-Control","public, max-age=3600")),H("/sitemap.xsl",("Content-Type","application/xslt+xml; charset=utf-8")),H("/robots.txt",("Cache-Control","public, max-age=3600")),H("/llms.txt",("Content-Type","text/plain; charset=utf-8")),H("/site.webmanifest",("Content-Type","application/manifest+json; charset=utf-8"))]},indent=1))
put("_headers","/*\n"+"".join(f"  {k}: {v}\n" for k,v in sec_)+"/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n")
put("_redirects","".join(f"{s} {d} 301\n" for s,d in OLD.items()))
put(".vercelignore","build.py\nREADME.txt\n_headers\n_redirects\n__pycache__\n*.zip\n.DS_Store\n")
put(".gitignore","__pycache__\n.DS_Store\n")
print(len(P),"pages built")
