---
title: "Binary 2D"
docbook_id: Binary2D_section
---

# Binary 2D

<a id="FRAGMENT2_gdlcommand"></a>

## FRAGMENT2

```
FRAGMENT2 fragment_index, use_current_attributes_flag
```

```
FRAGMENT2 ALL, use_current_attributes_flag
```

The fragment with the given index is inserted into the 2D Full View with the current transformations.
If `ALL` is specified, all fragments are inserted.

<code><b>use&#95;current&#95;attributes&#95;flag: </b></code>defines whether or not the current attributes will be used.

`0:`the fragment appears with the color, line type and fill type defined for it,

`1:`the current settings of the script are used instead of the color, line type and fill type of the fragment.
