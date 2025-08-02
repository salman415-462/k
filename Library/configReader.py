import configparser
import os

def readConfigData(section, key):
    config = configparser.ConfigParser()
    # Corrected path
    base_path = os.path.dirname(os.path.dirname(__file__))  # Goes to root of your project
    full_path = os.path.join(base_path, 'ConfigurationFiles', 'config.cfg')
    print("✅ Correct Path:", full_path)
    config.read(full_path)
    return config.get(section, key)

def readElementData(section, key):
    config = configparser.ConfigParser()
    base_path = os.path.dirname(os.path.dirname(__file__))  # Goes to root of your project
    full_path = os.path.join(base_path, 'ConfigurationFiles', 'element.cfg')
    config.read(full_path)
    return config.get(section, key)
