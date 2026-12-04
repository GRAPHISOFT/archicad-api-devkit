---
title: Text Element
old_url: https://gdl.graphisoft.com/reference-guide/text-element/
wp_id: 858
---

# Text Element

### <a id="TextElement_section"></a>TEXT2

```
TEXT2 x, y, expression
```

The value of the calculated numerical or string type expression is written in the set style at the x, y coordinates.

See also [the [SET] STYLE command](directives.md#SETSTYLE_gdlcommand) and [the DEFINE STYLE command](inline-attribute-definition.md#DEFINESTYLE_gdlcommand).

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_text2.png](../../assets/img/ac19-gdl/2Dshapes_text2.png)

### RICHTEXT2

```
RICHTEXT2 x, y, textblock_name
```

Place a previously defined TEXTBLOCK.

For more details, see [the TEXTBLOCK command](inline-attribute-definition.md#TEXTBLOCK_gdlcommand).

`x, y:`X-Y coordinates of the richtext location.

`textblock_name:`the name of a previously defined TEXTBLOCK
