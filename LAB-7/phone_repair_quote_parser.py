import re

IMEI_LENGTH = 15                     # a standard IMEI has exactly 15 digits
ITEM_PATTERN = re.compile(r'^(?P<part>.*?\S)\s*[xX]\s*(?P<qty>[0-9]+)$')


def mask_imei(imei):
    """
    Removes dashes and spaces, then hides all but the last four digits.
    Returns None if imei is not a string holding exactly 15 ASCII digits.
    """
    if not isinstance(imei, str):
        return None
    digits = imei.replace('-', '').replace(' ', '').strip()
    # isascii() stops Unicode digits like '²' or '٣' that str.isdigit() accepts
    if len(digits) != IMEI_LENGTH or not (digits.isascii() and digits.isdigit()):
        return None
    return '*' * (len(digits) - 4) + digits[-4:]


def parse_parts_order(text):
    """
    Parses 'screen x1; battery x2' into a {part: quantity} dictionary.
    Empty items (e.g. a trailing ';') are skipped; a repeated part adds up.
    Returns None if text is not a string, has no items, or any item is not
    written as 'part xQTY' with a whole-number quantity of at least 1.
    """
    if not isinstance(text, str):
        return None
    order = {}
    for item in text.split(';'):
        item = item.strip()
        if not item:
            continue
        # The quantity is the LAST 'x' followed by digits, so names that
        # contain an x ('box', 'xiaomi screen') still parse correctly.
        match = ITEM_PATTERN.match(item)
        if match is None:
            return None
        part = match.group('part').strip()
        qty = int(match.group('qty'))
        if qty < 1:
            return None
        order[part] = order.get(part, 0) + qty
    return order or None


def parse_model(text):
    """
    Splits 'Brand Model name' into a (brand, model) tuple.
    Any whitespace (spaces, tabs, repeats) separates the words.
    Returns None if text is not a string or has fewer than two words.
    """
    if not isinstance(text, str):
        return None
    words = text.split()
    if len(words) < 2:
        return None
    return words[0].title(), ' '.join(words[1:])


def main():
    print("==== Running mask_imei ====")
    value = input("Enter an IMEI number (e.g. 35-209900-176148-1): ")
    masked = mask_imei(value)
    print("Masked IMEI:", masked if masked is not None
          else "Invalid IMEI - it must contain exactly 15 digits.")

    print("\n==== Running parse_parts_order ====")
    value = input("Enter parts and quantities as PART xQTY separated by ; (e.g. screen x1; battery x2): ")
    order = parse_parts_order(value)
    print("Parts order:", order if order is not None
          else "Invalid order - write each item as PART xQTY with QTY of at least 1.")

    print("\n==== Running parse_model ====")
    value = input("Enter the phone brand and model (e.g. Samsung Galaxy S23): ")
    model = parse_model(value)
    print("Brand and model:", model if model is not None
          else "Invalid input - enter a brand followed by a model name.")


if __name__ == "__main__":
    main()
