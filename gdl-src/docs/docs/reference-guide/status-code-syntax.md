---
title: "Status Code Syntax"
docbook_id: StatusCodeSyntax_section
---

# Status Code Syntax

<code><b>si: </b></code>The si number is a binary integer (between 0 and 127) or -1.

<code>si = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 64&#42;j<sub>7</sub>[+ a&#95;code]</code>, where each j can be 0 or 1.

The j1, j2, j3, j4 numbers represent whether the vertices and the sides are present (1) or omitted (0):

<code>j<sub>1</sub>: </code>lower horizontal edge,

<code>j<sub>2</sub>: </code>vertical edge,

<code>j<sub>3</sub>: </code>upper horizontal edge,

<code>j<sub>4</sub>: </code>side face,

<code>j<sub>7</sub>: </code>special additional status value effective only when j2=1 and
controls the viewpoint dependent visibility of the current vertical edge,

`a_code:`additional status code (optional), which allows you to create segments and arcs in the polyline,

`j2=0`: the vertical edge is always invisible

`j2=1 and j7=1`: the vertical edge is only visible when it is a
contour observed from the current direction of view

`j2=1 and j7=0`: the vertical edge is always visible

Possible status values (the heavy lines denote visible edges):

![](../../assets/gdl-img/StatCod_VisibleInvisible.svg)

`si=-1` is used to define holes directly into the prism.
It marks the end of the contour and the beginning of a hole inside of the contour.
It is also used to indicate the end of one hole’s contour and the beginning of another.
Coordinates before that value must be identical to the coordinates of the first point of the contour/hole.
If you have used the -1 mask value, the last mask value in the parameter list must be -1, marking the end of the last hole.

The holes must be disjoint and internal intersections are forbidden in the polygon for a correct shading/rendering result.
