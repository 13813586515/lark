def has_valid_punctuation_spacing(text):
 return all(f' {x}' not in text for x in ',.;:!?')
