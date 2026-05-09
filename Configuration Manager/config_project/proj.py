def add_setting(test_settings, values):
    key = values[0].lower()
    value = values[1].lower()

    if key in test_settings:
        return f"Setting '{key}' already exists! Cannot add new setting with this name."
    else:
        test_settings[key] = value
        return f"Setting '{key}' added with value '{value}' successfully!."


def update_setting(test_settings, values):
    key = values[0].lower()
    value = values[1].lower()

    if key in test_settings:
        test_settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exists! Cannot update a non-existing setting."


def delete_setting(test_settings, key):
    key = key.lower()

    if key in test_settings:
        del test_settings[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return "Setting not found!"
    
def view_settings(test_settings):
    if not test_settings:
        return "No settings available."
    result = "Current User Settings:\n"
    for key, value in test_settings.items():
        result += f"{key.capitalize()}: {value.capitalize()}\n"
    return result

test_settings = {
    "theme": "dark",
    "notification": "enabled",
    "volume": "high"
}


print(add_setting(test_settings, ("subject", "math")))
print(update_setting(test_settings, ("volume", "low")))
print(delete_setting(test_settings, "volume"))
print(view_settings(test_settings))