import math
from decimal import Decimal

def calculate_distance(lat1, lng1, lat2, lng2):
    """
    Calculate Euclidean distance in km (approx).
    1 degree lat ~= 111 km.
    """
    lat1, lng1 = float(lat1), float(lng1)
    lat2, lng2 = float(lat2), float(lng2)
    
    dx = (lat2 - lat1) * 111
    dy = (lng2 - lng1) * 111 * math.cos(math.radians((lat1 + lat2) / 2))
    
    return math.sqrt(dx*dx + dy*dy)

def calculate_price(distance_km):
    """
    Pricing in Tunisian Dinar (TND/DT)
    Base price: 3.50 DT
    Per km: 2.00 DT
    """
    base = 3.50
    rate = 2.00
    price = base + (distance_km * rate)
    return Decimal(price).quantize(Decimal('0.01'))

