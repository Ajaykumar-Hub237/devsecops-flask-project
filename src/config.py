import os

def load_properties(filepath):
    props = {}
    with open(filepath, "rt") as f:
        for line in f:
            l = line.strip()
            if l and not l.startswith("#"):
                key, value = l.split("=")
                props[key.strip()] = value.strip()
    return props

# Properties file path
PROPS_PATH = os.path.join(os.path.dirname(__file__), 'resources/application.properties')
app_config = load_properties(PROPS_PATH)