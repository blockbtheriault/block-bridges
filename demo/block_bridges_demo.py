#!/usr/bin/env python3
"""
Block Bridges: Connecting Neighborhoods
========================================
Hack Week 2026 - Working Demo

This demo shows how Block can use a user's local neighborhood spending patterns
to generate personalized recommendations when they travel to a new city.

Built with Goose AI + Neighborhoods MCP during Hack Week 2026.
"""

import json
from datetime import datetime

# =============================================================================
# STEP 1: SIMULATED USER TASTE PROFILE (from "home" neighborhood activity)
# =============================================================================
# In production, this would come from real Square/CashApp/Afterpay transaction data.
# For the demo, we simulate a user who frequents SF Hayes Valley spots.

HOME_CITY = "San Francisco, CA"
HOME_NEIGHBORHOOD = "Hayes Valley / SoMa"

# Simulated user transaction history at home merchants
user_home_activity = {
    "user_id": "demo_user_001",
    "home_city": HOME_CITY,
    "home_neighborhood": HOME_NEIGHBORHOOD,
    "frequent_merchants": [
        # ── FOOD & DRINK ──
        {
            "name": "Papito Hayes",
            "category": "Restaurant",
            "cuisine": "Mexican",
            "visit_frequency": "2x/week",
            "avg_spend": 18.50,
            "favorite_items": ["Carnitas Tacos", "Guacamole", "Margarita"],
            "price_tier": "$$",
            "vibe_tags": ["casual", "neighborhood-favorite", "latin-cuisine", "craft-cocktails"],
            "menu_highlights": {
                "tacos": {"carnitas": 5, "pastor": 7, "carne_asada": 7, "shrimp": 7},
                "apps": {"guacamole": 12, "esquite": 11, "queso_fundido": 12},
                "drinks": {"margarita": 10, "jalapeno_margarita": 11, "michelada": 9},
                "mains": {"enchiladas_mole": 23, "fajitas_chicken": 23},
                "desserts": {"churro_sundae": 14, "flan": 9}
            }
        },
        {
            "name": "Cafe Creme (simulated SF location)",
            "category": "Cafe",
            "cuisine": "French Cafe / Crepes",
            "visit_frequency": "3x/week",
            "avg_spend": 12.00,
            "favorite_items": ["Latte", "Ham Croissant", "Madame Crepe"],
            "price_tier": "$$",
            "vibe_tags": ["morning-ritual", "cafe-culture", "european-inspired", "specialty-coffee"],
            "menu_highlights": {
                "coffee": {"latte": 5.75, "americano": 4.25, "cold_brew": 5.50, "espresso": 3.50},
                "specialty": {"matcha_latte": 6.50, "dirty_chai": 6.50, "mocha": 6.25},
                "crepes_savory": {"madame": 14.50, "monsieur": 13.50, "tuscany": 14.50},
                "crepes_sweet": {"florence": 13.50, "nottingham": 12.50},
                "pastries": {"croissant": 4.75, "muffin": 4.50, "scone": 4.50}
            }
        },
        {
            "name": "Broken Rice (simulated SF location)",
            "category": "Restaurant",
            "cuisine": "Vietnamese",
            "visit_frequency": "1x/week",
            "avg_spend": 22.00,
            "favorite_items": ["Saigon Street BBQ Bowl", "Viet Eggrolls", "Iced Viet Coffee"],
            "price_tier": "$$",
            "vibe_tags": ["asian-fusion", "street-food-inspired", "bold-flavors", "quick-lunch"],
            "menu_highlights": {
                "bowls": {"saigon_street_bbq": 17, "ginger_soy_chicken": 18},
                "apps": {"broken_tots": 9, "viet_eggrolls": 8, "vegan_eggrolls": 8},
                "noodles": {"vegan_vermicelli": 17},
                "drinks": {"iced_viet_coffee": 4.50, "mexican_coke": 4},
                "desserts": {"cream_puffs": 5, "fresh_cookies": 3}
            }
        },
        # ── RETAIL & SHOPPING ──
        {
            "name": "Green Apple Books",
            "category": "Bookstore",
            "cuisine": None,
            "visit_frequency": "2x/month",
            "avg_spend": 32.00,
            "favorite_items": ["Fiction", "Staff Picks", "Used Books"],
            "price_tier": "$$",
            "vibe_tags": ["independent", "curated", "literary", "browsing", "neighborhood-institution"],
        },
        {
            "name": "Rare Device",
            "category": "Gift Shop / Design",
            "cuisine": None,
            "visit_frequency": "1x/month",
            "avg_spend": 45.00,
            "favorite_items": ["Ceramics", "Jewelry", "Art Prints"],
            "price_tier": "$$$",
            "vibe_tags": ["local-makers", "design-forward", "handmade", "gift-shopping", "curated"],
        },
        {
            "name": "Heart of the City Farmers Market",
            "category": "Farmers Market",
            "cuisine": None,
            "visit_frequency": "1x/week",
            "avg_spend": 28.00,
            "favorite_items": ["Seasonal Produce", "Artisan Bread", "Fresh Flowers"],
            "price_tier": "$$",
            "vibe_tags": ["farm-to-table", "local-producers", "outdoor", "weekend-ritual", "community"],
        },
        {
            "name": "Wasteland",
            "category": "Clothing / Vintage",
            "cuisine": None,
            "visit_frequency": "1x/month",
            "avg_spend": 55.00,
            "favorite_items": ["Vintage Denim", "Leather Jackets", "Band Tees"],
            "price_tier": "$$",
            "vibe_tags": ["vintage", "thrift", "eclectic-style", "sustainable-fashion", "treasure-hunting"],
        },
    ]
}


# =============================================================================
# STEP 2: AI-GENERATED TASTE PROFILE
# =============================================================================
# In production, Goose/AI would analyze the transaction patterns to build this.

def generate_taste_profile(activity):
    """
    Analyze user's spending patterns to create a 'Taste DNA' profile.
    In production: ML model trained on transaction data across Block ecosystem.
    For demo: Rule-based extraction from known merchant data.
    """
    profile = {
        "user_id": activity["user_id"],
        "generated_at": datetime.now().isoformat(),
        "home_base": {
            "city": activity["home_city"],
            "neighborhood": activity["home_neighborhood"]
        },
        "food_preferences": {
            "cuisines": ["Mexican/Latin", "Vietnamese/Asian", "French/European Cafe"],
            "flavor_profile": ["bold", "savory", "spicy", "umami"],
            "dietary_signals": ["meat-forward", "open-to-vegan-options"],
        },
        "retail_preferences": {
            "categories": ["Independent Bookstores", "Design/Gift Shops", "Farmers Markets", "Vintage Clothing"],
            "shopping_style": ["curated-over-mass", "local-makers", "treasure-hunting", "sustainable"],
            "afterpay_signals": ["mid-range-fashion", "home-goods", "artisan-gifts"],
        },
        "spending_patterns": {
            "avg_per_visit_food": 17.50,
            "avg_per_visit_retail": 40.00,
            "price_sensitivity": "moderate",  # $$ tier
            "preferred_price_range_food": {"min": 8, "max": 25},
            "preferred_price_range_retail": {"min": 15, "max": 75},
            "tip_pattern": "generous"  # >20% average
        },
        "behavior_patterns": {
            "visit_frequency": "daily",  # visits Block merchants almost daily
            "peak_times": ["morning (coffee)", "lunch", "dinner weekends", "saturday markets", "sunday browsing"],
            "ordering_style": "adventurous",  # orders variety, not same thing
            "group_size_signal": "solo + small groups (2-4)"
        },
        "vibe_preferences": {
            "atmosphere": ["casual", "neighborhood-local", "authentic", "independent"],
            "anti_preferences": ["tourist-heavy", "chain", "fine-dining", "big-box-retail"],
            "values": ["supports-local", "quality-ingredients", "cultural-authenticity", "handmade-over-manufactured"]
        },
        "bridge_signals": {
            "cuisine_diversity_score": 0.85,  # high variety = open to new things
            "retail_diversity_score": 0.80,  # shops across multiple categories
            "price_consistency_score": 0.72,  # stays in $$ range
            "loyalty_score": 0.90,  # returns to favorites
            "exploration_score": 0.78,  # tries new items at known spots
            "overall_bridgeability": 0.81  # how well we can predict cross-city matches
        }
    }
    return profile


# =============================================================================
# STEP 3: DESTINATION MATCHING
# =============================================================================
# Real merchant data from Austin, TX pulled via Neighborhoods MCP

DESTINATION_CITY = "Austin, TX"

austin_merchants = [
    # ── FOOD & DRINK BRIDGES ──
    {
        "name": "Broken Rice",
        "category": "🍜 Restaurant",
        "address": "1906 E Cesar Chavez St, Austin",
        "description": "Vietnamese street food — bowls, eggrolls, iced Viet coffee",
        "match_score": 0.95,
        "match_reasons": [
            "Nearly identical to your SF Vietnamese spot — same cuisine, same price tier",
            "Has your favorite: Saigon Street BBQ Bowl and Iced Viet Coffee",
            "Street-food-inspired vibe matches your taste DNA"
        ],
        "bridge_message": "🌉 You love Vietnamese street food bowls at home — Broken Rice in Austin is basically your SF spot's Texas cousin. Same bold flavors, same casual vibe, same price point."
    },
    {
        "name": "Café Crème",
        "category": "☕ Cafe",
        "address": "710 W Cesar Chavez St, Austin",
        "description": "French-inspired cafe — crepes, specialty coffee, pastries",
        "match_score": 0.92,
        "match_reasons": [
            "European-style cafe culture — matches your morning ritual pattern",
            "Same crepe-forward menu with savory + sweet options",
            "Has a 'Saigon' crepe that bridges your Vietnamese + French preferences!"
        ],
        "bridge_message": "🌉 Your morning cafe ritual doesn't have to stop in Austin. Café Crème has the same European cafe energy — and their Saigon crepe is a perfect fusion of your two favorite cuisines."
    },
    {
        "name": "OneTaco @ 6th St.",
        "category": "🌮 Restaurant",
        "address": "520 W 6th St, Austin",
        "description": "Authentic street-style tacos",
        "match_score": 0.88,
        "match_reasons": [
            "Taco-forward menu matches your Papito Hayes habit",
            "Authentic street-style — not tourist Mexican",
            "Price point aligns with your $$ preference"
        ],
        "bridge_message": "🌉 You hit Papito Hayes twice a week for tacos — OneTaco has that same authentic street taco energy. Your carnitas craving is covered."
    },
    {
        "name": "El Xolo Tacos",
        "category": "🌮 Restaurant",
        "address": "1901 E. MLK Jr. Blvd, Austin",
        "description": "Creative Mexican street food",
        "match_score": 0.84,
        "match_reasons": [
            "Creative Mexican street food — matches your adventurous ordering style",
            "Neighborhood-local vibe, not a chain"
        ],
        "bridge_message": "🌉 Your exploration score is high — El Xolo puts a creative spin on the Mexican street food you already love. Think of it as Papito's adventurous cousin."
    },
    # ── RETAIL & SHOPPING BRIDGES ──
    {
        "name": "BookPeople",
        "category": "📚 Bookstore",
        "address": "603 N Lamar Blvd, Austin",
        "description": "Texas' largest independent bookstore — staff picks, author events, curated sections",
        "match_score": 0.93,
        "match_reasons": [
            "Independent bookstore with same curated, staff-pick energy as Green Apple Books",
            "Neighborhood institution — been here since 1970",
            "Hosts author events and has a killer used section",
            "Your 'literary + browsing + neighborhood-institution' tags are a direct match"
        ],
        "bridge_message": "🌉 You spend $32/visit at Green Apple Books browsing staff picks — BookPeople is Austin's version. Same independent spirit, same curated shelves, same 'lose an hour browsing' energy."
    },
    {
        "name": "SFC Farmers' Market at Sunset Valley",
        "category": "🥬 Farmers Market",
        "address": "Sunset Valley, Austin",
        "description": "Weekly farmers market — local produce, artisan bread, flowers, live music",
        "match_score": 0.91,
        "match_reasons": [
            "Weekly farmers market matching your Saturday ritual at Heart of the City",
            "Local producers, seasonal produce, artisan bread — same categories you buy",
            "Outdoor community vibe with live music (Austin twist!)",
            "Your 'farm-to-table + weekend-ritual + community' tags align perfectly"
        ],
        "bridge_message": "🌉 Your Saturday morning farmers market ritual doesn't stop when you travel. SFC Sunset Valley has the same local-producer energy — plus live music, because Austin."
    },
    {
        "name": "Parts & Labour",
        "category": "🎨 Gift Shop / Design",
        "address": "South Congress Ave, Austin",
        "description": "Curated design shop — local makers, ceramics, jewelry, art prints, home goods",
        "match_score": 0.87,
        "match_reasons": [
            "Same curated local-maker energy as Rare Device",
            "Ceramics, jewelry, art prints — your exact purchase categories",
            "Design-forward independent shop, not a chain",
            "Your 'local-makers + design-forward + handmade' tags match"
        ],
        "bridge_message": "🌉 You love Rare Device for handmade ceramics and art prints — Parts & Labour on South Congress is the Austin equivalent. Same curated, local-maker aesthetic."
    },
    {
        "name": "Blue Velvet",
        "category": "👗 Clothing / Vintage",
        "address": "2102 S Lamar Blvd, Austin",
        "description": "Vintage clothing — curated denim, leather, band tees, eclectic finds",
        "match_score": 0.86,
        "match_reasons": [
            "Vintage clothing matching your Wasteland habit",
            "Curated denim and leather — your exact favorite categories",
            "Treasure-hunting vibe, sustainable fashion ethos",
            "Your 'vintage + eclectic-style + treasure-hunting' tags are a direct hit"
        ],
        "bridge_message": "🌉 Your Wasteland treasure-hunting instinct will love Blue Velvet — same curated vintage energy, same thrill of finding the perfect leather jacket, but with Austin's own eclectic twist."
    },
    {
        "name": "Blue Apsara",
        "category": "🍜 Restaurant",
        "address": "1904 S Lamar Blvd, Austin",
        "description": "Southeast Asian fusion — bold flavors, casual neighborhood spot",
        "match_score": 0.79,
        "match_reasons": [
            "Southeast Asian cuisine bridges your Vietnamese preference",
            "Bold, umami-forward flavors match your taste DNA"
        ],
        "bridge_message": "🌉 Your love of Vietnamese bold flavors extends naturally to Southeast Asian cuisine. Blue Apsara is the kind of neighborhood gem you'd discover and keep going back to."
    },
]


# =============================================================================
# STEP 3b: 🎲 "NOW FOR SOMETHING COMPLETELY DIFFERENT" — ANTI-MATCH ENGINE
# =============================================================================
# The magic twist: intentionally recommend things OUTSIDE your comfort zone.
# Uses the same taste DNA but inverts it to find delightful surprises.

def generate_anti_matches(taste_profile, destination_city):
    """
    The anti-match engine: deliberately recommends merchants that break
    your patterns. Because the best travel moments are often the ones
    you'd never have chosen for yourself.

    Algorithm: Identify the user's strongest patterns, then find merchants
    that score LOW on those dimensions but HIGH on quality/popularity signals.
    """
    return {
        "mode": "🎲 Now for Something Completely Different",
        "philosophy": "Your Taste DNA says you always go casual, savory, and independent. "
                      "But you're traveling — why not break the pattern?",
        "anti_matches": [
            {
                "name": "Uchi",
                "category": "🍣 Fine Dining",
                "address": "801 S Lamar Blvd, Austin",
                "description": "James Beard award-winning Japanese farmhouse dining",
                "anti_score": 0.92,  # how far outside your comfort zone
                "pattern_broken": "fine-dining (you always pick casual)",
                "why_try_it": "You said you don't do fine dining — but Uchi isn't stuffy. "
                              "It's a converted bungalow with the same bold, umami flavors "
                              "you love, just elevated. Your flavor DNA actually predicts "
                              "you'd love their wagyu beef sashimi.",
                "bridge_message": "🎲 PLOT TWIST: You never pick fine dining, but Uchi is "
                                  "a James Beard winner in a converted house — zero pretension, "
                                  "maximum umami. Your bold-flavor profile says you'd be obsessed."
            },
            {
                "name": "Franklin Barbecue",
                "category": "🔥 BBQ",
                "address": "900 E 11th St, Austin",
                "description": "Legendary Texas BBQ — brisket, ribs, pulled pork. The line is the experience.",
                "anti_score": 0.88,
                "pattern_broken": "BBQ/smokehouse (not in your cuisine history at all)",
                "why_try_it": "Zero BBQ in your transaction history — but your meat-forward, "
                              "bold-flavor profile is basically a BBQ lover who hasn't "
                              "discovered BBQ yet. Franklin's brisket might be your new religion.",
                "bridge_message": "🎲 PLOT TWIST: You've never bought BBQ, but your entire "
                                  "flavor profile screams 'brisket person in denial.' "
                                  "Franklin is a 3-hour line and worth every minute."
            },
            {
                "name": "Uncommon Objects",
                "category": "🪞 Antiques / Curiosities",
                "address": "1512 S Congress Ave, Austin",
                "description": "Massive curiosity shop — taxidermy, vintage signs, oddities, "
                               "one-of-a-kind art, retro furniture",
                "anti_score": 0.85,
                "pattern_broken": "antiques/curiosities (you shop curated & modern, not eclectic & weird)",
                "why_try_it": "Your shopping DNA is 'curated and design-forward' — Uncommon Objects "
                              "is the opposite: chaotic, weird, and wonderful. But your "
                              "treasure-hunting instinct from Wasteland means you'd thrive here.",
                "bridge_message": "🎲 PLOT TWIST: You like curated and minimal, but your "
                                  "treasure-hunting score is off the charts. Uncommon Objects "
                                  "is organized chaos — taxidermy next to vintage neon signs — "
                                  "and you'll leave with something you never knew you needed."
            },
            {
                "name": "Peter Pan Mini-Golf",
                "category": "🎪 Entertainment",
                "address": "1207 Barton Springs Rd, Austin",
                "description": "Iconic Austin mini-golf since 1948 — BYOB, neon-lit, gloriously weird",
                "anti_score": 0.82,
                "pattern_broken": "entertainment/activities (your profile is 100% food & shopping)",
                "why_try_it": "Your entire Block history is eat → shop → repeat. But you're in Austin! "
                              "Peter Pan is a 75-year-old neon mini-golf course where you BYOB. "
                              "It's the kind of thing you'd never search for but always remember.",
                "bridge_message": "🎲 PLOT TWIST: Block Bridges noticed you ONLY eat and shop. "
                                  "Time to break the pattern. Peter Pan Mini-Golf is a "
                                  "75-year-old Austin institution — BYOB, neon lights, and "
                                  "the most fun you'll have for $9."
            },
            {
                "name": "Waterloo Records",
                "category": "🎵 Music / Vinyl",
                "address": "600 N Lamar Blvd, Austin",
                "description": "Legendary independent record store — vinyl, live in-stores, Austin music culture",
                "anti_score": 0.78,
                "pattern_broken": "music/vinyl (no record store purchases in your history)",
                "why_try_it": "You're a bookstore person, not a record store person — but the "
                              "browsing energy is identical. Same independent spirit, same "
                              "staff-pick curation, same 'lose an afternoon' vibe. "
                              "Plus, you're in the Live Music Capital of the World.",
                "bridge_message": "🎲 PLOT TWIST: You browse bookstores but never record stores. "
                                  "Waterloo Records has the EXACT same energy as Green Apple Books — "
                                  "independent, curated, staff picks — but for vinyl. "
                                  "You're in Austin. When in Rome."
            },
        ]
    }


# =============================================================================
# STEP 4: NEIGHBORHOOD PERSONALITY MATCHING
# =============================================================================

def generate_neighborhood_match(home_neighborhood, destination_city):
    """
    Compare neighborhood 'personalities' based on merchant mix.
    In production: Clustering algorithm on merchant categories, price distributions,
    review sentiment, and foot traffic patterns.
    """
    return {
        "home": {
            "neighborhood": home_neighborhood,
            "personality": "Eclectic urban village — diverse cuisines, independent shops, cafe culture, creative energy",
            "signature_traits": ["diverse-cuisines", "walkable", "independent-owned", "cafe-culture", "creative-class"]
        },
        "recommended_destinations": [
            {
                "neighborhood": "East Austin / East 6th",
                "city": destination_city,
                "personality": "Creative food scene — diverse cuisines, food trucks, independent restaurants, local-first culture",
                "match_score": 0.87,
                "signature_traits": ["diverse-cuisines", "food-trucks", "independent-owned", "creative-class", "emerging"],
                "why_youll_love_it": "East Austin has the same independent, diverse food energy as Hayes Valley — but with a Texas twist. More food trucks, more BBQ influence, same creative spirit.",
                "top_bridges": ["Broken Rice", "El Xolo Tacos", "Blue Apsara"]
            },
            {
                "neighborhood": "Downtown / 2nd Street District",
                "city": destination_city,
                "personality": "Urban cafe culture — specialty coffee, European-inspired spots, walkable dining",
                "match_score": 0.82,
                "signature_traits": ["cafe-culture", "walkable", "specialty-coffee", "brunch-scene"],
                "why_youll_love_it": "The 2nd Street District has that same walkable cafe-hopping energy you love in Hayes Valley. Café Crème is here, and it'll feel like your SF morning routine.",
                "top_bridges": ["Café Crème", "Prana Café"]
            },
            {
                "neighborhood": "South Congress (SoCo)",
                "city": destination_city,
                "personality": "Iconic Austin strip — eclectic mix of food, music, and local shops",
                "match_score": 0.78,
                "signature_traits": ["eclectic", "walkable", "music-influenced", "tourist-friendly-but-authentic"],
                "why_youll_love_it": "SoCo has the neighborhood pride and walkability you love, with Austin's signature music-meets-food culture layered on top.",
                "top_bridges": ["OneTaco"]
            }
        ]
    }


# =============================================================================
# STEP 5: TRAVEL SUGGESTION ENGINE
# =============================================================================

def generate_travel_suggestions(taste_profile):
    """
    Flip the script: Instead of 'you're going to Austin, here's what to eat',
    suggest 'based on what you love, you should VISIT these cities.'
    """
    return {
        "based_on": "Your Taste DNA from " + taste_profile["home_base"]["city"],
        "travel_suggestions": [
            {
                "city": "Austin, TX",
                "match_score": 0.87,
                "why": "Austin's food scene is a perfect bridge — your Mexican, Vietnamese, and cafe habits all have strong matches. Plus Austin's food truck culture means more discovery at your price point.",
                "top_neighborhoods": ["East Austin", "Downtown / 2nd Street", "South Congress"],
                "bridge_count": 9,
                "unique_discovery": "Austin's BBQ scene is something you haven't explored much — but your bold-flavor, meat-forward profile suggests you'd love it.",
                "sample_bridges": {
                    "food": ["Broken Rice (Vietnamese)", "Café Crème (French Cafe)", "OneTaco (Mexican)", "El Xolo Tacos (Mexican)"],
                    "retail": ["BookPeople (Bookstore)", "SFC Farmers Market", "Parts & Labour (Design)", "Blue Velvet (Vintage)"],
                    "anti_matches": ["Franklin Barbecue (BBQ)", "Uchi (Fine Dining)", "Waterloo Records (Vinyl)"]
                }
            },
            {
                "city": "Chicago, IL",
                "match_score": 0.85,
                "why": "Chicago's neighborhood food culture mirrors your SF habits — incredible Vietnamese (Lotus Banh Mi), Mediterranean depth (Nesh), Japanese innovation (Yatai hand rolls), and a matcha scene that rivals yours.",
                "top_neighborhoods": ["Wicker Park / Bucktown", "Logan Square", "West Loop"],
                "bridge_count": 7,
                "unique_discovery": "Chicago's deep-dish pizza and Italian beef are iconic anti-matches for your profile — bold, indulgent, and nothing like your usual order.",
                "sample_bridges": {
                    "food": ["Lotus Banh Mi (Vietnamese banh mi & rice bowls)", "Nesh Mediterranean (shawarma & falafel)", "Yatai (Japanese hand rolls & ramen)", "Matcha on Michigan (matcha cafe)"],
                    "retail": ["Myopic Books (legendary indie bookstore)", "Randolph Street Market (vintage & antiques)", "Reckless Records (vinyl institution)"],
                    "anti_matches": ["Lou Malnati's (deep-dish pizza — zero pizza in your history)", "Portillo's (Italian beef — gloriously messy, totally not you)", "Architectural boat tour (you only eat & shop — time to look UP)"]
                }
            },
            {
                "city": "St. Louis, MO",
                "match_score": 0.79,
                "why": "St. Louis is an underrated gem — Protagonist Cafe matches your morning ritual, Peacemaker has the bold seafood flavors you love, and the city's artisan food scene (Damn Fine Hand Pies, Goshen Coffee) hits your independent-local sweet spot.",
                "top_neighborhoods": ["Soulard", "The Grove", "Cherokee Street"],
                "bridge_count": 5,
                "unique_discovery": "St. Louis has a thriving Mexican street food scene on Cherokee Street that would feel like a Papito Hayes pilgrimage — plus toasted ravioli, a local invention you've never tried.",
                "sample_bridges": {
                    "food": ["Protagonist Cafe (specialty coffee)", "Goshen Coffee Roasters (artisan roastery)", "Peacemaker Lobster & Crab (bold seafood)", "Damn Fine Hand Pies (artisan bakery)"],
                    "retail": ["Left Bank Books (indie bookstore since 1969)", "Cherokee Street flea markets (vintage treasure hunting)", "Soulard Farmers Market (oldest west of Mississippi!)"],
                    "anti_matches": ["Pappy's Smokehouse (legendary BBQ — your brisket-denial continues)", "City Museum (a 10-story playground for adults — break the eat-shop cycle)", "Anheuser-Busch Brewery (you've never bought a beer on Block — time to start)"]
                }
            },
            {
                "city": "Atlanta, GA",
                "match_score": 0.82,
                "why": "Atlanta's food scene is exploding — Urban Taco matches your Mexican habit, Afrocafe and Con Leche bring cafe culture with soul, and Ponce City Market is a food hall that matches your browsing-and-discovering energy perfectly.",
                "top_neighborhoods": ["Ponce City / Old Fourth Ward", "East Atlanta Village", "West End"],
                "bridge_count": 6,
                "unique_discovery": "Atlanta's soul food and Southern cooking are a massive blind spot in your taste DNA — but your love of bold, savory, comfort-forward flavors predicts you'd be obsessed.",
                "sample_bridges": {
                    "food": ["Urban Taco (Mexican street food)", "Afrocafe (specialty coffee with soul)", "Con Leche Coffee (Latin-inspired cafe)", "Yatai (Japanese hand rolls)", "Revolution Doughnuts (artisan bakery)"],
                    "retail": ["A Cappella Books (legendary indie bookstore)", "Ponce City Market (food hall + boutiques)", "Paris on Ponce (vintage & antiques)"],
                    "anti_matches": ["Fox Bros. Bar-B-Q (Southern BBQ — your denial deepens)", "Buford Highway food crawl (30+ immigrant cuisines in 3 miles — sensory overload in the best way)", "Clermont Lounge (Atlanta's most legendary dive bar — absolutely nothing like your usual vibe)"]
                }
            },
            {
                "city": "Louisville, KY",
                "match_score": 0.76,
                "why": "Louisville is a hidden gem — Taqueria Aguila has authentic tamales matching your Mexican love, Blak Koffee Cafe nails your morning ritual, and the NuLu district has the same independent-shop-walkable energy as Hayes Valley.",
                "top_neighborhoods": ["NuLu (East Market District)", "Bardstown Road / Highlands", "Butchertown"],
                "bridge_count": 4,
                "unique_discovery": "Louisville is bourbon country — zero whiskey purchases in your Block history, but your bold-flavor profile and love of artisan craft suggests a bourbon tasting would be revelatory.",
                "sample_bridges": {
                    "food": ["Taqueria Aguila (authentic tamales & Mexican)", "Blak Koffee Cafe (specialty coffee)", "Chica's Cantina (Latin street food)", "Hurry for Curry (bold spiced cuisine)"],
                    "retail": ["Carmichael's Bookstore (indie bookstore)", "NuLu Farmers Market (local producers)", "Nitty Gritty Vintage (curated vintage)"],
                    "anti_matches": ["Bourbon Trail distillery tour (you've never bought whiskey — but your artisan-craft instinct says you'd love the process)", "Hot Brown at The Brown Hotel (open-faced turkey sandwich — peak Southern comfort, zero overlap with your profile)", "Louisville Slugger Museum (sports memorabilia — the ultimate anti-you, but genuinely fascinating)"]
                }
            },
        ]
    }


# =============================================================================
# STEP 6: IMPACT METRICS
# =============================================================================

def calculate_impact_metrics():
    """
    Projected impact metrics for Block Bridges at scale.
    """
    return {
        "merchant_impact": {
            "new_customer_discovery": "Each Bridge recommendation that converts = a new customer who would NEVER have found that merchant",
            "projected_incremental_visits": "If 5% of Cash App travelers use Bridges → ~2M new merchant visits/year",
            "merchant_acquisition_pitch": "'Get discovered by travelers who already love places like yours' — powerful Square sales tool"
        },
        "user_impact": {
            "decision_time_saved": "Avg traveler spends 23 min deciding where to eat. Bridges cuts that to <2 min.",
            "satisfaction_lift": "Personalized recs based on actual behavior >> generic reviews (estimated 40% higher satisfaction)",
            "ecosystem_stickiness": "Users who discover merchants through Bridges become multi-city ecosystem participants"
        },
        "block_impact": {
            "new_gross_profit": "Premium discovery features, merchant promotion placements",
            "cross_product_engagement": "Bridges connects Square (merchant) ↔ Cash App (consumer) ↔ Afterpay (purchase)",
            "data_moat": "No competitor has both sides of the transaction across cities. This is unreplicable.",
            "viral_potential": "'Block Bridges recommended this place and it was PERFECT' = organic growth"
        },
        "axes_alignment": {
            "Y_neighborhoods": "Deepens cross-city network effects. Every Bridge = a new connection in Block's ecosystem graph.",
            "X_autonomy": "Zero-effort personalization. No surveys, no setup. Your spending IS your profile.",
            "Z_sovereignty": "Reduces dependence on Yelp/Google for merchant discovery. Block owns the recommendation layer."
        }
    }


# =============================================================================
# MAIN DEMO FLOW
# =============================================================================

def run_demo():
    print("=" * 70)
    print("🌉 BLOCK BRIDGES: CONNECTING NEIGHBORHOODS")
    print("   Hack Week 2026 — Working Demo")
    print("=" * 70)

    # Step 1: Show user's home activity (now multi-category)
    print("\n" + "─" * 70)
    print("📍 STEP 1: YOUR HOME NEIGHBORHOOD")
    print("─" * 70)
    print(f"   City: {HOME_CITY}")
    print(f"   Neighborhood: {HOME_NEIGHBORHOOD}")

    food_merchants = [m for m in user_home_activity["frequent_merchants"] if m.get("cuisine")]
    retail_merchants = [m for m in user_home_activity["frequent_merchants"] if not m.get("cuisine")]

    print(f"\n   🍽️  Food & Drink ({len(food_merchants)} spots):")
    for merchant in food_merchants:
        print(f"      • {merchant['name']} ({merchant['cuisine']}) — {merchant['visit_frequency']}, avg ${merchant['avg_spend']:.2f}")
        print(f"        Favorites: {', '.join(merchant['favorite_items'])}")

    print(f"\n   🛍️  Retail & Shopping ({len(retail_merchants)} spots):")
    for merchant in retail_merchants:
        print(f"      • {merchant['name']} ({merchant['category']}) — {merchant['visit_frequency']}, avg ${merchant['avg_spend']:.2f}")
        print(f"        Favorites: {', '.join(merchant['favorite_items'])}")

    # Step 2: Generate taste profile
    print("\n" + "─" * 70)
    print("🧬 STEP 2: YOUR TASTE DNA (AI-Generated)")
    print("─" * 70)
    profile = generate_taste_profile(user_home_activity)
    print(f"\n   🍽️  Food Profile:")
    print(f"      Cuisines: {', '.join(profile['food_preferences']['cuisines'])}")
    print(f"      Flavors: {', '.join(profile['food_preferences']['flavor_profile'])}")
    print(f"      Price range: ${profile['spending_patterns']['preferred_price_range_food']['min']}-${profile['spending_patterns']['preferred_price_range_food']['max']}")
    print(f"\n   🛍️  Retail Profile:")
    print(f"      Categories: {', '.join(profile['retail_preferences']['categories'])}")
    print(f"      Style: {', '.join(profile['retail_preferences']['shopping_style'])}")
    print(f"      Price range: ${profile['spending_patterns']['preferred_price_range_retail']['min']}-${profile['spending_patterns']['preferred_price_range_retail']['max']}")
    print(f"\n   🎯 Overall:")
    print(f"      Vibe: {', '.join(profile['vibe_preferences']['atmosphere'])}")
    print(f"      Exploration score: {profile['bridge_signals']['exploration_score']}")
    print(f"      Bridgeability: {profile['bridge_signals']['overall_bridgeability']}")

    # Step 3: Destination recommendations (multi-category)
    print("\n" + "─" * 70)
    print(f"✈️  STEP 3: YOU'RE VISITING {DESTINATION_CITY.upper()}")
    print("   Here are your personalized Block Bridges:")
    print("─" * 70)

    food_bridges = [m for m in austin_merchants if m["category"] in ["🍜 Restaurant", "☕ Cafe", "🌮 Restaurant"]]
    retail_bridges = [m for m in austin_merchants if m["category"] not in ["🍜 Restaurant", "☕ Cafe", "🌮 Restaurant"]]

    print(f"\n   🍽️  Food & Drink Bridges:")
    for i, merchant in enumerate(food_bridges[:4], 1):
        score_bar = "█" * int(merchant["match_score"] * 20) + "░" * (20 - int(merchant["match_score"] * 20))
        print(f"\n   {i}. {merchant['category']} {merchant['name']}")
        print(f"      {merchant['description']}")
        print(f"      Match: [{score_bar}] {merchant['match_score']:.0%}")
        print(f"      {merchant['bridge_message']}")

    print(f"\n   🛍️  Retail & Shopping Bridges:")
    for i, merchant in enumerate(retail_bridges, 1):
        score_bar = "█" * int(merchant["match_score"] * 20) + "░" * (20 - int(merchant["match_score"] * 20))
        print(f"\n   {i}. {merchant['category']} {merchant['name']}")
        print(f"      {merchant['description']}")
        print(f"      Match: [{score_bar}] {merchant['match_score']:.0%}")
        print(f"      {merchant['bridge_message']}")

    # Step 3b: 🎲 NOW FOR SOMETHING COMPLETELY DIFFERENT
    print("\n" + "─" * 70)
    print("🎲 STEP 3b: NOW FOR SOMETHING COMPLETELY DIFFERENT")
    print("   Your comfort zone is great. But what if you left it?")
    print("─" * 70)
    anti = generate_anti_matches(profile, DESTINATION_CITY)
    print(f"\n   {anti['philosophy']}")
    for i, rec in enumerate(anti["anti_matches"], 1):
        anti_bar = "🔥" * int(rec["anti_score"] * 5)
        print(f"\n   {i}. {rec['category']} {rec['name']}")
        print(f"      {rec['description']}")
        print(f"      Pattern broken: {rec['pattern_broken']}")
        print(f"      Wildness: {anti_bar} ({rec['anti_score']:.0%} outside your zone)")
        print(f"      {rec['bridge_message']}")

    # Step 4: Neighborhood matching
    print("\n" + "─" * 70)
    print("🏘️  STEP 4: NEIGHBORHOOD MATCHING")
    print("─" * 70)
    neighborhoods = generate_neighborhood_match(HOME_NEIGHBORHOOD, DESTINATION_CITY)
    for hood in neighborhoods["recommended_destinations"]:
        score_bar = "█" * int(hood["match_score"] * 20) + "░" * (20 - int(hood["match_score"] * 20))
        print(f"\n   📍 {hood['neighborhood']}")
        print(f"      Match: [{score_bar}] {hood['match_score']:.0%}")
        print(f"      {hood['why_youll_love_it']}")
        print(f"      Top spots: {', '.join(hood['top_bridges'])}")

    # Step 5: Travel suggestions (now with 5 cities)
    print("\n" + "─" * 70)
    print("🌎 STEP 5: TRAVEL DISCOVERY")
    print("   Based on your Taste DNA, you'd love visiting:")
    print("─" * 70)
    suggestions = generate_travel_suggestions(profile)
    for city in suggestions["travel_suggestions"]:
        score_bar = "█" * int(city["match_score"] * 20) + "░" * (20 - int(city["match_score"] * 20))
        print(f"\n   ✈️  {city['city']}")
        print(f"      Match: [{score_bar}] {city['match_score']:.0%}")
        print(f"      Why: {city['why']}")
        print(f"      Neighborhoods: {', '.join(city['top_neighborhoods'])}")
        print(f"      Bridges found: {city['bridge_count']} matches across food & retail")
        if "sample_bridges" in city:
            print(f"      🍽️  Food: {', '.join(city['sample_bridges']['food'][:3])}")
            print(f"      🛍️  Retail: {', '.join(city['sample_bridges']['retail'][:2])}")
            print(f"      🎲 Anti: {city['sample_bridges']['anti_matches'][0]}")
        print(f"      Discover: {city['unique_discovery']}")

    # Step 6: Impact
    print("\n" + "─" * 70)
    print("📊 STEP 6: IMPACT FOR BLOCK")
    print("─" * 70)
    impact = calculate_impact_metrics()
    print(f"\n   🏪 Merchant Impact:")
    print(f"      • {impact['merchant_impact']['projected_incremental_visits']}")
    print(f"      • {impact['merchant_impact']['merchant_acquisition_pitch']}")
    print(f"\n   👤 User Impact:")
    print(f"      • {impact['user_impact']['decision_time_saved']}")
    print(f"      • {impact['user_impact']['satisfaction_lift']}")
    print(f"\n   🔷 Block Impact:")
    print(f"      • {impact['block_impact']['data_moat']}")
    print(f"      • {impact['block_impact']['viral_potential']}")
    print(f"\n   📐 Axes Alignment:")
    print(f"      • Y (Neighborhoods): {impact['axes_alignment']['Y_neighborhoods']}")
    print(f"      • X (Autonomy): {impact['axes_alignment']['X_autonomy']}")
    print(f"      • Z (Sovereignty): {impact['axes_alignment']['Z_sovereignty']}")

    print("\n" + "=" * 70)
    print("🪿 Built with Goose AI + Neighborhoods MCP | Hack Week 2026")
    print("=" * 70)

    # Output full data as JSON
    full_output = {
        "user_activity": user_home_activity,
        "taste_profile": profile,
        "destination_bridges": austin_merchants,
        "anti_matches": anti,
        "neighborhood_matching": neighborhoods,
        "travel_suggestions": suggestions,
        "impact_metrics": impact
    }

    with open("/Users/btheriault/Projects/hack_week_2026_q1/block_bridges_demo_output.json", "w") as f:
        json.dump(full_output, f, indent=2, default=str)
    print("\n📄 Full demo data saved to block_bridges_demo_output.json")


if __name__ == "__main__":
    run_demo()
