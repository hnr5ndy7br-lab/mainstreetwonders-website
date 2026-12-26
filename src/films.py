"""The "In Pencil" films: what each one is called, which product it belongs to and the day it comes out.

Each film is loaded onto the site the day before its date and stays hidden. site.js shows it when the visitor's
own date gets there, so nothing waits for the daily rebuild (which often runs around midday).
Files: raw/films/<slug>.mp4 (wide), <slug>-upright.mp4 (phones), <slug>.jpg and <slug>-upright.jpg (covers).
"""
ROTATE_FROM = "2027-01-08"   # the last film gets its three days too, then the home page shows another one every day

FILMS = [
    dict(slug="i-counted", date="2026-12-27", title="I Counted", product="days-til-disney-countdown",
         thing="countdown", seconds=49, length="49 seconds", crop=380,
         seo="I Counted, a short film about waiting for Disneyland Paris",
         line="There are 143 days left on a shelf in the hall, and a boy who can't wait.",
         body=["There are 143 days left on a shelf in the hall. His mother turns one cube every evening when she comes home. One morning he draws a line for every day that is left, and she writes back that she is counting too.",
               "Some trips begin long before you leave."],
         text="The countdown on the shelf in the film, with the cubes you turn yourself."),
    dict(slug="one-metre-forty", date="2026-12-30", title="One Metre Forty", product="space-mountain-desk-lamp",
         thing="lamp", seconds=62, length="One minute", crop=100,
         seo="One Metre Forty, a short film about Space Mountain in Paris",
         line="In 1995 you had to be 1 m 40 to ride Space Mountain in Paris, and a door frame still remembers.",
         body=["In 1995 you had to be 1 m 40 to ride Space Mountain in Paris. A lot of us were measured against a door frame that summer and came up a few centimetres short.",
               "This is a film about one of those door frames, thirty years later."],
         text="The lamp from the end of the film, Space Mountain as it opened in Paris in 1995."),
    dict(slug="about-here", date="2027-01-02", title="About Here", product="park-atlas-disneyland-paris",
         thing="map", seconds=51, length="51 seconds", crop=120,
         seo="About Here, a short film about the end of a day at Disneyland Paris",
         line="Small children never remember the end of a day at the park, because somebody carried them out of it asleep.",
         body=["Small children never remember the end of a day at the park, because somebody carried them out of it asleep. The person who carried them remembers exactly where it happened."],
         text="The map from the film, Disneyland Paris in relief with every building raised."),
    dict(slug="the-castle-is-in-this-one", date="2027-01-05", title="The Castle Is in This One",
         product="sleeping-beauty-castle-lamp", thing="lamp", seconds=38, length="38 seconds", crop=230,
         seo="The Castle Is in This One, a short film about four bad photos from 1992",
         line="Her parents took a camera to the opening day in April 1992, and hardly any of the photos came out.",
         body=["Her parents took a camera to the opening day in April 1992 and hardly any of the photos came out. She was seven, and she wrote under every one of them what it was supposed to be."],
         text="The lamp from the film, the castle at the end of Main Street in Disneyland Paris."),
]
