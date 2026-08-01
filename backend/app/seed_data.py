"""Static seed dataset for local development and demos.

All photo IDs point to real, publicly hotlinkable Unsplash images (verified
reachable at seed time). Coordinates are approximate neighborhood-level
locations for demo map pins, not precise addresses.
"""

_UNSPLASH = "https://images.unsplash.com/photo-{id}?w={w}&q=80&auto=format&fit=crop"

_EXTERIORS = [
    "1568605114967-8130f3a36994",
    "1580587771525-78b9dba3b914",
    "1560518883-ce09059eeffa",
    "1600596542815-ffad4c1539a9",
    "1600585154340-be6161a56a0c",
    "1600607687939-ce8a6c25118c",
    "1600607687920-4e2a09cf159d",
    "1600566753086-00f18fb6b3ea",
    "1600585154526-990dced4db0d",
    "1524758631624-e2822e304c36",
    "1523217582562-09d0def993a6",
    "1583608205776-bfd35f0d9f83",
    "1613977257363-707ba9348227",
    "1605146769289-440113cc3d00",
    "1502672260266-1c1ef2d93688",
    "1568605117036-5fe5e7bab0b7",
    "1570129477492-45c003edd2be",
    "1576941089067-2de3c901e126",
    "1449844908441-8829872d2607",
    "1490644658840-3f2e3f8c5625",
    "1479839672679-a46483c0e7c8",
    "1484154218962-a197022b5858",
    "1560185127-6ed189bf02f4",
    "1556909212-d5b604d0c90d",
    "1615529182904-14819c35db37",
    "1613490493576-7fde63acd811",
    "1512915922686-57c11dde9b6b",
]

_INTERIORS = [
    "1512917774080-9991f1c4c750",
    "1522708323590-d24dbb6b0267",
    "1493809842364-78817add7ffb",
    "1484101403633-562f891dc89a",
    "1560448204-e02f11c3d0e2",
    "1502005229762-cf1b2da7c5d6",
    "1595526114035-0d45ed16cfbf",
    "1616594039964-ae9021a400a0",
    "1583847268964-b28dc8f51f92",
    "1556911220-e15b29be8c8f",
    "1600489000022-c2086d79f9d4",
    "1584622650111-993a426fbf0a",
    "1620626011761-996317b8d101",
    "1512918728675-ed5a9ecdebfd",
    "1584622781564-1d987f7333c1",
    "1622015663084-307d19eabbbf",
]


def _exterior(i: int, w: int = 1200) -> str:
    return _UNSPLASH.format(id=_EXTERIORS[i % len(_EXTERIORS)], w=w)


def _interior(i: int, w: int = 1200) -> str:
    return _UNSPLASH.format(id=_INTERIORS[i % len(_INTERIORS)], w=w)


def _gallery(k: int) -> list[str]:
    return [_exterior(k), _interior(2 * k), _interior(2 * k + 1)]


_RAW = [
    # --- Austin, TX ---
    dict(
        title="Modern Downtown Loft-Style Apartment",
        description=(
            "A bright 2-bedroom apartment in the heart of downtown Austin with floor-to-ceiling "
            "windows, exposed concrete accents, and skyline views. Walk to restaurants, live music, "
            "and the lake trail."
        ),
        listing_type="rent", price=1450, property_type="Apartment",
        bedrooms=2, bathrooms=2, area_sqft=980, year_built=2016,
        address="301 W 5th St", location="Downtown", city="Austin", state="TX", zip_code="78701",
        lat=30.2687, lng=-97.7466,
        tags=["downtown", "near-transit", "pet-friendly", "newly-renovated"],
    ),
    dict(
        title="Charming Bungalow near Zilker Park",
        description=(
            "Sun-filled 3-bedroom bungalow two blocks from Zilker Park with a renovated kitchen, "
            "hardwood floors, and a large fenced backyard. Great for families who love the outdoors."
        ),
        listing_type="sale", price=415000, property_type="House",
        bedrooms=3, bathrooms=2, area_sqft=1650, year_built=1962,
        address="1900 Barton Springs Rd", location="Zilker", city="Austin", state="TX", zip_code="78704",
        lat=30.2669, lng=-97.7728,
        tags=["near-schools", "quiet-street", "garage", "backyard"],
    ),
    dict(
        title="Stylish Studio on South Congress",
        description=(
            "Walkable studio steps from the shops and cafes of South Congress. Freshly painted with "
            "in-unit laundry and a private balcony — ideal for a single professional."
        ),
        listing_type="rent", price=1350, property_type="Apartment",
        bedrooms=1, bathrooms=1, area_sqft=620, year_built=2005,
        address="1400 S Congress Ave", location="South Congress", city="Austin", state="TX", zip_code="78704",
        lat=30.2500, lng=-97.7500,
        tags=["downtown", "walkable", "near-transit"],
    ),
    dict(
        title="Family Home in Mueller with Community Pool",
        description=(
            "Spacious 4-bedroom home in the master-planned Mueller neighborhood, featuring an open "
            "floor plan, upgraded kitchen island, and access to community pools, parks, and top-rated schools."
        ),
        listing_type="sale", price=525000, property_type="House",
        bedrooms=4, bathrooms=3, area_sqft=2400, year_built=2014,
        address="4700 Mueller Blvd", location="Mueller", city="Austin", state="TX", zip_code="78723",
        lat=30.2980, lng=-97.7050,
        tags=["near-schools", "pool", "gated-community", "garage"],
    ),
    # --- Seattle, WA ---
    dict(
        title="Bright 2BR Apartment near Capitol Hill",
        description=(
            "A light-filled 2-bedroom apartment on a quiet block of Capitol Hill, close to light rail, "
            "coffee shops, and nightlife. Recently updated bathroom and in-building gym."
        ),
        listing_type="rent", price=2100, property_type="Apartment",
        bedrooms=2, bathrooms=1, area_sqft=900, year_built=2009,
        address="1200 E Pike St", location="Capitol Hill", city="Seattle", state="WA", zip_code="98122",
        lat=47.6231, lng=-122.3200,
        tags=["downtown", "near-transit", "pet-friendly"],
    ),
    dict(
        title="Craftsman House in Ballard",
        description=(
            "Beautifully maintained 3-bedroom craftsman on a tree-lined Ballard street, minutes from "
            "the locks and the farmers market. Updated kitchen, original woodwork, detached garage."
        ),
        listing_type="sale", price=689000, property_type="House",
        bedrooms=3, bathrooms=2, area_sqft=1800, year_built=1948,
        address="2200 NW 65th St", location="Ballard", city="Seattle", state="WA", zip_code="98107",
        lat=47.6683, lng=-122.3843,
        tags=["near-schools", "quiet-street", "garage", "newly-renovated"],
    ),
    dict(
        title="Modern Condo with Sound Views",
        description=(
            "Sleek 2-bedroom condo on Queen Anne with sweeping views of Puget Sound. Floor-to-ceiling "
            "windows, secure parking, and a rooftop deck shared with residents."
        ),
        listing_type="sale", price=749000, property_type="Condo",
        bedrooms=2, bathrooms=2, area_sqft=1150, year_built=2018,
        address="100 W Highland Dr", location="Queen Anne", city="Seattle", state="WA", zip_code="98119",
        lat=47.6371, lng=-122.3568,
        tags=["waterfront", "downtown", "gated-community"],
    ),
    dict(
        title="Cozy 1BR near Fremont Bridge",
        description=(
            "Compact and comfortable 1-bedroom rental a short stroll from the Fremont Bridge and "
            "the neighborhood's cafes and breweries. Pet-friendly building with bike storage."
        ),
        listing_type="rent", price=1650, property_type="Apartment",
        bedrooms=1, bathrooms=1, area_sqft=700, year_built=2001,
        address="3400 Fremont Ave N", location="Fremont", city="Seattle", state="WA", zip_code="98103",
        lat=47.6510, lng=-122.3500,
        tags=["near-transit", "walkable", "pet-friendly"],
    ),
    # --- Denver, CO ---
    dict(
        title="Industrial Loft in LoDo",
        description=(
            "Exposed brick and timber beams define this 1-bedroom loft in Lower Downtown, walking "
            "distance to Union Station, Coors Field, and dozens of restaurants."
        ),
        listing_type="rent", price=1900, property_type="Loft",
        bedrooms=1, bathrooms=1, area_sqft=850, year_built=1998,
        address="1700 Wynkoop St", location="LoDo", city="Denver", state="CO", zip_code="80202",
        lat=39.7515, lng=-104.9990,
        tags=["downtown", "near-transit", "newly-renovated"],
    ),
    dict(
        title="Classic Home near Washington Park",
        description=(
            "Charming 4-bedroom home two blocks from Washington Park with a remodeled kitchen, "
            "finished basement, and mature landscaping on a quiet, family-friendly street."
        ),
        listing_type="sale", price=610000, property_type="House",
        bedrooms=4, bathrooms=3, area_sqft=2200, year_built=1954,
        address="900 S Franklin St", location="Washington Park", city="Denver", state="CO", zip_code="80209",
        lat=39.7047, lng=-104.9720,
        tags=["near-schools", "quiet-street", "garage", "backyard"],
    ),
    dict(
        title="Modern Townhouse in the Highlands",
        description=(
            "Contemporary 3-bedroom townhouse with a rooftop deck and downtown skyline views, close "
            "to the boutiques and restaurants of 32nd Avenue."
        ),
        listing_type="sale", price=560000, property_type="Townhouse",
        bedrooms=3, bathrooms=2.5, area_sqft=1750, year_built=2019,
        address="3200 Vallejo St", location="Highlands", city="Denver", state="CO", zip_code="80211",
        lat=39.7625, lng=-105.0125,
        tags=["near-schools", "garage", "newly-renovated"],
    ),
    dict(
        title="Affordable Studio near Downtown Denver",
        description=(
            "Budget-friendly studio a quick bus ride from downtown Denver, freshly painted with new "
            "flooring throughout. A great starter rental near transit."
        ),
        listing_type="rent", price=1200, property_type="Apartment",
        bedrooms=1, bathrooms=1, area_sqft=550, year_built=1995,
        address="1100 Capitol Hill Ave", location="Capitol Hill", city="Denver", state="CO", zip_code="80218",
        lat=39.7350, lng=-104.9750,
        tags=["downtown", "near-transit", "walkable"],
    ),
    # --- Miami, FL ---
    dict(
        title="Luxury High-Rise Condo in Brickell",
        description=(
            "Waterfront 2-bedroom condo in a full-amenity Brickell tower with a private balcony, "
            "resort-style pool, gym, and 24-hour concierge overlooking Biscayne Bay."
        ),
        listing_type="sale", price=875000, property_type="Condo",
        bedrooms=2, bathrooms=2, area_sqft=1300, year_built=2017,
        address="1450 Brickell Bay Dr", location="Brickell", city="Miami", state="FL", zip_code="33131",
        lat=25.7617, lng=-80.1918,
        tags=["waterfront", "downtown", "gated-community", "pool"],
    ),
    dict(
        title="Mediterranean Villa in Coral Gables",
        description=(
            "Grand 5-bedroom Mediterranean-style villa with a private pool, lush courtyard, and "
            "circular driveway on a gated, tree-canopied street in Coral Gables."
        ),
        listing_type="sale", price=1250000, property_type="Villa",
        bedrooms=5, bathrooms=4, area_sqft=3600, year_built=1998,
        address="1000 Coral Way", location="Coral Gables", city="Miami", state="FL", zip_code="33134",
        lat=25.7215, lng=-80.2684,
        tags=["near-schools", "pool", "gated-community", "garage"],
    ),
    dict(
        title="Trendy 1BR Apartment in Wynwood",
        description=(
            "Industrial-chic 1-bedroom in the middle of the Wynwood Arts District, surrounded by "
            "galleries, murals, and rooftop bars. Building has a shared pool and coworking lounge."
        ),
        listing_type="rent", price=2050, property_type="Apartment",
        bedrooms=1, bathrooms=1, area_sqft=750, year_built=2020,
        address="250 NW 24th St", location="Wynwood", city="Miami", state="FL", zip_code="33127",
        lat=25.8010, lng=-80.1990,
        tags=["downtown", "walkable", "pet-friendly"],
    ),
    dict(
        title="Family House near Top-Rated Schools",
        description=(
            "Well-kept 4-bedroom single-family home in Kendall with a screened-in pool and a two-car "
            "garage, zoned for some of Miami-Dade's top-rated schools."
        ),
        listing_type="sale", price=489000, property_type="House",
        bedrooms=4, bathrooms=3, area_sqft=2300, year_built=1991,
        address="8800 SW 100th St", location="Kendall", city="Miami", state="FL", zip_code="33156",
        lat=25.6796, lng=-80.3173,
        tags=["near-schools", "pool", "garage", "quiet-street"],
    ),
    # --- Chicago, IL ---
    dict(
        title="Sunny 2BR in Lincoln Park",
        description=(
            "Airy 2-bedroom rental on a leafy Lincoln Park block near the zoo and lakefront trail, "
            "with an updated kitchen and in-unit washer/dryer."
        ),
        listing_type="rent", price=2400, property_type="Apartment",
        bedrooms=2, bathrooms=2, area_sqft=1100, year_built=2003,
        address="2400 N Clark St", location="Lincoln Park", city="Chicago", state="IL", zip_code="60614",
        lat=41.9214, lng=-87.6513,
        tags=["near-schools", "walkable", "pet-friendly"],
    ),
    dict(
        title="Renovated Brownstone in Wicker Park",
        description=(
            "Fully renovated 3-bedroom brownstone in Wicker Park with exposed brick, a chef's "
            "kitchen, and a rooftop deck overlooking the neighborhood's boutiques and music venues."
        ),
        listing_type="sale", price=720000, property_type="Townhouse",
        bedrooms=3, bathrooms=2.5, area_sqft=2000, year_built=1905,
        address="1500 N Damen Ave", location="Wicker Park", city="Chicago", state="IL", zip_code="60622",
        lat=41.9088, lng=-87.6796,
        tags=["downtown", "newly-renovated", "garage"],
    ),
    dict(
        title="Classic Home near the University",
        description=(
            "Solid 4-bedroom brick home in Hyde Park with a sunroom, formal dining room, and a deep "
            "backyard, walking distance to the university and the lakefront."
        ),
        listing_type="sale", price=399000, property_type="House",
        bedrooms=4, bathrooms=2, area_sqft=2100, year_built=1927,
        address="5500 S Kimbark Ave", location="Hyde Park", city="Chicago", state="IL", zip_code="60637",
        lat=41.7943, lng=-87.5907,
        tags=["near-schools", "quiet-street", "garage", "backyard"],
    ),
    dict(
        title="High-Rise Studio in The Loop",
        description=(
            "Efficient studio in a full-service high-rise in The Loop, steps from the L train, "
            "Millennium Park, and the Riverwalk. Building offers a gym and 24-hour doorman."
        ),
        listing_type="rent", price=1550, property_type="Apartment",
        bedrooms=1, bathrooms=1, area_sqft=600, year_built=2010,
        address="200 N State St", location="The Loop", city="Chicago", state="IL", zip_code="60601",
        lat=41.8786, lng=-87.6298,
        tags=["downtown", "near-transit", "walkable"],
    ),
    # --- San Francisco, CA ---
    dict(
        title="Modern 1BR in the Mission",
        description=(
            "Updated 1-bedroom apartment in the Mission District with a private patio, in-unit "
            "laundry, and easy access to BART, restaurants, and Dolores Park."
        ),
        listing_type="rent", price=2800, property_type="Apartment",
        bedrooms=1, bathrooms=1, area_sqft=680, year_built=2007,
        address="2200 Mission St", location="Mission District", city="San Francisco", state="CA", zip_code="94110",
        lat=37.7599, lng=-122.4148,
        tags=["downtown", "walkable", "pet-friendly"],
    ),
    dict(
        title="Victorian House in Noe Valley",
        description=(
            "Beautifully restored 3-bedroom Victorian in Noe Valley with period details, a modern "
            "kitchen, and a landscaped garden on a quiet, family-friendly street."
        ),
        listing_type="sale", price=1650000, property_type="House",
        bedrooms=3, bathrooms=2, area_sqft=1900, year_built=1908,
        address="1200 Church St", location="Noe Valley", city="San Francisco", state="CA", zip_code="94114",
        lat=37.7502, lng=-122.4337,
        tags=["near-schools", "quiet-street", "garage", "newly-renovated"],
    ),
    dict(
        title="Sleek Condo in SoMa with City Views",
        description=(
            "Contemporary 2-bedroom condo in a SoMa high-rise with floor-to-ceiling windows, secure "
            "parking, and a shared roof deck with panoramic city views."
        ),
        listing_type="sale", price=980000, property_type="Condo",
        bedrooms=2, bathrooms=2, area_sqft=1050, year_built=2015,
        address="400 Folsom St", location="SoMa", city="San Francisco", state="CA", zip_code="94103",
        lat=37.7785, lng=-122.4056,
        tags=["downtown", "near-transit", "gated-community"],
    ),
    dict(
        title="Spacious Family Home near Schools & Beach",
        description=(
            "Roomy 4-bedroom home in the Sunset District a few blocks from Ocean Beach, with a "
            "garage, fenced yard, and easy access to several highly-rated elementary schools."
        ),
        listing_type="sale", price=1150000, property_type="House",
        bedrooms=4, bathrooms=3, area_sqft=2200, year_built=1962,
        address="2100 Irving St", location="Sunset District", city="San Francisco", state="CA", zip_code="94122",
        lat=37.7431, lng=-122.4914,
        tags=["near-schools", "quiet-street", "garage", "backyard"],
    ),
    # --- Indianapolis, IN ---
    dict(
        title="Affordable Starter Home near Top Schools",
        description=(
            "Move-in ready 3-bedroom starter home in Broad Ripple with a renovated kitchen, fenced "
            "backyard, and attached garage, zoned for highly-rated elementary schools."
        ),
        listing_type="sale", price=235000, property_type="House",
        bedrooms=3, bathrooms=2, area_sqft=1450, year_built=1985,
        address="6200 Guilford Ave", location="Broad Ripple", city="Indianapolis", state="IN", zip_code="46220",
        lat=39.8681, lng=-86.1394,
        tags=["near-schools", "quiet-street", "garage", "backyard"],
    ),
    dict(
        title="Modern Downtown Indy Apartment",
        description=(
            "Newly built 2-bedroom apartment in downtown Indianapolis, an easy walk to the Cultural "
            "Trail, Circle Centre, and Lucas Oil Stadium. In-unit laundry and secure garage parking."
        ),
        listing_type="rent", price=1100, property_type="Apartment",
        bedrooms=2, bathrooms=1, area_sqft=850, year_built=2021,
        address="150 W Market St", location="Downtown", city="Indianapolis", state="IN", zip_code="46204",
        lat=39.7684, lng=-86.1581,
        tags=["downtown", "near-transit", "pet-friendly"],
    ),
    dict(
        title="Historic Home in Meridian-Kessler",
        description=(
            "Stately 4-bedroom historic home in Meridian-Kessler with original hardwood floors, a "
            "wraparound porch, and an updated kitchen, on a quiet street near several top schools."
        ),
        listing_type="sale", price=310000, property_type="House",
        bedrooms=4, bathrooms=2.5, area_sqft=2100, year_built=1932,
        address="5400 N Pennsylvania St", location="Meridian-Kessler", city="Indianapolis", state="IN", zip_code="46208",
        lat=39.8447, lng=-86.1522,
        tags=["near-schools", "quiet-street", "garage", "newly-renovated"],
    ),
    dict(
        title="Trendy Loft near Fountain Square",
        description=(
            "Compact 1-bedroom loft above the shops of Fountain Square, walkable to restaurants, "
            "record stores, and the neighborhood's famous vintage bowling alley."
        ),
        listing_type="rent", price=950, property_type="Loft",
        bedrooms=1, bathrooms=1, area_sqft=620, year_built=1925,
        address="1105 Prospect St", location="Fountain Square", city="Indianapolis", state="IN", zip_code="46203",
        lat=39.7597, lng=-86.1391,
        tags=["downtown", "walkable", "pet-friendly"],
    ),
]


def get_seed_properties() -> list[dict]:
    """Return the full seed dataset with computed image fields attached."""
    properties = []
    for k, item in enumerate(_RAW):
        gallery = _gallery(k)
        properties.append({**item, "image_url": gallery[0], "images": gallery})
    return properties
