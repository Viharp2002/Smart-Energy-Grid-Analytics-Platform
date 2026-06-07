import json
from collections import OrderedDict

def load(infile):
    """Return a dictionary of settings from the given file."""
    with open(infile, 'rb') as file:
        settings = OrderedDict(json.load(file))
    return settings
        
def save(settings, outfile):
    """Save the settings dictionary to the given file."""
    with open(outfile, 'wb') as file:
        json.dump(settings, file)
