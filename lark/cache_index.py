class GrammarCacheIndex:
 def __init__(self): self.items={}
 def store(self,k,v): self.items[k]=v
 def load(self,k): return self.items[k]
