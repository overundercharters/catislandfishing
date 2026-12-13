"""Site settings and content for catislandfishing.com.

Edit this file (plus index.html and img/), then run:  python3 tools/build_pages.py
House rules: never show prices (link to the rates page); don't name the captain on this site;
never claim Over Under owns LOW PROFILE ("booked through Over Under Charters");
no specific open dates ("a few dates left", point to the calendar).
"""
DOMAIN = "catislandfishing.com"
SITE = "https://" + DOMAIN
SITE_NAME = "Cat Island Fishing"
LOGO_HTML = '<img src="/img/ou-mark.svg" alt="Over Under Charters" width="44" height="44">CAT <span>ISLAND</span> FISHING'
NAV = [("/#island", "The island"), ("/#trip", "The trip"), ("/#plan", "Plan your trip"), ("/#catch", "Catch"), ("/#faq", "FAQ"), ("/#book", "Book")]
SMS_BODY = "Hi%2C%20I%27m%20interested%20in%20a%20Cat%20Island%20Bahamas%20trip.%20Dates%3A%20%20Group%20size%3A%20"
OTHERS_HEADING = "LOW PROFILE the rest of the year"
LOCATION_SUFFIX = "from Hawks Nest, Cat Island, Bahamas"
DEFAULT_BOOK = "bahamas"              # NC & Bahamas share one calendar (book.overundercharters.com/bahamas)
BOATS_LINE = ("Every trip is a private charter for your group of up to 6 aboard LOW PROFILE, a 55' Gwaltney custom "
              "Carolina sportfish, booked through Over Under Charters. LOW PROFILE is commercially insured and fully licensed.")
DEPOSIT = {"offshore": "$500", "inshore": "$150", "bahamas": "$500 per day"}

RATES = "https://overundercharters.com/fishing-charters/daily-rates/"
BOOK_BASE = "https://book.overundercharters.com/"
TEL = "tel:+18666828862"
TEL_SHOW = "866-682-8862"
SMS_NUMBER = "+16097809890"
SMS_SHOW = "609-780-9890"
ADDRESS = "Avalon Marine Center, 701 Old Avalon Blvd, Avalon, NJ 08202"
GHL_CHAT_WIDGET = "686254b581758b27dd3bfa13"
SOCIAL = [("https://www.overundercharters.com", "overundercharters.com"),
          ("https://www.facebook.com/fishOverUnder", "Facebook"),
          ("https://www.instagram.com/fishoverunder/", "Instagram")]
PRIVACY_UPDATED = "December 13, 2026"

# Shown instead of "more trips" on this one-trip site: where LOW PROFILE goes next.
CROSS = [
    {"href": "https://nctunacharters.com/", "img": "nc-bluefin-card",
     "alt": "Giant bluefin tuna on deck in North Carolina", "hrs": "Jan", "unit": "&ndash;FEB", "name": "NC giant bluefin",
     "text": "Before the Bahamas, LOW PROFILE fishes Oregon Inlet on the Outer Banks for winter giant bluefin."},
    {"href": "https://njtunacharters.com/", "img": "tuna-pair",
     "alt": "Two anglers with tuna offshore of New Jersey", "hrs": "12-22", "unit": "HRS", "name": "NJ canyon tuna",
     "text": "June through fall, canyon tuna trips from Avalon, NJ."},
]

TRIPS = [
    {
        "slug": "cat-island-bahamas-fishing-charter",
        "short": "Cat Island charter", "book": "bahamas",
        "hrs": "Feb", "unit": "&ndash;MAY",
        "eyebrow": "Spring dates go fast",
        "depart": "Hawks Nest Marina, Cat Island, Bahamas",
        "name": "Cat Island Bahamas Fishing Charter",
        "title": "Cat Island Bahamas Fishing Charter from Hawks Nest | Cat Island Fishing",
        "desc": "Private offshore fishing charters from Hawks Nest Marina on Cat Island, Bahamas, February 26 to May 25, aboard LOW PROFILE, a 55' custom Carolina, for up to 6. Remote, world-class fishery: billfish grand slams, wahoo, yellowfin and mahi.",
        "h1": "Cat Island <em>offshore</em>",
        "lede": "Remote, uncrowded blue water less than a mile from the beach, one private boat for your group, and a shot at a billfish grand slam, giant wahoo, tuna and mahi.",
        "img": "bahamas-blue-marlin-release", "alt": "Blue marlin alongside the boat off Cat Island, Bahamas",
        "facts": [("Season", "Feb 26 to May 25"), ("Base", "Hawks Nest Marina"), ("Island", "Cat Island, Bahamas"),
                  ("Target", "Blue marlin, wahoo, tuna"), ("Group", "Private, up to 6"), ("Book", "By the day")],
        "intro": [
            "Each day is a private charter for up to 6 aboard LOW PROFILE, a 55' Gwaltney custom Carolina, from Hawks Nest Marina at the south end of Cat Island. The drop-off is often less than a mile from shore, so lines go in minutes after you leave the dock.",
            "The captain works the edge in roughly 500 to 5,000 feet of water, where marlin, wahoo, tuna and mahi travel and feed. The crew has fished these exact remote waters for the better part of 20 years and knows every nook and cranny of the edge. Blue marlin, white marlin and sailfish all roam here in spring, so a billfish grand slam is a real possibility. Most groups book two to four days, and on calm days we sometimes make the run to San Salvador or farther into the southern Bahamas.",
        ],
        "timeline": [("Around 7 AM", "Meet the crew at Hawks Nest Marina."),
                     ("Minutes later", "Lines in along the drop-off off Columbus Point or Devils Point."),
                     ("Through the day", "Troll lures and rigged baits, with teasers and pitch baits ready for marlin."),
                     ("About 3 to 4 PM", "Back at the dock to clean the catch and hang the wahoo for photos."),
                     ("Evening", "Fresh fish for dinner on Cat Island.")],
        "species": ["Blue marlin", "White marlin", "Sailfish", "Wahoo", "Yellowfin tuna", "Mahi-mahi"],
        "fit": [
            "Groups who want a remote, world-class fishery without the crowds.",
            "Anglers chasing a first blue marlin, a billfish grand slam or a true trophy wahoo.",
            "Offshore regulars who want clear blue water close to the dock.",
        ],
        "season": "LOW PROFILE fishes Cat Island from February 26 to May 25. Dates are limited, so check the calendar for what's still open or text us the days you're thinking about.",
        "faq": [
            ("What time do trips leave and return?", "Trips usually leave Hawks Nest around 7 AM and are back about 3 to 4 PM, about an 8 hour day."),
            ("How many days should we book?", "Most groups fish two to four days. Book each day on the calendar, or text us your dates and we'll help you plan."),
            ("Do we keep the fish?", "Wahoo, tuna and mahi are kept within Bahamian limits. Billfish are released."),
            ("Do I need a fishing license?", "Licensing for charter guests is handled through the boat; we'll confirm what's needed when you book."),
            ("Is there a cabin and a bathroom?", "Yes. LOW PROFILE has an air-conditioned salon and a head."),
        ],
    },
]
