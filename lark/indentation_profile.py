def indentation_columns(prefix,tab_width=4):
 col=0
 for c in prefix: col += tab_width-col%tab_width if c=='\t' else 1
 return col
