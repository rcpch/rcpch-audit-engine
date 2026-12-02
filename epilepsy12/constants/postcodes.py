"""
Constants for 'unknown' postcodes
These are Office for National Statistics (ONS) codes for where a postcode is not known
"""

UNKNOWN_POSTCODES_NO_SPACES = ["ZZ993CZ", "ZZ993GZ", "ZZ993WZ", "ZZ993VZ"]

# Postcode prefixes for which there is no index of multiple deprivation (IMD),
# so no IMD lookup is attempted. Jersey (JE) and the Isle of Man (IM) are
# outside the UK IMD datasets. (IM postcodes still work for the postcodes.io
# location lookup; only IMD is skipped.)
IMD_SKIP_POSTCODE_PREFIXES = ["JE", "IM"]
