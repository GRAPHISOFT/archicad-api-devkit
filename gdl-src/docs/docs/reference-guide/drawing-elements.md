---
title: Drawing Elements
old_url: https://gdl.graphisoft.com/reference-guide/drawing-elements/
wp_id: 857
---

# Drawing Elements

### <a id="DrawingElements_section"></a>HOTSPOT2

```
HOTSPOT2 x, y [, unID [, paramReference [, flags [, displayParam [, "customDescription"]]]]]
```

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_hotspot2.png](../../assets/img/ac19-gdl/2Dshapes_hotspot2.png)

`unID:`the unique identifier of the hotspot in the 2D Script. Useful if you have a variable number of hotspots.

`paramReference:`parameter that can be edited by this hotspot using the graphical hotspot based parameter editing method.

`displayParam:`  
parameter to display in the information palette when editing the paramRefrence parameter.  
Members of arrays can be passed as well.

`customDescription:`  
custom description string of the displayed parameter in the information palette.  
When using this option, displayParam must be set as well (use paramReference for default).

See [Chapter 6, *Graphical Editing Using Hotspots*](graphical-editing-using-hotspots.md#GraphicalEditingUsingHotspots_chapter "Chapter 6. Graphical Editing Using Hotspots") for information on using HOTSPOT2.

### HOTLINE2

```
HOTLINE2 x1, y1, x2, y2, unID
```

Status line definition between two points. Status line is a line which is recognized by the intelligent cursor but it is not visible in itself.  
Can have a unique ID for associative dimensioning purpose.

### HOTARC2

```
HOTARC2 x, y, r, startangle, endangle, unID
```

Status arc definition with its centerpoint at (x, y) from the angle startangle to endangle, with a radius of r.  
Status arc is an arc which is recognized by the intelligent cursor but it is not visible in itself.  
Can have a unique ID for associative dimensioning purpose.

### LINE2

```
LINE2 x1, y1, x2, y2
```

Line definition between two points.

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_line2.png](../../assets/img/ac19-gdl/2Dshapes_line2.png)

### RECT2

```
RECT2 x1, y1, x2, y2
```

Rectangle definition by two nodes. The two points are on the diagonal of the rectangle, the sides are parallel to current X and Y axes.

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_rect2.png](../../assets/img/ac19-gdl/2Dshapes_rect2.png)

### POLY2

```
POLY2 n, frame_fill, x1, y1, ..., xn, yn
```

An open or closed polygon with n nodes.

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_poly2.png](../../assets/img/ac19-gdl/2Dshapes_poly2.png)

```
n >= 2
```

`n:`number of nodes.

`x1, y1, ..., xn, yn:`coordinates of each nodes.

`frame_fill:`

`frame_fill = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub>`, where each j can be 0 or 1.

`j<sub>1</sub>:`draw contour

`j<sub>2</sub>:`draw fill

`j<sub>3</sub>:`close an open polygon

### POLY2_

```
POLY2_ n, frame_fill, x1, y1, s1, ..., xn, yn, sn
```

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_poly2_.png](../../assets/img/ac19-gdl/2Dshapes_poly2_.png)

Similar to [the POLY2 command](drawing-elements.md#POLY2_gdlcommand), but any of the edges can be omitted.  
If `si = 0`, the edge starting from the (xi,yi) apex will be omitted.  
If `si = 1`, the vertex should be shown.  
`si = -1` is used to define holes directly.  
You can also define arcs and segments in the polyline using additional status code values.

```
n >= 2
```

`n:`number of nodes.

`x1, y1, ..., xn, yn:`coordinates of each nodes.

`frame_fill:`

`frame_fill = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub> + 32*j<sub>6</sub> + 64*j<sub>7</sub>`, where each j can be 0 or 1.

`j<sub>1</sub>:`draw contour,

`j<sub>2</sub>:`draw fill,

`j<sub>3</sub>:`close an open polygon,

`j<sub>4</sub>:`local fill orientation,

`j<sub>6</sub>:`fill is cut fill (default is drafting fill),

`j<sub>7</sub>:`fill is cover fill (only if j6 = 0, default is drafting fill).

`si:`Status values:

`si = j<sub>1</sub> + 16*j<sub>5</sub> + 32*j<sub>6</sub>`, where each j can be 0 or 1.

`j<sub>1</sub>:`next segment is visible,

`j<sub>5</sub>:`next segment is inner line (if 0, generic line),

`j<sub>6</sub>:`next segment is contour line (effective only if j5 is not set),

`-1:`end of a contour.

Default line property for POLY2_ lines is 0 (generic line), [the LINE_PROPERTY command](directives.md#LINE_PROPERTY_gdlcommand) has no effect on POLY2_ edges.  
Additional status codes allow you to create segments and arcs in the planar polyline using special constraints.

See [the section called “Additional Status Codes”](additional-status-codes.md#AdditionalStatusCodes_section "Additional Status Codes") for details.

### POLY2_A

```
POLY2_A n, frame_fill, fill_pen,
        x1, y1, s1, ..., xn, yn, sn
```

### POLY2_B

```
POLY2_B n, frame_fill,
        fill_pen, fill_background_pen,
        x1, y1, s1, ..., xn, yn, sn
```

Advanced versions of [the POLY2_ command](drawing-elements.md#POLY2__gdlcommand), with additional parameters: the fill pen and the fill background pen.  
All other parameters are similar to those described at [the POLY2_ command](drawing-elements.md#POLY2__gdlcommand).

`fill_pen:`fill pencolor number.

`fill_background_pen:`fill background pencolor number.

Additional status codes allow you to create segments and arcs in the planar polyline using special constraints.

See [the section called “Additional Status Codes”](additional-status-codes.md#AdditionalStatusCodes_section "Additional Status Codes") for details.

### POLY2_B{2}

```
POLY2_B{2} n, frame_fill,
        fill_pen, fill_background_pen,
        fillOrigoX, fillOrigoY, fillAngle,
        x1, y1, s1, ..., xn, yn, sn
```

Advanced version of [the POLY2_B command](drawing-elements.md#POLY2_B_gdlcommand) where the hatching origin and direction can be defined.

`frame_fill:`

`frame_fill = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub> + 16*j<sub>5</sub> + 32*j<sub>6</sub> + 64*j<sub>7</sub>`, where each j can be 0 or 1.

`j<sub>1</sub>:`draw contour

`j<sub>2</sub>:`draw fill

`j<sub>3</sub>:`close an open polygon

`j<sub>4</sub>:`local fill orientation

`j<sub>5</sub>:`global fill origin (effective only if j4 is set)

`j<sub>6</sub>:`fill in cut category (distinctive with j7, drafting category if none is set)

`j<sub>7</sub>:`fill in cover category (distinctive with j6, drafting category if none is set).

`fillOrigoX:`X coordinate of the fill origin.

`fillOrigoY:`Y coordinate of the fill origin.

`fillAngle:`direction angle of fill.

Additional status codes allow you to create segments and arcs in the planar polyline using special constraints.

See [the section called “Additional Status Codes”](additional-status-codes.md#AdditionalStatusCodes_section "Additional Status Codes") for details.

### POLY2_B{3}

```
POLY2_B{3} n, frame_fill,
        fill_pen, fill_background_pen,
        fillOrigoX, fillOrigoY,
        mxx, mxy, myx, myy, x1, y1, s1, ..., xn, yn, sn
```

Advanced version of [the POLY2_B command](drawing-elements.md#POLY2_B_gdlcommand), where the orientation of the fill can be defined using a matrix.

`frame_fill:`

`frame_fill = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub> + 16*j<sub>5</sub> + 32*j<sub>6</sub> + 64*j<sub>7</sub> + 128*j<sub>8</sub>`, where each j can be 0 or 1.

`j<sub>1</sub>-j<sub>7</sub>:` similar as for previous POLY2_ commands,

`j<sub>8</sub>:`use sloped fill.

`mxx, mxy, myx, myy:`if j8 is set, this matrix defines the orientation of the fill.

Additional status codes allow you to create segments and arcs in the planar polyline using special constraints.

See [the section called “Additional Status Codes”](additional-status-codes.md#AdditionalStatusCodes_section "Additional Status Codes") for details.

### POLY2_B{4}

```
POLY2_B{4} n, frame_fill,
        fill_pen, fill_background_pen,
        fillOrigoX, fillOrigoY,
        mxx, mxy, myx, myy,
        gradientInnerRadius,
        x1, y1, s1, ..., xn, yn, sn
```

Advanced version of POLY2_ B{3}, where the inner radius of radial gradient fill can be set.

`gradientInnerRadius:`inner radius of the gradient in case radial gradient fill is selected for the polygon.

### POLY2_B{5}

```
POLY2_B{5} n, frame_fill, fillcategory, distortion_flags,
        fill_pen, fill_background_pen,
        fillOrigoX, fillOrigoY,
        mxx, mxy, myx, myy,
        gradientInnerRadius,
        x1, y1, s1, ..., xn, yn, sn
```

Advanced version of POLY2_ B{4}, where fill distortion can be controlled in an enhanced way.

`frame_fill:`

`frame_fill = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub>`, where each j can be 0 or 1.

`j<sub>1</sub>:`draw contour

`j<sub>2</sub>:`draw fill

`j<sub>3</sub>:`close an open polygon.

`fillcategory:`

`0:`Draft,

`1:`Cut,

`2:`Cover.

`distortion_flags:`

`distortion_flags = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub> + 16*j<sub>5</sub> + 32*j<sub>6</sub> + 64*j<sub>7</sub>`, where each j can be 0 or 1.

The valid value for distortion_flags is between 0 and 127. Don’t use value out of this range.

`j<sub>1</sub>:`  
the fill origin’s X coordinate is the global origin’s X coordinate, meaningful only when j4 is set.  
The fillOrigo is the origin (0,0) projected on the line of the (mxx, mxy) vector,

`j<sub>2</sub>:`the fill origin’s Y coordinate is the global origin’s Y coordinate, meaningful only when j4 is set,

`j<sub>3</sub>:`create circular distortion using the innerRadius parameter,

`j<sub>4</sub>:`use local orientation, use the distortion matrix (mij parameters),

`j<sub>5</sub>:`(effective for symbol fills only) reset the pattern’s X size to the defined X vector’s length (mxx, mxy),

`j<sub>6</sub>:`(effective for symbol fills only) reset the pattern’s Y size to the defined Y vector’s length (myx, myy),

`j<sub>7</sub>:`(effective for symbol fills only) keep proportion of symbol fill pattern; effective only if one of j5 and j6 is set.

`innerRadius:`  
radius for circular fill distortion;  
the origin of the base circle will be placed on the Y fill axis in the (0, -innerRadius) position.

### POLY2_B{6}

```
POLY2_B6  n, frame_fill, fillcategory, distortion_flags,
   fill_pen, fill_background_pen,
   fillOrigoX, fillOrigoY,
   mxx, mxy, myx, myy,
   gradientInnerRadius,
   x1, y1, s1, pen1, linetype1, ..., xn, yn, sn, penn, linetypen
```

Advanced version of POLY2_B{5}, where contour attributes (pen and linetype) can be controlled individually for each contour segment.

`peni:`pen index of the contour line starting from control point i.

`linetypei:`line type index of the contour line starting from control point i.

*Compatibility: introduced in ARCHICAD 21.*

### ARC2

```
ARC2 x, y, r, alpha, beta
```

An arc with its centerpoint at (x, y) from the angle alpha to beta, with a radius of r.

Alpha and beta are in degrees.

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_arc2.png](../../assets/img/ac19-gdl/2Dshapes_arc2.png)

### CIRCLE2

```
CIRCLE2 x, y, r
```

A circle with its center at (x, y), with a radius of r.

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_circle2.png](../../assets/img/ac19-gdl/2Dshapes_circle2.png)

### SPLINE2

```
SPLINE2 n, status, x1, y1,
        angle1, ..., xn, yn, anglen
```

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_spline2.png](../../assets/img/ac19-gdl/2Dshapes_spline2.png)

Spline, with n control points. The tangent of the spline in the control point (xi, yi) is defined by anglei, the angle with the x axis in degrees.

```
n >= 2
```

`si:`Status values:

`0:`default,

`1:`closed spline; the last and first nodes of the spline will become connected, thus closing the spline,

`2:`automatically smoothed spline; the angle parameter value of the nodes between the first and the last node is not used when generating the spline. An internal autosmoothing algorithm is used.

<a id="idm7977772336"></a>

**Example 1:**

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_spline2_ex1.png](../../assets/img/ac19-gdl/2Dshapes_spline2_ex1.png)

<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>
<pre data-enlighter-language="generic">SPLINE2 5, 2,
        0,   0,  60,
        1,   2,  30,
        1.5, 1.5, -30,
        3,   4,  45,
        4,   3, -45</pre>
</td>
</tr>
</tbody>
</table>

<a id="idm7977772336"></a>

<a id="idm7977772336"></a><a id="idm7977767696"></a>

**Example 2:**

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_spline2_ex2.png](../../assets/img/ac19-gdl/2Dshapes_spline2_ex2.png)

<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>
<pre data-enlighter-language="generic">n = 5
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
</td>
</tr>
</tbody>
</table>

<a id="idm7977767696"></a>

### SPLINE2A

```
SPLINE2A n, status, x1, y1, angle1, length_previous1, length_next1,
        ...
        xn, yn, anglen, length_previousn,
        length_nextn
```

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_spline2A.png](../../assets/img/ac19-gdl/2Dshapes_spline2A.png)

<a id="idm7977767696"></a>Extension of [the SPLINE2 command](drawing-elements.md#SPLINE2_gdlcommand) (Bézier spline), used mainly in automatic 2D script generation because of its complexity.

For more details, see “Lines / Drawing Splines” in the Documentation chapter of the Help.

`si:`Status values:

`0:`default,

`1:`closed spline; the last and first nodes of the spline will become connected, thus closing the spline,

`2:`automatically smoothed spline; the angle, length_previous<sub>i</sub> and length_next<sub>i</sub> parameter values of the nodes between the first and the last node are not used when generating the spline. An internal autosmoothing algorithm is used.

`xi, yi:`control point coordinates.

`length_previousi, length_nexti:`tangent lengths for the previous and the next control points.

`anglei:`tangent direction angle.

<a id="idm7977749040"></a>

**Example:**

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/2Dshapes_spline2A_ex.png](../../assets/img/ac19-gdl/2Dshapes_spline2A_ex.png)

<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>
<pre data-enlighter-language="generic">SPLINE2A 9, 2,
        0.0, 0.0, 0.0, 0.0, 0.0,
        0.7, 1.5,  15, 0.9, 1.0,
        1.9, 0.8,  72, 0.8, 0.3,
        1.9, 1.8, 100, 0.3, 0.4,
        1.8, 3.1,  85, 0.4, 0.5,
        2.4, 4.1, 352, 0.4, 0.4,
        3.5, 3.3, 338, 0.4, 0.4,
        4.7, 3.7,  36, 0.4, 0.8,
        6.0, 4.6,   0, 0.0, 0.0</pre>
</td>
</tr>
</tbody>
</table>

<a id="idm7977749040"></a>

### PICTURE2

```
PICTURE2 expression, a, b
```

### PICTURE2{2}

```
PICTURE2{2} expression, a, b, mask
```

Can be used in 2D similarly to [the PICTURE command](elements-for-visualization.md#PICTURE_gdlcommand) in 3D.  
The mask values are the following for PICTURE2{2}:

- 0 transparent pixels are displayed as full white
- 1 transparent pixels are displayed as transparent

The `expression` parameter can either mean a file name (string), or an index (integer) of a picture stored in the library part.  
A 0 index is a special value, it refers to the preview picture of the library part.  
Other pictures can only be stored in library parts when saving the project or selected elements containing pictures as GDL objects.
