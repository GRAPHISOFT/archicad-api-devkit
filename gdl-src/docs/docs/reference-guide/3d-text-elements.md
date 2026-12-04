---
title: 3D Text Elements
old_url: https://gdl.graphisoft.com/reference-guide/3d-text-elements/
wp_id: 850
---

# 3D Text Elements

### <a id="idm7978394304"></a>TEXT

```
TEXT d, 0, expression
```

A 3D representation of the value of a string or numeric type  
expression in the current style.

See [the [SET] STYLE command](directives.md#SETSTYLE_gdlcommand) and [the DEFINE STYLE command](inline-attribute-definition.md#DEFINESTYLE_gdlcommand).

`d:`thickness of the characters in meters.

In the current version of GDL, the second parameter is always zero.

### Note

For compatibility with the 2D GDL script,  
character heights are always interpreted in millimeters in DEFINE STYLE statements.

<a id="idm7978386416"></a>

**Example 1:**

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/3Dshapes_text_ex1.png](../../assets/img/ac19-gdl/3Dshapes_text_ex1.png)

```
DEFINE STYLE "aa" "New York", 3, 7, 0
SET STYLE "aa"
TEXT 0.005, 0, "3D Text"
```

<a id="idm7978386416"></a>

<a id="idm7978386416"></a><a id="idm7978384720"></a>

**Example 2:**

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/3Dshapes_text_ex2.png](../../assets/img/ac19-gdl/3Dshapes_text_ex2.png)

```
name = "Grand"
ROTX 90
ROTY -30
TEXT 0.003, 0, name
ADDX STW (name)/1000
ROTY 60
TEXT 0.003, 0, "Hotel"
```

<a id="idm7978384720"></a>

### RICHTEXT

```
RICHTEXT x, y,
        height, 0, textblock_name
```

<a id="idm7978384720"></a>  
A 3D representation of a previously defined TEXTBLOCK.  
For more details, see [the TEXTBLOCK command](inline-attribute-definition.md#TEXTBLOCK_gdlcommand).

`x, y:`X-Y coordinates of the richtext location.

`height:`thickness of the characters in meters.

`textblock_name:`the name of a previously defined TEXTBLOCK.

In the current version of GDL, the 4th parameter is always zero.
