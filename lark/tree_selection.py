def select_tree_path(tree,path):
 if path=='$': return tree
 if not path.startswith('$.'): raise ValueError('tree paths must start with $')
 node=tree
 for i in path[2:].split('.'): node=node.children[int(i)]
 return node
