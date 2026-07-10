def normalize_grammar_name(name):
 return '/'.join(x for x in name.replace('.','/').split('/') if x).lower()
