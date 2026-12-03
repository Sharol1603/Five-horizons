# -*- coding: utf-8 -*-
"""
CONTENT FOR FIVE HORIZONS
Everything the travel guide says lives here (taken from places.docx).
Edit this file, then run:  python3 tools/build.py   to regenerate every page.
"""

# Month categories used by the "When to go" planner
CATS = {
    "prime": "Prime time",
    "lively": "Lively & busy",
    "calm": "Calm & quiet",
    "none": "Not covered in guide",
}

MONTHS = ["January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def months(spec):
    """spec = [(first_month, last_month, category, note), ...] (1-12)"""
    out = {}
    for a, b, cat, note in spec:
        for m in range(a, b + 1):
            out[m] = (cat, note)
    return [out.get(i, ("none", "Our guide doesn't cover this month. Check the forecast and local events before you book.")) for i in range(1, 13)]


DESTS = [
    # ------------------------------------------------------------------ BALI
    dict(
        slug="bali", file="bali.html", name="Bali", country="Indonesia", code="DPS",
        chapter=1, title="The Island of Gods", sub="Where Nature Meets Spirituality",
        mood="Calm & spiritual", pick="Temples, terraces & volcano sunrises",
        opener="Our first chapter begins where the sea meets the sky and the temples keep watch.",
        intro=("Bali is a tropical paradise famous for its beautiful beaches, ancient Hindu temples, lush green "
               "rice terraces and vibrant traditions. From breathtaking sunsets and volcanic mountains to peaceful "
               "jungle retreats, Bali offers a beautiful blend of adventure, culture and relaxation. Its unique "
               "Balinese Hindu traditions, colourful ceremonies and traditional dance performances make it much "
               "more than just a beach destination."),
        note="Rise early — Mount Batur saves its best light for sunrise.",
        passport=dict(Currency="Indonesian rupiah", Language="Indonesian & Balinese", Airport="Ngurah Rai (DPS)"),
        tz="Asia/Makassar", objpos="78% 50%", emoji="\U0001F33A",
        facts=[
            "Known as the Island of the Gods because of its rich spiritual culture and thousands of temples.",
            "Balinese people celebrate Nyepi, the Day of Silence, when the entire island observes a 24-hour period of silence.",
            "Traditional rice farming follows an ancient cooperative irrigation system called Subak.",
            "Bali has active volcanoes, including Mount Batur and Mount Agung.",
        ],
        months=months([
            (1, 3, "calm", "Rainy season — suitable for quieter holidays and wellness retreats."),
            (4, 6, "prime", "Pleasant weather, beautiful greenery and fewer crowds."),
            (7, 8, "lively", "Peak tourist season, ideal for beaches and outdoor adventures."),
            (9, 10, "prime", "Great weather with comparatively fewer tourists."),
            (11, 12, "calm", "Rainy season — suitable for quieter holidays and wellness retreats."),
        ]),
        places=[
            ("Uluwatu Temple", "\U0001F305", "Sunset", "Dramatic ocean views and traditional sunset performances."),
            ("Tegallalang Rice Terraces", "\U0001F33E", "Landscape", "Stunning landscapes of layered green rice fields."),
            ("Nusa Penida", "\U0001F3DD️", "Island", "Famous for dramatic cliffs and crystal-clear waters."),
            ("Tanah Lot Temple", "\U0001F6D5", "Sea temple", "An iconic sea temple surrounded by ocean waves."),
            ("Ubud", "\U0001F3A8", "Culture", "The cultural heart of Bali, filled with art, nature and traditional experiences."),
            ("Mount Batur", "\U0001F30B", "Sunrise", "A spectacular volcanic mountain famous for sunrise views."),
        ],
        museums=[
            ("Agung Rai Museum of Art (ARMA)", "Traditional and contemporary Balinese art."),
            ("Museum Puri Lukisan", "Historic Balinese paintings and wood carvings."),
            ("Bali Museum, Denpasar", "Balinese history, culture and traditional artefacts."),
            ("Neka Art Museum", "A collection of Indonesian and Balinese paintings."),
        ],
        acts=[
            "Watch a traditional Kecak fire dance at Uluwatu.",
            "Experience a sunrise trek up Mount Batur.",
            "Try surfing at Kuta or Canggu Beach.",
            "Explore waterfalls and jungle trails.",
            "Take a Balinese cooking class.",
            "Enjoy a traditional spa and flower bath.",
            "Go snorkelling or scuba diving around Nusa Penida.",
        ],
        food=["Nasi Goreng", "Mie Goreng", "Sate Lilit", "Ayam Betutu"], food_emoji="\U0001F35C",
    ),
    # ----------------------------------------------------------------- TOKYO
    dict(
        slug="tokyo", file="tokyo.html", name="Tokyo", country="Japan", code="HND",
        chapter=2, title="The City of the Future", sub="Where Tradition Meets Technology",
        mood="Neon & curious", pick="Neon streets, sakura & ancient shrines",
        opener="Chapter two is written in neon — and in the quiet courtyards hiding behind it.",
        intro=("Tokyo is a fascinating city where ancient Japanese traditions coexist with futuristic technology, "
               "neon-lit streets, anime culture and extraordinary architecture. From peaceful cherry blossom gardens "
               "and centuries-old temples to robot-inspired experiences, gaming arcades and innovative restaurants, "
               "Tokyo offers something for every kind of traveler. It is a destination where every neighbourhood "
               "feels like a completely different world."),
        note="Come for the neon, stay for the quiet shrines.",
        passport=dict(Currency="Japanese yen", Language="Japanese", Airport="Haneda (HND)"),
        tz="Asia/Tokyo", objpos="86% 50%", emoji="\U0001F338",
        facts=[
            "Tokyo was formerly known as Edo before becoming Japan’s capital.",
            "Japan’s famous Shinkansen bullet trains can travel at speeds of up to 320 km/h.",
            "Tokyo has some of the world’s busiest pedestrian crossings, particularly Shibuya Crossing.",
            "Cherry blossom season, known as Sakura, transforms the city into a beautiful pink landscape.",
            "Japan has a unique vending-machine culture, offering everything from hot drinks to unusual snacks.",
        ],
        months=months([
            (3, 4, "prime", "Cherry blossoms, pleasant spring weather and beautiful parks."),
            (5, 5, "prime", "Comfortable sightseeing, greenery and cultural festivals."),
            (6, 8, "lively", "Summer festivals, fireworks and lively street experiences — although it can be hot and humid."),
            (10, 11, "prime", "Beautiful autumn foliage and comfortable sightseeing weather."),
            (12, 12, "calm", "Winter illuminations, seasonal food and fewer crowds."),
            (1, 2, "calm", "Winter illuminations, seasonal food and fewer crowds."),
        ]),
        places=[
            ("Shibuya Crossing", "\U0001F6A6", "Icon", "Experience one of the world’s busiest pedestrian crossings."),
            ("Tokyo Skytree", "\U0001F5FC", "Views", "Enjoy spectacular panoramic views of the city."),
            ("Senso-ji Temple", "⛩️", "Temple", "Explore Tokyo’s oldest famous Buddhist temple."),
            ("Shinjuku", "\U0001F303", "Nightlife", "Discover skyscrapers, nightlife and vibrant entertainment streets."),
            ("Akihabara", "\U0001F3AE", "Anime & games", "The ultimate destination for anime, manga, gaming and electronics."),
            ("Meiji Jingu", "\U0001F333", "Shrine", "A peaceful Shinto shrine surrounded by a beautiful forest."),
            ("Mount Fuji", "\U0001F5FB", "Day trip", "Take a memorable day trip to Japan’s iconic mountain."),
        ],
        museums=[
            ("teamLab Planets", "An immersive digital art experience featuring interactive light, water and spectacular installations."),
            ("Tokyo National Museum", "Discover Japanese art, samurai armour and historical treasures."),
            ("Edo-Tokyo Museum", "Explore how Tokyo evolved from the Edo period into a modern metropolis."),
            ("Ghibli Museum", "Step into the magical world of Studio Ghibli animation."),
            ("Miraikan", "National Museum of Emerging Science and Innovation — explore robotics, space and future technology."),
        ],
        acts=[
            "Experience an immersive digital art exhibition at teamLab.",
            "Dress up in a traditional Japanese kimono and explore Asakusa.",
            "Try authentic sushi-making workshops.",
            "Visit anime and gaming arcades in Akihabara.",
            "Experience a Japanese tea ceremony.",
            "Sing karaoke in a private karaoke room.",
            "Enjoy go-kart-style sightseeing experiences where legally available and properly licensed.",
            "Visit Tokyo Disneyland or DisneySea.",
            "Watch a traditional sumo wrestling tournament.",
        ],
        food=["Sushi", "Ramen", "Tempura", "Takoyaki", "Mochi", "Japanese Wagyu"], food_emoji="\U0001F363",
    ),
    # ----------------------------------------------------------------- PARIS
    dict(
        slug="paris", file="paris.html", name="Paris", country="France", code="CDG",
        chapter=3, title="The City of Love", sub="A World of Art, Fashion and Romance",
        mood="Romantic & artsy", pick="Cafés, art & the Eiffel glow",
        opener="Chapter three is slower. It has a coffee in one hand and the Seine in view.",
        intro=("Paris is one of the world’s most enchanting destinations, celebrated for its romantic streets, "
               "magnificent architecture, iconic landmarks, world-famous museums and extraordinary culinary culture. "
               "Whether you’re enjoying coffee at a charming Parisian café, exploring historic art galleries, "
               "admiring the Eiffel Tower or walking beside the River Seine, Paris offers an unforgettable blend of "
               "elegance, history and creativity."),
        note="Order a coffee, sit down, and let the city walk past.",
        passport=dict(Currency="Euro", Language="French", Airport="Charles de Gaulle (CDG)"),
        tz="Europe/Paris", objpos="78% 40%", emoji="\U0001F950",
        facts=[
            "The Eiffel Tower was originally constructed for the 1889 World’s Fair.",
            "Paris is home to more than 200 museums and thousands of historic monuments.",
            "The Louvre was originally built as a royal palace before becoming a museum.",
            "Paris is often called the City of Light, reflecting its historical association with education and culture, as well as its illuminated streets.",
            "The River Seine flows through the heart of Paris and is central to the city’s historic landscape.",
        ],
        months=months([
            (3, 4, "prime", "Spring flowers, beautiful gardens and mild weather."),
            (5, 6, "prime", "Pleasant temperatures, outdoor cafés and longer days."),
            (7, 8, "lively", "Summer festivals and lively streets, but larger tourist crowds."),
            (9, 10, "prime", "Golden autumn colours, comfortable weather and cultural events."),
            (11, 12, "calm", "Christmas decorations, winter markets and a quieter city atmosphere."),
            (1, 2, "calm", "Winter markets and a quieter city atmosphere."),
        ]),
        places=[
            ("Eiffel Tower", "\U0001F5FC", "Icon", "The ultimate symbol of Paris, offering breathtaking city views."),
            ("Louvre Museum", "\U0001F5BC️", "Art", "Home to the world-famous Mona Lisa and countless masterpieces."),
            ("Notre-Dame Cathedral", "⛪", "Gothic", "A magnificent example of French Gothic architecture."),
            ("Arc de Triomphe", "\U0001F3DB️", "Monument", "A historic monument with spectacular views of the Champs-Élysées."),
            ("Montmartre", "\U0001F3A8", "Artists", "A charming artistic neighbourhood filled with cafés, painters and cobbled streets."),
            ("Palace of Versailles", "\U0001F451", "Royal", "An extraordinary royal palace famous for its luxurious interiors and gardens."),
            ("Luxembourg Gardens", "\U0001F333", "Relax", "A beautiful place to relax and experience Parisian outdoor life."),
            ("Sainte-Chapelle", "\U0001FA9F", "Stained glass", "Famous for its magnificent stained-glass windows."),
        ],
        museums=[
            ("Musée du Louvre", "Explore masterpieces including the Mona Lisa and Venus de Milo."),
            ("Musée d’Orsay", "Discover extraordinary Impressionist works by Monet, Renoir and Van Gogh."),
            ("Musée de l’Orangerie", "Famous for Claude Monet’s enormous Water Lilies paintings."),
            ("Centre Pompidou", "Known for modern and contemporary art; check its current visitor arrangements before planning."),
            ("Musée Rodin", "Explore sculptures and beautiful gardens featuring The Thinker."),
            ("Cité des Sciences et de l’Industrie", "An exciting science museum with interactive exhibitions."),
        ],
        acts=[
            "Take a romantic evening cruise along the River Seine.",
            "Enjoy a French pastry and coffee at a traditional Parisian café.",
            "Attend a live cabaret performance at the Moulin Rouge.",
            "Join a French cooking or pastry-making class.",
            "Explore Montmartre’s artistic streets and discover local painters.",
            "Enjoy a picnic near the Eiffel Tower.",
            "Take a bicycle tour through historic Paris.",
            "Visit Disneyland Paris for an exciting theme-park experience.",
            "Explore luxury fashion boutiques and charming local markets.",
        ],
        food=["Croissants", "Macarons", "Crêpes", "French Onion Soup", "Baguettes", "Éclairs", "Boeuf Bourguignon"], food_emoji="\U0001F950",
    ),
    # -------------------------------------------------------------- NEW YORK
    dict(
        slug="newyork", file="newyork.html", name="New York", country="USA", code="JFK",
        chapter=4, title="The City That Never Sleeps", sub="Where Dreams Meet Opportunity",
        mood="Fast & electric", pick="Skyscrapers, Broadway & Central Park",
        opener="Chapter four never really ends. The lights are always on somewhere.",
        intro=("New York is a vibrant global city famous for its towering skyscrapers, diverse cultures, fashion, "
               "entertainment and iconic landmarks. From the bright lights of Times Square to peaceful walks through "
               "Central Park, the city offers endless experiences."),
        note="Walk the High Line, then look up.",
        passport=dict(Currency="US dollar", Language="English", Airport="John F. Kennedy (JFK)"),
        tz="America/New_York", objpos="50% 40%", emoji="\U0001F5FD",
        facts=[
            "Home to the Statue of Liberty, a symbol of freedom and hope.",
            "Consists of five boroughs: Manhattan, Brooklyn, Queens, the Bronx and Staten Island.",
            "Known as the birthplace of many iconic cultural movements, including hip-hop.",
            "Central Park is larger than the principality of Monaco.",
        ],
        months=months([
            (1, 2, "calm", "Quieter sightseeing and winter experiences."),
            (4, 6, "prime", "Pleasant weather and spring flowers."),
            (9, 10, "prime", "Beautiful autumn colours and comfortable weather."),
            (11, 12, "prime", "Famous holiday decorations and a festive atmosphere."),
        ]),
        places=[
            ("Times Square", "\U0001F4A1", "Bright lights", "Bright lights, giant screens and entertainment."),
            ("Statue of Liberty", "\U0001F5FD", "Icon", "An iconic symbol of American freedom."),
            ("Central Park", "\U0001F333", "Green escape", "Beautiful gardens, lakes and walking trails."),
            ("Empire State Building", "\U0001F3E2", "Skyline", "Spectacular skyline views."),
            ("Brooklyn Bridge", "\U0001F309", "Walk", "Famous architecture and scenic walks."),
            ("Rockefeller Center", "⛸️", "Winter", "Shopping, observation decks and seasonal ice skating."),
            ("Fifth Avenue", "\U0001F6CD️", "Shopping", "Luxury shopping and famous boutiques."),
        ],
        museums=[
            ("The Metropolitan Museum of Art (The Met)", "Art and history from around the world."),
            ("Museum of Modern Art (MoMA)", "Famous modern and contemporary artworks."),
            ("American Museum of Natural History", "Dinosaurs, space and science."),
            ("9/11 Memorial & Museum", "A moving historical experience."),
            ("Intrepid Museum", "Explore aircraft, naval history and space exploration."),
        ],
        acts=[
            "Watch a Broadway musical.",
            "Take a helicopter tour over Manhattan.",
            "Enjoy a sunset cruise around the Statue of Liberty.",
            "Experience rooftop dining and skyline views.",
            "Explore Chinatown and Little Italy.",
            "Go ice skating at Rockefeller Center in winter.",
            "Walk the High Line, an elevated urban park.",
        ],
        food=["New York-style Pizza", "Bagels", "Cheesecake", "Hot Dogs", "Pastrami Sandwiches"], food_emoji="\U0001F355",
        boroughs=["Manhattan", "Brooklyn", "Queens", "The Bronx", "Staten Island"],
    ),
    # ------------------------------------------------------------------ ROME
    dict(
        slug="rome", file="rome.html", name="Rome", country="Italy", code="FCO",
        chapter=5, title="The Eternal City", sub="Where History Comes Alive",
        mood="Historic & hungry", pick="Ruins, fountains & pasta",
        opener="The final chapter is the oldest one. Every street already has a story.",
        intro=("Rome is a breathtaking destination filled with ancient ruins, magnificent architecture, beautiful "
               "fountains and world-famous Italian cuisine. Walking through Rome feels like travelling back in time, "
               "with every street revealing stories of the Roman Empire, Renaissance art and centuries of history."),
        note="Toss a coin at Trevi and make a wish.",
        passport=dict(Currency="Euro", Language="Italian", Airport="Fiumicino (FCO)"),
        tz="Europe/Rome", objpos="50% 45%", emoji="\U0001F35D",
        facts=[
            "Rome is known as the Eternal City because of its extraordinary historical legacy.",
            "The smallest country in the world, Vatican City, is located within Rome.",
            "The Colosseum once hosted gladiator battles and public spectacles.",
            "Rome has hundreds of historic fountains, including the famous Trevi Fountain.",
        ],
        months=months([
            (3, 5, "prime", "Pleasant spring weather and beautiful gardens."),
            (6, 8, "lively", "Summer atmosphere, but very hot and crowded."),
            (9, 10, "prime", "Comfortable weather for exploring historical sites."),
            (11, 12, "calm", "Fewer tourists and a quieter experience."),
            (1, 2, "calm", "Fewer tourists and a quieter experience."),
        ]),
        places=[
            ("Colosseum", "\U0001F3DF️", "Ancient", "Explore the legendary ancient Roman amphitheatre."),
            ("Trevi Fountain", "⛲", "Make a wish", "Toss a coin and make a wish."),
            ("Vatican City", "⛪", "Art & faith", "Discover magnificent religious architecture and art."),
            ("Pantheon", "\U0001F3DB️", "Temple", "Admire an extraordinary ancient Roman temple."),
            ("Roman Forum", "\U0001F3FA", "Ruins", "Walk through the ruins of ancient Roman public life."),
            ("Spanish Steps", "\U0001FA9C", "Meeting place", "A beautiful historic staircase and meeting place."),
            ("Trastevere", "\U0001F377", "Evenings", "Explore charming streets, cafés and traditional restaurants."),
        ],
        museums=[
            ("Vatican Museums", "Home to extraordinary Renaissance masterpieces."),
            ("Capitoline Museums", "Ancient Roman sculptures and historical collections."),
            ("Borghese Gallery", "Famous sculptures and paintings by Bernini and Caravaggio."),
            ("National Roman Museum", "Discover ancient Roman artefacts and treasures."),
        ],
        acts=[
            "Take a guided tour of the Colosseum.",
            "Enjoy a traditional Italian pasta-making class.",
            "Experience a Vespa sightseeing tour.",
            "Join a gelato and food-tasting tour.",
            "Watch the sunset from a beautiful rooftop.",
            "Explore the underground catacombs.",
            "Take a day trip to the nearby countryside.",
        ],
        food=["Carbonara", "Cacio e Pepe", "Margherita Pizza", "Supplì", "Gelato", "Tiramisu"], food_emoji="\U0001F35D",
    ),
]

# Accent colours per destination (also mirrored in css/style.css)
ACCENT = {"bali": "#f2b84b", "tokyo": "#ff4f9a", "paris": "#e8c27a", "newyork": "#ffd23f", "rome": "#e0894a"}
