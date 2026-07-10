def ambiguity_score(tree):
 return sum(1 for _ in tree.iter_subtrees())
