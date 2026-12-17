---
title: "3D Text Elements"
docbook_id: id2746
---

# 3D Text Elements

<a id="TEXT_gdlcommand"></a>

## TEXT

```
TEXT d, 0, expression
```

A 3D representation of the value of a string or numeric type
expression in the current style.

See [the [SET] STYLE command](directives.md#SETSTYLE_gdlcommand) and [the DEFINE STYLE command](inline-attribute-definition.md#DEFINESTYLE_gdlcommand).

<code><b>d: </b></code>thickness of the characters in meters.

In the current version of GDL, the second parameter is always zero.

> **Note**
>
> For compatibility with the 2D GDL script,
> character heights are always interpreted in millimeters in DEFINE STYLE statements.

**Example 1:**

![](../../assets/gdl-img/3Dshapes_text_ex1.svg)

```
DEFINE STYLE "aa" "New York", 3, 7, 0
SET STYLE "aa"
TEXT 0.005, 0, "3D Text"
```

**Example 2:**

![](../../assets/gdl-img/3Dshapes_text_ex2.svg)

```
name = "Grand"
ROTX 90
ROTY -30
TEXT 0.003, 0, name
ADDX STW (name)/1000
ROTY 60
TEXT 0.003, 0, "Hotel"
```

<a id="RICHTEXT_gdlcommand"></a>

## RICHTEXT

```
RICHTEXT x, y,
        height, 0, textblock_name
```

A 3D representation of a previously defined TEXTBLOCK.
For more details, see [the TEXTBLOCK command](inline-attribute-definition.md#TEXTBLOCK_gdlcommand).

<code><b>x, y: </b></code>X-Y coordinates of the richtext location.

<code><b>height: </b></code>thickness of the characters in meters.

<code><b>textblock&#95;name: </b></code>the name of a previously defined TEXTBLOCK.

In the current version of GDL, the 4th parameter is always zero.
