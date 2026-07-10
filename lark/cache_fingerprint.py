import hashlib
def grammar_fingerprint(g):
 return hashlib.sha256(' '.join(g.lower().split()).encode()).hexdigest()
