import json
import requests
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.http import require_GET
from django.views.decorators.csrf import csrf_exempt
from django.core.cache import cache

# ─────────────────────────────────────────────────────────────
# Conversion tables  (all values relative to SI / base unit)
# ─────────────────────────────────────────────────────────────

CONVERSIONS = {

    'length': {
        'label': 'Length',
        'icon': 'ruler',
        'base': 'metre',
        'units': {
            'kilometre':    {'factor': 1000,        'symbol': 'km',  'label': 'Kilometre'},
            'metre':        {'factor': 1,            'symbol': 'm',   'label': 'Metre'},
            'centimetre':   {'factor': 0.01,         'symbol': 'cm',  'label': 'Centimetre'},
            'millimetre':   {'factor': 0.001,        'symbol': 'mm',  'label': 'Millimetre'},
            'micrometre':   {'factor': 1e-6,         'symbol': 'µm',  'label': 'Micrometre'},
            'nanometre':    {'factor': 1e-9,         'symbol': 'nm',  'label': 'Nanometre'},
            'mile':         {'factor': 1609.344,     'symbol': 'mi',  'label': 'Mile'},
            'yard':         {'factor': 0.9144,       'symbol': 'yd',  'label': 'Yard'},
            'foot':         {'factor': 0.3048,       'symbol': 'ft',  'label': 'Foot'},
            'inch':         {'factor': 0.0254,       'symbol': 'in',  'label': 'Inch'},
            'nautical_mile':{'factor': 1852,         'symbol': 'nmi', 'label': 'Nautical Mile'},
            'light_year':   {'factor': 9.461e15,     'symbol': 'ly',  'label': 'Light Year'},
        }
    },

    'weight': {
        'label': 'Weight / Mass',
        'icon': 'weight',
        'base': 'kilogram',
        'units': {
            'tonne':        {'factor': 1000,         'symbol': 't',   'label': 'Tonne'},
            'kilogram':     {'factor': 1,            'symbol': 'kg',  'label': 'Kilogram'},
            'gram':         {'factor': 0.001,        'symbol': 'g',   'label': 'Gram'},
            'milligram':    {'factor': 1e-6,         'symbol': 'mg',  'label': 'Milligram'},
            'microgram':    {'factor': 1e-9,         'symbol': 'µg',  'label': 'Microgram'},
            'pound':        {'factor': 0.453592,     'symbol': 'lb',  'label': 'Pound'},
            'ounce':        {'factor': 0.0283495,    'symbol': 'oz',  'label': 'Ounce'},
            'stone':        {'factor': 6.35029,      'symbol': 'st',  'label': 'Stone'},
            'us_ton':       {'factor': 907.185,      'symbol': 'tn',  'label': 'US Ton'},
            'imperial_ton': {'factor': 1016.05,      'symbol': 'LT',  'label': 'Imperial Ton'},
        }
    },

    'temperature': {
        'label': 'Temperature',
        'icon': 'thermometer',
        'base': 'celsius',
        'special': True,
        'units': {
            'celsius':    {'symbol': '°C', 'label': 'Celsius'},
            'fahrenheit': {'symbol': '°F', 'label': 'Fahrenheit'},
            'kelvin':     {'symbol': 'K',  'label': 'Kelvin'},
            'rankine':    {'symbol': '°R', 'label': 'Rankine'},
        }
    },

    'time': {
        'label': 'Time',
        'icon': 'clock',
        'base': 'second',
        'units': {
            'nanosecond':  {'factor': 1e-9,      'symbol': 'ns',  'label': 'Nanosecond'},
            'microsecond': {'factor': 1e-6,      'symbol': 'µs',  'label': 'Microsecond'},
            'millisecond': {'factor': 0.001,     'symbol': 'ms',  'label': 'Millisecond'},
            'second':      {'factor': 1,         'symbol': 's',   'label': 'Second'},
            'minute':      {'factor': 60,        'symbol': 'min', 'label': 'Minute'},
            'hour':        {'factor': 3600,      'symbol': 'hr',  'label': 'Hour'},
            'day':         {'factor': 86400,     'symbol': 'd',   'label': 'Day'},
            'week':        {'factor': 604800,    'symbol': 'wk',  'label': 'Week'},
            'month':       {'factor': 2629746,   'symbol': 'mo',  'label': 'Month'},
            'year':        {'factor': 31556952,  'symbol': 'yr',  'label': 'Year'},
            'decade':      {'factor': 315569520, 'symbol': 'dec', 'label': 'Decade'},
            'century':     {'factor': 3155695200,'symbol': 'c',   'label': 'Century'},
        }
    },

    'area': {
        'label': 'Area',
        'icon': 'grid',
        'base': 'square_metre',
        'units': {
            'square_kilometre': {'factor': 1e6,        'symbol': 'km²',  'label': 'Square Kilometre'},
            'square_metre':     {'factor': 1,          'symbol': 'm²',   'label': 'Square Metre'},
            'square_centimetre':{'factor': 0.0001,     'symbol': 'cm²',  'label': 'Square Centimetre'},
            'square_millimetre':{'factor': 1e-6,       'symbol': 'mm²',  'label': 'Square Millimetre'},
            'square_mile':      {'factor': 2589988.11, 'symbol': 'mi²',  'label': 'Square Mile'},
            'square_yard':      {'factor': 0.836127,   'symbol': 'yd²',  'label': 'Square Yard'},
            'square_foot':      {'factor': 0.092903,   'symbol': 'ft²',  'label': 'Square Foot'},
            'square_inch':      {'factor': 0.00064516, 'symbol': 'in²',  'label': 'Square Inch'},
            'hectare':          {'factor': 10000,      'symbol': 'ha',   'label': 'Hectare'},
            'acre':             {'factor': 4046.86,    'symbol': 'ac',   'label': 'Acre'},
        }
    },

    'volume': {
        'label': 'Volume',
        'icon': 'droplet',
        'base': 'litre',
        'units': {
            'cubic_metre':   {'factor': 1000,       'symbol': 'm³',  'label': 'Cubic Metre'},
            'litre':         {'factor': 1,          'symbol': 'L',   'label': 'Litre'},
            'millilitre':    {'factor': 0.001,      'symbol': 'mL',  'label': 'Millilitre'},
            'cubic_centimetre':{'factor': 0.001,    'symbol': 'cm³', 'label': 'Cubic Centimetre'},
            'cubic_inch':    {'factor': 0.0163871,  'symbol': 'in³', 'label': 'Cubic Inch'},
            'cubic_foot':    {'factor': 28.3168,    'symbol': 'ft³', 'label': 'Cubic Foot'},
            'us_gallon':     {'factor': 3.78541,    'symbol': 'gal', 'label': 'US Gallon'},
            'us_quart':      {'factor': 0.946353,   'symbol': 'qt',  'label': 'US Quart'},
            'us_pint':       {'factor': 0.473176,   'symbol': 'pt',  'label': 'US Pint'},
            'us_cup':        {'factor': 0.236588,   'symbol': 'cup', 'label': 'US Cup'},
            'us_fluid_ounce':{'factor': 0.0295735,  'symbol': 'fl oz','label': 'US Fluid Ounce'},
            'imperial_gallon':{'factor': 4.54609,   'symbol': 'imp gal','label': 'Imperial Gallon'},
            'tablespoon':    {'factor': 0.0147868,  'symbol': 'tbsp','label': 'Tablespoon'},
            'teaspoon':      {'factor': 0.00492892, 'symbol': 'tsp', 'label': 'Teaspoon'},
        }
    },

    'speed': {
        'label': 'Speed',
        'icon': 'zap',
        'base': 'metre_per_second',
        'units': {
            'metre_per_second':   {'factor': 1,          'symbol': 'm/s',  'label': 'Metre/Second'},
            'kilometre_per_hour': {'factor': 0.277778,   'symbol': 'km/h', 'label': 'Kilometre/Hour'},
            'mile_per_hour':      {'factor': 0.44704,    'symbol': 'mph',  'label': 'Mile/Hour'},
            'foot_per_second':    {'factor': 0.3048,     'symbol': 'ft/s', 'label': 'Foot/Second'},
            'knot':               {'factor': 0.514444,   'symbol': 'kn',   'label': 'Knot'},
            'mach':               {'factor': 340.29,     'symbol': 'Ma',   'label': 'Mach'},
            'speed_of_light':     {'factor': 299792458,  'symbol': 'c',    'label': 'Speed of Light'},
        }
    },

    'data_storage': {
        'label': 'Data Storage',
        'icon': 'hard-drive',
        'base': 'byte',
        'units': {
            'bit':       {'factor': 0.125,      'symbol': 'b',   'label': 'Bit'},
            'byte':      {'factor': 1,          'symbol': 'B',   'label': 'Byte'},
            'kilobyte':  {'factor': 1024,       'symbol': 'KB',  'label': 'Kilobyte'},
            'megabyte':  {'factor': 1048576,    'symbol': 'MB',  'label': 'Megabyte'},
            'gigabyte':  {'factor': 1073741824, 'symbol': 'GB',  'label': 'Gigabyte'},
            'terabyte':  {'factor': 1.0995e12,  'symbol': 'TB',  'label': 'Terabyte'},
            'petabyte':  {'factor': 1.1259e15,  'symbol': 'PB',  'label': 'Petabyte'},
            'kilobit':   {'factor': 125,        'symbol': 'Kb',  'label': 'Kilobit'},
            'megabit':   {'factor': 125000,     'symbol': 'Mb',  'label': 'Megabit'},
            'gigabit':   {'factor': 125000000,  'symbol': 'Gb',  'label': 'Gigabit'},
        }
    },

    'frequency': {
        'label': 'Frequency',
        'icon': 'activity',
        'base': 'hertz',
        'units': {
            'hertz':      {'factor': 1,      'symbol': 'Hz',  'label': 'Hertz'},
            'kilohertz':  {'factor': 1e3,    'symbol': 'kHz', 'label': 'Kilohertz'},
            'megahertz':  {'factor': 1e6,    'symbol': 'MHz', 'label': 'Megahertz'},
            'gigahertz':  {'factor': 1e9,    'symbol': 'GHz', 'label': 'Gigahertz'},
            'terahertz':  {'factor': 1e12,   'symbol': 'THz', 'label': 'Terahertz'},
            'rpm':        {'factor': 1/60,   'symbol': 'RPM', 'label': 'RPM'},
            'rps':        {'factor': 1,      'symbol': 'RPS', 'label': 'Rev/Second'},
        }
    },

    'currency': {
        'label': 'Currency',
        'icon': 'dollar-sign',
        'base': 'USD',
        'live': True,
        'units': {
            'USD': {'symbol': '$',    'label': 'US Dollar'},
            'EUR': {'symbol': '€',    'label': 'Euro'},
            'GBP': {'symbol': '£',    'label': 'British Pound'},
            'JPY': {'symbol': '¥',    'label': 'Japanese Yen'},
            'CNY': {'symbol': '¥',    'label': 'Chinese Yuan'},
            'INR': {'symbol': '₹',    'label': 'Indian Rupee'},
            'AUD': {'symbol': 'A$',   'label': 'Australian Dollar'},
            'CAD': {'symbol': 'C$',   'label': 'Canadian Dollar'},
            'CHF': {'symbol': 'Fr',   'label': 'Swiss Franc'},
            'HKD': {'symbol': 'HK$',  'label': 'Hong Kong Dollar'},
            'SGD': {'symbol': 'S$',   'label': 'Singapore Dollar'},
            'SEK': {'symbol': 'kr',   'label': 'Swedish Krona'},
            'NOK': {'symbol': 'kr',   'label': 'Norwegian Krone'},
            'DKK': {'symbol': 'kr',   'label': 'Danish Krone'},
            'NZD': {'symbol': 'NZ$',  'label': 'New Zealand Dollar'},
            'MXN': {'symbol': '$',    'label': 'Mexican Peso'},
            'BRL': {'symbol': 'R$',   'label': 'Brazilian Real'},
            'ZAR': {'symbol': 'R',    'label': 'South African Rand'},
            'AED': {'symbol': 'د.إ',  'label': 'UAE Dirham'},
            'SAR': {'symbol': '﷼',    'label': 'Saudi Riyal'},
            'KRW': {'symbol': '₩',    'label': 'South Korean Won'},
            'TRY': {'symbol': '₺',    'label': 'Turkish Lira'},
            'RUB': {'symbol': '₽',    'label': 'Russian Ruble'},
            'MYR': {'symbol': 'RM',   'label': 'Malaysian Ringgit'},
            'THB': {'symbol': '฿',    'label': 'Thai Baht'},
            'IDR': {'symbol': 'Rp',   'label': 'Indonesian Rupiah'},
            'PHP': {'symbol': '₱',    'label': 'Philippine Peso'},
            'PKR': {'symbol': '₨',    'label': 'Pakistani Rupee'},
            'BDT': {'symbol': '৳',    'label': 'Bangladeshi Taka'},
            'EGP': {'symbol': '£',    'label': 'Egyptian Pound'},
        }
    },
}

# ─────────────────────────────────────────────────────────────
# Temperature helper
# ─────────────────────────────────────────────────────────────

def convert_temperature(value, from_unit, to_unit):
    # First convert to Celsius
    if from_unit == 'celsius':
        celsius = value
    elif from_unit == 'fahrenheit':
        celsius = (value - 32) * 5 / 9
    elif from_unit == 'kelvin':
        celsius = value - 273.15
    elif from_unit == 'rankine':
        celsius = (value - 491.67) * 5 / 9
    else:
        return None

    # Then from Celsius to target
    if to_unit == 'celsius':
        return celsius
    elif to_unit == 'fahrenheit':
        return celsius * 9 / 5 + 32
    elif to_unit == 'kelvin':
        return celsius + 273.15
    elif to_unit == 'rankine':
        return (celsius + 273.15) * 9 / 5
    return None


# ─────────────────────────────────────────────────────────────
# Currency rates fetcher (cached 30 min)
# ─────────────────────────────────────────────────────────────

def get_exchange_rates():
    cached = cache.get('exchange_rates')
    if cached:
        return cached
    try:
        resp = requests.get(
            'https://open.er-api.com/v6/latest/USD',
            timeout=5
        )
        data = resp.json()
        if data.get('result') == 'success':
            rates = data['rates']
            cache.set('exchange_rates', rates, 1800)  # 30 min
            return rates
    except Exception:
        pass
    # Fallback static rates (approximate)
    return {
        'USD': 1, 'EUR': 0.92, 'GBP': 0.79, 'JPY': 149.5, 'CNY': 7.24,
        'INR': 83.1, 'AUD': 1.53, 'CAD': 1.36, 'CHF': 0.89, 'HKD': 7.82,
        'SGD': 1.34, 'SEK': 10.42, 'NOK': 10.55, 'DKK': 6.88, 'NZD': 1.63,
        'MXN': 17.15, 'BRL': 4.97, 'ZAR': 18.63, 'AED': 3.67, 'SAR': 3.75,
        'KRW': 1325, 'TRY': 30.5, 'RUB': 90.2, 'MYR': 4.72, 'THB': 35.1,
        'IDR': 15650, 'PHP': 56.7, 'PKR': 278, 'BDT': 110, 'EGP': 30.9,
    }


# ─────────────────────────────────────────────────────────────
# Views
# ─────────────────────────────────────────────────────────────

def home(request):
    categories = {k: v for k, v in CONVERSIONS.items()}
    return render(request, 'converter/home.html', {'categories': categories})


def convert_view(request, category):
    if category not in CONVERSIONS:
        from django.http import Http404
        raise Http404("Category not found")
    cat = CONVERSIONS[category]
    units = cat['units']
    is_currency = cat.get('live', False)
    return render(request, 'converter/convert.html', {
        'category': category,
        'cat': cat,
        'units': units,
        'is_currency': is_currency,
        'categories': CONVERSIONS,
    })


@require_GET
def api_convert(request):
    category = request.GET.get('category', '')
    from_unit = request.GET.get('from_unit', '')
    to_unit = request.GET.get('to_unit', '')
    try:
        value = float(request.GET.get('value', 0))
    except (ValueError, TypeError):
        return JsonResponse({'error': 'Invalid value'}, status=400)

    if category not in CONVERSIONS:
        return JsonResponse({'error': 'Invalid category'}, status=400)

    cat = CONVERSIONS[category]

    # Temperature – special case
    if cat.get('special'):
        result = convert_temperature(value, from_unit, to_unit)
        if result is None:
            return JsonResponse({'error': 'Invalid unit'}, status=400)
        return JsonResponse({'result': round(result, 8), 'formatted': fmt(result)})

    # Currency – live rates
    if cat.get('live'):
        rates = get_exchange_rates()
        if from_unit not in rates or to_unit not in rates:
            return JsonResponse({'error': 'Invalid currency'}, status=400)
        result = value * (rates[to_unit] / rates[from_unit])
        return JsonResponse({'result': round(result, 6), 'formatted': fmt(result)})

    # Standard factor conversion
    units = cat['units']
    if from_unit not in units or to_unit not in units:
        return JsonResponse({'error': 'Invalid unit'}, status=400)

    base_value = value * units[from_unit]['factor']
    result = base_value / units[to_unit]['factor']
    return JsonResponse({'result': round(result, 10), 'formatted': fmt(result)})


@require_GET
def currency_rates(request):
    rates = get_exchange_rates()
    return JsonResponse({'rates': rates})


def fmt(value):
    """Smart number formatting."""
    if value == 0:
        return '0'
    abs_v = abs(value)
    if abs_v >= 1e15 or (abs_v < 1e-9 and abs_v > 0):
        return f'{value:.6e}'
    if abs_v >= 1000:
        return f'{value:,.6g}'
    if abs_v >= 1:
        return f'{value:.8g}'
    return f'{value:.10g}'
