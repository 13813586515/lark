from .tree import Tree

def tree_from_mapping(v):
 return Tree(v['name'],[tree_from_mapping(x) if isinstance(x,dict) else x for x in v.get('children',[])])
