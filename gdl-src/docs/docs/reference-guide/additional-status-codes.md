---
title: Additional Status Codes
old_url: https://gdl.graphisoft.com/reference-guide/additional-status-codes/
wp_id: 865
---

# Additional Status Codes

The following additional status codes allow you to create segments and arcs in the polyline using special constraints. They refer to the next segment or arc. Original status code(s) are only effective where they are specified (a “+s” is included after the additional code).

### Note

Resolution of arcs is controlled by directives described in [the section called “Directives for 3D and 2D Scripts”](directives.md#Directivesfor3Dand2DScripts_section "Directives for 3D and 2D Scripts"). In case of [the POLY2_ command](drawing-elements.md#POLY2__gdlcommand), if the resolution is greater than 8, it generates real arcs; otherwise all generated arcs will be segmented.

### Previous part of the polyline: current position and tangent is defined

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_prevPart.png](../../assets/img/ac19-gdl/StatCod_prevPart.png)

### Segment by absolute endpoint

x, y, s

where 0 < s < 100

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_absEndpoint.png](../../assets/img/ac19-gdl/StatCod_absEndpoint.png)

### Segment by relative endpoint

dx, dy, 100+s,

where 0 < s < 100

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_relEndpoint.png](../../assets/img/ac19-gdl/StatCod_relEndpoint.png)

### <a id="idm7977546992"></a>Segment by length and direction

```
<a id="idm7977546992"></a>l, a, 200+s,
```

<a id="idm7977546992"></a>where 0 < s < 100

<a id="idm7977546992"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_lengthDirection.png](../../assets/img/ac19-gdl/StatCod_lengthDirection.png)

### <a id="idm7977544912"></a>Tangential segment by length

```
<a id="idm7977544912"></a>l, 0, 300+s,
```

<a id="idm7977544912"></a>where 0 < s < 100

<a id="idm7977544912"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_tangLength.png](../../assets/img/ac19-gdl/StatCod_tangLength.png)

### <a id="idm7977542832"></a>Set start point

```
<a id="idm7977542832"></a>x1, y1, 600,
```

<a id="idm7977542832"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_startPoint.png](../../assets/img/ac19-gdl/StatCod_startPoint.png)

### <a id="idm7977541056"></a>Close polyline

```
<a id="idm7977541056"></a>0, 0, 700,
```

<a id="idm7977541056"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_close.png](../../assets/img/ac19-gdl/StatCod_close.png)

### <a id="idm7977539280"></a>Set tangent

```
<a id="idm7977539280"></a>ex, ey, 800,
```

<a id="idm7977539280"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_tangent.png](../../assets/img/ac19-gdl/StatCod_tangent.png)

### <a id="idm7977537504"></a>Set centerpoint

```
<a id="idm7977537504"></a>x0, y0, 900,
```

<a id="idm7977537504"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_centerPoint.png](../../assets/img/ac19-gdl/StatCod_centerPoint.png)

### <a id="idm7977535728"></a>Tangential arc to endpoint

```
<a id="idm7977535728"></a>x, y, 1000+s,
```

<a id="idm7977535728"></a>where 0 < s < 100

<a id="idm7977535728"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_tangArcEnd.png](../../assets/img/ac19-gdl/StatCod_tangArcEnd.png)

### <a id="idm7977533648"></a>Tangential arc by radius and angle

```
<a id="idm7977533648"></a>r, a, 2000+s,
```

<a id="idm7977533648"></a>where 0 < s < 100

<a id="idm7977533648"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_tangArcRadAng.png](../../assets/img/ac19-gdl/StatCod_tangArcRadAng.png)

### <a id="idm7977531552"></a>Arc using centerpoint and point on the final radius

```
<a id="idm7977531552"></a>x, y, 3000+s,
```

<a id="idm7977531552"></a>where 0 < s < 100

<a id="idm7977531552"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_arcCentRad.png](../../assets/img/ac19-gdl/StatCod_arcCentRad.png)

### <a id="idm7977529440"></a>Arc using centerpoint and angle

```
<a id="idm7977529440"></a>0, a, 4000+s,
```

<a id="idm7977529440"></a>where 0 < s < 100

<a id="idm7977529440"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_arcCentAng.png](../../assets/img/ac19-gdl/StatCod_arcCentAng.png)

### <a id="idm7977527360"></a>Full circle using centerpoint and radius

```
<a id="idm7977527360"></a>r, 360, 4000+s,
```

<a id="idm7977527360"></a>where 0 < s < 100

<a id="idm7977527360"></a>![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_circleCentRad.png](../../assets/img/ac19-gdl/StatCod_circleCentRad.png)

<a id="idm7977527360"></a>In this case the s status refers to the whole circle.

<a id="idm7977527360"></a>  
All angle values are in degrees. Omitted coordinates marked by 0  
(for codes 300, 700, 4000) can have any value.

<a id="idm7977524560"></a>

**Example 1:**

<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>
<div><img alt="https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_addStatCod_ex1_1.png" src="../../assets/img/ac19-gdl/StatCod_addStatCod_ex1_1.png"/></div>
</td>
<td>
<div><img alt="https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_addStatCod_ex1_2.png" src="../../assets/img/ac19-gdl/StatCod_addStatCod_ex1_2.png"/></div>
</td>
</tr>
</tbody>
</table>

```
EXTRUDE 21, 0, 0, 3, 1+2+4+16+32,
        0, 0, 0,
        7,   0,    0,
        7,   3,    1,
        6,   3,    1000, ! tangential arc to endpoint
        5,   3,    1001, ! tangential arc to endpoint
        1,   90,   2000, ! tangential arc by radius and angle
        2,   3,    1001, ! tangential arc to endpoint
        1,   3,    900,  ! set centerpoint
        1,   2,    3000, ! arc using startpoint, centerpoint and point on final radius
        1,   2.5,  900,  ! set centerpoint
        0, -180, 4001,   ! arc using start point, centerpoint and angle
        1,   5,    1000, !tangential arc to endpoint
        -1,  0,    100,  ! segment by (dx, dy)
        2,   225,  200,  ! segment by (len, angle)
        -1,  0,    800,  ! set tangent
        -1,  0,    1000, ! tangential arc to endpoint
        0,   0,    -1,   ! end of contour
        1,   1,    900,  ! set centerpoint
        0.5, 360,  4000, ! full circle by centerpoint and radius
        3.5, 1.5,  900,  ! set centerpoint
        1, 360, 4001     ! full circle by centerpoint and radius
```

<a id="idm7977519312"></a>

**Example 2:**

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_addStatCod_ex2.png](../../assets/img/ac19-gdl/StatCod_addStatCod_ex2.png)

<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>
<pre data-enlighter-language="generic">EXTRUDE 2+5+10+10+2, 0, 0, 3, 1+2+4+16+32,
        0,    0,   900,
        3, 360, 4001,
        2.5,  -1,  0,
        2.5,  1,   0,
        1.5,  1,   1,
        1.5,  -1,  1001,
        2.5,  -1,  -1,
        0,    2.5, 600,
        0,    -1,  800,
        1,    1.5, 1001,
        -1,   0,   800,
        0,    0.5, 1001,
        0,    1,   800,
        -1,   1.5, 1001,
        1,    0,   800,
        0,    2.5, 1001,
        0,    2.5, 700,
        -1.5, 0,   900,
        -2.5, 0,   600,
        -2.5, 1,   3000,
        -2.5, 1,   0,
        -1.5, 1,   0,
        -1.5, -1,  1001,
        -2.5, -1,  0,
        SQR(2)-1, 45, 200,
        -2.5, 0,   3000,
        -2.5, 0,   700,
        0,    -1.5, 900,
        1, 360, 4000</pre>
</td>
</tr>
</tbody>
</table>

<a id="idm7977514192"></a>

**Example 3:**

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_addStatCod_ex3.png](../../assets/img/ac19-gdl/StatCod_addStatCod_ex3.png)

```
EXTRUDE 3, 1, 1, 3, 1+2+4+16+32,
        0, 0, 900,
        3, 360, 4001,
        2, 360, 4000
```

**Example 4:**

![https://gdl.graphisoft.com/wp-content/uploads/ac19-gdl/StatCod_addStatCod_ex4.png](../../assets/img/ac19-gdl/StatCod_addStatCod_ex4.png)

```

ROTY-90
REVOLVE 9, 180, 16+32,
        7, 1, 0,
        6, 1, 0,
        5.5, 2, 0,
        5, 1, 0,
        4, 1, 0,
        3, 1, 900, ! set centerpoint
        0, 180, 4001, ! arc using startpoint, centerpoint and angle
        2, 1, 0,
        1, 1, 0
```
