"""SEO copy: per-product extras, category pages, gift guides and the About page.

Facts here come from the Etsy listings and the shop's own notes. Keep claims to what is true of the products.
"""

# ---------------------------------------------------------------- per product
# seo_title: <title> (brand is appended); meta: meta description (~150 chars)
# specs: table rows; gift: who it suits; faq: product questions (also FAQPage schema)
EXTRA = {
    "space-mountain-desk-lamp": dict(
        seo_title="Space Mountain Lamp, Disneyland Paris 3D Printed Night Light",
        meta="A 3D printed Space Mountain lamp inspired by Disneyland Paris: dome, rings and Columbiad cannon with a warm LED glow. USB powered, 17 cm wide. {price:space-mountain-desk-lamp}.",
        specs=[("Size", "17 cm wide × 10 cm tall"), ("Light", "Warm white LED module, included"),
               ("Power", "USB, with a USB-A cable (no wall adapter)"), ("Material", "PLA, 3D printed"),
               ("Handmade in", "Lisbon, Portugal"), ("Ships to", "EU countries, with tracking")],
        gift="For Space Mountain fans, anyone who remembers De la Terre à la Lune, and for a desk or a nightstand that needs a warm glow.",
        faq=[
            ("Which Space Mountain is this lamp based on?",
             "Disneyland Paris. Its Space Mountain is a bronze and gold dome with the Columbiad cannon at its side, very different from the white cones in Florida and California. The lamp has the dome, the rings round it and the cannon."),
            ("Does it come with a plug?",
             "It comes with a warm white LED module and a USB-A cable. Plug it into any USB phone charger, a laptop or a power bank. A wall adapter is not included."),
            ("Is it bright enough to read by?",
             "It's a mood light more than a reading lamp: the glow comes through the printed pattern, warm and soft rather than harsh, which makes it a good night light or desk accent."),
            ("How big is it?",
             "17 cm wide and 10 cm tall, so it fits on a bedside table, a desk or a shelf."),
        ],
    ),
    "sleeping-beauty-castle-lamp": dict(
        seo_title="Sleeping Beauty Castle Lamp, Disneyland Paris Castle Night Light",
        meta="A 3D printed lamp of the Disneyland Paris castle, 20 cm tall and lit from inside with a warm LED. A castle night light for fans, handmade in Lisbon. {price:sleeping-beauty-castle-lamp}.",
        specs=[("Size", "20 cm tall × 13.5 cm wide × 12 cm deep"), ("Light", "Warm white LED module, included"),
               ("Power", "USB, with a USB-A cable (no wall adapter)"), ("Material", "PLA, 3D printed"),
               ("Handmade in", "Lisbon, Portugal"), ("Ships to", "EU countries, with tracking")],
        gift="For Disneyland Paris fans, a child's bedroom, a first visit or an anniversary trip.",
        faq=[
            ("Which castle is it?",
             "The Sleeping Beauty Castle at Disneyland Paris, Le Château de la Belle au Bois Dormant, with its tall central tower, slender spires and stone gateway. It is not the castle from California, Florida or Tokyo."),
            ("Can it be a night light in a child's room?",
             "Yes, the warm glow is made for that. Put it somewhere small hands can't knock it over: the towers and spires are delicate."),
            ("How is it powered?",
             "By USB. It comes with the LED module and a USB-A cable; any USB charger, laptop or power bank works. The wall adapter isn't included."),
            ("How tall is the castle lamp?",
             "20 cm tall, 13.5 cm wide and 12 cm deep."),
        ],
    ),
    "spaceship-earth-desk-lamp": dict(
        seo_title="Spaceship Earth Lamp, EPCOT Inspired 3D Printed Night Light",
        meta="An EPCOT Spaceship Earth lamp: a 3D printed geosphere that glows warm through every facet. Grey or white, 14 cm, USB powered. Handmade in Lisbon. {price:spaceship-earth-desk-lamp}.",
        specs=[("Size", "14 cm wide × 14 cm tall"), ("Colours", "Grey or white"),
               ("Light", "Warm white LED module, included"), ("Power", "USB, with a USB-A cable (no wall adapter)"),
               ("Material", "PLA, 3D printed"), ("Handmade in", "Lisbon, Portugal"), ("Ships to", "EU countries, with tracking")],
        gift="For EPCOT fans, Walt Disney World regulars, a study or a reading corner. It pairs with the Spaceship Earth bookend.",
        faq=[
            ("What colours does the Spaceship Earth lamp come in?",
             "Grey or white. Both glow warm when lit; the colour shows most when it's switched off."),
            ("How is it powered?",
             "By USB, with the LED module and a USB-A cable included. Any USB charger, laptop or power bank works; the wall adapter isn't included."),
            ("How big is it?",
             "14 cm wide and 14 cm tall, sphere and stand together."),
        ],
    ),
    "spaceship-earth-bookend": dict(
        seo_title="Spaceship Earth Bookend, EPCOT Inspired 3D Printed Bookend",
        meta="A 3D printed bookend inspired by EPCOT's Spaceship Earth, with the sphere's faceted triangles in relief. 10 × 15 cm, sold singly. Handmade in Lisbon. {price:spaceship-earth-bookend}.",
        specs=[("Size", "10 cm wide × 15 cm tall"), ("Sold as", "A single bookend"),
               ("Material", "PLA, 3D printed"), ("Handmade in", "Lisbon, Portugal"), ("Ships to", "EU countries, with tracking")],
        gift="For book lovers and EPCOT fans, a smaller gift, or a pair with the Spaceship Earth lamp.",
        faq=[
            ("Is it sold as a pair?",
             "It's sold as a single bookend. Use it at the end of a row against a wall or a shelf side, or order two."),
            ("Does it match the Spaceship Earth lamp?",
             "Yes: the same faceted triangle texture as the lamp, so the two sit well together on a shelf."),
        ],
    ),
    "euro-disney-coasters": dict(
        seo_title="Euro Disney Coasters, Retro Globe Coaster Set with Holder",
        meta="Five 3D printed coasters with the globe from the original Euro Disney logo, cork backing and a stacking holder. A retro Disneyland Paris gift. {price:euro-disney-coasters}.",
        specs=[("In the box", "5 coasters and a holder"), ("Size", "About 10 cm across each"),
               ("Backing", "Cork on every coaster"), ("Colours", "Five retro colours"),
               ("Material", "PLA, 3D printed"), ("Handmade in", "Lisbon, Portugal"), ("Ships to", "EU countries, with tracking")],
        gift="For fans who remember the park's first years, a home bar, a housewarming or a Secret Santa.",
        faq=[
            ("Where does the globe design come from?",
             "From the original Euro Disney logo, where a globe with a grid replaced the “o” of Euro. The park opened in 1992 under that name before it became Disneyland Paris."),
            ("Are they dishwasher safe?",
             "No. Wipe them with a damp cloth and let them dry before stacking them back in the holder."),
            ("What's included?",
             "Five coasters about 10 cm across, each with cork backing, and a matching holder to stack them in."),
        ],
    ),
    "from-the-earth-to-the-moon-coasters": dict(
        seo_title="Space Mountain Coasters, From the Earth to the Moon Set",
        meta="Five coasters inspired by Space Mountain at Disneyland Paris seen from above, with cork backing and a holder the cannon tabs slot into. 3D printed. {price:from-the-earth-to-the-moon-coasters}.",
        specs=[("In the box", "5 coasters and a holder"), ("Size", "About 10 cm across each"),
               ("Backing", "Cork on every coaster"), ("Material", "PLA, 3D printed"),
               ("Handmade in", "Lisbon, Portugal"), ("Ships to", "EU countries, with tracking")],
        gift="For Space Mountain fans, a coffee table, and a gift that gets used every day.",
        faq=[
            ("What is the design?",
             "The top of Space Mountain at Disneyland Paris, as it opened in 1995 as De la Terre à la Lune: the cannon launching into a burst of blue, yellow and red."),
            ("How do they stack?",
             "Each coaster has a small cannon tab that slots into the holder, so the set stacks neatly."),
            ("Are they dishwasher safe?",
             "No. Wipe them with a damp cloth and let them dry before stacking."),
        ],
    ),
    "park-atlas-walt-disney-world": dict(
        seo_title="Walt Disney World Map Wall Art, 3D Printed Park Maps",
        meta="3D printed relief maps of Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom, framed 19.2 × 14.2 cm. Buy one park or all four. From {price:park-atlas-walt-disney-world}.",
        specs=[("Parks", "Magic Kingdom, EPCOT, Hollywood Studios, Animal Kingdom"),
               ("Frame", "Black, 19.2 × 14.2 cm (13 × 18 cm size), hangers + fold-out stand"),
               ("Visible map", "16.8 × 11.6 cm, landmarks up to about 1 cm tall"),
               ("In the box", "Framed map, blue water base, name plates"),
               ("Material", "PLA in five colours"), ("Print time", "More than 10 hours per map"),
               ("Handmade in", "Lisbon, Portugal"), ("Ships to", "EU countries, with tracking")],
        gift="For fans who have done every park in Florida, a honeymoon souvenir, or a gallery wall.",
        faq=[
            ("Can I buy just one park?",
             "Yes. Choose one park, any two or all four from the menu on the Etsy listing."),
            ("How are the maps made?",
             "From real survey data: paths, buildings and water from OpenStreetMap, landmark heights from USGS 3DEP lidar. The big icons, the castle, the sphere, the tower and the mountain, are shaped from the scans. Each map is printed in Lisbon over more than 10 hours."),
            ("Is there glass in the frame?",
             "No, so you can see and touch the relief. Dust it now and then with a soft, dry brush."),
            ("Can I hang it portrait or landscape?",
             "Both. The frame has hangers for either way and a fold-out stand for a shelf or desk."),
        ],
    ),
    "park-atlas-disneyland-paris": dict(
        seo_title="Disneyland Paris Map Wall Art, 3D Printed Park Maps",
        meta="3D printed relief maps of Parc Disneyland and Disney Adventure World, every building raised and framed 19.2 × 14.2 cm. One park or the pair. From {price:park-atlas-disneyland-paris}.",
        specs=[("Parks", "Parc Disneyland, Disney Adventure World"),
               ("Frame", "Black, 19.2 × 14.2 cm (13 × 18 cm size), hangers + fold-out stand"),
               ("Visible map", "16.8 × 11.6 cm, landmarks up to about 1 cm tall"),
               ("In the box", "Framed map, blue water base, name plates"),
               ("Material", "PLA in five colours"), ("Print time", "More than 10 hours per map"),
               ("Handmade in", "Lisbon, Portugal"), ("Ships to", "EU countries, with tracking")],
        gift="For Disneyland Paris annual pass holders, a map of the park where you got engaged, a pair for the hallway.",
        faq=[
            ("Which parks are in the Paris Pair?",
             "Parc Disneyland and Disney Adventure World (formerly Walt Disney Studios Park). Buy either one or both."),
            ("What can I find on the Parc Disneyland map?",
             "The castle, Big Thunder Mountain on its island in the Rivers of the Far West, Space Mountain and the Autopia track in Discoveryland, all raised in relief."),
            ("How are the maps made?",
             "From real survey data: paths, buildings and water from OpenStreetMap, landmark heights from IGN LiDAR HD, with the castle, Big Thunder Mountain, the Tower of Terror and others modelled by hand where the scans fall short."),
            ("Is there glass in the frame?",
             "No, so the relief stays visible. Dust it with a soft, dry brush."),
        ],
    ),
}


# ---------------------------------------------------------------- category pages
CATEGORIES = [
    dict(
        slug="lamps",
        nav="Lamps",
        h1="Disney park inspired lamps",
        title="Disney Park Inspired Lamps & Night Lights",
        meta="3D printed lamps of the Disneyland Paris castle, Space Mountain and EPCOT's Spaceship Earth. Warm LED night lights, USB powered, handmade in Lisbon.",
        intro=[
            "Three park icons that glow: the Sleeping Beauty Castle and Space Mountain from Disneyland Paris, and Spaceship Earth from EPCOT. Each lamp is 3D printed in a soft filament that lets the light through its walls, windows and facets, so it glows warm instead of shining harsh.",
            "They all run on USB and come with a warm white LED module and a USB-A cable. Plug them into a phone charger, a laptop or a power bank. Lit, they're night lights and desk lamps; switched off, they're small sculptures of the parks.",
        ],
        products=["sleeping-beauty-castle-lamp", "space-mountain-desk-lamp", "spaceship-earth-desk-lamp"],
        also=("spaceship-earth-bookend", "Also for the shelf: the Spaceship Earth bookend, in the same faceted texture as the lamp."),
        faq=[
            ("Which lamp is the brightest?",
             "They're all mood lights rather than task lamps. The castle and Space Mountain glow through their walls and pattern; Spaceship Earth glows through every facet of the sphere."),
            ("Do the lamps need batteries?",
             "No. They run on USB from a charger, a laptop or a power bank. The cable and LED module are included; a wall adapter isn't."),
        ],
    ),
    dict(
        slug="park-atlas",
        nav="Park Atlas",
        h1="Park Atlas: 3D printed Disney park maps",
        title="Park Atlas, 3D Printed Disney Park Maps & Wall Art",
        meta="Framed 3D printed relief maps of Disneyland Paris and Walt Disney World parks, every building raised from real survey data. From {price:park-atlas-disneyland-paris}, handmade in Lisbon.",
        intro=[
            "Park Atlas is our collection of 3D printed park maps. Every building stands up from the ground, every path you walked is there, and every lake and river is cut through to a blue base, so the water shows through.",
            "The maps are built from real survey data: OpenStreetMap for the paths, buildings and water, and lidar scans for the heights of the big landmarks. Each one is printed in Lisbon in five colours over more than 10 hours, then framed in black, 19.2 × 14.2 cm, ready to hang or stand on its fold-out stand.",
            "Six parks so far: the four Walt Disney World parks in Florida, and both parks at Disneyland Paris.",
        ],
        products=["park-atlas-disneyland-paris", "park-atlas-walt-disney-world"],
        also=None,
        faq=[
            ("Which parks are in Park Atlas?",
             "Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom at Walt Disney World, and Parc Disneyland and Disney Adventure World at Disneyland Paris."),
            ("How big is a Park Atlas map?",
             "The frame is 19.2 × 14.2 cm (the standard 13 × 18 cm size); the visible map is 16.8 × 11.6 cm, and the tallest landmarks stand about 1 cm proud."),
            ("Are the maps to scale?",
             "Each park is framed at its own scale, from about 1:6,200 to 1:8,300, so every map fills its frame."),
        ],
    ),
    dict(
        slug="coasters",
        nav="Coasters",
        h1="Disney park inspired coasters",
        title="Disney Park Inspired Coaster Sets with Holder",
        meta="3D printed coaster sets inspired by Disneyland Paris: the retro Euro Disney globe and Space Mountain from above. Cork backed, with a holder. {price:euro-disney-coasters}.",
        intro=[
            "Two coaster sets from Disneyland Paris history. The Euro Disney set brings back the gridded globe from the park's original 1992 logo; From the Earth to the Moon turns the top of Space Mountain into five bursts of blue, yellow and red.",
            "Every set has five coasters about 10 cm across, cork on the back of each to protect the table and stop them sliding, and a matching holder to stack them in.",
        ],
        products=["euro-disney-coasters", "from-the-earth-to-the-moon-coasters"],
        also=("spaceship-earth-bookend", "Looking for something for the shelf? The Spaceship Earth bookend holds up your favourite reads."),
        faq=[
            ("Are the coasters dishwasher safe?",
             "No. Wipe them with a damp cloth and let them dry before stacking."),
            ("Can I buy single coasters?",
             "They come as a set of five with the holder."),
        ],
    ),
]


# ---------------------------------------------------------------- gift guides
# body blocks: ("p", text) | ("h2", text) | ("product", slug, text)
GUIDES = [
    dict(
        slug="disneyland-paris-gifts",
        nav="Gift ideas",
        title="Disneyland Paris Gifts: Ideas for Fans of the Paris Parks",
        h1="Disneyland Paris gift ideas",
        meta="Gift ideas for Disneyland Paris fans: a castle lamp, a Space Mountain lamp, Euro Disney coasters and 3D printed maps of both parks. Shipped across the EU.",
        image="sleeping-beauty-castle-lamp",
        date="2026-11-27",
        body=[
            ("p", "Disneyland Paris fans are a particular kind of fan. They know the castle here has a dragon sleeping underneath it, that Space Mountain once fired its riders out of a Jules Verne cannon, and that before any of it was Disneyland Paris it was Euro Disney. These gifts are for them: pieces that nod to the Paris parks specifically, made by fans in Lisbon."),
            ("h2", "For the desk or the bedside table"),
            ("product", "sleeping-beauty-castle-lamp",
             "The castle at the end of Main Street, U.S.A. in Paris looks like no other Disney castle: slender spires, a tall central tower and a stone gateway. Our castle lamp is 20 cm tall and glows from inside, a night light that's still a castle on the shelf when it's switched off."),
            ("product", "space-mountain-desk-lamp",
             "Space Mountain in Paris opened in 1995 as De la Terre à la Lune, a ride inspired by Jules Verne with the Columbiad cannon at its side. The lamp has the dome, the rings and the cannon, and a warm, textured glow."),
            ("h2", "For the coffee table"),
            ("product", "euro-disney-coasters",
             "For the fan who remembers 1992. The park's original Euro Disney logo had a globe for the “o”, and this coaster set brings it back in five retro colours, with cork backing and a holder."),
            ("product", "from-the-earth-to-the-moon-coasters",
             "The top of Space Mountain seen from above, as five coasters that stack into a holder by their cannon tabs."),
            ("h2", "For the wall"),
            ("product", "park-atlas-disneyland-paris",
             "Both Paris parks as framed 3D printed relief maps: Parc Disneyland, with the castle, Big Thunder Mountain and Discoveryland, and Disney Adventure World. Buy the one they love most, or the pair."),
            ("h2", "Ordering"),
            ("p", "Everything is sold through our Etsy shop and shipped from Lisbon to EU countries with tracking. Please allow a few business days for your order to be prepared and packed. Ordering a Christmas present? We pack and ship as quickly as we can, but once a parcel is with the carrier we can't guarantee it will arrive before Christmas, so please order as early as you can."),
        ],
    ),
    dict(
        slug="epcot-gifts",
        nav="EPCOT gifts",
        title="EPCOT and Walt Disney World Gifts for Disney Fans",
        h1="EPCOT and Walt Disney World gift ideas",
        meta="Gifts for EPCOT and Walt Disney World fans: a Spaceship Earth lamp, a Spaceship Earth bookend and 3D printed maps of the four Florida parks.",
        image="spaceship-earth-desk-lamp",
        date="2026-11-27",
        body=[
            ("p", "Some fans plan their year around a trip to Orlando; some still have the World Showcase passport from their last visit. If you're shopping for someone who lights up at the sight of Spaceship Earth, these are for them."),
            ("h2", "Spaceship Earth, at home"),
            ("product", "spaceship-earth-desk-lamp",
             "The geodesic sphere at the heart of EPCOT, as a 14 cm lamp that glows warm through every triangular facet. In grey or white, powered by USB."),
            ("product", "spaceship-earth-bookend",
             "The same faceted sphere, as a bookend. A smaller gift for a reader, or a set with the lamp."),
            ("h2", "All four parks on one wall"),
            ("product", "park-atlas-walt-disney-world",
             "Magic Kingdom, EPCOT, Hollywood Studios and Animal Kingdom as framed 3D printed relief maps, every building raised and every lake cut through to blue. Pick their favourite park, or give them the Florida Four."),
            ("h2", "Ordering"),
            ("p", "Everything is sold through our Etsy shop and shipped from Lisbon to EU countries with tracking. Please allow a few business days for your order to be prepared and packed. Ordering a Christmas present? We pack and ship as quickly as we can, but once a parcel is with the carrier we can't guarantee it will arrive before Christmas, so please order as early as you can."),
        ],
    ),
]


ABOUT = dict(
    title="About Main Street Wonders, Handmade Park Inspired Gifts from Lisbon",
    h1="About Main Street Wonders",
    meta="Main Street Wonders is a small independent shop in Lisbon designing and 3D printing Disney park inspired lamps, coasters and maps by hand.",
    body=[
        ("p", "Every visit to a park begins the same way: you step onto Main Street and something changes. The smell of popcorn, the warm glow of the shopfront lights, the feeling that something wonderful is just around the corner. Main Street Wonders was born from that feeling."),
        ("p", "We're a small independent shop in Lisbon, Portugal, run by Bernardo, who grew up obsessed with theme parks and always making things. Starting the shop felt less like a business decision and more like the obvious next step."),
        ("h2", "How our pieces are made"),
        ("p", "Every design starts on the computer, traced from photos, plans and survey data, then refined print after print until it looks right. The pieces are 3D printed in our Lisbon studio in PLA, a plant-based plastic, and finished by hand. The lamps get a warm white LED module; the coasters get cork backs; the Park Atlas maps get a blue water base and a frame."),
        ("p", "3D printing builds each piece in fine layers, so small variations in texture are part of the process and part of the charm."),
        ("h2", "Shipping"),
        ("p", "We ship to countries in the European Union from Lisbon. Orders are packed in a cardboard box with kraft paper padding, and you get a tracking number as soon as it's on its way."),
        ("h2", "Fan-made"),
        ("p", "Main Street Wonders is not affiliated with, licensed or endorsed by The Walt Disney Company. Our pieces are unofficial, fan-made designs inspired by places we love."),
    ],
)


# 2026-12-08: "Make a post on the website with the video wishing happy holidays". The page stays up; the home-page card
# shows until home_until.
HOLIDAY = dict(
    slug="happy-holidays",
    title="Happy Holidays from Main Street Wonders: Our Christmas Film",
    h1="Happy holidays from Main Street Wonders",
    meta="Happy holidays from our workshop in Lisbon: a short Christmas film with the castle, Space Mountain and Spaceship Earth lamps and a Park Atlas map.",
    date="2026-12-08",
    home_until="2027-01-06",
    video="raw/video/christmas-2026.mp4",
    poster="raw/holiday-2026-poster.jpg",
    video_alt="Christmas film: a living room with a tree, four gifts opening into glowing park lamps and a Park Atlas map",
    body=[
        ("p", "This year we made a little Christmas film. Four gifts under the tree, each one a small piece of the parks: the castle, Space Mountain and Spaceship Earth lamps glowing warm from inside, and a Park Atlas map with every building raised in relief."),
        ("p", "Thank you to everyone who ordered from us, left a review or shared a photo of their piece at home this year. Everything leaves our workshop in Lisbon by hand, and seeing it on your shelves and walls is the best part of the job."),
        ("h2", "In the film"),
        ("product", "sleeping-beauty-castle-lamp", "The Paris castle, 20 cm tall, glowing from inside: a night light that's still a castle on the shelf when it's switched off."),
        ("product", "space-mountain-desk-lamp", "Space Mountain as it opened in Paris in 1995, with the dome, the rings and the Columbiad cannon."),
        ("product", "spaceship-earth-desk-lamp", "EPCOT's geodesic sphere as a desk lamp, every triangle lit from within."),
        ("product", "park-atlas-walt-disney-world", "A park as a framed 3D printed relief map, the lakes cut through to the blue."),
        ("h2", "Ordering for Christmas"),
        ("p", "Everything is sold through our Etsy shop and shipped from Lisbon across the EU with tracking. We pack and ship as quickly as we can, but once a parcel is with the carrier we can't guarantee it will arrive before Christmas, so please order as early as you can."),
        ("p", "From our workshop to your home: happy holidays, and see you in 2027."),
    ],
)
