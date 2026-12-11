---
title: "Text Element"
docbook_id: TextElement_section
---

# Text Element

<a id="TEXT2_gdlcommand"></a>

## TEXT2

```
TEXT2 x, y, expression
```

The value of the calculated numerical or string type expression is written in the set style at the x, y coordinates.

See also [the [SET] STYLE command](directives.md#SETSTYLE_gdlcommand) and [the DEFINE STYLE command](inline-attribute-definition.md#DEFINESTYLE_gdlcommand).

![](../../assets/gdl-img/2Dshapes_text2.svg)

<a id="RICHTEXT2_gdlcommand"></a>

## RICHTEXT2

```
RICHTEXT2 x, y, textblock_name
```

Place a previously defined TEXTBLOCK.

For more details, see [the TEXTBLOCK command](inline-attribute-definition.md#TEXTBLOCK_gdlcommand).

<code><b>x, y: </b></code>X-Y coordinates of the richtext location.

<code><b>textblock&#95;name: </b></code>the name of a previously defined TEXTBLOCK
