---
title: "Drawing Elements"
docbook_id: DrawingElements_section
---

# Drawing Elements

<a id="HOTSPOT2_gdlcommand"></a>

## HOTSPOT2

```
HOTSPOT2 x, y [, unID [, paramReference [, flags [, displayParam [, "customDescription"]]]]]
```

![](../../assets/gdl-img/2Dshapes_hotspot2.svg)

<code><b>unID: </b></code>the unique identifier of the hotspot in the 2D Script. Useful if you have a variable number of hotspots.

<code><b>paramReference: </b></code>parameter that can be edited by this hotspot using the graphical hotspot based parameter editing method.

<code><b>displayParam: </b></code>
parameter to display in the information palette when editing the paramRefrence parameter.
Members of arrays can be passed as well.

<code><b>customDescription: </b></code>
custom description string of the displayed parameter in the information palette.
When using this option, displayParam must be set as well (use paramReference for default).

See [Chapter 6, *Graphical Editing Using Hotspots*](graphical-editing-using-hotspots.md) for information on using HOTSPOT2.

<a id="HOTLINE2_gdlcommand"></a>

## HOTLINE2

```
HOTLINE2 x1, y1, x2, y2, unID
```

Status line definition between two points. Status line is a line which is recognized by the intelligent cursor but it is not visible in itself.
Can have a unique ID for associative dimensioning purpose.

<a id="HOTARC2_gdlcommand"></a>

## HOTARC2

```
HOTARC2 x, y, r, startangle, endangle, unID
```

Status arc definition with its centerpoint at (x, y) from the angle startangle to endangle, with a radius of r.
Status arc is an arc which is recognized by the intelligent cursor but it is not visible in itself.
Can have a unique ID for associative dimensioning purpose.

<a id="LINE2_gdlcommand"></a>

## LINE2

```
LINE2 x1, y1, x2, y2
```

Line definition between two points.

![](../../assets/gdl-img/2Dshapes_line2.svg)

<a id="RECT2_gdlcommand"></a>

## RECT2

```
RECT2 x1, y1, x2, y2
```

Rectangle definition by two nodes. The two points are on the diagonal of the rectangle, the sides are parallel to current X and Y axes.

![](../../assets/gdl-img/2Dshapes_rect2.svg)

<a id="POLY2_gdlcommand"></a>

## POLY2

```
POLY2 n, frame_fill, x1, y1, ..., xn, yn
```

An open or closed polygon with n nodes.

![](../../assets/gdl-img/2Dshapes_poly2.svg)

```
n >= 2
```

<code><b>n: </b></code>number of nodes.

<code><b>x1, y1, ..., xn, yn: </b></code>coordinates of each nodes.

<code><b>frame&#95;fill: </b></code>

<code>frame&#95;fill = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>draw contour

<code>j<sub>2</sub>: </code>draw fill

<code>j<sub>3</sub>: </code>close an open polygon

<a id="POLY2__gdlcommand"></a>

## POLY2_

```
POLY2_ n, frame_fill, x1, y1, s1, ..., xn, yn, sn
```

![](../../assets/gdl-img/2Dshapes_poly2_.svg)

Similar to [the POLY2 command](#POLY2_gdlcommand), but any of the edges can be omitted.
If `si = 0`, the edge starting from the (xi,yi) apex will be omitted.
If `si = 1`, the vertex should be shown.
`si = -1` is used to define holes directly.
You can also define arcs and segments in the polyline using additional status code values.

```
n >= 2
```

<code><b>n: </b></code>number of nodes.

<code><b>x1, y1, ..., xn, yn: </b></code>coordinates of each nodes.

<code><b>frame&#95;fill: </b></code>

<code>frame&#95;fill = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>draw contour,

<code>j<sub>2</sub>: </code>draw fill,

<code>j<sub>3</sub>: </code>close an open polygon,

<code>j<sub>4</sub>: </code>local fill orientation,

<code>j<sub>6</sub>: </code>fill is cut fill (default is drafting fill),

<code>j<sub>7</sub>: </code>fill is cover fill (only if j6 = 0, default is drafting fill).

<code><b>si: </b></code>Status values:

<code>si = j<sub>1</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>next segment is visible,

<code>j<sub>5</sub>: </code>next segment is inner line (if 0, generic line),

<code>j<sub>6</sub>: </code>next segment is contour line (effective only if j5 is not set),

`-1:`end of a contour.

Default line property for POLY2_ lines is 0 (generic line), [the LINE_PROPERTY command](directives.md#LINE_PROPERTY_gdlcommand) has no effect on POLY2_ edges.
Additional status codes allow you to create segments and arcs in the planar polyline using special constraints.

See [the section called “Additional Status Codes”](additional-status-codes.md) for details.

<a id="POLY2_A_gdlcommand"></a>

## POLY2_A

```
POLY2_A n, frame_fill, fill_pen,
        x1, y1, s1, ..., xn, yn, sn
```

<a id="POLY2_B_gdlcommand"></a>

## POLY2_B

```
POLY2_B n, frame_fill,
        fill_pen, fill_background_pen,
        x1, y1, s1, ..., xn, yn, sn
```

Advanced versions of [the POLY2_ command](#POLY2__gdlcommand), with additional parameters: the fill pen and the fill background pen.
All other parameters are similar to those described at [the POLY2_ command](#POLY2__gdlcommand).

<code><b>fill&#95;pen: </b></code>fill pencolor number.

<code><b>fill&#95;background&#95;pen: </b></code>fill background pencolor number.

Additional status codes allow you to create segments and arcs in the planar polyline using special constraints.

See [the section called “Additional Status Codes”](additional-status-codes.md) for details.

<a id="POLY2_B2_gdlcommand"></a>

## POLY2_B{2}

```
POLY2_B{2} n, frame_fill,
        fill_pen, fill_background_pen,
        fillOrigoX, fillOrigoY, fillAngle,
        x1, y1, s1, ..., xn, yn, sn
```

Advanced version of [the POLY2_B command](#POLY2_B_gdlcommand) where the hatching origin and direction can be defined.

<code><b>frame&#95;fill: </b></code>

<code>frame&#95;fill = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>draw contour

<code>j<sub>2</sub>: </code>draw fill

<code>j<sub>3</sub>: </code>close an open polygon

<code>j<sub>4</sub>: </code>local fill orientation

<code>j<sub>5</sub>: </code>global fill origin (effective only if j4 is set)

<code>j<sub>6</sub>: </code>fill in cut category (distinctive with j7, drafting category if none is set)

<code>j<sub>7</sub>: </code>fill in cover category (distinctive with j6, drafting category if none is set).

<code><b>fillOrigoX: </b></code>X coordinate of the fill origin.

<code><b>fillOrigoY: </b></code>Y coordinate of the fill origin.

<code><b>fillAngle: </b></code>direction angle of fill.

Additional status codes allow you to create segments and arcs in the planar polyline using special constraints.

See [the section called “Additional Status Codes”](additional-status-codes.md) for details.

<a id="POLY2_B3_gdlcommand"></a>

## POLY2_B{3}

```
POLY2_B{3} n, frame_fill,
        fill_pen, fill_background_pen,
        fillOrigoX, fillOrigoY,
        mxx, mxy, myx, myy, x1, y1, s1, ..., xn, yn, sn
```

Advanced version of [the POLY2_B command](#POLY2_B_gdlcommand), where the orientation of the fill can be defined using a matrix.

<code><b>frame&#95;fill: </b></code>

<code>frame&#95;fill = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub> + 128&#42;j<sub>8</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>-j<sub>7</sub>:</code> similar as for previous POLY2_ commands,

<code>j<sub>8</sub>: </code>use sloped fill.

<code><b>mxx, mxy, myx, myy: </b></code>if j8 is set, this matrix defines the orientation of the fill.

Additional status codes allow you to create segments and arcs in the planar polyline using special constraints.

See [the section called “Additional Status Codes”](additional-status-codes.md) for details.

<a id="POLY2_B4_gdlcommand"></a>

## POLY2_B{4}

```
POLY2_B{4} n, frame_fill,
        fill_pen, fill_background_pen,
        fillOrigoX, fillOrigoY,
        mxx, mxy, myx, myy,
        gradientInnerRadius,
        x1, y1, s1, ..., xn, yn, sn
```

Advanced version of POLY2_ B{3}, where the inner radius of radial gradient fill can be set.

<code><b>gradientInnerRadius: </b></code>inner radius of the gradient in case radial gradient fill is selected for the polygon.

<a id="POLY2_B5_gdlcommand"></a>

## POLY2_B{5}

```
POLY2_B{5} n, frame_fill, fillcategory, distortion_flags,
        fill_pen, fill_background_pen,
        fillOrigoX, fillOrigoY,
        mxx, mxy, myx, myy,
        gradientInnerRadius,
        x1, y1, s1, ..., xn, yn, sn
```

Advanced version of POLY2_ B{4}, where fill distortion can be controlled in an enhanced way.

<code><b>frame&#95;fill: </b></code>

<code>frame&#95;fill = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>draw contour

<code>j<sub>2</sub>: </code>draw fill

<code>j<sub>3</sub>: </code>close an open polygon.

<code><b>fillcategory: </b></code>

`0:`Draft,

`1:`Cut,

`2:`Cover.

<code><b>distortion&#95;flags: </b></code>

<code>distortion&#95;flags = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub></code>, where each j can be 0 or 1.

The valid value for distortion_flags is between 0 and 127. Don’t use value out of this range.

<code>j<sub>1</sub>: </code>
the fill origin’s X coordinate is the global origin’s X coordinate, meaningful only when j4 is set.
The fillOrigo is the origin (0,0) projected on the line of the (mxx, mxy) vector,

<code>j<sub>2</sub>: </code>the fill origin’s Y coordinate is the global origin’s Y coordinate, meaningful only when j4 is set,

<code>j<sub>3</sub>: </code>create circular distortion using the innerRadius parameter,

<code>j<sub>4</sub>: </code>use local orientation, use the distortion matrix (mij parameters),

<code>j<sub>5</sub>: </code>(effective for symbol fills only) reset the pattern’s X size to the defined X vector’s length (mxx, mxy),

<code>j<sub>6</sub>: </code>(effective for symbol fills only) reset the pattern’s Y size to the defined Y vector’s length (myx, myy),

<code>j<sub>7</sub>: </code>(effective for symbol fills only) keep proportion of symbol fill pattern; effective only if one of j5 and j6 is set.

<code><b>innerRadius: </b></code>
radius for circular fill distortion;
the origin of the base circle will be placed on the Y fill axis in the (0, -innerRadius) position.

<a id="POLY2_B6_gdlcommand"></a>

## POLY2_B{6}

```
POLY2_B{6} n, frame_fill, fillcategory, distortion_flags,
                    fill_pen, fill_background_pen,
                    fillOrigoX, fillOrigoY,
                    mxx, mxy, myx, myy,
                    gradientInnerRadius,
                    x1, y1, s1, pen1, linetype1, ..., xn, yn, sn, penn, linetypen
```

Advanced version of POLY2_B{5}, where contour attributes (pen and linetype) can be controlled individually for each contour segment.

<code><b>peni: </b></code>pen index of the contour line starting from control point i.

<code><b>linetypei: </b></code>line type index of the contour line starting from control point i.

Compatibility: introduced in Archicad 21.

<a id="ARC2_gdlcommand"></a>

## ARC2

```
ARC2 x, y, r, alpha, beta
```

An arc with its centerpoint at (x, y) from the angle alpha to beta, with a radius of r.

Alpha and beta are in degrees.

![](../../assets/gdl-img/2Dshapes_arc2.svg)

<a id="CIRCLE2_gdlcommand"></a>

## CIRCLE2

```
CIRCLE2 x, y, r
```

A circle with its center at (x, y), with a radius of r.

![](../../assets/gdl-img/2Dshapes_circle2.svg)

<a id="SPLINE2_gdlcommand"></a>

## SPLINE2

```
SPLINE2 n, status, x1, y1,
        angle1, ..., xn, yn, anglen
```

![](../../assets/gdl-img/2Dshapes_spline2.svg)

Spline, with n control points. The tangent of the spline in the control point (xi, yi) is defined by anglei, the angle with the x axis in degrees.

```
n >= 2
```

<code><b>si: </b></code>Status values:

`0:`default,

`1:`closed spline; the last and first nodes of the spline will become connected, thus closing the spline,

`2:`
automatically smoothed spline;
the angle parameter value of the nodes between the first and the last node is not used when generating the spline.
An internal autosmoothing algorithm is used.

**Example 1:**

<table><colgroup><col/><col/></colgroup><tbody><tr><td>
<pre>SPLINE2 5, 2,
        0,   0,  60,
        1,   2,  30,
        1.5, 1.5, -30,
        3,   4,  45,
        4,   3, -45</pre>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/2Dshapes_spline2_ex1.svg"/></div>
</td></tr></tbody></table>

**Example 2:**

<table><colgroup><col/><col/></colgroup><tbody><tr><td>
<pre>n = 5
FOR i = 1 TO n
    SPLINE2 4, 0,
            0.0, 2.0, 135.0,
            -1.0, 1.8, 240.0,
            -1.0, 1.0, 290.0,
            0.0, 0.0,  45.0
    MUL2 -1.0, 1.0
    SPLINE2 4, 0,
            0.0, 2.0, 135.0,
            -1.0, 1.8, 240.0,
            -1.0, 1.0, 290.0,
            0.0, 0.0,  45.0
    DEL 1
    SPLINE2 4, 0,
            0.0, 2.0, 100.0,
            0.0, 2.5,   0.0,
            0.0, 2.4, 270.0,
            0.0, 2.0, 270.0
    ADD2 2.5, 0
NEXT i</pre>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/2Dshapes_spline2_ex2.svg"/></div>
</td></tr></tbody></table>

<a id="SPLINE2A_gdlcommand"></a>

## SPLINE2A

```
SPLINE2A n, status, x1, y1, angle1, length_previous1, length_next1,
        ...
        xn, yn, anglen, length_previousn,
        length_nextn
```

![](../../assets/gdl-img/2Dshapes_spline2A.svg)

Extension of [the SPLINE2 command](#SPLINE2_gdlcommand) (Bézier spline), used mainly in automatic 2D script generation because of its complexity.

For more details, see “Lines / Drawing Splines” in the Documentation chapter of the Archicad Help.

<code><b>si: </b></code>Status values:

`0:`default,

`1:`closed spline; the last and first nodes of the spline will become connected, thus closing the spline,

`2:`
automatically smoothed spline;
the angle, length_previous<sub>i</sub> and length_next<sub>i</sub> parameter values of the nodes
between the first and the last node are not used when generating the spline. An internal autosmoothing algorithm is used.

<code><b>xi, yi: </b></code>control point coordinates.

<code><b>length&#95;previousi, length&#95;nexti: </b></code>tangent lengths for the previous and the next control points.

<code><b>anglei: </b></code>tangent direction angle.

**Example:**

<table><colgroup><col/><col/></colgroup><tbody><tr><td>
<pre>SPLINE2A 9, 2,
        0.0, 0.0, 0.0, 0.0, 0.0,
        0.7, 1.5,  15, 0.9, 1.0,
        1.9, 0.8,  72, 0.8, 0.3,
        1.9, 1.8, 100, 0.3, 0.4,
        1.8, 3.1,  85, 0.4, 0.5,
        2.4, 4.1, 352, 0.4, 0.4,
        3.5, 3.3, 338, 0.4, 0.4,
        4.7, 3.7,  36, 0.4, 0.8,
        6.0, 4.6,   0, 0.0, 0.0</pre>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/2Dshapes_spline2A_ex.svg"/></div>
</td></tr></tbody></table>

<a id="PICTURE2_gdlcommand"></a>

## PICTURE2

```
PICTURE2 expression, a, b, mask
```

<a id="PICTURE22_gdlcommand"></a>

## PICTURE2{2}

```
PICTURE2{2} expression, a, b, mask
```

Can be used in 2D similarly to [the PICTURE command](elements-for-visualization.md#PICTURE_gdlcommand) in 3D.
Unlike in 3D, the mask values have no effect on 2D pictures.

A string type expression means a file name, a numerical expression means an index of a picture stored in the library part.
A 0 index is a special value, it refers to the preview picture of the library part.
For PICTURE2{2} mask = 1 means that exact white colored pixels are transparent.

Other pictures can only be stored in library parts when saving the project or selected elements containing pictures as GDL objects.
