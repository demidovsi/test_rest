"""Color theme definitions.

Provides color schemes for light and dark themes.
"""
from typing import Dict

ColorScheme = Dict[str, str]
ThemeColors = Dict[str, ColorScheme]

colors: ThemeColors = {
    'white': {
        'background': 'white',
        'background2': '#C0C0C0',
        'color_combobox': 'black',
        'color_select': 'black',
        'blue': 'blue',
        'green': 'green',
        'black': 'black',
        'black2': 'black',
        'lightgray': '#E0E0E0',
        'red': 'red',
        'yellow': 'brown',
        'white2': 'white',
        'select_background': 'MediumSeaGreen',
        'select_color': 'white'
    },
    'black': {
        'background': 'black',
        'background2': '#808080',
        'color_combobox': 'yellow',
        'color_select': 'white',
        'blue': 'lightblue',
        'green': 'lightgreen',
        'black': 'white',
        'black2': 'black',
        'lightgray': '#696969',
        'red': 'Wheat',
        'yellow': 'yellow',
        'white2': 'white',
        'select_background': 'DarkSlateGray',
        'select_color': 'white'
    }
}
