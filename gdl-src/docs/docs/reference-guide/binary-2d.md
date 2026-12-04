---
title: Binary 2D
old_url: https://gdl.graphisoft.com/reference-guide/binary-2d/
wp_id: 859
---

# Binary 2D

### <a id="Binary2D_section"></a>FRAGMENT2

```
FRAGMENT2 fragment_index, use_current_attributes_flag
```

```
FRAGMENT2 ALL, use_current_attributes_flag
```

The fragment with the given index is inserted into the 2D Full View with the current transformations.  
If `ALL` is specified, all fragments are inserted.

`use_current_attributes_flag:`defines whether or not the current attributes will be used.

`0:`the fragment appears with the pen, line type and fill type defined for it,

`1:`the current settings of the script are used instead of the pen, line type and fill type of the fragment.
