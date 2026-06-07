DATE_FORMAT = '%Y-%m-%d %H:%M:%S'
ICON_FILE = 'app/merit_icon.png'
LOG_FILE = '/var/log/sequential.log'

# Logging information
import logging
logging.basicConfig(filename=LOG_FILE, level=logging.INFO)