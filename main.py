def convert_metric_to_imperial(unit, value):
    if unit == 'meter':
        return f'{value * 3.28084:.2f} feet'
    elif unit == 'kilogram':
        return f'{value * 2.20462:.2f} pounds'
    elif unit == 'liter':
        return f'{value * 0.264172:.2f} gallons'
    else:
        return 'Unsupported unit'

if __name__ == '__main__':
    print(convert_metric_to_imperial(input('Unit: ').lower(), float(input('Value: '))))