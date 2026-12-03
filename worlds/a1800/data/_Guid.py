_GUID_RANGE_START = 1701000000  # Start of Anno 1800 Archipelago Randomizer GUID range
_GUID_INIT_VALUE = _GUID_RANGE_START - 1  # Offset -1 as 1 will be added before returning

_g_next_anno_guid = _GUID_INIT_VALUE
_g_guid_reinit_value = _GUID_INIT_VALUE


def get_next_anno_guid() -> int:
    global _g_next_anno_guid
    _g_next_anno_guid += 1
    return _g_next_anno_guid


def get_next_anno_guid_static() -> int:
    global _g_guid_reinit_value
    _g_guid_reinit_value += 1
    return get_next_anno_guid()


RECIPE_GUIDS = {
    "Restaurant: Archduke's Schnitzel": (133864, 0, 0, False),
    "Restaurant: Stroggof Goulash": (133867, 0, 0, False),
    "Restaurant: Fish and Frites": (133868, 0, 0, False),
    "Restaurant: Venison en Croute": (133869, 0, 0, False),
    "Restaurant: Lobster Cheminee": (133870, 0, 0, False),
    "Cafe: Donut Fourre": (133865, 0, 0, False),
    "Cafe: Eclair": (134241, 0, 0, False),
    "Cafe: Palmier Biscuit": (134240, 0, 0, False),
    "Cafe: Venison Tartare": (133872, 0, 0, False),
    "Cafe: Banana Surprise": (133873, 0, 0, False),
    "Bar: Daiquiri Tropic": (133866, 0, 0, False),
    "Bar: Black Muscovy": (133874, 133369, 135036, False),
    "Bar: Montmartre '75'": (133875, 0, 0, False),
    "Bar: Glogg": (133876, 133371, 135038, False),
    "Bar: Enbesa Sunrise": (133877, 0, 0, False),
    "The Iron Tower: Brioche Royale": (134908, 133377, 135045, False),
    "The Iron Tower: Trifle Tower": (134243, 0, 0, False),
    "The Iron Tower: Lady Marmelade": (134244, 133379, 135043, True),
    "The Iron Tower: Age of Exploration": (134981, 133380, 135046, False),
    "The Iron Tower: Homard Lit de Terroir": (134985, 133381, 135047, False),
    "Department Store: Toasters": (135732, 0, 0, False),
    "Department Store: Vacuum Cleaners": (135734, 0, 0, False),
    "Department Store: Crockery": (135733, 0, 0, False),
    "Department Store: Refrigerators": (135735, 0, 0, False),
    "Department Store: Briefcases": (135737, 0, 0, False),
    "Furniture Store: Banker's Lamps": (135738, 0, 0, False),
    "Furniture Store: Vanity Screens": (135739, 0, 0, False),
    "Furniture Store: Writing Desks": (135740, 0, 0, False),
    "Furniture Store: Four-Poster Beds": (135741, 0, 0, True),
    "Furniture Store: Lounge Seating": (135742, 0, 0, False),
    "Drug Store: Toothpaste": (135743, 0, 0, False),
    "Drug Store: Detergent": (135744, 0, 0, False),
    "Drug Store: Lipstick": (135745, 0, 0, False),
    "Drug Store: Face Cream": (135746, 0, 0, False),
    "Drug Store: Pomade": (135747, 0, 0, False),
}

HACIENDA_QUARTER_GUIDS = {
    "Hacienda Jornalero Quarters": 101254,
    "Hacienda Obrera Quarters": 101255,
    "Hacienda Artista Quarters": 5405,
}


def reset_anno_guids() -> None:
    global _g_next_anno_guid
    global _g_guid_reinit_value
    _g_next_anno_guid = _g_guid_reinit_value
