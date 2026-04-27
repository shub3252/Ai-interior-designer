# def extract_room_features(vision_caption):
#     return {
#         "room_type": "bedroom" if "bed" in vision_caption else "living room",
#         "size": "medium",
#         "lighting": "natural light" if "window" in vision_caption else "artificial",
#         "walls": "white or light-colored",
#         "floor": "wooden or tiled",
#         "features": ["windows", "doors"]
#     }
# def extract_room_features(caption):
#     caption = caption.lower()

#     room_type = "bedroom"
#     if "sofa" in caption or "couch" in caption:
#         room_type = "living room"
#     elif "desk" in caption:
#         room_type = "home office"

#     lighting = "artificial"
#     if "window" in caption or "sunlight" in caption:
#         lighting = "natural"

#     floor = "carpeted"
#     if "wood" in caption:
#         floor = "wooden"
#     elif "tile" in caption or "marble" in caption:
#         floor = "tiled"

#     walls = "light-colored"
#     if "dark wall" in caption:
#         walls = "dark"

#     size = "medium"
#     if "small room" in caption:
#         size = "small"
#     elif "large room" in caption:
#         size = "large"

#     features = []
#     if "window" in caption:
#         features.append("window")
#     if "door" in caption:
#         features.append("door")

#     return {
#         "room_type": room_type,
#         "size": size,
#         "lighting": lighting,
#         "floor": floor,
#         "walls": walls,
#         "features": features
#     }

# def extract_room_features(vision_caption: str):
#     caption = vision_caption.lower()

#     ROOM_KEYWORDS = {
#         "kitchen": [
#             "kitchen", "stove", "oven", "sink", "cabinet",
#             "dishwasher", "microwave", "countertop", "fridge"
#         ],
#         "bedroom": [
#             "bed", "mattress", "pillow", "blanket",
#             "headboard", "nightstand", "wardrobe"
#         ],
#         "living room": [
#             "sofa", "couch", "coffee table", "tv",
#             "television", "armchair", "living room"
#         ],
#         "bathroom": [
#             "toilet", "sink", "bathtub", "shower",
#             "mirror", "washbasin", "bathroom"
#         ],
#         "dining room": [
#             "dining table", "dining room", "chairs",
#             "cutlery", "placemats"
#         ],
#         "office": [
#             "desk", "office chair", "laptop",
#             "computer", "bookshelf", "study"
#         ],
#         "balcony": [
#             "balcony", "railing", "outdoor",
#             "terrace", "patio"
#         ],
#         "hallway": [
#             "hallway", "corridor", "entryway",
#             "foyer"
#         ],
#         "utility": [
#             "washing machine", "dryer",
#             "storage", "utility room"
#         ]
#     }

#     room_type = "room"
#     for room, keywords in ROOM_KEYWORDS.items():
#         if any(word in caption for word in keywords):
#             room_type = room
#             break

#     # Lighting detection
#     if any(w in caption for w in ["window", "sunlight", "daylight"]):
#         lighting = "natural"
#     else:
#         lighting = "artificial"

#     # Floor detection
#     if any(w in caption for w in ["wood", "hardwood", "laminate"]):
#         floor = "wooden"
#     elif any(w in caption for w in ["tile", "tiled"]):
#         floor = "tiled"
#     elif any(w in caption for w in ["carpet", "rug"]):
#         floor = "carpeted"
#     else:
#         floor = "unknown"

#     # Feature detection
#     features = []
#     if "window" in caption:
#         features.append("window")
#     if "door" in caption:
#         features.append("door")
#     if "sink" in caption:
#         features.append("sink")
#     if "stove" in caption:
#         features.append("stove")

#     return {
#         "room_type": room_type,
#         "size": "medium",
#         "lighting": lighting,
#         "floor": floor,
#         "walls": "light-colored",
#         "features": features
#     }
def extract_room_features(vision_caption: str):
    caption = vision_caption.lower()

    ROOM_KEYWORDS = {
        "kitchen": ["kitchen", "stove", "oven", "sink", "cabinet", "countertop", "fridge"],
        "bedroom": ["bed", "mattress", "pillow", "headboard", "wardrobe"],
        "living room": ["sofa", "couch", "coffee table", "tv", "armchair"],
        "bathroom": ["toilet", "shower", "bathtub", "washbasin", "mirror"],
        "dining room": ["dining table", "chairs", "cutlery"],
        "office": ["desk", "office chair", "laptop", "monitor"],
    }

    room_type = "room"
    for r, keywords in ROOM_KEYWORDS.items():
        if any(k in caption for k in keywords):
            room_type = r
            break

    lighting = "natural" if any(w in caption for w in ["window", "sunlight", "daylight"]) else "artificial"

    if "wood" in caption:
        floor = "wooden"
    elif "tile" in caption:
        floor = "tiled"
    elif "carpet" in caption or "rug" in caption:
        floor = "carpeted"
    else:
        floor = "unknown"

    features = []
    for obj in ["window", "door", "sink", "stove", "cabinet", "island"]:
        if obj in caption:
            features.append(obj)

    return {
        "room_type": room_type,
        "size": "medium",
        "lighting": lighting,
        "floor": floor,
        "walls": "light-colored",
        "features": features,

        # 🔥 NEW FLAGS
        "can_change_layout": True,
        "can_replace_furniture": True
    }
