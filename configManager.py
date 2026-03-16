test_settings = {
    'Theme': 'dark',
    'Notifications': 'enabled',
    'Volume': 'low'
}
def add_setting(settings,key_val):
    key_val = tuple(item.lower() for item in key_val)
    key,val = key_val
    if key in settings.keys():
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."
    settings[key] = val
    return f"Setting '{key}' added with value '{val}' successfully!"       

def update_setting(settings,key_val):
    key_val = tuple(item.lower() for item in key_val)
    key,val = key_val
    if key in settings.keys():
        settings[key] = val
        return f"Setting '{key}' updated to '{val}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(settings,key):
    key = key.lower()
    if key in settings.keys():
        del settings[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"

def view_settings(settings):
    if not settings:
        return "No settings available."
    else:
        output = 'Current User Settings:\n'
        for key, val in settings.items():
            output += f"{key.capitalize()}: {val}\n"
        return output

print(add_setting({'theme': 'light'}, ('THEME', 'dark')))
print(add_setting({'theme': 'light'}, ('volume', 'high')))
print(update_setting({'theme': 'light'}, ('theme', 'dark')))
print(delete_setting({'theme': 'light'}, 'theme'))
print(view_settings({'theme': 'dark', 'notifications': 'enabled', 'volume': 'high'}))
print(add_setting(test_settings, ('test', 'butt')))
print(update_setting(test_settings, ('Theme', 'light')))
print(delete_setting(test_settings, 'Volume'))
print(view_settings(test_settings))

