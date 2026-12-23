#!/usr/bin/env python3
"""Generates every page of the site from the content in this file.

Run:  python3 build.py
Edit content here, never in the generated .html files.
"""
import datetime
import hashlib
import html
import json
import pathlib
import re

from guides import CATEGORIES, GUIDES, PUBLISHED

ROOT = pathlib.Path(__file__).parent
SITE = "https://packwithgati.com"
NAME = "Gati Express Packers and Movers"
PHONE = "+918199073923"
PHONE_SHOW = "+91 81990 73923"
EMAIL = "helpdeskgatiexpress@gmail.com"
GST = "27BSJPG0203P2ZP"
STREET = "Room No. 301, Tanmay Villa, Sector 9, Airoli"
CITY, REGION, PIN = "Navi Mumbai", "Maharashtra", "400708"
ADDRESS = f"{STREET}, {CITY}, {REGION} {PIN}"
HOURS = "8 am to 8 pm, all 7 days"
INSTAGRAM = "https://www.instagram.com/packwithgati"
GFORM = "https://docs.google.com/forms/d/1yXUfsXzJNEVylCqPXNMaKEzomSIMyCASyWPRtv73prk/formResponse"
BIZ_ID = SITE + "/#business"
TODAY = datetime.date.today()

COST_FAQ = (
    "How is the moving cost calculated?",
    "Pricing depends on the volume of goods, distance, crew size, floor and lift access, and any items "
    "that need special handling. We share a written estimate after a pre-move survey.",
)

# ---------------------------------------------------------------- services

SERVICES = [
    dict(
        slug="home-shifting-services",
        name="Home Shifting",
        blurb="Room-by-room packing, loading, transport and placement for local and long-distance household moves.",
        title="Home Shifting Services in Pune & Mumbai | Gati Express",
        desc="House shifting in Pune, Mumbai and Navi Mumbai: pre-move survey, room-wise packing, careful loading and placement at your new home. Get a free quote.",
        h1="Home Shifting Services in Pune, Mumbai and Navi Mumbai",
        lead="Room-by-room packing, careful loading and on-time delivery for anything from a single room to a full bungalow.",
        paras=[
            "A house move usually goes wrong in the small things: a mirror wrapped in one layer instead of three, a fridge loaded before it was defrosted, a carton nobody labelled. Our home shifting service starts with a written item list made during the pre-move survey, so the crew arrives knowing what has to be packed, how, and in which order.",
            "We handle local shifting within the same city and long-distance household moves to other states. Each room is packed separately, cartons are labelled by room, and at the new address we place furniture and cartons where you want them.",
        ],
        inc_h="What home shifting includes",
        includes=[
            "Pre-move survey by visit or video call, with item and volume confirmation",
            "Cartons, bubble wrap, foam sheets, tape and labels",
            "Room-wise packing and carton labelling",
            "Dismantling and re-assembly of beds, wardrobes and tables",
            "Loading, transport and unloading by a trained crew",
            "Placement of furniture and cartons in the right rooms",
            "Transit insurance on request",
        ],
        tips_h="Before the packing team arrives",
        tips=[
            "Defrost and dry the fridge a day earlier, and drain the washing machine.",
            "Keep documents, jewellery, cash and medicines with you, not in the truck.",
            "Tell us the lift timings, parking situation and any society move-in or move-out form.",
            "Point out fragile or high-value items so they are packed and listed separately.",
        ],
        faqs=[
            ("How early should I book a home move?", "A week ahead is comfortable for most local moves. Weekend and month-end slots fill first, so book those earlier."),
            ("Do I need to pack anything myself?", "No. Our crew brings the material and packs everything on the item list. You only need to keep valuables and documents with you."),
            COST_FAQ,
        ],
    ),
    dict(
        slug="office-relocation-services",
        name="Office Relocation",
        blurb="Weekend and off-peak office moves with asset labelling, workstation dismantling and set-up at the new site.",
        title="Office Relocation Services in Pune & Mumbai | Gati Express",
        desc="Office shifting in Pune, Mumbai and Navi Mumbai with weekend move windows, asset labelling, workstation dismantling and set-up at the new site.",
        h1="Office Relocation Services in Pune, Mumbai and Navi Mumbai",
        lead="Move your office over a weekend or after hours, with every workstation, file and device labelled and placed where it belongs.",
        paras=[
            "The real cost of an office move is downtime. We plan the move around your working hours: packing after the last shift, transport overnight or over the weekend, and set-up at the new site before your team walks in.",
            "Every workstation, cabinet and IT asset is labelled against a seating plan, so nothing has to be searched for on Monday morning. Loading is supervised and items are checked off at both ends.",
        ],
        inc_h="What office relocation includes",
        includes=[
            "Site visit at both addresses and a move plan with timings",
            "Asset labelling by department, cabin or seat number",
            "Dismantling and re-assembly of workstations and storage",
            "Packing for monitors, CPUs, printers and other IT equipment",
            "Supervised loading and placement as per your seating plan",
            "Weekend, night and non-peak move windows",
        ],
        tips_h="How to prepare your team",
        tips=[
            "Share the new floor plan with seat numbers before packing day.",
            "Ask your IT team to back up data and disconnect servers and network gear.",
            "Have each employee clear personal items and lock or empty drawers.",
            "Confirm building rules for goods lifts and loading bays at both sites.",
        ],
        faqs=[
            ("Can you move our office over a weekend?", "Yes. Weekend and non-peak windows are the usual choice for offices. Slots are subject to availability, so book in advance."),
            ("Do you handle IT assets?", "Yes. We pack and move monitors, CPUs, printers and similar equipment with monitored loading. Your IT team should handle data back-up and server shutdown."),
            COST_FAQ,
        ],
    ),
    dict(
        slug="car-bike-transport",
        name="Car and Bike Transport",
        blurb="Vehicle transport with secured loading, updates on the way and delivery confirmation at destination.",
        title="Car and Bike Transport from Pune & Mumbai | Gati Express",
        desc="Car and bike transport from Pune, Mumbai and Navi Mumbai to other cities, with secured loading, status updates and delivery confirmation.",
        h1="Car and Bike Transport from Pune, Mumbai and Navi Mumbai",
        lead="Send your car or two-wheeler to another city on its own, or along with your household goods.",
        paras=[
            "Driving a car or riding a bike across states at the end of a relocation is tiring and adds wear you do not need. We move vehicles with secured loading and share updates on the way, then confirm delivery with you at the destination.",
            "The condition of the vehicle is noted with you at pick-up and checked again at delivery, so there is a clear record on both sides.",
        ],
        inc_h="What vehicle transport includes",
        includes=[
            "Pick-up from your address and delivery to the destination address",
            "Condition check at pick-up and at delivery",
            "Secured loading for cars and protective packing for bikes",
            "Status updates during transit",
            "Transit insurance on request",
        ],
        tips_h="Getting your vehicle ready",
        tips=[
            "Keep the fuel tank around a quarter full.",
            "Remove loose items, toll tags you still need, and detachable accessories.",
            "Keep copies of the RC, insurance and your ID ready for the paperwork.",
            "Note existing scratches or dents with our team at pick-up.",
        ],
        faqs=[
            ("Can you move my car along with my household goods?", "Yes. Tell us at the survey stage and we plan both together, with one point of contact for the whole move."),
            ("Which documents are needed for vehicle transport?", "Usually a copy of the registration certificate, valid insurance and your ID proof. We confirm the exact list when you book."),
            ("How is the vehicle transport cost decided?", "It depends on the vehicle type, the distance and the route. Share the pick-up and delivery cities for a written quote."),
        ],
    ),
    dict(
        slug="packing-and-unpacking-services",
        name="Packing and Unpacking",
        blurb="Quality cartons, bubble wrap and foam protection, plus unpacking help so you settle in faster.",
        title="Packing and Unpacking Services in Pune | Gati Express",
        desc="Professional packing and unpacking in Pune, Mumbai and Navi Mumbai. Cartons, bubble wrap, foam edge protection and labelled, room-wise packing.",
        h1="Packing and Unpacking Services",
        lead="Good packing is what actually protects your goods. We bring the material and pack each item for what it is.",
        paras=[
            "Most damage in a move is decided before the truck starts: by how a television was cushioned, whether glass was packed flat or on edge, and how much empty space was left in a carton. We pack by item type, with extra layers for anything fragile.",
            "Cartons are labelled by room and contents. At the new address we can unpack, remove the used material and help you get the main rooms usable on day one.",
        ],
        inc_h="Packing material we use",
        includes=[
            "Strong cartons in sizes suited to books, kitchenware and clothes",
            "Bubble wrap and foam sheets for glass, crockery and electronics",
            "Foam edge protection for furniture corners and table tops",
            "Covers and wrapping for mattresses and sofas",
            "Tape and room-wise labels on every carton",
        ],
        tips_h="Items that need special packing",
        tips=[
            "Televisions, monitors and glass table tops.",
            "Crockery, glassware and showpieces.",
            "Fridges, washing machines and microwave ovens.",
            "Paintings, mirrors and framed photographs.",
        ],
        faqs=[
            ("Do you provide the packing material?", "Yes. We bring cartons, bubble wrap, foam sheets, tape and labels, chosen for the type and fragility of each item."),
            ("Can I book only packing, without transport?", "Tell us what you need. Packing is usually booked with the move, and we will let you know if a packing-only slot is possible on your date."),
            ("Will you unpack at the new home?", "Yes, on request. We unpack, place items and take the used packing material away."),
        ],
    ),
    dict(
        slug="loading-and-unloading-services",
        name="Loading and Unloading",
        blurb="Trained crew for safe handling of heavy, fragile and high-value household and commercial goods.",
        title="Loading and Unloading Services in Pune | Gati Express",
        desc="Trained loading and unloading crew in Pune, Mumbai and Navi Mumbai for heavy, fragile and high-value household and commercial goods.",
        h1="Loading and Unloading Services",
        lead="A trained crew for the heaviest part of any move: getting goods out of one building and safely into another.",
        paras=[
            "Loading is a skill. Heavy items go in first and low, fragile cartons go on top, and everything is tied so the load cannot shift on the road. Done badly, even well-packed goods arrive damaged.",
            "Our crew handles staircases, tight corners and long carries, and we size the team to your building: more hands where there is no lift or the truck has to park at a distance.",
        ],
        inc_h="What the crew handles",
        includes=[
            "Wardrobes, beds, sofas and dining tables",
            "Fridges, washing machines and other heavy appliances",
            "Office furniture, storage units and equipment",
            "Stair carries where there is no goods lift",
            "Stacking and securing the load inside the vehicle",
        ],
        tips_h="Tell us in advance",
        tips=[
            "The floor number at both addresses and whether a lift can be used for goods.",
            "How close a truck can park to the building entrance.",
            "Any single item that is unusually heavy or large.",
            "Society or building timings for goods movement.",
        ],
        faqs=[
            ("My building has no lift. Can you still load?", "Yes. Tell us the floor number so we can send enough crew. Floor access is one of the things that affects the cost."),
            ("Can I hire only a loading and unloading crew?", "Yes, if you have arranged your own vehicle. Share the item list and both addresses for a quote."),
            COST_FAQ,
        ],
    ),
    dict(
        slug="intercity-packers-and-movers",
        name="Intercity Relocation",
        blurb="Planned long-distance moves with expected transit timelines and coordinated delivery at destination.",
        title="Intercity Packers and Movers, Pune & Mumbai | Gati Express",
        desc="Intercity packers and movers from Pune, Mumbai and Navi Mumbai to cities across India, with planned transit timelines and coordinated delivery.",
        h1="Intercity Packers and Movers from Pune, Mumbai and Navi Mumbai",
        lead="Long-distance household and office moves across India, with a clear timeline before your goods leave.",
        paras=[
            "An intercity move adds distance, loading time on the highway and often a gap between the day you hand over your home and the day you reach the new one. We plan the trip before pick-up and tell you the expected transit window, so you can plan your own travel around it.",
            "Goods are packed for the longer journey, with more cushioning than a local move needs. Intercity moves are coordinated through planned routes and verified partners, and the handover at destination is checked against the same item list made at pick-up.",
        ],
        inc_h="What intercity relocation includes",
        includes=[
            "Pre-move survey and written quote",
            "Long-distance grade packing",
            "Trip planning with an expected transit timeline",
            "Item list at pick-up and checked handover at delivery",
            "Car and bike transport with the same move, if needed",
            "Transit insurance on request",
        ],
        tips_h="Good to know",
        tips=[
            "Book earlier than you would for a local move, especially at month-end.",
            "Keep a copy of the item list and the quote with you while travelling.",
            "Carry essentials for the transit days: clothes, chargers, documents and medicines.",
            "Share the delivery address and a local contact number as soon as you have them.",
        ],
        faqs=[
            ("How long does an intercity move take?", "It depends on the distance and route. We give an expected transit window with the quote, before you confirm the booking."),
            ("Do you move between Pune and Mumbai?", 'Yes, in both directions. See <a href="/packers-and-movers-pune-to-mumbai.html">Pune to Mumbai packers and movers</a>.'),
            ("Is transit insurance available?", "Yes, on request. Ask for the cover and the premium to be written into your quote."),
        ],
    ),
]

# ---------------------------------------------------------------- locations

LOCATIONS = [
    dict(
        slug="packers-and-movers-pune",
        name="Pune",
        where="Pune",
        desc="Packers and movers in Pune for home shifting, office relocation and vehicle transport. Free survey, written quote, trained packing crew. Call now.",
        lead="Local and intercity shifting across Pune, from a single room to a full bungalow or office floor.",
        paras=[
            "Pune moves have their own rhythm. The IT corridors jam during office hours, older areas such as Kothrud have lanes a large truck cannot enter, and most gated societies allow goods movement only in fixed time windows. We plan the vehicle size, crew and loading time around those details before moving day, not on it.",
            "From June to September we add plastic wrapping and waterproof covers for mattresses, sofas and electronics, because a Pune monsoon shower during loading is a matter of when, not if.",
        ],
        plan=[
            "Society move-in or move-out form and service-lift timings",
            "Truck access and parking at both addresses",
            "Furniture that needs dismantling or special packing",
            "A loading time that avoids peak-hour traffic",
        ],
        nearby="We also cover Marunji, Punawale, Bavdhan, Lavale and Koregaon Park.",
        links=["packers-and-movers-hinjewadi", "packers-and-movers-wakad", "packers-and-movers-baner", "packers-and-movers-kothrud", "packers-and-movers-viman-nagar", "packers-and-movers-hadapsar"],
        faqs=[
            ("Which areas of Pune do you cover?", "Hinjewadi, Wakad, Baner, Kothrud, Viman Nagar, Hadapsar, Bavdhan, Koregaon Park, Marunji, Punawale and Lavale, along with moves from Pune to other cities."),
            ("Do you work on weekends and at month-end?", "Yes, subject to slot availability. These are the busiest days, so book in advance."),
        ],
    ),
    dict(
        slug="packers-and-movers-hinjewadi",
        name="Hinjewadi",
        where="Hinjewadi, Pune",
        desc="Packers and movers in Hinjewadi, Pune, covering Phase 1, 2, 3 and Marunji. Society-friendly timings, careful packing and a free written quote.",
        lead="Shifting in and around Rajiv Gandhi Infotech Park: Phase 1, Phase 2, Phase 3 and Marunji.",
        paras=[
            "Most moves in Hinjewadi are flats in gated societies and rented apartments near the IT park, often on a tight notice period. Two things decide how smoothly the day goes: society rules and traffic. Many societies ask for a move-in or move-out form in advance and limit service-lift use to certain hours, and the roads around the IT park slow to a crawl when offices open and close.",
            "We schedule loading outside those peak hours wherever the society allows, and confirm lift booking and gate-pass needs with you during the survey, so the truck is not left waiting at the gate.",
        ],
        plan=[
            "Your society's move timings and lift booking",
            "Gate pass or prior intimation for the goods vehicle",
            "An early-morning or weekend slot to stay clear of office traffic",
            "Your notice-period date, so we can suggest the nearest free slot",
        ],
        nearby="Nearby areas we cover include Marunji, Punawale, Lavale and Bavdhan.",
        links=["packers-and-movers-wakad", "packers-and-movers-baner", "packers-and-movers-pune"],
        faqs=[
            ("Do you cover all three phases of Hinjewadi?", "Yes. We cover Phase 1, Phase 2 and Phase 3, as well as Marunji."),
            ("My society needs a move-out NOC. Who arranges it?", "The resident applies to the society office. Tell us the permitted days and timings and we plan the move around them."),
        ],
    ),
    dict(
        slug="packers-and-movers-wakad",
        name="Wakad",
        where="Wakad, Pune",
        desc="Packers and movers in Wakad, Pune for flat shifting, office moves and Wakad to Mumbai relocation. Free survey and written quote from Gati Express.",
        lead="Flat shifting within Wakad, and a quick start for moves to Mumbai and beyond.",
        paras=[
            "Wakad sits between Hinjewadi and the Mumbai\u2013Bengaluru highway, which makes it one of Pune's busiest rental areas and a common starting point for moves towards Mumbai. Most homes here are apartments in mid-rise and high-rise societies, where the service lift and the parking bay have to be booked before the truck arrives.",
            "Internal roads get crowded in the evening, so we prefer morning loading. For intercity moves the highway is minutes away, which keeps the first leg of the journey short.",
        ],
        plan=[
            "Service-lift booking and parking for the truck",
            "Morning loading to avoid evening congestion",
            "Packing a day ahead for larger homes",
            "Highway departure timing for moves to other cities",
        ],
        nearby="We also cover nearby Punawale and Marunji.",
        links=["packers-and-movers-hinjewadi", "packers-and-movers-baner", "packers-and-movers-pune-to-mumbai"],
        faqs=[
            ("Can you shift from Wakad to Mumbai or Navi Mumbai?", 'Yes. It is one of our regular routes. See <a href="/packers-and-movers-pune-to-mumbai.html">Pune to Mumbai packers and movers</a>.'),
            ("How long does a flat move within Wakad take?", "Most local flat moves are packed, moved and unloaded on the same day. Larger homes may be packed a day earlier. We confirm the schedule after the survey."),
        ],
    ),
    dict(
        slug="packers-and-movers-baner",
        name="Baner",
        where="Baner, Pune",
        desc="Packers and movers in Baner, Pune for apartments, row houses, bungalows and offices. Careful packing, trained crew and a free written quote.",
        lead="Apartment, bungalow and office moves along Baner Road and the Baner\u2013Pashan Link Road.",
        paras=[
            "Baner mixes newer high-rise towers with row houses and bungalows, and has a growing number of offices and co-working spaces towards Balewadi. That means two quite different kinds of move. Towers need lift booking and a tight loading schedule. Bungalows and row houses usually have more furniture, more dismantling and a larger volume than the owner expects.",
            "We size the vehicle and crew after seeing the home, by visit or video call, and prefer morning loading because Baner Road is slow in the evening.",
        ],
        plan=[
            "Volume check for larger homes, so one vehicle is enough",
            "Dismantling of beds, wardrobes and dining sets",
            "Lift booking and loading-bay access in towers",
            "Weekend windows for office moves",
        ],
        nearby="We also cover Baner Gaon, Bavdhan and Lavale.",
        links=["packers-and-movers-hinjewadi", "packers-and-movers-wakad", "packers-and-movers-kothrud"],
        faqs=[
            ("Do you handle bungalow and row-house moves in Baner?", "Yes. We survey the home first, because larger homes need more packing time, more dismantling and the right vehicle size."),
            ("Can you relocate a small office in Baner over a weekend?", 'Yes, subject to slot availability. See our <a href="/office-relocation-services.html">office relocation service</a>.'),
        ],
    ),
    dict(
        slug="packers-and-movers-kothrud",
        name="Kothrud",
        where="Kothrud, Pune",
        desc="Packers and movers in Kothrud, Pune. Experienced with narrow lanes, buildings without lifts and heavy wooden furniture. Free survey and quote.",
        lead="Moves planned for Kothrud's narrow lanes, low-rise buildings and solid old furniture.",
        paras=[
            "Kothrud is one of Pune's older, densely built residential areas. Around Karve Road and Paud Road many buildings are low-rise without a goods lift, and the internal lanes are often too narrow for a large truck. A move here is less about distance and more about access.",
            "During the survey we check how close a vehicle can get to your gate. Where a big truck cannot enter, we use a smaller vehicle or carry from the nearest parking point, and we send extra crew for stair carries. Older homes also tend to have heavy wooden wardrobes and beds that need careful dismantling.",
        ],
        plan=[
            "Lane width and the nearest point a truck can park",
            "Floor number and stair carries where there is no lift",
            "Dismantling of heavy wooden furniture",
            "Extra crew for long carries",
        ],
        nearby="We also cover Bavdhan and nearby parts of west Pune.",
        links=["packers-and-movers-baner", "packers-and-movers-pune", "packers-and-movers-hadapsar"],
        faqs=[
            ("My building has no lift. Is that a problem?", "No. Tell us the floor number and we send enough crew for a stair carry. Floor access is one of the factors in the cost."),
            ("What if a truck cannot reach my lane?", "We check access during the survey. If a large truck cannot enter, we use a smaller vehicle or carry from the nearest parking point."),
        ],
    ),
    dict(
        slug="packers-and-movers-viman-nagar",
        name="Viman Nagar",
        where="Viman Nagar, Pune",
        desc="Packers and movers in Viman Nagar, Pune for local shifting and corporate transfers to other cities. GST invoice provided. Free written quote.",
        lead="Local shifting and job-transfer moves from Viman Nagar, close to Pune Airport and Nagar Road.",
        paras=[
            "Close to the airport and the Nagar Road business belt, Viman Nagar sees a steady flow of corporate transfers, with people moving in from other cities and out again a few years later. Many of our moves here are intercity, and many are paid for by an employer.",
            "As a GST-registered business we provide a GST invoice, which most employers ask for when reimbursing relocation costs. If your car or bike has to travel too, we plan it with the household goods so everything is handled under one booking.",
        ],
        plan=[
            "A written quote you can submit for employer approval",
            "GST invoice for reimbursement",
            "Car or bike transport with the same move",
            "An expected transit window for moves to other cities",
        ],
        nearby="We also cover Koregaon Park and nearby parts of east Pune.",
        links=["packers-and-movers-hadapsar", "packers-and-movers-pune", "intercity-packers-and-movers"],
        faqs=[
            ("Do you provide a GST bill for company reimbursement?", f"Yes. We are GST registered (GSTIN {GST}) and provide a GST invoice for your move."),
            ("Can you move my car along with household goods?", 'Yes. See our <a href="/car-bike-transport.html">car and bike transport service</a>.'),
        ],
    ),
    dict(
        slug="packers-and-movers-hadapsar",
        name="Hadapsar",
        where="Hadapsar, Pune",
        desc="Packers and movers in Hadapsar, Pune, including Magarpatta City and Amanora Park Town. Township rules handled, careful packing, free quote.",
        lead="Shifting in Hadapsar and its gated townships, including Magarpatta City and Amanora Park Town.",
        paras=[
            "Hadapsar's large gated townships run on clear rules: prior intimation or a gate pass for goods vehicles, fixed timings for shifting and designated service lifts. They are easy places to move in once the paperwork is done, and frustrating if the truck turns up without it.",
            "We ask about township rules during the survey and plan the loading slot to match. Hadapsar also has IT parks and offices along Solapur Road, and we handle office moves here in weekend and off-peak windows.",
        ],
        plan=[
            "Gate pass or intimation required by your township",
            "Permitted shifting hours and the service lift to use",
            "Parking position for the truck near your tower",
            "Weekend windows for office moves",
        ],
        nearby="We also cover nearby parts of east Pune, including Koregaon Park.",
        links=["packers-and-movers-viman-nagar", "packers-and-movers-pune", "packers-and-movers-kothrud"],
        faqs=[
            ("Do you shift within Magarpatta City and Amanora Park Town?", "Yes. We handle moves within, into and out of both townships."),
            ("What do townships usually ask for before a move?", "Typically prior intimation to the facility office, a gate pass for the vehicle and shifting within set hours. Please check with your facility office and share the details with us."),
        ],
    ),
    dict(
        slug="packers-and-movers-mumbai",
        name="Mumbai",
        where="Mumbai",
        desc="Packers and movers in Mumbai for home, office and vehicle shifting. Moves planned around society rules, parking and goods-vehicle timings.",
        lead="Home, office and vehicle shifting in Mumbai, planned around high-rise rules, tight parking and goods-vehicle timings.",
        paras=[
            "Moving in Mumbai is mostly a logistics puzzle. Heavy goods vehicles are restricted on many city roads during peak hours, parking outside a building is rarely guaranteed, and housing societies commonly fix the days and hours when shifting is allowed. A move that ignores these ends with a truck parked two lanes away and a crew carrying a sofa down the road.",
            "We plan the vehicle size and loading window for your specific building, and use our base in Airoli, Navi Mumbai, to position crew and material for moves across the city and suburbs. In the monsoon we add waterproof wrapping for mattresses, sofas and electronics.",
        ],
        plan=[
            "Society shifting days, hours and lift rules",
            "Where the vehicle can legally stop and for how long",
            "Vehicle size that suits your lane and building",
            "Permitted hours for goods vehicles on the route",
        ],
        nearby="Our office is across the creek in Airoli, Navi Mumbai.",
        links=["packers-and-movers-navi-mumbai", "packers-and-movers-airoli", "packers-and-movers-pune-to-mumbai"],
        faqs=[
            ("Do you shift between Mumbai and Pune?", 'Yes, in both directions. See <a href="/packers-and-movers-pune-to-mumbai.html">Pune to Mumbai packers and movers</a>.'),
            ("Can you move during the monsoon?", "Yes. We use plastic wrapping and waterproof covers and plan loading to keep goods under cover as far as possible."),
        ],
    ),
    dict(
        slug="packers-and-movers-navi-mumbai",
        name="Navi Mumbai",
        where="Navi Mumbai",
        desc="Packers and movers in Navi Mumbai, based in Airoli. Home shifting, office relocation and vehicle transport across the city's nodes. Free quote.",
        lead="Based in Airoli, covering Navi Mumbai's nodes from Airoli and Ghansoli to Vashi, Nerul, Belapur and Kharghar.",
        paras=[
            "Our office is in Sector 9, Airoli, so Navi Mumbai is home ground. The city's planned, sector-wise layout makes shifting simpler than in Mumbai proper: wider roads, proper society compounds and quick access to the Thane\u2013Belapur Road and the Sion\u2013Panvel Highway.",
            "Most moves here are apartments in housing societies, where we work to the society's shifting hours and lift rules. We also handle office moves in the business districts and regular trips between Navi Mumbai and Pune.",
        ],
        plan=[
            "Society shifting hours and service-lift booking",
            "Sector and building access for the vehicle",
            "Same-day local moves where volume allows",
            "Onward transport to Pune or other cities",
        ],
        nearby="Areas include Airoli, Ghansoli, Kopar Khairane, Vashi, Nerul, Belapur and Kharghar.",
        links=["packers-and-movers-airoli", "packers-and-movers-mumbai", "packers-and-movers-pune-to-mumbai"],
        faqs=[
            ("Where is your office?", f"{ADDRESS}. Please call before visiting so the right person is available."),
            ("Do you shift from Navi Mumbai to Pune?", 'Yes, regularly. See <a href="/packers-and-movers-pune-to-mumbai.html">our Pune and Mumbai route page</a>.'),
        ],
    ),
    dict(
        slug="packers-and-movers-airoli",
        name="Airoli",
        where="Airoli, Navi Mumbai",
        desc="Packers and movers in Airoli, Navi Mumbai. Our office is in Sector 9. Local shifting, office moves and transport to Mumbai, Pune and beyond.",
        lead="Our own neighbourhood: the office is in Sector 9, Airoli.",
        paras=[
            "We are based in Airoli, so local moves here start minutes from our door. The node is laid out sector by sector, with housing societies on one side and the IT and business parks along the Thane\u2013Belapur Road on the other, and the Airoli Bridge gives a direct road to Mulund and the rest of Mumbai.",
            "Being local means a survey visit is easy to arrange, material reaches you quickly, and short-distance moves within Airoli can often be packed and finished in a day.",
        ],
        plan=[
            "A survey visit at a time that suits you",
            "Society shifting hours and lift use",
            "Same-day completion for local moves where volume allows",
            "Onward moves to Mumbai, Pune or other cities",
        ],
        nearby="We also cover the rest of Navi Mumbai and moves across the bridge into Mumbai.",
        links=["packers-and-movers-navi-mumbai", "packers-and-movers-mumbai", "packers-and-movers-pune-to-mumbai"],
        faqs=[
            ("Can I visit your office in Airoli?", f"Yes. The address is {ADDRESS}. Please call first so the right person is there to meet you."),
            ("Do you move from Airoli to Mumbai?", 'Yes. See <a href="/packers-and-movers-mumbai.html">packers and movers in Mumbai</a>.'),
        ],
    ),
]
for loc in LOCATIONS:
    loc["h1"] = f"Packers and Movers in {loc['where']}"
    loc["title"] = f"{loc['h1']} | Gati Express"

ROUTE = dict(
    slug="packers-and-movers-pune-to-mumbai",
    name="Pune to Mumbai",
    where="Pune to Mumbai",
    h1="Pune to Mumbai Packers and Movers",
    title="Pune to Mumbai Packers and Movers | Gati Express",
    desc="Pune to Mumbai and Mumbai to Pune packers and movers. Door-to-door household, office and vehicle shifting with a free survey and written quote.",
    lead="Door-to-door household, office and vehicle shifting between Pune and Mumbai or Navi Mumbai, in either direction.",
    paras=[
        "Pune and Mumbai are roughly 150 km apart by the Mumbai\u2013Pune Expressway, a drive of about three to four hours for a goods vehicle in normal traffic. That makes it one of the few intercity moves that can usually be packed, moved and delivered within one or two days.",
        "What takes planning is the two ends rather than the highway: society timings and truck access in Pune, and goods-vehicle hours and parking in Mumbai. In the monsoon the ghat section around Lonavala and Khandala can slow traffic, so we keep a buffer in the delivery window.",
    ],
    plan=[
        "Packing a day ahead for larger homes, so loading starts early",
        "Society rules at both the pick-up and delivery buildings",
        "Arrival time that fits goods-vehicle hours at the destination",
        "Car or bike transport along with the household goods",
    ],
    nearby="We pick up and deliver across Pune, Mumbai and Navi Mumbai.",
    links=["packers-and-movers-pune", "packers-and-movers-mumbai", "packers-and-movers-navi-mumbai"],
    faqs=[
        ("How long does a Pune to Mumbai move take?", "The drive is about three to four hours in normal traffic. Most homes are packed, moved and delivered within one or two days. We confirm the schedule with your quote."),
        ("Do you also move from Mumbai to Pune?", "Yes. We work in both directions, with our office in Airoli, Navi Mumbai, and regular work across Pune."),
        ("What decides the price on this route?", "Mainly the volume of goods, the packing needed, and floor and lift access at both ends. The distance itself is fixed, so a survey gives an accurate quote."),
    ],
)

AREAS = LOCATIONS + [ROUTE]
BY_SLUG = {x["slug"]: x for x in SERVICES + AREAS}
ART = {"home-shifting-services": "home", "office-relocation-services": "office", "car-bike-transport": "car",
       "packing-and-unpacking-services": "box", "loading-and-unloading-services": "trolley",
       "intercity-packers-and-movers": "route"}
ICON = {"home-shifting-services": "home", "office-relocation-services": "office", "car-bike-transport": "car",
        "packing-and-unpacking-services": "box", "loading-and-unloading-services": "truck",
        "intercity-packers-and-movers": "pin"}
CAT_ICON = {"Room by Room": "home", "Fragile Items": "glass", "Safety": "shield", "Hacks": "bulb", "Checklists": "check"}
assert set(CAT_ICON) == set(CATEGORIES)
# The number is assumed to be on WhatsApp. If it is not, set WHATSAPP to another wa.me link.
WHATSAPP = f"https://wa.me/{PHONE[1:]}?text=Hi%2C%20I%20need%20a%20quote%20for%20shifting."
QUOTE_PAGE = "/moving-cost-calculator.html#quote"

# ---------------------------------------------------------------- rates
# Indicative market ranges in rupees, gathered from published 2025-26 price guides. NOT this business's tariff.
# Put your own rate card here: the price table and the cost calculator both read these numbers.
ROUTES = ["Within the same city", "Pune \u21c4 Mumbai / Navi Mumbai", "Another city, up to 500 km", "Another city, over 500 km"]
HOMES = [  # cost holds one [low, high] pair per entry in ROUTES
    dict(name="1 RK / few items", cost=[[3000, 6000], [6000, 10000], [8000, 15000], [12000, 22000]], truck="Tata Ace (7 ft)", crew="2", cartons="10\u201315"),
    dict(name="1 BHK", cost=[[4000, 9000], [8000, 12000], [10000, 25000], [14000, 32000]], truck="8\u201310 ft truck", crew="2\u20133", cartons="15\u201325"),
    dict(name="2 BHK", cost=[[8000, 15000], [15000, 25000], [18000, 35000], [22000, 45000]], truck="14 ft truck", crew="3\u20134", cartons="25\u201340"),
    dict(name="3 BHK", cost=[[12000, 20000], [25000, 45000], [28000, 50000], [32000, 58000]], truck="17 ft truck", crew="4\u20135", cartons="40\u201360"),
    dict(name="4 BHK / bungalow", cost=[[16000, 30000], [33000, 60000], [35000, 70000], [40000, 80000]], truck="19 ft truck or larger", crew="5\u20136", cartons="60\u201380"),
]
TRUCKS = [  # name, approximate capacity in cubic feet, what usually fits
    ("Tata Ace (7 ft)", 200, "1 RK or a few items"), ("Pickup (8 ft)", 300, "Light 1 BHK"), ("10 ft truck", 450, "1 BHK"),
    ("14 ft truck", 700, "2 BHK"), ("17 ft truck", 900, "3 BHK"), ("19 ft truck", 1100, "4 BHK or bungalow"),
]
ITEMS = [  # name, approximate cubic feet each, default quantity in the calculator
    ("Double bed with mattress", 60, 1), ("Single bed with mattress", 35, 0), ("Wardrobe or almirah", 40, 1),
    ("Sofa, 3-seater", 45, 1), ("Sofa, 2-seater", 30, 0), ("Dining table with 4 chairs", 40, 0),
    ("Fridge", 30, 1), ("Washing machine", 15, 1), ("TV, packed", 8, 1), ("TV unit or cabinet", 20, 0),
    ("Study or office table", 15, 0), ("Chair", 5, 2), ("AC or cooler", 12, 0), ("Two-wheeler", 40, 0),
    ("Medium carton", 3, 15),
]
FLOOR_STEP = 0.03  # each floor carried by stairs adds 3%
PREMIUM = 1.15  # premium packing adds 15%
RATE_NOTE = ("These are typical market ranges for a rough budget, based on published 2025\u201326 price guides. "
             "They are not a quote. Your written quote from Gati Express follows a free survey of your actual goods.")

# ---------------------------------------------------------------- html helpers


def url(slug):
    return "/" if slug == "index" else f"/{slug}.html"


# Every icon and illustration, read from static/art.svg. page() copies the ones a page uses into that page,
# so they show without a second file: an external sprite fails from a stale cache or when a page is opened from disk.
SYMBOLS = {name: body.replace(f'id="{name}"', f'id="a-{name}"', 1)
           for body, name in re.findall(r'(<symbol id="([\w-]+)".*?</symbol>)', (ROOT / "static/art.svg").read_text(encoding="utf-8"), re.S)}


def asset(name):  # the address changes whenever the file changes, so browsers and the CDN never serve an old copy
    return f"/static/{name}?v=" + hashlib.md5((ROOT / "static" / name).read_bytes()).hexdigest()[:8]


def art(name, cls="art"):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#a-{name}"/></svg>'


def ico(name):  # small line icon in a white circle
    return f'<span class="ico"><svg aria-hidden="true"><use href="#a-i-{name}"/></svg></span>'


def card(icon, title, href, body, label="", attrs=""):
    # The title link covers the whole card and draws the black + button. With a label, the label sits beside the icon.
    link = f'<h3><a href="{href}">{title}</a></h3>'
    head = f'<div class="chead">{ico(icon)}<span>{label}</span></div>{link}' if label else f'<div class="chead">{ico(icon)}{link}</div>'
    return f'<li class="card go"{attrs}>{head}{body}</li>'


def photo(name, alt):
    # Returns nothing until static/images/<name>.jpg exists, so the page never shows an empty frame.
    # Add the file and run the build again and the photo (and its section) appears.
    if (ROOT / f"static/images/{name}.jpg").exists():
        return f'<img class="photo" src="/static/images/{name}.jpg" alt="{alt}" loading="lazy" width="800" height="600">'
    return ""


def table(label, head, rows):
    return (f'<div class="scroll" tabindex="0" role="region" aria-label="{label}"><table><thead><tr>'
            + "".join(f"<th>{h}</th>" for h in head) + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")


def rupees(lo, hi):
    return f"\u20b9{lo:,} \u2013 \u20b9{hi:,}"


def options(names, selected=0):
    return "".join(f'<option value="{i}"{" selected" if i == selected else ""}>{n}</option>' for i, n in enumerate(names))


def ps(paras):
    return "".join(f"<p>{p}</p>" for p in paras)


def ul(items, cls=""):
    return (f'<ul class="{cls}">' if cls else "<ul>") + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def sec(inner, soft=False, narrow=False):
    return f'<section class="{"soft" if soft else ""}"><div class="wrap{" narrow" if narrow else ""}">{inner}</div></section>'


def cards(items):
    return '<ul class="cards">' + "".join(
        card(ICON[x["slug"]], x["name"], url(x["slug"]), f'<p>{x["blurb"]}</p>{art(ART[x["slug"]])}') for x in items
    ) + "</ul>"


def cat_id(cat):
    return cat.lower().replace(" ", "-")


def guide_url(g):
    return f'/packing-guides/{g["slug"]}.html'


def guide_cards(guides):
    return '<ul class="cards">' + "".join(
        card(CAT_ICON[g["cat"]], g["title"], guide_url(g), f'<p>{g["desc"]}</p>', g["cat"], f' data-cat="{cat_id(g["cat"])}"')
        for g in guides) + "</ul>"


def chips(slugs):
    return '<ul class="chips">' + "".join(
        f'<li><a href="{url(s)}">{BY_SLUG[s]["name"] if s in BY_SLUG else s}</a></li>' for s in slugs
    ) + "</ul>"


AREA_CHIPS = chips([a["slug"] for a in AREAS])
SERVICE_CARDS = cards(SERVICES)

FORM = f"""<form class="quote" id="quote" action="{GFORM}" method="post" data-gform data-phone="{PHONE_SHOW}">
<h2>Get a free moving quote</h2>
<label>Moving from<input name="entry.412959369" required maxlength="255" placeholder="Area, city"></label>
<label>Moving to<input name="entry.908649083" required maxlength="255" placeholder="Area, city"></label>
<label>Your name<input name="entry.340834121" required maxlength="200" autocomplete="name"></label>
<label>Mobile number<input name="entry.2135405290" type="tel" required inputmode="numeric" maxlength="10" pattern="[6-9][0-9]{{9}}" title="10-digit Indian mobile number" autocomplete="tel-national"></label>
<label>Moving date<input name="date" type="date" data-entry="entry.728161333"></label>
<label>Email (optional)<input name="entry.1058251324" type="email" maxlength="254" autocomplete="email"></label>
<input class="hp" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
<button class="btn">Get free quote</button>
<p class="form-status" role="status"></p>
<p class="small">Or call <a href="tel:{PHONE}">{PHONE_SHOW}</a>, {HOURS}.</p>
</form>"""

MINI_FORM = FORM.replace("<h2>Get a free moving quote</h2>\n", "")  # inside a card that already has a title
assert MINI_FORM != FORM
TICKS = ul(["Free pre-move survey and written quote", f"GST registered, GSTIN {GST}", f"Open {HOURS}"], "ticks")

NAV = [("Services", "services"), ("Pricing", "moving-cost-calculator"), ("Packing Guides", "packing-guides"),
       ("Areas", "service-areas"), ("About", "about-us"), ("Contact", "contact")]

MARK = ('<svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><rect class="m1" width="32" height="32" rx="10"/>'
        '<path class="m2" d="m8 13 8-3.5 8 3.5v8l-8 3.5L8 21z"/>'
        '<path class="m3" d="m8 13 8 3.5 8-3.5M16 16.5V24" fill="none" stroke-width="1.6"/></svg>')
LOGO = f'<a class="logo" href="/">{MARK}<span>Gati Express<small>Packers and Movers</small></span></a>'

BUSINESS = {
    "@type": "MovingCompany",
    "@id": BIZ_ID,
    "name": NAME,
    "url": SITE + "/",
    "telephone": PHONE,
    "email": EMAIL,
    "taxID": GST,
    "priceRange": "\u20b9\u20b9",
    "image": SITE + "/static/images/favicon.png",
    "address": {"@type": "PostalAddress", "streetAddress": STREET, "addressLocality": CITY,
                "addressRegion": REGION, "postalCode": PIN, "addressCountry": "IN"},
    "areaServed": [{"@type": "City", "name": c} for c in ("Pune", "Mumbai", "Navi Mumbai")],
    "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "opens": "08:00", "closes": "20:00",
                                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]},
    "sameAs": [INSTAGRAM],
}

FOOTER = f"""<footer class="foot"><div class="wrap">
<div class="foot-cta"><div><h2>Ready to move?</h2><p>Free survey and a written quote. Open {HOURS}.</p></div>
<p><a class="btn" href="QUOTE_HREF">Get free quote</a><a class="btn white" href="tel:{PHONE}">Call {PHONE_SHOW}</a></p></div>
<div class="cols">
<div class="brand">{LOGO}<p>Home shifting, office relocation and vehicle transport in Pune, Mumbai and Navi Mumbai.</p>
<p>GSTIN {GST}</p><p><a href="{WHATSAPP}" rel="noopener">WhatsApp</a> &middot; <a href="{INSTAGRAM}" rel="noopener">Instagram</a></p></div>
<div><h2>Services</h2>{ul(f'<a href="{url(s["slug"])}">{s["name"]}</a>' for s in SERVICES)}</div>
<div><h2>Areas</h2>{ul((f'<a href="{url(a["slug"])}">{a["name"]}</a>' for a in AREAS), "two")}</div>
<div><h2>Company</h2>{ul(f'<a href="{url(s)}">{t}</a>' for t, s in [("About us", "about-us"), ("Pricing and calculator", "moving-cost-calculator"), ("Packing guides", "packing-guides"), ("Shifting checklist", "moving-checklist"), ("Customer reviews", "testimonials"), ("FAQ", "faq"), ("Contact", "contact")])}</div>
<div><h2>Contact</h2><address>{STREET},<br>{CITY}, {REGION} {PIN}<br><a href="tel:{PHONE}">{PHONE_SHOW}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a><br>{HOURS}</address></div>
</div>
<div class="legal"><p>&copy; {TODAY.year} {NAME}. <a href="/privacy-policy.html">Privacy policy</a> &middot; <a href="/terms-conditions.html">Terms and conditions</a></p>
<p>{NAME} is an independent business and is not affiliated with Allcargo Gati Ltd (gati.com) or any other company using the name Gati.</p></div>
</div></footer>"""

PAGES = {}  # slug -> dict(title, desc, index)


def page(slug, title, desc, h1, lead, body, crumbs=(), schema=(), faqs=(), form=True, index=True, hero=None):
    # hero: ready-made hero HTML, which must hold the h1. Without it the hero is built from h1, lead and form.
    canonical = SITE + url(slug)
    current = crumbs[0][1] if crumbs else slug
    quote = "#quote" if form or 'id="quote"' in body else QUOTE_PAGE
    trail = [("Home", "index"), *crumbs]

    graph = [BUSINESS, {"@type": "WebPage", "@id": canonical, "url": canonical, "name": title,
                        "description": desc, "about": {"@id": BIZ_ID}, "inLanguage": "en-IN"}, *schema]
    if slug != "index":
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + url(s)}
            for i, (n, s) in enumerate([*trail, (h1, slug)])]})
    if faqs:
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
        body += sec("<h2>Common questions</h2>" + "".join(
            f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in faqs), narrow=True)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")

    crumb_html = ""
    kicker = f'<p class="kicker">{NAME}</p>'
    if slug != "index":
        crumb_html = '<nav class="crumbs" aria-label="Breadcrumb">' + " \u203a ".join(
            f'<a href="{url(s)}">{n}</a>' for n, s in trail) + f" \u203a {h1}</nav>"
    intro = f'{crumb_html or kicker}<h1>{h1}</h1><p class="lead">{lead}</p>'
    if not hero:
        hero = f'<div class="wrap">{intro}{FORM}{TICKS}</div>' if form else f'<div class="wrap narrow">{intro}</div>'

    out = f"""<!doctype html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canonical}">
<meta name="robots" content="{"index, follow" if index else "noindex"}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}{asset("images/og.png")}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME}: packing and moving in Pune, Mumbai and Navi Mumbai">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#F8D961">
<link rel="icon" type="image/png" href="/static/images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;700;800&amp;display=swap">
<link rel="stylesheet" href="{asset("site.css")}">
<script>document.documentElement.className="js"</script>
<script src="{asset("site.js")}" defer></script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="sheet">
<header class="top"><div class="wrap">
{LOGO}
<button class="menu-btn" aria-expanded="false" aria-controls="nav" aria-label="Menu"><i></i></button>
<nav class="main" id="nav" aria-label="Main">{"".join(f'<a href="{url(s)}"{" aria-current=page" if s == current else ""}>{n}</a>' for n, s in NAV)}</nav>
<a class="tel" href="tel:{PHONE}">{PHONE_SHOW}</a>
<a class="btn btn-sm purple" href="{WHATSAPP}" rel="noopener">WhatsApp</a>
<a class="btn btn-sm" href="{quote}">Free quote</a>
</div></header>
<main id="main">
<section class="hero{" home" if slug == "index" else ""}">{hero}</section>
{body}
</main>
{FOOTER.replace("QUOTE_HREF", quote)}
</div>
<div class="bar"><a href="tel:{PHONE}">Call</a><a href="{WHATSAPP}" rel="noopener">WhatsApp</a><a href="{quote}">Free quote</a></div>
</body>
</html>
"""
    used = sorted(set(re.findall(r'<use href="#a-([\w-]+)"', out)))
    out = out.replace("<body>", '<body>\n<svg width="0" height="0" style="position:absolute" aria-hidden="true">'
                      + "".join(SYMBOLS[n] for n in used) + "</svg>", 1)
    path = ROOT / f"{slug}.html"
    path.parent.mkdir(exist_ok=True)  # guide pages live in a subfolder
    path.write_text(out, encoding="utf-8")
    PAGES[slug] = dict(title=title, desc=desc, index=index, html=out)


def redirect(old, new):
    # Old template URLs that may still be indexed; the static host has no server-side redirects configured.
    (ROOT / f"{old}.html").write_text(
        f'<!doctype html><meta charset="utf-8"><title>Moved</title>'
        f'<link rel="canonical" href="{SITE}{url(new)}"><meta http-equiv="refresh" content="0;url={url(new)}">'
        f'<a href="{url(new)}">This page has moved.</a>\n', encoding="utf-8")


# ---------------------------------------------------------------- pages

def tiles(items):  # items: (illustration, heading, body html), shown as numbered cards
    return '<ol class="cards">' + "".join(
        f'<li class="card"><div class="chead"><span class="ico">{n}</span><h3>{h}</h3></div>{b}{art(a)}</li>'
        for n, (a, h, b) in enumerate(items, 1)) + "</ol>"


STEPS = tiles([
    ("list", "Free survey and written quote", "<p>Send the form or call. We check your item list at your home or on a video call. Then you get a written quote.</p>"),
    ("box", "Packing and loading", "<p>The crew packs room by room with cartons, bubble wrap and foam. Every carton is labelled before it is loaded.</p>"),
    ("truck", "Transport and delivery", "<p>Your goods travel door to door. We unload, put furniture and cartons where you want them, and check the item list with you.</p>"),
])

PRICE_TABLE = table("Indicative moving charges by home size", ["Home size", *ROUTES],
                    [[h["name"], *(rupees(*c) for c in h["cost"])] for h in HOMES])
TRUCK_TABLE = table("Truck size guide", ["Vehicle", "Approx. capacity", "Usually fits"],
                    [[n, f"{c:,} cu ft", fits] for n, c, fits in TRUCKS])
RATES_JSON = json.dumps({"homes": [{k: h[k] for k in ("cost", "truck", "crew", "cartons")} for h in HOMES],
                         "trucks": [[n, c] for n, c, _ in TRUCKS], "floorStep": FLOOR_STEP}, ensure_ascii=False)
COST_CALC = f"""<form class="calc" id="cost-calc">
<label>Home size<select name="size">{options([h["name"] for h in HOMES], 2)}</select></label>
<label>Move type<select name="route">{options(ROUTES)}</select></label>
<label>Floors without a lift, both ends<input name="floors" type="number" min="0" max="20" value="0" inputmode="numeric"></label>
<label>Packing<select name="pack"><option value="1">Standard</option><option value="{PREMIUM}">Premium, extra layers</option></select></label>
<output></output>
</form>
<script type="application/json" id="rates">{RATES_JSON}</script>
<p class="note">{RATE_NOTE}</p>"""
LOAD_CALC = ('<form class="calc" id="load-calc"><fieldset class="items"><legend class="note">How many of each are you moving?</legend>'
             + "".join(f'<label>{n}<input type="number" min="0" max="99" value="{d}" data-cft="{c}" inputmode="numeric"></label>' for n, c, d in ITEMS)
             + "</fieldset><output></output></form>")

TOOLS = (f'<div class="panel sky">{art("calc")}<h2>Planning tools</h2><p>Get a rough budget, plan the weeks before your move, or pack by yourself.</p>'
         '<ul class="chips"><li><a href="/moving-cost-calculator.html">Moving cost calculator</a></li>'
         '<li><a href="/moving-checklist.html">House shifting checklist</a></li>'
         '<li><a href="/packing-guides.html">Packing guides</a></li></ul></div>')

VERIFY = (f'<div class="panel mint">{art("shield")}<h2>Check any mover before you book</h2>'
          "<p>Many unrelated firms in India trade under similar names. Whoever you choose, ask for these four things. Here are ours.</p>"
          + ul([f"<strong>GST number.</strong> {GST}, which you can verify on the government GST portal.",
                f"<strong>Office address.</strong> {ADDRESS}.",
                "<strong>Written quote.</strong> An item list and a price on paper before any goods are loaded.",
                "<strong>GST invoice.</strong> A proper bill for every move."], "ticks") + "</div>")

REVIEWS = [
    ("Excellent coordination from packing through delivery. Team arrived on time and handled fragile items safely.", "Anita K., Hinjewadi"),
    ("Office move was completed over one weekend. Minimal downtime and clear communication at each step.", "R. Shah, Wakad"),
    ("Bike transport was smooth and status updates were frequent. Delivery was on promised date.", "M. Desai, Viman Nagar"),
    ("Transparent pricing and no surprise charges. Packing quality and loading discipline were strong.", "Neha P., Baner"),
]
QUOTES = '<div class="quotes">' + "".join(f"<blockquote><p>{q}</p><footer>{who}</footer></blockquote>" for q, who in REVIEWS) + "</div>"

GENERAL_FAQS = [
    COST_FAQ,
    ("Do you provide packing materials?", "Yes. We use cartons, bubble wrap, foam sheets, tape and labels, chosen for the type and fragility of each item."),
    ("Can I schedule a weekend move?", "Yes, subject to slot availability. Weekend and month-end schedules should be booked in advance."),
    ("Do you handle office and IT assets?", "Yes. We support workstation dismantling, monitored loading and placement at the destination."),
    ("What cities do you cover?", "We serve Pune, Mumbai and Navi Mumbai locally, and coordinate intercity relocation across India."),
]

HERO_HOME = f"""<div class="wrap">
<h1><span class="kicker">Packing and moving in Pune, Mumbai and Navi Mumbai, done carefully.</span> One call is all it takes to move home.</h1>
<form class="pill" action="#quote" data-prefill><label class="vh" for="from">Where are you moving from?</label>
<input id="from" placeholder="Where are you moving from?" maxlength="255"><button class="btn">Get Free Quote</button></form>
<p class="small">Free survey and a written quote. GST registered. Open {HOURS}.</p>
</div>"""

BENTO = f"""<div class="bento">
<div class="card b-quote"><div class="chead">{ico("doc")}<h2>Get a Quote</h2></div>{MINI_FORM}</div>
<div class="card go mint b-guides"><div class="chead">{ico("box")}<h2><a href="/packing-guides.html">Packing Guides</a></h2></div>
<p>{len(GUIDES)} free guides for people who want to pack by themselves.</p>{art("stack", "art big")}
<ul class="thumbs">{"".join(f'<li><a href="/packing-guides.html#{cat_id(c)}">{ico(CAT_ICON[c])}{c}</a></li>' for c in CATEGORIES)}</ul></div>
<div class="card go lav b-services"><div class="chead">{ico("truck")}<h2><a href="/services.html">Our Services</a></h2></div>
<ul class="links">{"".join(f'<li><a href="{url(k)}">{ico(ICON[k])}{n}</a></li>' for n, k in [("Home shifting", "home-shifting-services"), ("Office relocation", "office-relocation-services"), ("Car and bike transport", "car-bike-transport"), ("Packing and unpacking", "packing-and-unpacking-services")])}</ul></div>
<div class="card go sky b-check"><div class="chead">{ico("check")}<h2><a href="/moving-checklist.html">Moving Checklist</a></h2></div>
{ul(["Fix the date and book your mover", "Tell both housing societies", "Sort, sell or give away", "Pack a first-night bag"], "boxes fake")}</div>
<div class="card go b-talk"><div class="chead">{ico("phone")}<h2><a href="/contact.html">Talk to Us</a></h2></div>
<p>Tell us what you are moving and where. Open {HOURS}.</p>{art("mover", "art big")}
<p class="pills"><a class="btn white" href="tel:{PHONE}">Call {PHONE_SHOW}</a><a class="btn white" href="{WHATSAPP}" rel="noopener">WhatsApp</a></p></div>
</div>"""

PHOTOS = photo("team", "The Gati Express packing and moving crew") + photo("truck", "A Gati Express moving truck")
PHOTOS = sec('<h2>Who turns up on moving day</h2><div class="split">' + PHOTOS + "</div>") if PHOTOS else ""

page(
    "index",
    "Gati Express Packers and Movers | Pune, Mumbai, Navi Mumbai",
    "Gati Express Packers and Movers: home shifting, office relocation and car or bike transport in Pune, Mumbai and Navi Mumbai. Free survey and written quote.",
    "One call is all it takes to move home.",
    "",
    sec(BENTO)
    + sec("<h2>How a move with us works</h2>" + STEPS)
    + sec("<h2>Packers and movers in Pune, Mumbai and Navi Mumbai</h2>"
          "<p>We do local shifting in these areas, and we move homes and offices from here to other cities in India.</p>" + AREA_CHIPS, soft=True)
    + PHOTOS
    + sec('<div class="split"><div class="panel"><h2>What you get with Gati Express</h2>' + ul([
        "<strong>A survey before the quote.</strong> We check your items first, so the price holds on moving day.",
        "<strong>Packing that fits the item.</strong> Extra layers and edge guards for glass, electronics and furniture.",
        "<strong>One person to call.</strong> The same contact from booking to delivery.",
        "<strong>A written price.</strong> No hidden loading charges, and a GST invoice.",
    ], "ticks") + "</div>" + VERIFY + "</div>")
    + sec("<h2>Estimate your moving cost</h2><p>Pick your home size and route for a rough budget in seconds.</p>" + COST_CALC
          + '<p><a href="/moving-cost-calculator.html">See how pricing works and the truck size guide</a></p>', soft=True)
    + sec("<h2>What customers say</h2>" + QUOTES + '<p><a href="/testimonials.html">Read all customer reviews</a></p>')
    + sec("<h2>Packing tips</h2><p>Packing by yourself? Start with our three newest guides.</p>" + guide_cards(GUIDES[:3])
          + '<p><a class="btn" href="/packing-guides.html">All packing guides</a></p>'),
    faqs=GENERAL_FAQS[:4],
    form=False,
    hero=HERO_HOME,
)

page(
    "services",
    "Packing and Moving Services in Pune & Mumbai | Gati Express",
    "All moving services from Gati Express: home shifting, office relocation, car and bike transport, packing, loading and intercity relocation.",
    "Packing and Moving Services",
    "We pack and move homes, offices, cars and bikes in Pune, Mumbai and Navi Mumbai, and to other cities.",
    sec("<h2>Choose a service</h2>" + SERVICE_CARDS)
    + sec("<h2>How it works</h2>" + STEPS, soft=True, narrow=True)
    + sec("<h2>Where we work</h2>" + AREA_CHIPS),
)

for s in SERVICES:
    page(
        s["slug"], s["title"], s["desc"], s["h1"], s["lead"],
        sec(ps(s["paras"]) + f"<h2>{s['inc_h']}</h2>" + ul(s["includes"], "ticks"), narrow=True)
        + sec(f"<h2>{s['tips_h']}</h2>" + ul(s["tips"]), soft=True, narrow=True)
        + sec(f"<h2>Where we offer {s['name'].lower()}</h2>" + AREA_CHIPS
              + "<h2>Other services</h2>" + chips([o["slug"] for o in SERVICES if o is not s]))
        + sec("<h2>How it works</h2>" + STEPS) + sec(TOOLS),
        crumbs=[("Services", "services")],
        schema=[{"@type": "Service", "name": s["name"], "serviceType": s["name"], "url": SITE + url(s["slug"]),
                 "provider": {"@id": BIZ_ID}, "areaServed": ["Pune", "Mumbai", "Navi Mumbai"]}],
        faqs=s["faqs"],
    )

page(
    "service-areas",
    "Service Areas in Pune, Mumbai & Navi Mumbai | Gati Express",
    "Areas served by Gati Express Packers and Movers: Pune localities including Hinjewadi, Wakad and Baner, plus Mumbai, Navi Mumbai and Airoli.",
    "Areas We Serve",
    "Local shifting across Pune, Mumbai and Navi Mumbai, and intercity moves to the rest of India.",
    sec("<h2>Pune</h2>" + chips([a["slug"] for a in LOCATIONS if "Pune" in a["where"]])
        + "<h2>Mumbai and Navi Mumbai</h2>" + chips([a["slug"] for a in LOCATIONS if "Mumbai" in a["where"]])
        + "<h2>Routes</h2>" + chips([ROUTE["slug"], "intercity-packers-and-movers"])
        + "<p>Moving somewhere not listed here? Call us. We coordinate intercity relocation across India.</p>")
    + sec("<h2>Services in every area</h2>" + SERVICE_CARDS, soft=True),
)

for a in AREAS:
    is_route = a is ROUTE
    plan_h = "What we plan on this route" if is_route else f"What we check before a move in {a['name']}"
    page(
        a["slug"], a["title"], a["desc"], a["h1"], a["lead"],
        sec(f"<h2>{'Moving between Pune and Mumbai' if is_route else 'Moving in ' + a['name']}</h2>" + ps(a["paras"])
            + f"<h2>{plan_h}</h2>" + ul(a["plan"], "ticks"), narrow=True)
        + sec(f"<h2>{'Services on this route' if is_route else 'Services in ' + a['name']}</h2>" + SERVICE_CARDS, soft=True)
        + sec(f"<h2>Nearby areas</h2><p>{a['nearby']}</p>" + chips(a["links"]))
        + sec("<h2>Indicative charges</h2>" + PRICE_TABLE + f'<p class="note">{RATE_NOTE}</p>', soft=True)
        + sec(TOOLS),
        crumbs=[("Areas", "service-areas")],
        schema=[{"@type": "Service", "name": a["h1"], "serviceType": "Packers and movers", "url": SITE + url(a["slug"]),
                 "provider": {"@id": BIZ_ID}, "areaServed": {"@type": "Place", "name": a["where"]}}],
        faqs=a["faqs"] if is_route else a["faqs"] + [COST_FAQ],
    )

page(
    "about-us",
    "About Gati Express Packers and Movers | Navi Mumbai & Pune",
    "About Gati Express Packers and Movers: a GST-registered moving company based in Airoli, Navi Mumbai, serving Pune, Mumbai and intercity routes.",
    "About Gati Express Packers and Movers",
    "A GST-registered packing and moving company based in Airoli, Navi Mumbai.",
    sec("<h2>Who we are</h2>"
        "<p>We pack and move homes, offices, cars and bikes. Most of our work is in Pune, Mumbai and Navi Mumbai. We also move people from here to other cities in India.</p>"
        "<p>Before every move we check your item list, at your home or on a video call. Then we give you a written quote. On moving day one person stays your contact until the last carton is in place.</p>"
        + photo("team", "The Gati Express packing and moving crew")
        + "<h2>How we work</h2>" + ul([
            "We survey first. The items and the volume are confirmed before we quote.",
            "We choose the packing for the item. Glass, electronics and polished furniture get extra layers.",
            "You get one person to call, from booking to delivery.",
            "The price is written down. No hidden loading charges, and a GST invoice for every move.",
        ], "ticks")
        + "<h2>Business details</h2>"
        f"<p>{NAME}<br>{ADDRESS}<br>GSTIN {GST}<br>Phone <a href=\"tel:{PHONE}\">{PHONE_SHOW}</a></p>"
        f"<p>{NAME} is an independent business. We are not affiliated with Allcargo Gati Ltd (gati.com) or any other company using the name Gati.</p>",
        narrow=True)
    + sec("<h2>Service coverage</h2>" + AREA_CHIPS, soft=True),
)

page(
    "faq",
    "Packers and Movers FAQ: Cost and Booking | Gati Express",
    "Answers to common questions about moving with Gati Express: how cost is calculated, packing material, weekend moves, insurance and GST invoices.",
    "Frequently Asked Questions",
    "Clear answers before you schedule your move.",
    "",
    faqs=GENERAL_FAQS + [
        ("Do you offer transit insurance?", "Transit insurance is available on request. Ask for the cover and the premium to be written into your quote."),
        ("Do you give a GST invoice?", f"Yes. We are GST registered (GSTIN {GST}) and provide a GST invoice for every move."),
        ("Which items should I not send in the truck?", "Cash, jewellery, important documents, and hazardous or inflammable items such as fuel and filled gas cylinders. Please carry valuables yourself."),
        ("How do I book?", f"Send the quote form on this page or call {PHONE_SHOW}. Your booking is confirmed once you accept the quote and we confirm the slot."),
    ],
)

page(
    "moving-cost-calculator",
    "Packers and Movers Charges & Cost Calculator | Gati Express",
    "How packers and movers charges work, with a free cost calculator: estimate house shifting cost by home size and route, and find the right truck size.",
    "Packers and Movers Cost Calculator",
    "How our pricing works, a rough budget in seconds, and a written quote after a free survey.",
    sec("<h2>How pricing works</h2><ol class=\"steps\">"
        "<li><h3>We look at your things first</h3><p>A visit or a video call. The survey is free.</p></li>"
        "<li><h3>You get a written quote</h3><p>It lists your items, the packing, the vehicle and every charge.</p></li>"
        "<li><h3>The price follows the item list</h3><p>The quote is for the items on the list. If you add things, the price changes, and we tell you before loading.</p></li>"
        "<li><h3>You get a GST invoice</h3><p>Payment is as written in the quote. Every move gets a proper bill.</p></li></ol>", narrow=True)
    + sec("<h2>Estimate your moving cost</h2>" + COST_CALC, soft=True)
    + sec("<h2>Indicative packers and movers charges</h2>" + PRICE_TABLE + f'<p class="note">{RATE_NOTE}</p>'
          "<h2>What moves the price up or down</h2>" + ul([
              "<strong>Volume of goods.</strong> The biggest factor. It decides the vehicle size and the crew.",
              "<strong>Distance.</strong> Local moves are priced mostly on labour and vehicle, intercity moves on distance too.",
              "<strong>Floor and lift access.</strong> Stair carries need more people and more time.",
              "<strong>Packing grade.</strong> Extra layers for glass, electronics and polished furniture cost more material.",
              "<strong>Date.</strong> Weekends and month-ends are the busiest. A mid-week, mid-month date is easier to get.",
              "<strong>Access for the truck.</strong> A narrow lane or a long carry from the parking spot adds effort.",
              "<strong>Transit insurance.</strong> Optional, and priced on the declared value of your goods.",
          ], "ticks"), narrow=True)
    + sec("<h2>Which truck size do you need?</h2><p>Enter your main items for an approximate volume and a suggested vehicle.</p>"
          + LOAD_CALC + TRUCK_TABLE
          + '<p class="note">Volumes and capacities are approximate rules of thumb. The survey confirms the right vehicle.</p>', soft=True)
    + sec("<h2>Get a free quote</h2><p>Send your move details. We call back, check your item list and send a written quote.</p>" + MINI_FORM),
    faqs=[
        ("How accurate is this calculator?", "It gives a budget range, not a price. The range comes from typical market charges for your home size and route. Your actual quote depends on your item list, floor access and date, which we confirm in a free survey."),
        ("Why do quotes for the same home differ so much?", "Movers assume different volumes, packing quality and crew sizes, and some leave out charges that appear later. Compare written quotes that list the items, the packing and every charge."),
        ("How can I reduce my moving cost?", "Sell or give away what you will not use, avoid weekends and month-ends, and tell the mover about lift timings and parking in advance so no time is lost on the day."),
        ("Is GST included in the estimate?", "The ranges are for a rough budget only. Ask for your written quote to show GST separately so the final total is clear."),
    ],
    form=False,
)

CHECKLIST = [
    ("list", "2 to 3 weeks before", [
        "Fix the moving date and book your mover. Weekends and month-ends fill first.",
        "Get a survey and a written quote with an item list.",
        "Tell the society office at both ends and ask about move-in or move-out forms and lift timings.",
        "Give notice to your landlord and agree the handover date.",
        "Sort your things: sell, donate or discard. Less volume means a lower cost.",
    ]),
    ("home", "1 week before", [
        "Update your address with your bank, insurer and employer.",
        "Arrange transfer or closure of internet, gas, DTH and newspaper.",
        "Book a technician to uninstall the AC, geyser or water purifier.",
        "Put all important documents in one folder that travels with you.",
        "Photograph expensive items and note any existing damage.",
    ]),
    ("box", "1 to 2 days before", [
        "Defrost and dry the fridge. Drain the washing machine.",
        "Pack a first-night bag: clothes, chargers, medicines, toiletries and a bedsheet.",
        "Keep cash, jewellery and documents with you, not in the truck.",
        "Confirm timing, parking and lift booking with the society and the mover.",
        "Use up or give away perishable food.",
    ]),
    ("truck", "Moving day", [
        "Walk the crew through the home and point out fragile items.",
        "Check every room, loft, balcony and shoe rack before the truck leaves.",
        "Note the electricity and gas meter readings and hand over the keys.",
        "Keep a copy of the item list and the quote with you.",
        "Stay reachable by phone until delivery.",
    ]),
    ("shield", "After delivery", [
        "Check items against the list while the crew is still there.",
        "Report any damage straight away, in writing.",
        "Ask the crew to place furniture and reassemble beds and wardrobes.",
        "Settle the payment as per the quote and collect your GST invoice.",
        "Finish the remaining address changes.",
    ]),
]
page(
    "moving-checklist",
    "House Shifting Checklist: Week-by-Week Plan | Gati Express",
    "A practical house shifting checklist: what to do three weeks, one week and one day before the move, on moving day and after delivery.",
    "House Shifting Checklist",
    "A week-by-week plan, so nothing is left for the last night.",
    sec(tiles([(a, h, ul(items)) for a, h, items in CHECKLIST]))
    + sec("<h2>What not to send in the truck</h2>" + ul([
        "Cash, jewellery and other valuables",
        "Original documents: passports, property papers, certificates",
        "Filled gas cylinders, fuel and other inflammable items",
        "Perishable food",
        "Medicines you need daily",
    ], "ticks"), soft=True, narrow=True)
    + sec(TOOLS),
    faqs=[
        ("When should I start preparing for a house move?", "Two to three weeks ahead is comfortable. That leaves time to book a good slot, complete society formalities and sort your things."),
        ("Do I need permission from my housing society to shift?", "Many societies ask for prior intimation or a move-in or move-out form, and allow goods movement only at certain hours. Ask your society office early."),
        COST_FAQ,
    ],
)

DIY = ('<div class="card cta"><h2>Don\'t want to do it yourself?</h2><p>We pack, load, move and unload. The survey and the written quote are free.</p>'
       f'<p><a class="btn" href="{QUOTE_PAGE}">Get a free quote</a></p></div>')

page(
    "packing-guides",
    "Packing Guides: How to Pack for a House Move | Gati Express",
    f"{len(GUIDES)} free packing guides for people who pack by themselves: kitchen, fragile items, electronics, furniture, labelling, safety and checklists.",
    "Packing Guides",
    "Free step-by-step guides for people who want to pack by themselves.",
    sec('<p class="filters" role="group" aria-label="Filter guides by topic">' + "".join(
        f'<button class="chip" data-filter="{cat_id(c)}" aria-pressed="{"false" if c else "true"}">{c or "All guides"}</button>'
        for c in ["", *CATEGORIES]) + '</p><h2 class="vh">All packing guides</h2>' + guide_cards(GUIDES))
    + sec(DIY, narrow=True),
    form=False,
)

for g in GUIDES:
    words = len(" ".join([*g["intro"], *g["need"], *(h + " " + t for h, t in g["steps"]), *g["mistakes"], *g["checklist"]]).split())
    assert 600 <= words <= 900, f'{g["slug"]}: {words} words'
    more = sorted((o for o in GUIDES if o is not g), key=lambda o: o["cat"] != g["cat"])[:3]  # same topic first
    page(
        "packing-guides/" + g["slug"], g["seo"] + " | Gati Express", g["desc"], g["title"],
        f'{g["cat"]} &middot; about {round(words / 200)} minutes to read',
        sec('<div class="stack">' + ps(g["intro"])
            + f'<div class="card mint"><h2>What you need</h2>{ul(g["need"])}</div>'
            + f'<h2>{g.get("steps_h", "Step by step")}</h2><ol class="steps">'
            + "".join(f"<li><h3>{h}</h3><p>{t}</p></li>" for h, t in g["steps"]) + "</ol>"
            + f'<div class="card lav"><h2>Common mistakes</h2>{ul(g["mistakes"])}</div>'
            + f'<div class="card sky print"><h2>Printable checklist</h2><p>{g["title"]}</p><ul class="boxes">'
            + "".join(f'<li><label><input type="checkbox">{c}</label></li>' for c in g["checklist"])
            + '</ul><p class="print-btn"><button class="btn" onclick="print()">Print this checklist</button></p></div>'
            + DIY + "</div>", narrow=True)
        + sec("<h2>More packing guides</h2>" + guide_cards(more)),
        crumbs=[("Packing Guides", "packing-guides")],
        schema=[{"@type": "Article", "headline": g["title"], "description": g["desc"], "datePublished": PUBLISHED,
                 "dateModified": PUBLISHED, "author": {"@id": BIZ_ID}, "publisher": {"@id": BIZ_ID}}],
        form=False,
    )

page(
    "testimonials",
    "Customer Reviews | Gati Express Packers and Movers",
    "Feedback from residential and commercial relocation customers of Gati Express Packers and Movers in Pune, Mumbai and Navi Mumbai.",
    "Customer Reviews",
    "Feedback from residential and commercial relocation clients.",
    sec(QUOTES),
)

page(
    "contact",
    "Contact Us | Gati Express Packers and Movers",
    f"Contact Gati Express Packers and Movers in Airoli, Navi Mumbai. Call {PHONE_SHOW} or send the quote form. Open {HOURS}.",
    "Contact Gati Express Packers and Movers",
    "Call, email or send the form. We reply with a written quote after a short survey.",
    sec("<h2>Office</h2>"
        f"<p>{STREET},<br>{CITY}, {REGION} {PIN}</p>"
        f"<p>Phone: <a href=\"tel:{PHONE}\">{PHONE_SHOW}</a><br>WhatsApp: <a href=\"{WHATSAPP}\" rel=\"noopener\">send us a message</a><br>Email: <a href=\"mailto:{EMAIL}\">{EMAIL}</a><br>Hours: {HOURS}<br>GSTIN: {GST}</p>"
        "<h2>Areas we serve</h2>" + AREA_CHIPS, narrow=True),
)

page(
    "privacy-policy",
    "Privacy Policy | Gati Express Packers and Movers",
    "How Gati Express Packers and Movers collects, uses, shares and retains the contact details and move requirements you send us.",
    "Privacy Policy",
    "Effective date: February 15, 2026",
    sec("<h2>Information we collect</h2><p>We collect contact details, service requirements and communication history submitted through forms, calls or email. Quote requests sent from this website are stored using Google Forms. The fonts on this website are loaded from Google Fonts.</p>"
        "<h2>How we use information</h2><p>We use collected data to provide quotations, schedule services, send move updates and improve service quality.</p>"
        "<h2>Data sharing</h2><p>We do not sell personal data. Limited data may be shared with logistics partners only for operational delivery.</p>"
        "<h2>Security</h2><p>We apply access controls and secure handling practices to reduce unauthorized access risk.</p>"
        "<h2>Data retention</h2><p>We retain data only as long as required for legal, operational and customer support obligations.</p>"
        f"<h2>Contact</h2><p>For data requests, write to <a href=\"mailto:{EMAIL}\">{EMAIL}</a>.</p>", narrow=True),
    form=False,
)

page(
    "terms-conditions",
    "Terms and Conditions | Gati Express Packers and Movers",
    "Terms for booking a move with Gati Express Packers and Movers: confirmation, pricing and payments, liability, rescheduling and cancellation.",
    "Terms and Conditions",
    "Effective date: February 15, 2026",
    sec("<h2>Booking and confirmation</h2><p>Bookings are confirmed only after quote acceptance and slot confirmation from our operations team.</p>"
        "<h2>Pricing and payments</h2><p>Quoted charges are based on declared scope. Scope changes can affect final billing. Payment milestones are shared before dispatch.</p>"
        "<h2>Customer responsibilities</h2><p>Customers must provide accurate pickup and delivery details, restricted item disclosures and access instructions.</p>"
        "<h2>Liability</h2><p>Liability is governed by declared value and agreed service scope. Claims must be reported within the committed reporting window.</p>"
        "<h2>Rescheduling and cancellation</h2><p>Charges may apply for last-minute cancellation or schedule changes after resource allocation.</p>"
        "<h2>Governing jurisdiction</h2><p>Disputes are subject to applicable laws and local jurisdiction based on service contract terms.</p>", narrow=True),
    form=False,
)

page(
    "404",
    "Page Not Found | Gati Express Packers and Movers",
    "This page does not exist. Go to the Gati Express Packers and Movers home page for services, areas and a free moving quote.",
    "Page not found",
    'That page does not exist. Go to the <a href="/">home page</a> or pick a service below.',
    sec("<h2>Our services</h2>" + SERVICE_CARDS),
    form=False, index=False,
)

redirect("contact-us", "contact")
redirect("ourcompany", "about-us")
redirect("teams", "about-us")

# shortcut: lastmod is the build date for every page, not each page's real change date. Track per-page dates if the site grows.
indexable = [s for s, p in PAGES.items() if p["index"]]
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"<url><loc>{SITE}{url(s)}</loc><lastmod>{TODAY}</lastmod></url>\n" for s in indexable)
    + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")

# ---------------------------------------------------------------- self-check

for h in HOMES:  # rate table sanity: low < high, and a longer route never costs less
    assert len(h["cost"]) == len(ROUTES) and all(lo < hi for lo, hi in h["cost"]), h["name"]
    assert h["cost"] == sorted(h["cost"]), f"{h['name']}: route prices out of order"
for small, big in zip(HOMES, HOMES[1:]):
    assert all(s <= b for s, b in zip(small["cost"], big["cost"])), f"{big['name']} is cheaper than {small['name']}"
assert [c for _, c, _ in TRUCKS] == sorted(c for _, c, _ in TRUCKS), "trucks must be listed smallest first"
for field in ("title", "desc"):
    seen = [p[field] for p in PAGES.values()]
    assert len(seen) == len(set(seen)), f"duplicate {field}"
for slug, p in PAGES.items():
    assert len(p["title"]) <= 60, f"{slug}: title is {len(p['title'])} chars"
    assert 70 <= len(p["desc"]) <= 160, f"{slug}: description is {len(p['desc'])} chars"
    assert p["html"].count("<h1") == 1, f"{slug}: needs exactly one h1"
    for name in set(re.findall(r'<use href="#([\w-]+)"', p["html"])):
        assert f'<symbol id="{name}"' in p["html"], f"{slug}: icon {name} is not in the page"
    for href in set(re.findall(r'(?:href|src)="(/[^"#?]*)', p["html"])):
        assert (ROOT / (href.lstrip("/") or "index.html")).exists(), f"{slug}: broken link {href}"
print(f"Built {len(PAGES)} pages, {len(indexable)} in sitemap.")
