from .tree import Tree

def tree_to_mapping(tree):
 return {'data':tree.data,'children':[tree_to_mapping(x) if isinstance(x,Tree) else x for x in tree.children]}
