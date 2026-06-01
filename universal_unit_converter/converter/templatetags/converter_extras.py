from django import template

register = template.Library()

@register.filter
def first_unit_label(units_dict):
    """Return the label of the first unit in the dict."""
    if units_dict:
        first_key = next(iter(units_dict))
        return units_dict[first_key].get('label', first_key)
    return ''
