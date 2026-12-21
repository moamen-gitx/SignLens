from settings_io import (parse_settings, validate_settings, merge_settings,
                         settings_to_text, DEFAULT_SETTINGS)

# parse_settings: normal, edge, bad input
assert parse_settings("k=3, threshold=0.4") == {"k": 3.0, "threshold": 0.4}
assert parse_settings("k = 3 ,threshold= 0.4\n") == {"k": 3.0, "threshold": 0.4}
assert parse_settings("k=3") == {"k": 3.0}
assert parse_settings("hello") is None
assert parse_settings("k=abc") is None
assert parse_settings("") is None

# merge_settings: missing values come from the defaults
merged = merge_settings({"k": 5.0})
assert merged["k"] == 5.0
assert merged["threshold"] == DEFAULT_SETTINGS["threshold"]

# validate_settings
assert validate_settings(merge_settings({})) is True
assert validate_settings({"k": 3.0}) is False
assert validate_settings(merge_settings({"k": 0.0})) is False
assert validate_settings(merge_settings({"threshold": 0.0})) is False
assert validate_settings(merge_settings({"min_margin": 2.0})) is False

# settings_to_text can be read back by parse_settings
assert parse_settings(settings_to_text(merged)) == merged

print("settings_io tests passed")
