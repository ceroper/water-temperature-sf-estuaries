from geopy.geocoders import Nominatim
import time

def clean(x):
    '''Correct misspellings'''
    return x.replace('Woodland ', 'Woodland').replace('Decker Island', 'Deckers Island')

# retrieved this function here: https://thepythoncode.com/article/get-geolocation-in-python
def get_address_by_location(app, latitude, longitude, language="en"):
    """This function returns an address as raw from a location
    will repeat until success"""
    # build coordinates string to pass to reverse() function
    coordinates = f"{latitude}, {longitude}"
    # sleep for a second to respect Usage Policy
    time.sleep(1)
    try:
        return app.reverse(coordinates, language=language).raw
    except:
        return get_address_by_location(latitude, longitude)


def get_details_by_lat_long(app, lat, long):
    '''
    Helper to look up the county and postcode associated with a given latitude and longitude
    '''
    try:
        address_info = get_address_by_location(app, lat, long)
        print ('address_info', address_info)
        county = address_info['address']['county']
        postcode = address_info['address'].get('postcode', None)
    except (KeyError, TypeError):
        # In case address lookup fails
        return None, None
    
    return county, postcode