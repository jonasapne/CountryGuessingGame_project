"""
Solver module for country guessing game.
Provides functions for the game logic.

moduleauthor: Jonas Apneseth
"""
import pandas as pd
import math

def select_difficulty():
    """Prompt user for difficulty level and return the corresponding CSV filename.
    
    Returns:
        str: Path to the difficulty CSV file ('easy', 'medium', or 'hard')
             Returns empty string if invalid input
    
    Note:
        This function is interactive and requires user input.
    """
    df = ""
    level = input("Select difficulty level (easy, medium, hard): ").strip().lower()
    if level == "easy" or level == "e":
        df = "Difficulties/easy_countries.csv"
    elif level == "medium" or level == "m":
        df = "Difficulties/medium_countries.csv"
    elif level == "hard" or level == "h":
        df = "Difficulties/hard_countries.csv"
    else:
        print("Invalid difficulty level. try again.")
        return True
    
    return df

def countries_df(df):
    """Load country data from CSV and return as dictionary.
    
    Args:
        df (str): Path to the CSV file containing country data
    
    Returns:
        dict: Dictionary mapping country ID to tuple of
              (COUNTRY, LONGITUDE, LATITUDE, CAPITAL, POPULATION)
    
    Examples:
        >>> data = countries_df('Difficulties/easy_countries.csv')
        >>> data[35][0]
        'China'
        >>> data[35][3] 
        'Beijing'
    """
    df = pd.read_csv(df)

    coordinates = {}
    for _, row in df.iterrows():
        coordinates[row['ID']] = (row['COUNTRY'], row['LONGITUDE'], row['LATITUDE'], row['CAPITAL'], row['POPULATION'])
    return coordinates

def valid_guess_id(guess, countries_df):
    """Find and return the ID for a guessed country name.
    
    Performs case-insensitive matching and corrects common spelling mistakes.
    
    Args:
        guess (str): The country name to search for
        countries_df (dict): Dictionary mapping country IDs to country data tuples
    
    Returns:
        int: Country ID if found, None otherwise
    
    Examples:
        >>> df = {35: ('China', 104.69, 38.07, 'Beijing', 1425887337)}
        >>> valid_guess_id('china', df) 
        35
        >>> valid_guess_id('CHINA', df)
        35
        >>> valid_guess_id('Österreich', df) is None
        True
    """
    if not guess:
        return None
    corrected_guess = common_spelling_mistakes(guess)
    
    for key, value in countries_df.items():
        if value[0].strip().lower() == corrected_guess:
            return key
    return None

def haversine(lon1, lat1, lon2, lat2):
    """Calculate the great circle distance between two points on Earth.
    
    Uses the haversine formula to compute the distance in kilometers between
    two points specified in decimal degrees (longitude, latitude).
    
    Args:
        lon1 (float): Longitude of first point in degrees
        lat1 (float): Latitude of first point in degrees
        lon2 (float): Longitude of second point in degrees
        lat2 (float): Latitude of second point in degrees
    
    Returns:
        float: Distance in kilometers
    
    Examples:
        >>> haversine(104.69, 38.07, 104.69, 38.07)  # Same point (China)
        0.0
        >>> round(haversine(104.69, 38.07, 81.17, 23.59), 0)  # China to India
        3144.0
        >>> round(haversine(104.69, 38.07, -96.33, 38.82), 0)  # China to USA
        11055.0
    """
    # Convert decimal degrees to radians
    lon1, lat1, lon2, lat2 = map(math.radians, [lon1, lat1, lon2, lat2])
    EARTH_RADIUS = 6371

    # Haversine formula
    dlon = lon2 - lon1 
    dlat = lat2 - lat1 
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a)) 
    r = EARTH_RADIUS
    return c * r

def distance_to_answer(countries_df, id_from, id_to):
    """Calculate distance between two countries using their centroids.
    
    Args:
        countries_df (dict): Dictionary mapping country IDs to data tuples
        id_from (int): ID of the starting country
        id_to (int): ID of the destination country
    
    Returns:
        float: Distance in kilometers
    
    Examples:
        >>> df = {35: ('China', 104.69, 38.07, 'Beijing', 1425887337), 35: ('China', 104.69, 38.07, 'Beijing', 1425887337)}
        >>> distance_to_answer(df, 35, 35)  # Same country
        0.0
    """
    lon1, lat1 = countries_df[id_from][1], countries_df[id_from][2]
    lon2, lat2 = countries_df[id_to][1], countries_df[id_to][2]
    return haversine(lon1, lat1, lon2, lat2)


def calculate_bearing(lon1, lat1, lon2, lat2):
    """Compute initial bearing from one point to another on Earth.
    
    Calculates the compass bearing (angle clockwise from North) from the first point
    to the second point using the great-circle formula. All inputs and outputs in degrees.
    
    Args:
        lon1 (float): Longitude of starting point in degrees
        lat1 (float): Latitude of starting point in degrees
        lon2 (float): Longitude of ending point in degrees
        lat2 (float): Latitude of ending point in degrees
    
    Returns:
        float: Bearing in degrees [0, 360)
    
    Examples:
        >>> round(calculate_bearing(104.69, 38.07, 81.17, 23.59), 0)  # China to India
        237.0
        >>> round(calculate_bearing(81.17, 23.59, 104.69, 38.07), 0)  # India to China
        57.0
        >>> round(calculate_bearing(104.69, 38.07, -96.33, 38.82), 0)  # China to USA
        280.0
    """
    # convert to radians
    lon1r, lat1r, lon2r, lat2r = map(math.radians, [lon1, lat1, lon2, lat2])
    dlon = lon2r - lon1r
    x = math.sin(dlon) * math.cos(lat2r)
    y = math.cos(lat1r) * math.sin(lat2r) - math.sin(lat1r) * math.cos(lat2r) * math.cos(dlon)
    initial = math.atan2(x, y)
    
    # convert to degrees clockwise from North
    bearing = (math.degrees(initial) + 360.0) % 360.0
    return bearing


def direction_to_answer(countries_df, id_from, id_to):
    """Determine the compass direction from one country to another.
    
    Converts the bearing angle into one of 8 cardinal/intercardinal directions.
    
    Args:
        countries_df (dict): Dictionary mapping country IDs to data tuples
        id_from (int): ID of the starting country
        id_to (int): ID of the destination country
    
    Returns:
        str: One of 'N ↑', 'NE ↗', 'E →', 'SE ↘', 'S ↓', 'SW ↙', 'W ←', 'NW ↖'
    
    Examples:
        >>> df = {63: ('Germany', 10.43, 51.08, 'Berlin', 83369843), 108: ('Mexico', -101.55, 23.87, 'Mexico City', 127504125), 140: ('Russia', 98.67, 59.04, 'Moscow', 144713314)}
        >>> direction_to_answer(df, 63, 108)  # Germany to Mexico
        'NW ↖'
        >>> direction_to_answer(df, 63, 140)  # Germany to Russia
        'NE ↗'
    """
    lon1, lat1 = countries_df[id_from][1], countries_df[id_from][2]
    lon2, lat2 = countries_df[id_to][1], countries_df[id_to][2]
    bearing = calculate_bearing(lon1, lat1, lon2, lat2)

    # Map bearing to 8 compass points
    if bearing >= 337.5 or bearing < 22.5:
        return 'N ↑'
    if bearing < 67.5:
        return 'NE ↗'
    if bearing < 112.5:
        return 'E →'
    if bearing < 157.5:
        return 'SE ↘'
    if bearing < 202.5:
        return 'S ↓'
    if bearing < 247.5:
        return 'SW ↙'
    if bearing < 292.5:
        return 'W ←'
    return 'NW ↖'

def get_capital(country_id, coordinates):
    """Retrieve the capital city for a given country.
    
    Args:
        country_id (int): The ID of the country
        coordinates (dict): Dictionary mapping country IDs to data tuples
    
    Returns:
        str: Capital city name if found, None otherwise
    
    Examples:
        >>> data = {35: ('China', 104.69, 38.07, 'Beijing', 1425887337)}
        >>> get_capital(35, data)
        'Beijing'
        >>> get_capital(999, data) is None
        True
    """
    if country_id in coordinates:
        return coordinates[country_id][3]  # CAPITAL is at index 3
    return None


def validate_capital_guess(country_id, capital_guess, coordinates):
    """Check if a capital guess matches the actual capital.
    
    Performs case-insensitive matching with whitespace handling.
    
    Args:
        country_id (int): The ID of the country
        capital_guess (str): The guessed capital city name
        coordinates (dict): Dictionary mapping country IDs to data tuples
    
    Returns:
        bool: True if guess is correct, False otherwise
    
    Examples:
        >>> data = {35: ('China', 104.69, 38.07, 'Beijing', 1425887337)}
        >>> validate_capital_guess(35, 'Beijing', data)
        True
        >>> validate_capital_guess(35, 'beijing', data)  # Case-insensitive
        True
        >>> validate_capital_guess(35, 'Shanghai', data)
        False
        >>> validate_capital_guess(35, '', data)
        False
    """
    if not capital_guess:
        return False
    actual_capital = get_capital(country_id, coordinates)
    if actual_capital is None or pd.isna(actual_capital):
        return False
    return actual_capital.strip().lower() == capital_guess.strip().lower()

def common_spelling_mistakes(guess):
    """Correct common country name misspellings and abbreviations.
    
    Returns the corrected country name if a common mistake is found,
    otherwise returns the original guess in lowercase.
    
    Args:
        guess (str): The country name or abbreviation to check
    
    Returns:
        str: Corrected country name in lowercase
    
    Examples:
        >>> common_spelling_mistakes('USA')
        'united states'
        >>> common_spelling_mistakes('UK')
        'united kingdom'
        >>> common_spelling_mistakes('France')
        'france'
        >>> common_spelling_mistakes('DRC')
        'congo drc'
    """
    corrections = {
        "usa": "united states",
        "us": "united states",
        "america": "united states",
        "uk": "united kingdom",
        "uae": "united arab emirates",
        "drc": "congo drc",
        "democratic republic of the congo": "congo drc",
        "republic of the congo": "congo",
        "czech": "czech republic",
        "czechia": "czech republic",
        "holland": "netherlands",
        "burma": "myanmar",
        "côte d'ivoire": "ivory coast",
        "cape verde": "cabo verde",
        "russian federation":  "russia",
        "republic of korea": "south korea",
        "democratic people's republic of korea" : "north korea",
        "car": "central african republic"
    }
    
    guess_lower = guess.strip().lower()
    if guess_lower in corrections:
        return corrections[guess_lower]
    else:
        return guess_lower

def list_countries_matrix(df):
    """Return countries in a 3-column matrix format as a formatted string.
    
    Args:
        df (dict): Dictionary mapping country IDs to data tuples
    
    Returns:
        str: Formatted string with countries in 3-column layout, sorted alphabetically
    
    Examples:
        >>> data = {35: ('China', 104.69, 38.07, 'Beijing', 1425887337), 75: ('India', 81.17, 23.59, 'New Delhi', 1417173173)}
        >>> output = list_countries_matrix(data)
        >>> 'China' in output
        True
        >>> 'India' in output
        True
    """
    countries = sorted([df[key][0] for key in df])
    lines = []
    for i in range(0, len(countries), 3):
        row = countries[i:i+3]
        # Pad row with empty strings if it has fewer than 3 items
        row += [""] * (3 - len(row))
        lines.append("{:<35} {:<35} {:<35}".format(*row))
    return "\n".join(lines)
