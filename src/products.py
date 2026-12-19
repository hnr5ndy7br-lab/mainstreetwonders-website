"""Shop catalogue for mainstreetwonders.com.

Edit this file to add a product or change a price, then run build.py.
Images: list of (source path, alt text, is_render). The first image is the card image.
"""
from pathlib import Path

HOME = Path.home()
CASTLE = HOME / "Desktop/Castle lamp photos - edited/web 2400px"
SMLAMP = HOME / "Desktop/Lamp photos - edited/web 2400px"
ATLAS = HOME / "claude code/marketing/Main Street Wonders marketing/Park Atlas listing photos"
BLOG = HOME / "claude code/marketing/blog/images"
RAW = Path(__file__).parent / "raw"  # shop photos saved from the Etsy listings

ETSY_SHOP = "https://www.etsy.com/shop/TheMainStreetWonders"
INSTAGRAM = "https://www.instagram.com/mainstreetwonders"

SECTIONS = [
    ("lamps", "Lamps", "Park icons that glow. Each lamp runs on USB and comes with its warm white LED module."),
    ("park-atlas", "Park Atlas", "3D printed park maps, every building raised in relief and framed for the wall."),
    ("countdown", "Trip countdown", "The days until your next trip to the parks, counted down on your desk one cube at a time."),
    ("table-and-shelf", "Coasters & bookends", "Coaster sets with cork backing and a holder, and a bookend for your favourite reads."),
]

PRODUCTS = [
    dict(
        slug="space-mountain-desk-lamp",
        section="lamps",
        name="Space Mountain Desk Lamp",
        seo_title="Space Mountain Desk Lamp, Disneyland Paris Inspired",
        tagline="The greatest lamp in the Universe",
        short="Inspired by Space Mountain at Disneyland Paris: the dome, its rings and the Columbiad cannon, with a warm, textured glow.",
        price="45.00",
        price_note=None,
        etsy="https://www.etsy.com/listing/4599361023/space-mountain-desk-lamp-disney-parks",
        intro=[
            "When Space Mountain opened at Disneyland Paris in 1995 it was De la Terre à la Lune, a ride inspired by Jules Verne, with a giant cannon firing guests at the Moon. This lamp is our tribute to it: the dome, the rings round it and the Columbiad cannon, 3D printed so the light comes through the pattern.",
            "The glow is warm and soft rather than harsh, so it works as a bedside light, a desk lamp or a quiet accent on a shelf.",
        ],
        details=[
            "17 cm wide × 10 cm tall",
            "Warm white LED module included",
            "USB powered, USB-A cable included. Works with a laptop, a wall adapter or a power bank (adapter not included)",
            "3D printed by hand in Lisbon in PLA; small variations in texture are part of the process",
        ],
        care="Wipe gently with a dry cloth. Keep away from direct heat and long spells of direct sunlight. The top details are fragile, so handle it by the base.",
        images=[
            (SMLAMP / "IMG_6162_edit_2400.jpg", "Space Mountain desk lamp glowing warm yellow on a wooden table", False),
            (SMLAMP / "IMG_6161_edit_2400.jpg", "Space Mountain lamp lit next to a Columbiad cannon model", False),
            (SMLAMP / "IMG_6163_edit_2400.jpg", "Side view of the lit Space Mountain lamp", False),
            (SMLAMP / "IMG_6165_edit_2400.jpg", "Space Mountain lamp switched off, showing the white 3D printed dome", False),
            (SMLAMP / "IMG_6166_edit_2400.jpg", "Close view of the glowing Space Mountain lamp", False),
        ],
    ),
    dict(
        slug="sleeping-beauty-castle-lamp",
        section="lamps",
        name="Sleeping Beauty Castle Lamp",
        seo_title="Sleeping Beauty Castle Lamp, Disneyland Paris Inspired",
        tagline="Once upon a time, there was a lamp",
        short="The castle at the end of Main Street in Disneyland Paris, 20 cm tall and lit from inside.",
        price="45.00",
        price_note=None,
        etsy="https://www.etsy.com/listing/4622518401/sleeping-beauty-castle-lamp-3d-printed",
        intro=[
            "The castle at Disneyland Paris is unlike any other: a tall central tower, slender spires and a stone gateway. This lamp is 3D printed in a soft filament, so the light shines through its windows, walls and details.",
            "Lit, it is a night light for a bedside table. Switched off, it is still a castle on your shelf.",
        ],
        details=[
            "20 cm tall × 13.5 cm wide × 12 cm deep",
            "Warm white LED module included",
            "USB powered, USB-A cable included (adapter not included)",
            "3D printed by hand in Lisbon in PLA",
        ],
        care="Wipe gently with a dry cloth. The towers and spires are delicate, so lift it by the base. Keep away from direct heat and strong sunlight.",
        images=[
            (CASTLE / "IMG_6319_edit_2400.jpg", "Sleeping Beauty Castle lamp glowing warm yellow on a dark wooden table", False),
            (CASTLE / "IMG_6322_edit_2400.jpg", "The castle lamp lit, seen from the side", False),
            (CASTLE / "IMG_6319_edit_dimensions_2400.jpg", "Castle lamp dimensions: 20 cm tall, 13.5 cm wide, 12 cm deep", False),
            (CASTLE / "IMG_6327_edit_2400.jpg", "The castle lamp switched off: white 3D printed towers and spires", False),
            (CASTLE / "IMG_6329_edit_2400.jpg", "Close-up of the castle lamp's printed towers and stonework", False),
        ],
    ),
    dict(
        slug="spaceship-earth-desk-lamp",
        section="lamps",
        name="Spaceship Earth Desk Lamp",
        seo_title="Spaceship Earth Desk Lamp, EPCOT Inspired Night Light",
        tagline="A gentle beacon for your home port",
        short="EPCOT's geosphere as a soft, faceted night light. In grey or white.",
        price="45.00",
        price_note=None,
        etsy="https://www.etsy.com/listing/4554463388/spaceship-earth-desk-lamp-epcot-inspired",
        intro=[
            "Spaceship Earth is the sphere at the heart of EPCOT, and one of the most recognisable shapes in any park. This lamp is printed in a soft filament that catches the light through every triangular facet, for a warm glow on a desk, a nightstand or a shelf.",
        ],
        details=[
            "14 cm wide × 14 cm tall",
            "In grey or white",
            "Warm white LED module included",
            "USB powered, USB-A cable included (adapter not included)",
            "3D printed by hand in Lisbon in PLA",
        ],
        care="Wipe gently with a dry or slightly damp cloth. Keep away from direct heat and long spells of direct sunlight.",
        images=[
            (RAW / "se-lamp-1.jpg", "Spaceship Earth desk lamp glowing on a wooden table", False),
            (RAW / "se-lamp-3.jpg", "The Spaceship Earth lamp lit on its three-legged stand", False),
            (RAW / "se-lamp-2.jpg", "The Spaceship Earth lamp switched off, showing its faceted sphere", False),
            (RAW / "se-lamp-4.jpg", "Spaceship Earth lamp as a night light in a dark room", False),
        ],
    ),
    dict(
        slug="euro-disney-coasters",
        section="table-and-shelf",
        name="Euro Disney Coaster Set",
        seo_title="Euro Disney Retro Coaster Set with Holder",
        tagline="Some things deserve a second life",
        short="Five coasters with the globe from the original Euro Disney logo, cork backing and a holder.",
        price="22.00",
        price_note=None,
        etsy="https://www.etsy.com/listing/4574988539/euro-disney-inspired-drink-coasters",
        intro=[
            "Before it was Disneyland Paris it was Euro Disney, and its logo had a globe for the “o”. That grid was on every ticket, every map and every sign. We brought it back, this time to hold your morning coffee instead of your park itinerary.",
            "A quiet tribute: most people won't notice, and those who remember will spot it straight away.",
        ],
        details=[
            "5 coasters, about 10 cm across, in five retro colours",
            "Cork backing on every coaster",
            "Matching holder included",
            "3D printed by hand in Lisbon",
        ],
        care="Wipe with a damp cloth and let them dry before stacking. Not dishwasher safe.",
        images=[
            (RAW / "euro-coasters-1.jpg", "Euro Disney coaster set: globe coasters in five colours with a glass and the holder", False),
            (RAW / "euro-coasters-3.jpg", "Red globe coaster with its cork back and holder", False),
            (RAW / "euro-coasters-4.jpg", "Blue globe coaster with its cork back and holder", False),
            (RAW / "euro-coasters-5.jpg", "Green globe coaster with its cork back and holder", False),
            (RAW / "euro-coasters-2.jpg", "Euro Disney coasters on a desk", False),
        ],
    ),
    dict(
        slug="from-the-earth-to-the-moon-coasters",
        section="table-and-shelf",
        name="From the Earth to the Moon Coaster Set",
        seo_title="From the Earth to the Moon Coasters, Space Mountain Inspired",
        tagline="Between the Earth and the Moon lies the adventure",
        short="Space Mountain at Disneyland Paris seen from above: five coasters and a holder.",
        price="22.00",
        price_note=None,
        etsy="https://www.etsy.com/listing/4590413367/from-the-earth-to-the-moon-coaster-set",
        intro=[
            "Inspired by the Jules Verne adventure at the centre of Discoveryland: the top of Space Mountain, with the cannon launching into a burst of blue, yellow and red. Retro space-age style for a desk, a coffee table or a bar cart.",
            "A small cannon tab on each coaster slots into the holder, so the set stacks neatly.",
        ],
        details=[
            "5 coasters, about 10 cm across",
            "Cork backing on every coaster",
            "Matching holder included",
            "3D printed by hand in Lisbon",
        ],
        care="Wipe with a damp cloth and let them dry before stacking. Not dishwasher safe.",
        images=[
            (RAW / "moon-coasters-3.jpg", "From the Earth to the Moon coasters on a coffee table with a cup of coffee", False),
            (RAW / "moon-coasters-1.jpg", "Five Space Mountain coasters with a glass and the holder", False),
            (RAW / "moon-coasters-2.jpg", "One coaster with its cork back next to the holder", False),
        ],
    ),
    dict(
        slug="park-atlas-walt-disney-world",
        section="park-atlas",
        name="Park Atlas: Walt Disney World",
        seo_title="Walt Disney World 3D Printed Park Maps, The Florida Four",
        tagline="Four parks, one wall, no queues",
        short="Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom, raised in relief and framed.",
        price="35.00",
        price_note="from",
        etsy="https://www.etsy.com/listing/4625585573/walt-disney-world-parks-3d-printed",
        intro=[
            "Remember the walk up Main Street to the castle, a lap of World Showcase, Sunset Boulevard, the bridges to the Tree of Life? The Florida Four puts the Orlando parks on your wall in relief: every building standing up from the ground, every path you walked, every lake cut through to the blue below.",
            "Each map is built from real survey data and printed in Lisbon, one thin layer at a time, for more than 10 hours. The big icons are shaped from lidar scans, tall enough to trace with a fingertip. Pick one park, any two, or all four.",
        ],
        details=[
            "Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom",
            "Black frame, 19.2 × 14.2 cm (the 13 × 18 cm size), to hang or stand on its fold-out stand",
            "A blue base behind the map, so the water shows through",
            "Name plates included",
            "Visible map 16.8 × 11.6 cm; the tallest landmarks stand about 1 cm proud",
            "Printed in five colours of PLA",
        ],
        care="Dust with a soft, dry brush (a make-up brush is perfect). Keep out of strong direct sunlight. A decoration, not a toy.",
        images=[
            (ATLAS / "Park Atlas - Orlando four on the wall.jpg", "Four framed 3D printed relief maps of the Walt Disney World parks on a wall", True),
            (ATLAS / "Park Atlas - Magic Kingdom.jpg", "Framed 3D printed relief map of Magic Kingdom", True),
            (ATLAS / "Park Atlas - EPCOT.jpg", "Framed 3D printed relief map of EPCOT", True),
            (ATLAS / "Park Atlas - Hollywood Studios.jpg", "Framed 3D printed relief map of Hollywood Studios", True),
            (ATLAS / "Park Atlas - Animal Kingdom.jpg", "Framed 3D printed relief map of Animal Kingdom", True),
            (ATLAS / "Park Atlas - what's in the box.jpg", "What's in the box: frame, map, blue base and name plates", True),
        ],
    ),
    dict(
        slug="park-atlas-disneyland-paris",
        section="park-atlas",
        name="Park Atlas: Disneyland Paris",
        seo_title="Disneyland Paris 3D Printed Park Maps, The Paris Pair",
        tagline="Two parks, one esplanade, every path you've walked",
        short="Parc Disneyland and Disney Adventure World, raised in relief and framed.",
        price="35.00",
        price_note="from",
        etsy="https://www.etsy.com/listing/4625611571/disneyland-paris-parks-3d-printed-raised",
        intro=[
            "From the castle at the end of Main Street to the Tower of Terror across the way, the Paris Pair puts both parks on your wall in relief: every building standing up from the ground, every path you walked, every lake and river cut through to the blue below.",
            "The landmarks are shaped from lidar scans and modelled by hand where the scans fall short: the castle, Big Thunder Mountain, the Tower of Terror, the mountain of World of Frozen and Pride Rock. Pick your favourite park, or take the pair.",
        ],
        details=[
            "Parc Disneyland and Disney Adventure World, one or both",
            "Black frame, 19.2 × 14.2 cm (the 13 × 18 cm size), to hang or stand on its fold-out stand",
            "A blue base behind the map, so the water shows through",
            "Name plates included",
            "Visible map 16.8 × 11.6 cm; the tallest landmarks stand about 1 cm proud",
            "Printed in five colours of PLA",
        ],
        care="Dust with a soft, dry brush (a make-up brush is perfect). Keep out of strong direct sunlight. A decoration, not a toy.",
        images=[
            (ATLAS / "Park Atlas - Paris pair on the wall.jpg", "Two framed 3D printed relief maps of the Disneyland Paris parks on a wall", True),
            (BLOG / "park-atlas-parc-disneyland-close-up.jpg", "A real print of the Parc Disneyland map up close, with the castle and Big Thunder Mountain in relief", False),
            (ATLAS / "Park Atlas - Parc Disneyland.jpg", "Framed 3D printed relief map of Parc Disneyland", True),
            (ATLAS / "Park Atlas - Disney Adventure World.jpg", "Framed 3D printed relief map of Disney Adventure World", True),
            (ATLAS / "Park Atlas - Paris close-up - detail.jpg", "Close-up of the map: mountains, rockwork and water cut through to the blue base", True),
            (ATLAS / "Park Atlas - what's in the box.jpg", "What's in the box: frame, map, blue base and name plates", True),
        ],
    ),
    dict(
        slug="days-til-disney-countdown",
        section="countdown",
        listed="2026-12-19",
        name="Days 'til Disney Countdown",
        seo_title="Days 'til Disney Countdown, Disneyland Paris Inspired Trip Countdown",
        tagline="Turn a cube, one day closer",
        short="The Disneyland Paris entrance on your desk, counting down the days to your trip.",
        price="35.00",
        price_note=None,
        etsy="https://www.etsy.com/listing/4644135372/days-til-disney-countdown-disneyland",
        intro=[
            "The countdown starts long before you reach the gates. This one brings the Disneyland Paris entrance to your desk, with its blue lattice sign, gold lettering, little red flags and a row of bulbs.",
            "Set it to the days left until your trip and turn a cube each morning until it's finally time to go. Four number cubes show any count from 0 to 554 days. A star fills each empty place, so 47 days reads ★47 and 7 days reads ★★7, and the 6 turned upside down reads 9.",
            "Want your own words on the sign? Choose Personalised on Etsy and type up to 20 characters, like a name or \"Emma's Disney Trip\". We'll send you a preview before we print it. Personalised orders are made just for you, so they can't be returned.",
        ],
        details=[
            "18.3 cm wide × 11.9 cm tall × 4 cm deep",
            "Four 2.8 cm number cubes, three in the gate and one spare",
            "Counts from 0 to 554 days; the instructions in the box show what's on every cube",
            "Arrives assembled, with the four cubes loose",
            "3D printed by hand in Lisbon in matte PLA, so small layer lines and tiny variations are part of each piece",
        ],
        care="Lift it by the base, as the flags, domes and bulbs are delicate. Dust it with a soft, dry brush and keep it away from direct heat and long hours of direct sunlight.",
        images=[
            (RAW / "countdown-1.jpg", "Days 'til Disney countdown on a wooden desk, the gate showing 128 days", True),
            (RAW / "countdown-2.jpg", "Front view of the gate showing 100 days, with its blue lattice sign and gold lettering", True),
            (RAW / "countdown-3.jpg", "Close-up of the white number cubes reading 128", True),
            (RAW / "countdown-4.jpg", "Close-up of a dome and red flag on top of the gate", True),
            (RAW / "countdown-5.jpg", "The countdown from above on a desk, showing 425 days, with the spare star cube beside it", True),
            (RAW / "countdown-6.jpg", "Countdown size: 18.3 cm wide and 11.9 cm tall, counting from 0 to 554 days with 4 cubes", True),
            (RAW / "countdown-7.jpg", "Personalised countdown with Emma's Disney Trip written on the sign", True),
        ],
    ),
    dict(
        slug="spaceship-earth-bookend",
        section="table-and-shelf",
        name="Spaceship Earth Bookend",
        seo_title="Spaceship Earth Bookend, EPCOT Inspired",
        tagline="Thank the Phoenicians, hold some books",
        short="EPCOT's sphere in faceted relief, holding up your favourite reads.",
        price="20.00",
        price_note=None,
        etsy="https://www.etsy.com/listing/4555201910/spaceship-earth-book-holder-epcot",
        intro=[
            "A small tribute to the ball that started it all. The bookend has the same faceted triangular texture that makes Spaceship Earth recognisable from across the park, and it is as much a sculpture as it is a book holder.",
        ],
        details=[
            "10 cm wide × 15 cm tall",
            "Sold as a single bookend",
            "3D printed by hand in Lisbon in PLA",
        ],
        care="Wipe with a dry or slightly damp cloth. Keep away from direct heat and long spells of direct sunlight.",
        images=[
            (RAW / "se-bookend-1.jpg", "Spaceship Earth bookend holding books on a wooden shelf", False),
            (RAW / "se-bookend-2.jpg", "Front view of the Spaceship Earth bookend", False),
            (RAW / "se-bookend-3.jpg", "Spaceship Earth bookend against a row of books", False),
            (RAW / "se-bookend-4.jpg", "Side view of the bookend showing its flat back plate", False),
        ],
    ),
]

REVIEWS = [
    ("Sarah", "Space Mountain Desk Lamp", "Very fast shipping, beautiful lamp with attention to every detail!"),
    ("Mart", "Spaceship Earth Desk Lamp", "Great quality would certainly buy again"),
    ("Rein", "Euro Disney Coaster Set", "Item was as described, good quality and easy delivery."),
    ("Cathy", "Spaceship Earth Desk Lamp", "Items of great quality and friendly seller"),
]

# Etsy Share & Save links (Shop Manager > share button): Etsy refunds part of the fees on orders that come
# through them, and only through them -- a plain etsy.com link earns nothing. Every "Buy on Etsy" / shop link on
# the site uses these; the plain URLs stay in the structured data for Google. Keys: listing id (int), or "shop".
# Copied from Etsy's own share dialogs (Shop Manager > Share & Save, and each listing's Manage > Share), 2026-12-06.
SHARE_LINKS = {
    "shop": "https://themainstreetwonders.etsy.com",
    4599361023: "https://themainstreetwonders.etsy.com/listing/4599361023/space-mountain-desk-lamp-disney-parks",
    4622518401: "https://themainstreetwonders.etsy.com/listing/4622518401/sleeping-beauty-castle-lamp-3d-printed",
    4554463388: "https://themainstreetwonders.etsy.com/listing/4554463388/spaceship-earth-desk-lamp-epcot-inspired",
    4555201910: "https://themainstreetwonders.etsy.com/listing/4555201910/spaceship-earth-book-holder-epcot",
    4644135372: "https://themainstreetwonders.etsy.com/listing/4644135372/days-til-disney-countdown-disneyland",
    4574988539: "https://themainstreetwonders.etsy.com/listing/4574988539/euro-disney-inspired-drink-coasters",
    4590413367: "https://themainstreetwonders.etsy.com/listing/4590413367/from-the-earth-to-the-moon-coaster-set",
    4625585573: "https://themainstreetwonders.etsy.com/listing/4625585573/walt-disney-world-parks-3d-printed",
    4625611571: "https://themainstreetwonders.etsy.com/listing/4625611571/disneyland-paris-parks-3d-printed-raised",
}
# A listing Etsy's sync adds later gets the same form (all eight above follow it): the shop's own etsy.com subdomain.
SHARE_HOST = "https://themainstreetwonders.etsy.com"

# The current Etsy sale (Etsy's API gives full prices only, so it's set here by hand). The site shows it until `ends`
# (Lisbon time): the build leaves it out after that date, and a script on the page hides it the moment it ends.
# None = no sale.
SALE = dict(name="Black Friday sale", percent=10, ends="2026-11-29T23:59:59+00:00", ends_label="tonight (Sunday 29 November)",
            exclude=["park-atlas-walt-disney-world", "park-atlas-disneyland-paris"],
            banner="Black Friday sale ends tonight: 10% off lamps, coasters and the bookend")

# Website-exclusive promo code (Etsy: Shop Manager > Sales and discounts). While it runs, every Etsy link on the
# site carries ?coupon=CODE, which Etsy keeps through the Share & Save redirect and applies at checkout.
PROMO = dict(code="ENDOFYEAR", percent=5, ends="2026-12-31T23:59:59+00:00", ends_label="31 December")

# Reviews Etsy returns in another language: original text -> (buyer name, English text shown on the site)
REVIEW_OVERRIDES = {
    "Velocissimo nella spedizione, lampada bellissima curata in tutti i dettagli!":
        ("Sarah", "Very fast shipping, beautiful lamp with attention to every detail!"),
    "L'article était conforme à la description et Bernardo s'est montré très réactif en cas de questions ! Merci à lui":
        ("Maxime", "The item matched the description, and Bernardo was very responsive to any questions! Thank you to him!"),
    # English ones, only to put the buyer's first name on them (Etsy's API gives no names)
    "Great seller to deal with!": ("Aileen", "Great seller to deal with!"),
}

FAQ = [
    ("Where do I buy?",
     "Every product is sold through our Etsy shop, so checkout, payment and order tracking are handled by Etsy. Each “Buy on Etsy” button takes you straight to that product's listing."),
    ("Do you ship outside the EU?",
     "Not at the moment. We ship to countries in the European Union from Lisbon, Portugal. Follow @mainstreetwonders on Instagram, as that might change."),
    ("How long does an order take?",
     "Please allow a few business days for your order to be prepared and packed before it ships. You get a tracking number as soon as it's on its way. We ship as quickly as we can, but once a parcel is with the carrier we can't guarantee it will arrive before Christmas, so if it's a present, please order as early as you can."),
    ("How are the lamps powered?",
     "By USB. Each lamp comes with a warm white LED module and a USB-A cable. Plug it into a laptop, a wall adapter or a power bank; the wall adapter isn't included."),
    ("How big is a Park Atlas map?",
     "Each map comes in a black frame of 19.2 × 14.2 cm, with hangers for landscape or portrait and a fold-out stand."),
    ("Are these official Disney products?",
     "No. Every Main Street Wonders piece is an unofficial, fan-made design, not affiliated with, licensed or endorsed by The Walt Disney Company."),
]
