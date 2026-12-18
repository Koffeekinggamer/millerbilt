"""Facts and unique copy for MillerBilt location pages."""

from __future__ import annotations

SITE = "https://millerbilt.com"

LANDRUM = {
    "key": "landrum",
    "slug": "/landrum-sc/",
    "name": "MillerBilt Cabinetry, Landrum",
    "short": "Landrum",
    "place": "Inside Foothills Amish Furniture",
    "street": "106 E. Rutherford St",
    "city": "Landrum",
    "region": "SC",
    "postal": "29356",
    "phone_display": "(864) 457-1164",
    "phone_tel": "+18644571164",
    "hours": "Monday to Saturday, 10 a.m. to 5 p.m.",
    "hours_note": "Sunday closed. Meetings by appointment.",
    "opens": "10:00",
    "closes": "17:00",
    "director": "Michael Holladay",
    "director_role": "Director of Cabinetry, Landrum",
    "director_photo": "/images/Michael-782A7554-bBW_540x.jpg",
    "director_alt": "Black and white portrait of Michael Holladay, director of cabinetry in Landrum, seated with his hands clasped.",
    "director_w": 540,
    "director_h": 810,
    "booking": "https://calendar.app.google/vaJ4ZSxPxy5kznrv8",
    "maps": "https://www.google.com/maps/search/?api=1&query=106+E.+Rutherford+St,+Landrum,+SC+29356",
    "schema_id": "https://millerbilt.com/#landrum",
}

CHARLESTON = {
    "key": "charleston",
    "slug": "/charleston-sc/",
    "name": "MillerBilt Cabinetry, Charleston",
    "short": "Charleston",
    "place": "Located independently inside Charleston Amish Furniture",
    "street": "1750 Sam Rittenberg Blvd",
    "city": "Charleston",
    "region": "SC",
    "postal": "29407",
    "phone_display": "(843) 371-4636",
    "phone_tel": "+18433714636",
    "hours": "Monday to Saturday, 10 a.m. to 6 p.m.",
    "hours_note": "Sunday closed. Meetings by appointment.",
    "opens": "10:00",
    "closes": "18:00",
    "director": "Lauren Manzin",
    "director_role": "Director of Cabinetry, Charleston",
    "director_photo": "/images/lauren-manzin_540x.jpg",
    "director_alt": "Black and white portrait of Lauren Manzin, director of cabinetry in Charleston, seated on a stool.",
    "director_w": 540,
    "director_h": 756,
    "booking": "https://calendar.app.google/rnWxmnkiUnAPbouN6",
    "maps": "https://www.google.com/maps/search/?api=1&query=1750+Sam+Rittenberg+Blvd,+Charleston,+SC+29407",
    "schema_id": "https://millerbilt.com/#charleston",
}

SHOWROOMS = {"landrum": LANDRUM, "charleston": CHARLESTON}

LANDRUM_AREAS = [
    ("/greenville-sc/", "Greenville, SC"),
    ("/spartanburg-sc/", "Spartanburg, SC"),
    ("/asheville-nc/", "Asheville, NC"),
    ("/hendersonville-nc/", "Hendersonville, NC"),
    ("/tryon-nc/", "Tryon, NC"),
    ("/lake-lure-nc/", "Lake Lure and The Cliffs"),
]

CHARLESTON_AREAS = [
    ("/mount-pleasant-sc/", "Mount Pleasant, SC"),
    ("/kiawah-island-sc/", "Kiawah Island, SC"),
    ("/daniel-island-sc/", "Daniel Island, SC"),
    ("/sullivans-island-sc/", "Sullivan's Island and Isle of Palms"),
    ("/summerville-sc/", "Summerville, SC"),
]

PHOTOS = {
    "landrum_hero": {
        "src": "/images/faf-cabinetry-showroom.jpg",
        "alt": "The Landrum showroom kitchen: sage green cabinets, a dark patterned tin ceiling, brass pendant lights, and a wood island with three stools, inside Foothills Amish Furniture.",
        "w": 1024,
        "h": 683,
        "caption": "Landrum showroom, inside Foothills Amish Furniture",
    },
    "landrum_island": {
        "src": "/images/landrum-showroom-0236.jpg",
        "alt": "Landrum showroom. Front view of wood-paneled island, counter stools and green range cabinetry.",
        "w": 1466,
        "h": 2200,
        "caption": "Landrum showroom island and green range wall",
    },
    "landrum_range": {
        "src": "/images/landrum-showroom-0241.jpg",
        "alt": "Landrum showroom. Long green range wall with integrated refrigerator and glass-front uppers.",
        "w": 2200,
        "h": 1467,
        "caption": "Landrum showroom range wall",
    },
    "landrum_side": {
        "src": "/images/landrum-showroom-0237.jpg",
        "alt": "Landrum showroom. Side view along green base and wall cabinets beneath a black curved hood.",
        "w": 1466,
        "h": 2200,
        "caption": "Landrum showroom cabinet run",
    },
    "charleston_hero": {
        "src": "/images/faf-cabinetry-charleston.jpg",
        "alt": "The Charleston showroom kitchen: white cabinets, brass hardware, a metal range hood with brass straps, and a blue-gray island, inside Charleston Amish Furniture.",
        "w": 1400,
        "h": 1085,
        "caption": "Charleston showroom kitchen, inside Charleston Amish Furniture",
    },
    "charleston_island": {
        "src": "/images/charleston-showroom-0021.jpg",
        "alt": "Charleston showroom. Blue island with waterfall butcher-block end beside the white range wall.",
        "w": 2200,
        "h": 1466,
        "caption": "Charleston showroom island",
    },
    "charleston_angle": {
        "src": "/images/charleston-showroom-0009.jpg",
        "alt": "Charleston showroom. Angled view of blue island, range wall, glass-front uppers and brass hardware.",
        "w": 1466,
        "h": 2200,
        "caption": "Charleston showroom range wall and island",
    },
    "charleston_sink": {
        "src": "/images/charleston-showroom-0067.jpg",
        "alt": "Charleston showroom. Apron-front white sink with brass faucet and white perimeter cabinetry.",
        "w": 1466,
        "h": 2200,
        "caption": "Charleston showroom sink wall",
    },
    "snowy_wide": {
        "src": "/images/snowy-egret-0133.jpg",
        "alt": "Snowy Egret. Wide view of marble island, green kitchen cabinetry and black curved hood.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret kitchen, Kiawah",
    },
    "snowy_range": {
        "src": "/images/snowy-egret-0105.jpg",
        "alt": "Snowy Egret. Green kitchen with marble island, brass pendants and black-and-brass range hood.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret range wall, Kiawah",
    },
    "snowy_center": {
        "src": "/images/snowy-egret-0119.jpg",
        "alt": "Snowy Egret. Centered range wall and marble island framed by two white pendants.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret island and range, Kiawah",
    },
    "snowy_long": {
        "src": "/images/snowy-egret-0092.jpg",
        "alt": "Snowy Egret. Long green kitchen with a central wood table, marble island and glazed cabinets.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret kitchen length, Kiawah",
    },
    "snowy_bath": {
        "src": "/images/snowy-egret-0137.jpg",
        "alt": "Snowy Egret. Blue double vanity beneath two brass mirrors and floral wallpaper.",
        "w": 2200,
        "h": 1466,
        "caption": "Snowy Egret bath, Kiawah",
    },
    "snowy_grill": {
        "src": "/images/snowy-egret-0135.jpg",
        "alt": "Snowy Egret. Covered outdoor kitchen with wood base cabinets, stainless grill and metal hood.",
        "w": 1466,
        "h": 2200,
        "caption": "Snowy Egret outdoor grill, Kiawah",
    },
    "sage_kitchen": {
        "src": "/images/faf-cabinetry-g08.jpg",
        "alt": "A sage green kitchen with a white island, brass pendant lights, and a wood dining table in the foreground.",
        "w": 2800,
        "h": 1866,
        "caption": "Custom Amish kitchen cabinetry",
    },
    "white_kitchen": {
        "src": "/images/white-kitchen-0005.jpg",
        "alt": "White kitchen with paneled island, brass lighting, glass-front upper cabinets and tall refrigerator storage.",
        "w": 2200,
        "h": 1466,
        "caption": "White kitchen with paneled island",
    },
    "hobcaw": {
        "src": "/images/hobcaw-0214.jpg",
        "alt": "Hobcaw. Centered kitchen view with ribbed wood island, white drawers and black globe pendant lights.",
        "w": 2200,
        "h": 1466,
        "caption": "Hobcaw kitchen with ribbed wood island",
    },
}


def faq(question: str, answer: str) -> dict[str, str]:
    return {"q": question, "a": answer}


HUB = {
    "path": "/areas-we-serve/",
    "title": "Areas We Serve | MillerBilt Cabinetry in Landrum and Charleston",
    "description": "MillerBilt Cabinetry serves Upstate SC and Western NC from Landrum, and Charleston and the Lowcountry from Charleston. Meetings by appointment.",
    "h1": "From Kiawah to Asheville, with two showrooms.",
    "eyebrow": "Areas we serve",
    "lede": "The same cabinetry team meets clients in Landrum and in Charleston. Use this page to find the showroom, director, and local pages that match where you live or build.",
    "hero": PHOTOS["landrum_hero"],
    "og_image": PHOTOS["landrum_hero"],
}

LANDRUM_PAGE = {
    "path": "/landrum-sc/",
    "kind": "showroom",
    "hub": "landrum",
    "title": "Landrum Showroom | MillerBilt Cabinetry",
    "description": "Visit MillerBilt Cabinetry in Landrum at 106 E. Rutherford St. See the showroom kitchen, meet Michael Holladay, and schedule a cabinetry appointment.",
    "h1": "MillerBilt Cabinetry Landrum Showroom",
    "eyebrow": "Landrum, South Carolina",
    "lede": "The Landrum showroom sits inside Foothills Amish Furniture at 106 E. Rutherford St. Meetings are by appointment. Michael Holladay, Director of Cabinetry in Landrum, helps clients choose cabinets for homes and workplaces across Upstate SC and Western NC.",
    "hero": PHOTOS["landrum_hero"],
    "gallery": [PHOTOS["landrum_range"], PHOTOS["landrum_island"], PHOTOS["landrum_side"], PHOTOS["sage_kitchen"]],
    "og_image": PHOTOS["landrum_hero"],
    "sections": [
        {
            "h2": "A working kitchen you can walk through",
            "ps": [
                "The Landrum showroom kitchen is the first room many clients remember: sage green cabinets, a dark patterned tin ceiling, brass pendant lights, and a wood island with three stools. Closer photographs show the wood-paneled island, the long green range wall with an integrated refrigerator, and the black curved hood over the range.",
                "This is a cabinetry showroom, not a furniture sales floor. The visit is for door styles, finish samples, hardware, and a conversation about how the rooms in your house should work together. Judson Miller owns MillerBilt Cabinetry in Landrum and Charleston, and he also owns Foothills Amish Furniture, which is the Landrum building that houses this showroom.",
            ],
        },
        {
            "h2": "Who you will meet in Landrum",
            "ps": [
                "Michael Holladay is Director of Cabinetry in Landrum. He brings more than 25 years of experience and a keen eye for craftsmanship. His role is to help clients choose cabinetry that fits the room, the series, and the way the household lives.",
                "If you would rather talk first, call (864) 457-1164. Sunday is closed. Monday to Saturday hours are 10 a.m. to 5 p.m., and meetings are by appointment so the team can give the drawings and samples the time they need.",
            ],
        },
        {
            "h2": "Upstate SC and Western NC coverage",
            "ps": [
                "Landrum sits on the North Carolina line, which is why this showroom is the practical meeting place for Greenville, Spartanburg, Tryon, Hendersonville, Asheville, Lake Lure, and The Cliffs communities. The work itself is the same full custom cabinetry offered in Charleston: kitchens, baths, mudrooms, laundry, closets, built-ins, bars, media walls, and workplace millwork.",
                "Bridgeman Builders is the recommended contractor for new home builds and large remodel projects in the South Carolina Upstate and in North Carolina. MillerBilt still measures, draws, coordinates, and installs with its own team.",
            ],
        },
    ],
    "faqs": [
        faq("Where is the MillerBilt Landrum showroom?", "Inside Foothills Amish Furniture at 106 E. Rutherford St, Landrum, SC 29356."),
        faq("How do I schedule a Landrum appointment?", "Use Michael Holladay's booking page, or call (864) 457-1164. Meetings are by appointment."),
        faq("What are the Landrum hours?", "Monday to Saturday, 10 a.m. to 5 p.m. Sunday closed."),
        faq("Which areas does the Landrum showroom serve?", "Upstate South Carolina and Western North Carolina, including Greenville, Spartanburg, Tryon, Hendersonville, Asheville, Lake Lure, and The Cliffs communities."),
        faq("Does MillerBilt install the cabinets?", "Yes. MillerBilt's own installers handle delivery and installation on site."),
    ],
}

CHARLESTON_PAGE = {
    "path": "/charleston-sc/",
    "kind": "showroom",
    "hub": "charleston",
    "title": "Charleston Showroom | MillerBilt Cabinetry",
    "description": "MillerBilt Cabinetry Charleston is by appointment only at 1750 Sam Rittenberg Blvd. Meet Lauren Manzin and plan Lowcountry cabinetry.",
    "h1": "MillerBilt Cabinetry Charleston Showroom",
    "eyebrow": "Charleston, South Carolina",
    "lede": "The Charleston showroom is by appointment only. It is located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd. Lauren Manzin, Director of Cabinetry in Charleston, guides Lowcountry clients through custom cabinets for kitchens, homes, and workplaces.",
    "hero": PHOTOS["charleston_hero"],
    "gallery": [PHOTOS["charleston_island"], PHOTOS["charleston_angle"], PHOTOS["charleston_sink"], PHOTOS["snowy_wide"]],
    "og_image": PHOTOS["charleston_hero"],
    "sections": [
        {
            "h2": "A Lowcountry showroom kitchen, seen by appointment",
            "ps": [
                "The Charleston showroom kitchen uses white cabinets, brass hardware, a metal range hood with brass straps, and a blue-gray island. Other photographs show the waterfall butcher-block end, the apron-front sink, and the glass-front uppers. Finish samples read differently in coastal light than they do on a screen, which is why the appointment matters.",
                "This space is the MillerBilt cabinetry team's showroom within Charleston Amish Furniture. It is not ownership of that furniture store. Judson Miller owns MillerBilt Cabinetry in Landrum and Charleston, and Foothills Amish Furniture. The Charleston cabinetry visit is for cabinets, drawings, and samples.",
            ],
        },
        {
            "h2": "Who you will meet in Charleston",
            "ps": [
                "Lauren Manzin leads MillerBilt Cabinetry in Charleston. Her background in home design informs the way she guides clients through the custom cabinet process. Away from work, she enjoys time with her husband and two children.",
                "Call (843) 371-4636 if you would rather talk first. Monday to Saturday hours are 10 a.m. to 6 p.m. Sunday is closed. Because meetings are by appointment, the team can set aside time for layouts, series choices, and the rooms beyond the kitchen.",
            ],
        },
        {
            "h2": "Charleston and Lowcountry coverage",
            "ps": [
                "From this showroom the team serves Charleston, Mount Pleasant, Kiawah Island, Daniel Island, Sullivan's Island, Isle of Palms, and Summerville. Installed work on the MillerBilt site includes Snowy Egret in Kiawah: a green kitchen, blue baths and laundry, a white pantry, cane-front built-ins, and a covered outdoor grill.",
                "Vintage Homes is the premier Lowcountry builder MillerBilt recommends for custom homes and renovations in the greater Charleston area. Cabinetry still runs through MillerBilt measure, project management, and installation.",
            ],
        },
    ],
    "faqs": [
        faq("Where is the MillerBilt Charleston showroom?", "Located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd, Charleston, SC 29407."),
        faq("Is the Charleston showroom appointment only?", "Yes. Meetings are by appointment. Call (843) 371-4636 or use Lauren Manzin's booking page."),
        faq("What are the Charleston hours?", "Monday to Saturday, 10 a.m. to 6 p.m. Sunday closed."),
        faq("Which Lowcountry areas does Charleston serve?", "Charleston, Mount Pleasant, Kiawah Island, Daniel Island, Sullivan's Island, Isle of Palms, and Summerville."),
        faq("Can I see Lowcountry installed work?", "Yes. The Snowy Egret project in Kiawah is photographed on the MillerBilt site, including the green kitchen, baths, pantry, built-ins, and outdoor grill."),
    ],
}

AREA_PAGES = [
    {
        "path": "/greenville-sc/",
        "kind": "area",
        "hub": "landrum",
        "place": "Greenville, SC",
        "title": "Custom Cabinets in Greenville, SC | MillerBilt Cabinetry",
        "description": "Custom Amish-made cabinets for Greenville, SC kitchens, homes, and workplaces. Meet the Landrum team with Michael Holladay by appointment.",
        "h1": "Custom cabinetry for Greenville, SC",
        "eyebrow": "Greenville, South Carolina",
        "lede": "Greenville kitchens often have to work as hard as the rest of a busy Upstate house: weekday cooking, guests downtown, and a remodel that has to stay coordinated. MillerBilt builds full custom Amish-made cabinets for those rooms, then meets Greenville clients at the Landrum showroom.",
        "hero": PHOTOS["sage_kitchen"],
        "gallery": [PHOTOS["landrum_hero"], PHOTOS["white_kitchen"], PHOTOS["landrum_range"]],
        "og_image": PHOTOS["sage_kitchen"],
        "sections": [
            {
                "h2": "Cabinets planned for Greenville houses, not a catalog box",
                "ps": [
                    "A Greenville project may be a downtown remodel, a neighborhood kitchen that needs a harder working island, or a new house with a scullery, pantry, and mudroom that should share one finish plan. MillerBilt starts with on-site measurements, layouts, and cabinet drawings so the work fits the room and the client's plans.",
                    "The same woods, stains, and hardware can run from the kitchen to baths, laundry, closets, and built-ins. Workplace rooms are part of the offer too: private offices, conference and reception, break rooms, and millwork for retail, clinic, and hospitality interiors.",
                ],
            },
            {
                "h2": "Why Greenville clients meet in Landrum",
                "ps": [
                    "The Landrum showroom is the Upstate meeting place. It is inside Foothills Amish Furniture at 106 E. Rutherford St, with the sage green showroom kitchen on display. Michael Holladay is Director of Cabinetry in Landrum. Meetings are by appointment, Monday to Saturday, 10 a.m. to 5 p.m.",
                    "Greenville is close enough that many clients treat the Landrum visit as a focused working session: series choice, finish samples in real light, and a first pass at how the kitchen relates to the rest of the house. After that, MillerBilt manages timeline, scope, and permitting from order through delivery, and its own installers set the cabinets.",
                ],
            },
            {
                "h2": "Series, samples, and the rest of the house",
                "ps": [
                    "Value, Signature, and Designer are the three series. The team helps clients choose in the showroom. Signature has an optional $2,000 hardware allowance, and Designer has an optional $3,000 hardware allowance. Those allowances are not included in the cabinet price.",
                    "For new home builds and large remodel projects in the South Carolina Upstate, Bridgeman Builders is the recommended contractor. Cabinetry still stays with MillerBilt from measure to install.",
                ],
            },
        ],
        "faqs": [
            faq("Does MillerBilt serve Greenville, SC?", "Yes. Greenville clients meet the Landrum team and can schedule with Michael Holladay."),
            faq("Where do Greenville clients see samples?", "At the Landrum showroom, 106 E. Rutherford St, Landrum, SC 29356, by appointment."),
            faq("What can MillerBilt build for a Greenville home?", "Kitchens, baths and vanities, mudrooms, laundry, closets, built-ins, bars, media walls, and workplace millwork."),
            faq("How do I book a Greenville consultation?", "Use the Landrum booking page for Michael Holladay, or call (864) 457-1164."),
        ],
    },
    {
        "path": "/spartanburg-sc/",
        "kind": "area",
        "hub": "landrum",
        "place": "Spartanburg, SC",
        "title": "Custom Cabinets in Spartanburg, SC | MillerBilt Cabinetry",
        "description": "MillerBilt Cabinetry builds custom Amish-made cabinets for Spartanburg, SC. Visit the nearby Landrum showroom and schedule with Michael Holladay.",
        "h1": "Custom cabinetry for Spartanburg, SC",
        "eyebrow": "Spartanburg, South Carolina",
        "lede": "Spartanburg sits in the same Upstate corridor as Landrum, so a cabinetry appointment does not have to mean a long coastal drive. MillerBilt builds full custom cabinets for Spartanburg kitchens, whole-house millwork, and workplaces, with samples at the Landrum showroom.",
        "hero": PHOTOS["landrum_range"],
        "gallery": [PHOTOS["landrum_hero"], PHOTOS["landrum_island"], PHOTOS["white_kitchen"]],
        "og_image": PHOTOS["landrum_range"],
        "sections": [
            {
                "h2": "A nearby showroom for Spartanburg projects",
                "ps": [
                    "Landrum is north of Spartanburg, close enough that clients can see door styles, stains, and the showroom kitchen in one appointment. The kitchen on display uses sage green cabinets, a wood island, and a dark patterned tin ceiling. Those photographs are of the Landrum showroom, not a Spartanburg job site.",
                    "Spartanburg houses range from older rooms with tight walls to newer plans with larger islands and pantry walls. Full custom cabinets matter when a stock box run would leave fillers, awkward appliance panels, or a kitchen that cannot match the laundry and mudroom.",
                ],
            },
            {
                "h2": "From first measure to Spartanburg install",
                "ps": [
                    "MillerBilt measures on site, prepares layouts and cabinet drawings, and keeps one point of contact for timeline, scope, and permitting from order through delivery. Installation is handled by MillerBilt's own installers.",
                    "Michael Holladay is the Landrum director clients meet. Call (864) 457-1164 or use his booking page. The showroom is open Monday to Saturday, 10 a.m. to 5 p.m., by appointment. Sunday is closed.",
                ],
            },
            {
                "h2": "Kitchens first, then the rooms that have to match",
                "ps": [
                    "Most Spartanburg conversations start with the kitchen: perimeter runs, islands, pantries, and appliance panels. The useful next step is the rest of the house. Baths, mudrooms, laundry, closets, and built-ins look finished when they share the kitchen's woods and hardware.",
                    "If the project is a new build or a large remodel in the Upstate, Bridgeman Builders is the recommended contractor. MillerBilt remains the cabinetry team.",
                ],
            },
        ],
        "faqs": [
            faq("Is there a MillerBilt showroom near Spartanburg?", "Yes. Spartanburg clients use the Landrum showroom at 106 E. Rutherford St, Landrum, SC 29356."),
            faq("Who helps Spartanburg clients choose cabinets?", "Michael Holladay, Director of Cabinetry in Landrum."),
            faq("Are Spartanburg meetings by appointment?", "Yes. Call (864) 457-1164 or book with Michael Holladay."),
            faq("Does MillerBilt only build kitchens in Spartanburg?", "No. The team also builds baths, mudrooms, laundry, closets, built-ins, bars, media walls, and workplace millwork."),
        ],
    },
    {
        "path": "/asheville-nc/",
        "kind": "area",
        "hub": "landrum",
        "place": "Asheville, NC",
        "title": "Custom Cabinets in Asheville, NC | MillerBilt Cabinetry",
        "description": "Custom Amish-made cabinets for Asheville, NC homes and workplaces. MillerBilt serves Western NC from the Landrum showroom by appointment.",
        "h1": "Custom cabinetry for Asheville, NC",
        "eyebrow": "Asheville, North Carolina",
        "lede": "MillerBilt's own homepage describes the work as running from Kiawah to Asheville. For Asheville and the rest of Western NC, the meeting place is the Landrum showroom, just south of the state line, with Michael Holladay leading cabinetry appointments.",
        "hero": PHOTOS["landrum_hero"],
        "gallery": [PHOTOS["sage_kitchen"], PHOTOS["landrum_range"], PHOTOS["white_kitchen"]],
        "og_image": PHOTOS["landrum_hero"],
        "sections": [
            {
                "h2": "Western NC rooms, planned from Landrum",
                "ps": [
                    "Asheville houses often mix mountain light, older plaster walls, and kitchens that have to store more than a weekend kitchen. Full custom cabinets let the drawings follow the room instead of forcing the room to follow a stock width.",
                    "The Landrum showroom is the practical place to see finishes. Clients can compare paint and stain samples, look at the sage green showroom kitchen, and talk through Value, Signature, or Designer before drawings go further. Meetings are by appointment.",
                ],
            },
            {
                "h2": "What Asheville clients can ask for",
                "ps": [
                    "MillerBilt builds kitchens, baths and vanities, mudrooms, laundry, closets, built-ins, bars, and media walls. Workplace millwork is available for offices, reception, break rooms, and retail, clinic, or hospitality interiors under one finish plan.",
                    "The process stays the same as in South Carolina: measure and design, manage the project, then install with MillerBilt's own team. Bridgeman Builders is the recommended contractor for new home builds and large remodels in North Carolina.",
                ],
            },
            {
                "h2": "A note on mountain light and finish samples",
                "ps": [
                    "Finish samples are worth seeing in your own light. Oak, maple, cherry, hickory, and walnut each bring different grain. The Landrum appointment is the chance to look at those choices beside the showroom kitchen rather than only on a phone.",
                    "Call (864) 457-1164 or book with Michael Holladay. Landrum hours are Monday to Saturday, 10 a.m. to 5 p.m. Sunday closed.",
                ],
            },
        ],
        "faqs": [
            faq("Does MillerBilt serve Asheville, NC?", "Yes. Asheville is part of the Kiawah to Asheville service area. Western NC clients meet in Landrum."),
            faq("Where is the closest MillerBilt showroom to Asheville?", "The Landrum showroom at 106 E. Rutherford St, Landrum, SC 29356."),
            faq("Who books Asheville cabinetry appointments?", "Michael Holladay, Director of Cabinetry in Landrum."),
            faq("Can MillerBilt match cabinets throughout an Asheville house?", "Yes. The same woods, stains, and hardware can run from the kitchen to the last closet."),
        ],
    },
    {
        "path": "/hendersonville-nc/",
        "kind": "area",
        "hub": "landrum",
        "place": "Hendersonville, NC",
        "title": "Custom Cabinets in Hendersonville, NC | MillerBilt Cabinetry",
        "description": "Custom Amish-made cabinets for Hendersonville, NC. Meet MillerBilt in Landrum with Michael Holladay and plan kitchens, baths, and built-ins.",
        "h1": "Custom cabinetry for Hendersonville, NC",
        "eyebrow": "Hendersonville, North Carolina",
        "lede": "Hendersonville sits between Asheville and the South Carolina line, which makes the Landrum showroom a natural stop for cabinetry samples. MillerBilt builds full custom Amish-made cabinets for Hendersonville kitchens and the rooms that should match them.",
        "hero": PHOTOS["white_kitchen"],
        "gallery": [PHOTOS["landrum_hero"], PHOTOS["landrum_island"], PHOTOS["sage_kitchen"]],
        "og_image": PHOTOS["white_kitchen"],
        "sections": [
            {
                "h2": "Hendersonville kitchens that have to live well every day",
                "ps": [
                    "Many Hendersonville projects are everyday houses: a kitchen that needs better storage, a bath vanity that should feel finished, or a mudroom that collects mountain gear. Custom cabinets help when the wall is not a standard run, or when the island has to seat people and still leave a clear work aisle.",
                    "MillerBilt measures on site and draws the cabinets to the room. The Landrum showroom is where clients compare series and finishes. The white kitchen photographs on this page show installed MillerBilt work, not a Hendersonville address.",
                ],
            },
            {
                "h2": "One team from Landrum to the job site",
                "ps": [
                    "Michael Holladay leads cabinetry in Landrum. After the appointment, MillerBilt keeps one point of contact for timeline, scope, and permitting, then installs with its own crew. That matters in Hendersonville, where a remodel still has to land cleanly in an occupied house.",
                    "Hours in Landrum are Monday to Saturday, 10 a.m. to 5 p.m. Sunday closed. Meetings by appointment. Call (864) 457-1164.",
                ],
            },
            {
                "h2": "Beyond the kitchen",
                "ps": [
                    "Hendersonville clients can carry the kitchen finish into laundry, closets, built-ins, and a bar or media wall. Workplace millwork is available when a local office or shop needs the same standard of fit.",
                    "For new homes and large remodels in North Carolina, Bridgeman Builders is the recommended contractor. Cabinetry remains a MillerBilt scope.",
                ],
            },
        ],
        "faqs": [
            faq("Does MillerBilt work in Hendersonville, NC?", "Yes. Hendersonville clients meet the Landrum team."),
            faq("Where can I see MillerBilt samples near Hendersonville?", "At the Landrum showroom, 106 E. Rutherford St, by appointment."),
            faq("How do I schedule from Hendersonville?", "Book with Michael Holladay or call (864) 457-1164."),
            faq("Does MillerBilt install in Hendersonville?", "Yes. MillerBilt's own installers handle delivery and installation on site."),
        ],
    },
    {
        "path": "/tryon-nc/",
        "kind": "area",
        "hub": "landrum",
        "place": "Tryon, NC",
        "title": "Custom Cabinets in Tryon, NC | MillerBilt Cabinetry",
        "description": "Custom Amish-made cabinets for Tryon, NC. The Landrum showroom is nearby. Schedule with Michael Holladay by appointment.",
        "h1": "Custom cabinetry for Tryon, NC",
        "eyebrow": "Tryon, North Carolina",
        "lede": "Tryon is a short hop from Landrum, on the North Carolina side of the same ridge country. MillerBilt builds custom Amish-made cabinets for Tryon houses and meets those clients at the Landrum showroom, where the kitchen displays and finish samples are already set.",
        "hero": PHOTOS["landrum_island"],
        "gallery": [PHOTOS["landrum_hero"], PHOTOS["landrum_side"], PHOTOS["sage_kitchen"]],
        "og_image": PHOTOS["landrum_island"],
        "sections": [
            {
                "h2": "A close showroom for Tryon cabinetry",
                "ps": [
                    "Because Landrum and Tryon sit near the same state line, a Tryon client can see the showroom kitchen, open a drawer, and compare hardware without treating the appointment as a day trip to the coast. The Landrum photographs on this page are the showroom, inside Foothills Amish Furniture.",
                    "Tryon houses often have older rooms, additions, or views that make a stock cabinet layout feel forced. Full custom drawings let the team fit fillers, appliance panels, and storage to the actual walls.",
                ],
            },
            {
                "h2": "Appointments with Michael Holladay",
                "ps": [
                    "Michael Holladay is Director of Cabinetry in Landrum. He helps clients choose cabinetry that fits their style and needs. Meetings are by appointment, Monday to Saturday, 10 a.m. to 5 p.m. Call (864) 457-1164 if you would rather talk first.",
                    "After the visit, MillerBilt measures, manages the project, and installs. The same team can carry a Tryon kitchen into baths, laundry, and built-ins so the house feels considered rather than pieced together.",
                ],
            },
            {
                "h2": "Craft, samples, and honest limits",
                "ps": [
                    "Amish cabinetry is a tradition of workshop-made work, not one universal construction standard. Wood choice, fit, hardware, and finish all deserve a closer look. Ask which woods and construction details are available in the series you are considering.",
                    "MillerBilt does not publish a price list, lead time, or warranty on this site. Those conversations happen with the team, using the drawings for your rooms.",
                ],
            },
        ],
        "faqs": [
            faq("Is MillerBilt close to Tryon, NC?", "Yes. Tryon clients use the Landrum showroom at 106 E. Rutherford St, Landrum, SC."),
            faq("Who should Tryon clients book with?", "Michael Holladay, Director of Cabinetry in Landrum."),
            faq("Are Tryon meetings by appointment?", "Yes. The Landrum showroom is open Monday to Saturday, 10 a.m. to 5 p.m., by appointment."),
            faq("Can Tryon projects include more than a kitchen?", "Yes. Baths, mudrooms, laundry, closets, built-ins, bars, and media walls are part of the work."),
        ],
    },
    {
        "path": "/lake-lure-nc/",
        "kind": "area",
        "hub": "landrum",
        "place": "Lake Lure and The Cliffs",
        "title": "Custom Cabinets for Lake Lure and The Cliffs | MillerBilt",
        "description": "Custom Amish-made cabinets for Lake Lure and The Cliffs communities in NC and SC. Meet MillerBilt in Landrum with Michael Holladay.",
        "h1": "Custom cabinetry for Lake Lure and The Cliffs",
        "eyebrow": "Lake Lure and The Cliffs",
        "lede": "Lake houses and mountain communities around Lake Lure and The Cliffs ask more of cabinetry than a simple kitchen swap. Rooms have to handle guests, gear, and long views. MillerBilt builds full custom cabinets for those houses and meets clients at the Landrum showroom.",
        "hero": PHOTOS["sage_kitchen"],
        "gallery": [PHOTOS["landrum_hero"], PHOTOS["hobcaw"], PHOTOS["landrum_range"]],
        "og_image": PHOTOS["sage_kitchen"],
        "sections": [
            {
                "h2": "Cabinets for lake and mountain houses",
                "ps": [
                    "A Lake Lure or Cliffs kitchen often has to serve a full-time household and a house that fills up on weekends. Islands, pantries, appliance panels, and a hard-working mudroom matter. So do baths, bunk or guest storage, and built-ins that keep the main rooms calm.",
                    "The Cliffs communities span the North Carolina and South Carolina mountains. This page treats them as one service area because clients in those communities use the same Landrum showroom and the same director, Michael Holladay. The photographs here are MillerBilt showroom and project images, not a claim that a named Cliffs house is pictured.",
                ],
            },
            {
                "h2": "Why Landrum is the meeting place",
                "ps": [
                    "Landrum sits on the approach between the Upstate and Western NC. Clients can review the sage green showroom kitchen, compare series, and look at finish samples in person. Meetings are by appointment, Monday to Saturday, 10 a.m. to 5 p.m.",
                    "The Hobcaw photographs on this page show a finished MillerBilt kitchen with a ribbed wood island and a home bar. They are included as examples of kitchen and bar millwork, not as a Lake Lure project credit.",
                ],
            },
            {
                "h2": "Measure, manage, install",
                "ps": [
                    "Mountain and lake houses still need accurate field measurements. MillerBilt takes those measurements, prepares layouts and drawings, manages timeline and scope, and installs with its own team.",
                    "Bridgeman Builders is the recommended contractor for new home builds and large remodels in the South Carolina Upstate and in North Carolina. Call (864) 457-1164 or book with Michael Holladay to start a cabinetry conversation.",
                ],
            },
        ],
        "faqs": [
            faq("Does MillerBilt serve Lake Lure and The Cliffs?", "Yes. Those communities are served from the Landrum showroom."),
            faq("Where do Lake Lure clients see samples?", "At 106 E. Rutherford St, Landrum, SC 29356, by appointment."),
            faq("Who books appointments for this area?", "Michael Holladay, Director of Cabinetry in Landrum."),
            faq("Can cabinetry cover more than the kitchen in a lake house?", "Yes. Baths, mudrooms, laundry, closets, built-ins, bars, and media walls can share the kitchen finish plan."),
        ],
    },
    {
        "path": "/mount-pleasant-sc/",
        "kind": "area",
        "hub": "charleston",
        "place": "Mount Pleasant, SC",
        "title": "Custom Cabinets in Mount Pleasant, SC | MillerBilt Cabinetry",
        "description": "Custom Amish-made cabinets for Mount Pleasant, SC. Meet Lauren Manzin at the Charleston showroom by appointment for kitchens, baths, and built-ins.",
        "h1": "Custom cabinetry for Mount Pleasant, SC",
        "eyebrow": "Mount Pleasant, South Carolina",
        "lede": "Mount Pleasant kitchens have to live with coastal light, busy family schedules, and houses that often open toward the water or a courtyard. MillerBilt builds full custom Amish-made cabinets for those rooms and meets Mount Pleasant clients at the Charleston showroom, by appointment.",
        "hero": PHOTOS["charleston_hero"],
        "gallery": [PHOTOS["charleston_island"], PHOTOS["snowy_wide"], PHOTOS["white_kitchen"]],
        "og_image": PHOTOS["charleston_hero"],
        "sections": [
            {
                "h2": "Lowcountry rooms, planned in Charleston",
                "ps": [
                    "Mount Pleasant projects often start with the kitchen and then move quickly to the rest of the house: a scullery, a hard-working pantry, baths, laundry, and built-ins that should share one finish. Custom cabinets let the drawings follow the plan instead of leaving a filler strip where a window or slider wants a cleaner line.",
                    "The Charleston showroom kitchen, with white cabinets, brass hardware, and a blue-gray island, is the place to see those choices in person. The showroom is located independently inside Charleston Amish Furniture. It is the MillerBilt cabinetry team's space, not ownership of that furniture store.",
                ],
            },
            {
                "h2": "Lauren Manzin and appointment visits",
                "ps": [
                    "Lauren Manzin leads MillerBilt Cabinetry in Charleston. Her background in home design informs the way she guides clients through series, layout, and the rooms beyond the kitchen. Meetings are by appointment. Call (843) 371-4636 or use her booking page.",
                    "Charleston hours are Monday to Saturday, 10 a.m. to 6 p.m. Sunday closed. Vintage Homes is the premier Lowcountry builder MillerBilt recommends for custom homes and renovations in the greater Charleston area.",
                ],
            },
            {
                "h2": "Installed Lowcountry work nearby",
                "ps": [
                    "Snowy Egret in Kiawah is the named Lowcountry project on the MillerBilt site: a green kitchen, blue baths and laundry, a white pantry, cane-front built-ins, and a covered outdoor grill. Mount Pleasant clients can use those photographs to talk about finish, storage, and how a whole house can share one cabinetry language.",
                    "MillerBilt measures on site, manages the project, and installs with its own team.",
                ],
            },
        ],
        "faqs": [
            faq("Does MillerBilt serve Mount Pleasant, SC?", "Yes. Mount Pleasant clients meet at the Charleston showroom."),
            faq("Where is the Charleston showroom?", "1750 Sam Rittenberg Blvd, Charleston, SC 29407, independently inside Charleston Amish Furniture."),
            faq("Who books Mount Pleasant appointments?", "Lauren Manzin, Director of Cabinetry in Charleston."),
            faq("Are Charleston meetings by appointment?", "Yes. Call (843) 371-4636 or use Lauren Manzin's booking page."),
        ],
    },
    {
        "path": "/kiawah-island-sc/",
        "kind": "area",
        "hub": "charleston",
        "place": "Kiawah Island, SC",
        "title": "Custom Cabinets on Kiawah Island, SC | MillerBilt Cabinetry",
        "description": "See Snowy Egret, a MillerBilt cabinetry project on Kiawah Island, and schedule Lowcountry cabinets with Lauren Manzin in Charleston.",
        "h1": "Custom cabinetry for Kiawah Island, SC",
        "eyebrow": "Kiawah Island, South Carolina",
        "lede": "Kiawah is already part of the MillerBilt story. The Snowy Egret project on Kiawah shows a green kitchen, blue baths and laundry, a white pantry, cane-front built-ins, and a covered outdoor grill. Clients planning Kiawah cabinets meet the Charleston team by appointment.",
        "hero": PHOTOS["snowy_wide"],
        "gallery": [
            PHOTOS["snowy_range"],
            PHOTOS["snowy_center"],
            PHOTOS["snowy_long"],
            PHOTOS["snowy_bath"],
            PHOTOS["snowy_grill"],
            PHOTOS["charleston_hero"],
        ],
        "og_image": PHOTOS["snowy_wide"],
        "sections": [
            {
                "h2": "Snowy Egret, photographed on Kiawah",
                "ps": [
                    "The Snowy Egret kitchen uses green perimeter cabinets, a white marble island, and a black-and-brass hood. Other rooms in the same project include blue vanities, a blue laundry, smaller white baths, white sink cabinetry, glass-front storage, cane-front plate cabinets, green display shelves, a covered grill with wood base cabinets, and a paneled media wall.",
                    "Those photographs are the reason this page can be specific. Kiawah clients can look at real MillerBilt rooms from the island, then sit with Lauren Manzin in Charleston to talk about what their own house needs. The Charleston showroom is by appointment only.",
                ],
            },
            {
                "h2": "Island houses and a whole-house finish plan",
                "ps": [
                    "Kiawah homes often ask the kitchen, baths, pantry, and outdoor cooking area to feel related. Snowy Egret is useful because it shows that range in one project, not only a single hero kitchen. Custom cabinets make that consistency possible when rooms have different light, storage, and traffic.",
                    "MillerBilt still follows the same process: on-site measurements, layouts, and drawings; one point of contact for timeline, scope, and permitting; installation by MillerBilt's own team.",
                ],
            },
            {
                "h2": "Meet in Charleston, build for Kiawah",
                "ps": [
                    "The Charleston showroom is at 1750 Sam Rittenberg Blvd, located independently inside Charleston Amish Furniture. Lauren Manzin is Director of Cabinetry in Charleston. Call (843) 371-4636. Monday to Saturday, 10 a.m. to 6 p.m. Sunday closed.",
                    "Vintage Homes is the premier Lowcountry builder MillerBilt recommends for custom homes and renovations in the greater Charleston area, including Kiawah.",
                ],
            },
        ],
        "faqs": [
            faq("Has MillerBilt completed cabinetry on Kiawah Island?", "Yes. Snowy Egret in Kiawah is photographed on the MillerBilt site, including the kitchen, baths, pantry, built-ins, and outdoor grill."),
            faq("Where do Kiawah clients meet the cabinetry team?", "At the Charleston showroom, 1750 Sam Rittenberg Blvd, by appointment."),
            faq("Who books Kiawah consultations?", "Lauren Manzin, Director of Cabinetry in Charleston."),
            faq("Can I see the Snowy Egret photographs?", "Yes. This page and the MillerBilt homepage gallery include the Kiawah project photographs."),
        ],
    },
    {
        "path": "/daniel-island-sc/",
        "kind": "area",
        "hub": "charleston",
        "place": "Daniel Island, SC",
        "title": "Custom Cabinets on Daniel Island, SC | MillerBilt Cabinetry",
        "description": "Custom Amish-made cabinets for Daniel Island, SC kitchens, baths, and built-ins. Meet Lauren Manzin at the Charleston showroom by appointment.",
        "h1": "Custom cabinetry for Daniel Island, SC",
        "eyebrow": "Daniel Island, South Carolina",
        "lede": "Daniel Island houses often have open main floors, a kitchen that faces the living rooms, and storage that has to look intentional. MillerBilt builds full custom Amish-made cabinets for those plans and meets Daniel Island clients at the Charleston showroom by appointment.",
        "hero": PHOTOS["charleston_island"],
        "gallery": [PHOTOS["charleston_hero"], PHOTOS["snowy_center"], PHOTOS["white_kitchen"]],
        "og_image": PHOTOS["charleston_island"],
        "sections": [
            {
                "h2": "Open plans need quieter cabinetry",
                "ps": [
                    "When the kitchen is visible from the rest of the house, door style, hardware, and the island elevation matter as much as storage. Custom cabinets let the team align panels, appliance walls, and a pantry so the room reads as furniture rather than a row of boxes.",
                    "Daniel Island clients can see the Charleston showroom kitchen in person: white cabinets, brass hardware, a metal hood with brass straps, and a blue-gray island. The visit is by appointment.",
                ],
            },
            {
                "h2": "From Charleston samples to a Daniel Island install",
                "ps": [
                    "Lauren Manzin leads the Charleston cabinetry team. After samples and drawings, MillerBilt manages the project and installs with its own crew. The same finish plan can continue into baths, laundry, closets, and a media wall.",
                    "The showroom is located independently inside Charleston Amish Furniture at 1750 Sam Rittenberg Blvd. Call (843) 371-4636. Monday to Saturday, 10 a.m. to 6 p.m. Sunday closed.",
                ],
            },
            {
                "h2": "Lowcountry partners and nearby work",
                "ps": [
                    "Vintage Homes is the recommended Lowcountry builder for custom homes and renovations in the greater Charleston area. Snowy Egret in Kiawah remains the named installed project clients can study for whole-house cabinetry.",
                    "Hardware allowances on Signature and Designer are optional and are not included in the cabinet price. The team helps clients choose the series in the showroom.",
                ],
            },
        ],
        "faqs": [
            faq("Does MillerBilt serve Daniel Island?", "Yes. Daniel Island clients meet at the Charleston showroom."),
            faq("Who is the Charleston cabinetry director?", "Lauren Manzin."),
            faq("Is the Charleston showroom appointment only?", "Yes. Meetings are by appointment."),
            faq("Can Daniel Island projects include built-ins beyond the kitchen?", "Yes. Baths, laundry, closets, built-ins, bars, and media walls are part of the work."),
        ],
    },
    {
        "path": "/sullivans-island-sc/",
        "kind": "area",
        "hub": "charleston",
        "place": "Sullivan's Island and Isle of Palms",
        "title": "Custom Cabinets for Sullivan's Island and Isle of Palms | MillerBilt",
        "description": "Custom Amish-made cabinets for Sullivan's Island and Isle of Palms. Meet Lauren Manzin at the Charleston showroom by appointment.",
        "h1": "Custom cabinetry for Sullivan's Island and Isle of Palms",
        "eyebrow": "Sullivan's Island and Isle of Palms",
        "lede": "Barrier island houses deal with bright coastal light, sand, guests, and rooms that open to porches. MillerBilt builds full custom Amish-made cabinets for Sullivan's Island and Isle of Palms, then meets those clients at the Charleston showroom by appointment.",
        "hero": PHOTOS["snowy_long"],
        "gallery": [PHOTOS["charleston_hero"], PHOTOS["snowy_wide"], PHOTOS["charleston_sink"]],
        "og_image": PHOTOS["snowy_long"],
        "sections": [
            {
                "h2": "Island kitchens, baths, and outdoor rooms",
                "ps": [
                    "Sullivan's Island and Isle of Palms projects often need a kitchen that can cook for a crowd, a mud or beach entry that can take wet gear, and baths that feel as finished as the main rooms. Custom cabinets help when porch doors, low eaves, or older island houses refuse a standard layout.",
                    "The Snowy Egret photographs on this page are from Kiawah, another Lowcountry island project. They show how a green kitchen, pantry, and outdoor grill can belong to one house. They are not photographs of a Sullivan's Island or Isle of Palms address.",
                ],
            },
            {
                "h2": "See finishes in Charleston before the island install",
                "ps": [
                    "Coastal light changes paint and stain. The Charleston showroom appointment is the chance to look at samples beside the white and blue showroom kitchen. Lauren Manzin guides that visit. Meetings are by appointment. Call (843) 371-4636.",
                    "The showroom is at 1750 Sam Rittenberg Blvd, located independently inside Charleston Amish Furniture. Monday to Saturday, 10 a.m. to 6 p.m. Sunday closed.",
                ],
            },
            {
                "h2": "A full cabinetry scope for island houses",
                "ps": [
                    "MillerBilt can carry one finish plan through kitchens, baths, laundry, closets, built-ins, bars, and media walls. Outdoor cooking storage is part of the Snowy Egret example and can be discussed when a house needs it.",
                    "Vintage Homes is the premier Lowcountry builder MillerBilt recommends for custom homes and renovations in the greater Charleston area. Installation is by MillerBilt's own team.",
                ],
            },
        ],
        "faqs": [
            faq("Does MillerBilt serve Sullivan's Island and Isle of Palms?", "Yes. Both islands are served from the Charleston showroom."),
            faq("Where do island clients see samples?", "At 1750 Sam Rittenberg Blvd, Charleston, SC 29407, by appointment."),
            faq("Who books these appointments?", "Lauren Manzin, Director of Cabinetry in Charleston."),
            faq("Are the green kitchen photos from Sullivan's Island?", "No. Those photographs are from Snowy Egret in Kiawah, another Lowcountry island project."),
        ],
    },
    {
        "path": "/summerville-sc/",
        "kind": "area",
        "hub": "charleston",
        "place": "Summerville, SC",
        "title": "Custom Cabinets in Summerville, SC | MillerBilt Cabinetry",
        "description": "Custom Amish-made cabinets for Summerville, SC. Meet Lauren Manzin at the Charleston showroom by appointment for kitchens, baths, and built-ins.",
        "h1": "Custom cabinetry for Summerville, SC",
        "eyebrow": "Summerville, South Carolina",
        "lede": "Summerville sits inland from Charleston, with established neighborhoods, newer subdivisions, and houses that still want Lowcountry cabinetry without a downtown showroom visit every week. MillerBilt builds full custom cabinets for Summerville and meets clients in Charleston by appointment.",
        "hero": PHOTOS["white_kitchen"],
        "gallery": [PHOTOS["charleston_hero"], PHOTOS["charleston_island"], PHOTOS["snowy_range"]],
        "og_image": PHOTOS["white_kitchen"],
        "sections": [
            {
                "h2": "Summerville kitchens that have to work on a Tuesday",
                "ps": [
                    "Many Summerville projects are family houses: a kitchen that needs a better island, a pantry that can take a warehouse run, a mudroom off the garage, and a laundry that should not feel like an afterthought. Custom cabinets let those rooms share one finish instead of mixing leftover stock pieces.",
                    "The white kitchen photographs on this page show installed MillerBilt work. They are not labeled as a Summerville address. The Charleston showroom photographs show the kitchen clients can visit by appointment.",
                ],
            },
            {
                "h2": "Charleston appointments for Summerville clients",
                "ps": [
                    "Lauren Manzin leads MillerBilt Cabinetry in Charleston. Summerville clients can book with her, see samples, and talk through Value, Signature, or Designer. Call (843) 371-4636. The showroom is at 1750 Sam Rittenberg Blvd, independently inside Charleston Amish Furniture.",
                    "Hours are Monday to Saturday, 10 a.m. to 6 p.m. Sunday closed. Meetings by appointment.",
                ],
            },
            {
                "h2": "Measure in Summerville, install with the same team",
                "ps": [
                    "MillerBilt takes on-site measurements in the house, prepares layouts and drawings, manages timeline and scope, and installs with its own crew. That keeps a Summerville remodel from splitting design, ordering, and install across unrelated vendors.",
                    "Vintage Homes is the recommended Lowcountry builder for custom homes and renovations in the greater Charleston area. Cabinetry remains MillerBilt's scope.",
                ],
            },
        ],
        "faqs": [
            faq("Does MillerBilt serve Summerville, SC?", "Yes. Summerville clients meet at the Charleston showroom."),
            faq("Where is the showroom Summerville clients use?", "1750 Sam Rittenberg Blvd, Charleston, SC 29407."),
            faq("How do I schedule from Summerville?", "Book with Lauren Manzin or call (843) 371-4636."),
            faq("Can a Summerville project include laundry and mudroom cabinets?", "Yes. MillerBilt builds kitchens and the rest of the house, including mudrooms, laundry, closets, and built-ins."),
        ],
    },
]

ALL_PAGES = [HUB, LANDRUM_PAGE, CHARLESTON_PAGE, *AREA_PAGES]
