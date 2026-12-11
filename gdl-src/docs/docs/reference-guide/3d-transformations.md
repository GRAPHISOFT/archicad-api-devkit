---
title: "3D Transformations"
docbook_id: id584
---

# 3D Transformations

<a id="ADDX_gdlcommand"></a>

## ADDX

```
ADDX dx
```

<a id="ADDY_gdlcommand"></a>

## ADDY

```
ADDY dy
```

<a id="ADDZ_gdlcommand"></a>

## ADDZ

```
ADDZ dz
```

Moves the local coordinate system along the given axis by dx, dy or dz respectively.

<a id="ADD_gdlcommand"></a>

## ADD

```
ADD dx, dy, dz
```

Replaces the sequence ADDX dx: ADDY dy: ADDZ dz.

**Example:**

```
ADD a, b, c
```

![](../../assets/gdl-img/cordtrans_add.svg)

It has only one entry in the stack, thus it can be deleted with DEL 1.

<a id="MULX_gdlcommand"></a>

## MULX

```
MULX mx
```

<a id="MULY_gdlcommand"></a>

## MULY

```
MULY my
```

<a id="MULZ_gdlcommand"></a>

## MULZ

```
MULZ mz
```

Scales the local coordinate system along the given axis. Negative mx, my, mz means simultaneous mirroring.

<a id="MUL_gdlcommand"></a>

## MUL

```
MUL mx, my, mz
```

Replaces the sequence MULX mx: MULY my: MULZ mz. It has only one entry in the stack, thus it can be deleted with DEL 1.

<a id="ROTX_gdlcommand"></a>

## ROTX

```
ROTX alphax
```

<a id="ROTY_gdlcommand"></a>

## ROTY

```
ROTY alphay
```

<a id="ROTZ_gdlcommand"></a>

## ROTZ

```
ROTZ alphaz
```

Rotates the local coordinate system around the given axis by alphax, alphay, alphaz degrees respectively, counterclockwise.

**Example:**

![](../../assets/gdl-img/cordtrans_rotz.svg)

```
ROTZ beta
```

<a id="ROT_gdlcommand"></a>

## ROT

```
ROT x, y, z, alpha
```

Rotates the local coordinate system around the axis defined by the vector (x, y, z) by alpha degrees, counterclockwise.
It has only one entry in the stack, thus it can be deleted with DEL 1.

<a id="XFORM_gdlcommand"></a>

## XFORM

```
XFORM newx_x, newy_x, newz_x, offset_x,
      newx_y, newy_y, newz_y, offset_y,
      newx_z, newy_z, newz_z, offset_z
```

Defines a complete transformation matrix. It is mainly used in
automatic GDL code generation. It has only one entry in the stack.

x' = newx_x * x + newy_x * y + newz_x * z + offset_x

y' = newx_y * x + newy_y * y + newz_y * z + offset_y

z' = newx_z * x + newy_z * y + newz_z * z + offset_z

**Example:**

<table><colgroup><col/><col/></colgroup><tbody><tr><td>
<pre>A=60
B=30
XFORM 2, COS(A), COS(B)*0.6, 0,
      0, SIN(A), SIN(B)*0.6, 0,
      0, 0, 1, 0
BLOCK 1, 1, 1</pre>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/cordtrans_blockxform.svg"/></div>
</td></tr></tbody></table>
