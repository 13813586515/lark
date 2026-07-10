class GrammarRegistry:
 def __init__(self): self.items={}
 def register(self,name,value): self.items[name]=value
 def resolve(self,name): return self.items[tuple(name.rsplit('.',1))]
