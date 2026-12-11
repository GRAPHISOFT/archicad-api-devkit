---
title: "3D Projections in 2D"
docbook_id: id4374
---

# 3D Projections in 2D

<a id="PROJECT2_gdlcommand"></a>

## PROJECT2

```
PROJECT2 projection_code, angle, method
```

<a id="PROJECT22_gdlcommand"></a>

## PROJECT2{2}

```
PROJECT2{2} projection_code, angle, method [, backgroundColor,
        fillOrigoX, fillOrigoY, filldirection]
```

Creates a projection of the 3D script in the same library part and adds the generated lines to the 2D parametric symbol.
The 2nd version PROJECT2{2}, together with a previous [`[SET] FILL`](directives.md#SETFILL_gdlcommand) command,
allows the user to control the fill background, origin and direction of the resulting drawing from the 2D script.
The `SET FILL 0` shortcut to get an empty fill does not work in this case,
you need to reference an actual empty fill.

<code><b>projection&#95;code: </b></code>the type of projection.

`3:`Top view,

`4:`Side view,

`5:`Side view 2,

`6:`Frontal axonometry,

`7:`Isometric axonometry,

`8:`Monometric axonometry,

`9:`Dimetric axonometry,

`-3:`Bottom view,

`-6:`Frontal bottom view,

`-7:`Isometric bottom view,

`-8:`Monometric bottom view,

`-9:` Dimetric bottom view.

<code><b>angle: </b></code>the azimuth angle set in the 3D Projection Settings dialog box.

<code><b>method: </b></code>the chosen imaging method. If invalid or none is set, the default is hidden lines (2).

`1:`wireframe,

`2:`hidden lines (analytic),

`3:`shading,

`16:`addition modifier: draws vectorial hatches (effective only in hidden line and shaded mode),

`32:`addition modifier: use current attributes instead of attributes from 3D (effective only in shading mode),

`64:`addition modifier: local fill orientation (effective only in shading mode),

`128:`addition modifier: lines are all inner lines (effective only together with 32). Default is generic,

`256:`addition modifier: lines are all contour lines (effective only together with 32, if 128 is not set). Default is generic,

`512:`addition modifier: fills are all cut (effective only together with 32). Default is drafting fills,

`1024:`addition modifier: fills are all cover (effective only together with 32, if 512 is not set). Default is drafting fills.

<code><b>BackgroundColor: </b></code>background color of the fill.

<code><b>fillOrigoX: </b></code>X coordinate of the fill origin.

<code><b>fillOrigoY: </b></code>Y coordinate of the fill origin.

<code><b>filldirection: </b></code>direction angle of fill.

> **Note**
>
> [the [SET] FILL command](directives.md#SETFILL_gdlcommand) is effective for PROJECT2{2}

**Example:**

<table><colgroup><col/><col/></colgroup><tbody><tr><td colspan="2">
<span>2D</span>
</td></tr><tr><td>
<pre>PROJECT2 3, 270, 2

LINE_TYPE "DASHED"
ARC2 0, 0, A-B/3, 0, E

E = 270
A = 1
B = 0.2

ROT2 E
ADD2 A-B/3, 0
LINE2 0, 0, -0.05, -0.1
LINE2 0, 0,  0.05, -0.1

DEL 2</pre>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/2Dshapes_project2_2_1.svg"/></div>
</td></tr><tr><td colspan="2">
<span>3D</span>
</td></tr><tr><td>
<pre>n = 12
E = 270
D = 0.2
A = 1
B = 0.2

FOR i=1 TO n
    prism  4, D,
         -B/3, -B/2,
         -B/3,  B/2,
        A-B/3,  B/8,
        A-B/3, -B/8
    ADDZ D
    ROTz E/(n-1)
NEXT i

DEL n*2</pre>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/2Dshapes_project2_2_2.svg"/></div>
</td></tr></tbody></table>

<a id="PROJECT23_gdlcommand"></a>

## PROJECT2{3}

```
PROJECT2{3} projection_code, angle, method, parts [, backgroundColor,
        fillOrigoX, fillOrigoY, filldirection][[,]
        PARAMETERS name1=value1, ..., namen=valuen]
```

Creates a projection of the 3D script in the same library part and adds the generated lines to the 2D parametric symbol.
The third version, PROJECT2{3}, adds the possibility to define which parts of the projected model are required
and to control separately the attributes of the cut and view part, including the line type.
You can also generate the projection with actual parameters set in the command.

<code><b>method: </b></code>the chosen imaging method. If invalid or none is set, the default is hidden lines (2).

`1:`wireframe,

`2:`hidden lines (analytic),

`3:`shading,

`16:`addition modifier: draws vectorial hatches (effective only in hidden line and shaded mode),

`32:`addition modifier: use current attributes instead of attributes from 3D (effective only in shading mode),

`64:`addition modifier: local fill orientation (effective only in shading mode),

`128:`addition modifier: lines are all inner lines (effective only together with 32). Default is generic.

`256:`addition modifier: lines are all contour lines (effective only together with 32, if 128 is not set). Default is generic.

`512:`addition modifier: fills are all cut (effective only together with 32). Default is drafting fills.

`1024:`addition modifier: fills are all cover (effective only together with 32, if 512 is not set). Default is drafting fills.

`2048:`addition modifier: modifiers 16, 32, 64, 128, 256, 512, 1024 and fill attribute parameters are effective only for the view part of the projection. By default they are effective for all parts.

`4096:`addition modifier: modifiers 16, 32, 64, 128, 256, 512, 1024 and fill attribute parameters are effective only for the cut part of the projection. By default they are effective for all parts.

`8192:`addition modifier: cut fills are slanted.

`16384:`addition modifier: enables transparency for transparent surfaces. Note that transparency in this case means full transparency for surfaces with transmittance greater than 50, everything else is non-transparent.

Known limitation: lines of the cut part cannot be treated separately, only all lines together can be set to be inner or contour.

Compatibility note: up to Archicad 19, cut polygons were generated with attributes defined by [the SECT_FILL command](directives.md#SECT_FILL_gdlcommand) or [the SECT_ATTRS command](directives.md#SECT_ATTRS_gdlcommand) in the 3D script. From Archicad 20 the attributes of the cut polygons are defined by the cover fill of the outer surfaces (in case the addition modifier 32 is not set).

<code><b>parts: </b></code>defines the parts to generate. The 1+2+4+8+16+32 value means all parts.

<code>parts = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub></code>, where each j can be 0 or 1.

The j1, j2, j3, j4, j5, j6 numbers represent whether the corresponding parts of the projected model are present (1) or omitted (0):

<code>j<sub>1</sub>: </code>cut polygons (effective only in shading mode),

<code>j<sub>2</sub>: </code>cut polygon edges,

<code>j<sub>3</sub>: </code>view polygons,

<code>j<sub>4</sub>: </code>view polygon edges,

<code>j<sub>5</sub>: </code>project 3D hotspots as static 2D hotspots,

<code>j<sub>6</sub>: </code>project 3D hotlines and hotarcs (including related 3D hotspots converted to static 2D hotspots).

<a id="PROJECT24_gdlcommand"></a>

## PROJECT2{4}

```
PROJECT2{4} projection_code, angle,
            useTransparency, statusParts,
            numCutplanes,
            cutplaneHeight1, ..., cutplaneHeightn,

            method1, parts1,
            cutFillIndex1,
            cutFillFgPen1, cutFillBgPen1,
            cutFillOrigoX1, cutFillOrigoY1, cutFillDirection1,
            cutLinePen1, cutLineType1,
            projectedFillIndex1,
            projectedFillFgPen1, projectedFillBgPen1,
            projectedFillOrigoX1, projectedFillOrigoY1,
            projectedFillDirection1,
            projectedLinePen1, projectedLineType1,
            ...
            method(numCutplanes+1)), parts(numCutplanes+1),
            cutFillIndex(numCutplanes+1),
            cutFillFgPen(numCutplanes+1), cutFillBgPen(numCutplanes+1),
            cutFillOrigoX(numCutplanes+1), cutFillOrigoY(numCutplanes+1),
            cutFillDirection(numCutplanes+1),
            cutLinePen(numCutplanes+1), cutLineType(numCutplanes+1),
            projectedFillIndex(numCutplanes+1),
            projectedFillFgPen(numCutplanes+1), projectedFillBgPen(numCutplanes+1),
            projectedFillOrigoX(numCutplanes+1), projectedFillOrigoY(numCutplanes+1),
            projectedFillDirection(numCutplanes+1),
            projectedLinePen(numCutplanes+1), projectedLineType(numCutplanes+1)
```

Compatibility: introduced in Archicad 20.

Creates a projection of the 3D script in the same library part and adds the generated lines to the 2D parametric symbol.
The fourth version, PROJECT2{4}, adds the possibility to define multiple cutting planes parallel to the X-Y plane,
and to control the attributes of the cut and projected parts of the slices, including the line type, pens and fills.
The number of cutplanes can be zero, creating exactly one uncut slice (numCutplanes+1).

<code><b>useTransparency: </b></code>can be 0 (no transparency) or positive integer (1: transparency enabled).

<code><b>statusParts: </b></code>defines the status parts to generate (hotlines, hotspots, hotarcs). The 1+2 value means all parts. Setting is applied for all slices.

<code>statusParts = j<sub>1</sub> + 2&#42;j<sub>2</sub></code>, where each j can be 0 or 1.

The j1, j2 numbers represent whether the corresponding status parts of the projected model are present (1) or omitted (0):

<code>j<sub>1</sub>: </code>project 3D hotspots as static 2D hotspots,

<code>j<sub>2</sub>: </code>project 3D hotlines and hotarcs (including related 3D hotspots converted to static 2D hotspots).

<code><b>numCutplanes: </b></code>the number of defined cutplanes. Can be zero, but preferably more.

<code><b>cutplaneHeighti: </b></code>the position of each individually defined cutplane. Measured as length perpendicularly from the X-Y plane of the object.

<code><b>method: </b></code>the chosen imaging method. If invalid or none is set, the default is hidden lines (2).

`0:`the current slice is not part of the projection,

`1:`wireframe,

`2:`hidden lines (analytic),

`3:`shading,

`4:`hidden lines with polygon: the polygon does not eliminate any polygon or line belonging to parts created with shading method, but will cover/eliminate polygons and lines belonging to other wireframe/hidden line parts. Set it to Air Space for best result. Such exploded polygons will behave in 2D according to slice order (will cover, but not eliminate shaded parts).

`16:`addition modifier: draws vectorial hatches (effective only in hidden line modes and shaded mode),

`32:`addition modifier: use current attributes instead of attributes from 3D (effective only in shading mode and hidden line with polygon mode),

`64:`addition modifier: local fill orientation (effective only in shading mode and hidden line with polygon mode),

`128:`addition modifier: lines are all inner lines (effective only together with 32). Default is generic.

`256:`addition modifier: lines are all contour lines (effective only together with 32, if 128 is not set). Default is generic.

`512:`addition modifier: fills are all cut (effective only together with 32). Default is drafting fills.

`1024:`addition modifier: fills are all cover (effective only together with 32, if 512 is not set). Default is drafting fills.

`2048:`addition modifier: modifiers 16, 32, 64, 128, 256, 512, 1024 and fill attribute parameters are effective only for the view part of the projection. By default they are effective for all parts.

`4096:`addition modifier: modifiers 16, 32, 64, 128, 256, 512, 1024 and fill attribute parameters are effective only for the cut part of the projection. By default they are effective for all parts.

`8192:`addition modifier: cut fills are slanted.

<code><b>partsi: </b></code>defines the parts to generate. The 1+2+4+8+64 value means all parts.

<code>partsi = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 64&#42;j<sub>7</sub></code>, where each j can be 0 or 1.

The j1, j2, j3, j4, j7 numbers represent whether the corresponding parts of the projected model are present (1) or omitted (0):

<code>j<sub>1</sub>: </code>cut polygons (effective only in shading mode),

<code>j<sub>2</sub>: </code>cut polygon edges,

<code>j<sub>3</sub>: </code>view polygons,

<code>j<sub>4</sub>: </code>view polygon edges,

<code>j<sub>7</sub>: </code>project pointclouds.

<code><b>cutFillIndexi: </b></code>fill type index of the cut part of the current slice.

<code><b>cutFillFgPeni: </b></code>fill pen of the cut part of the current slice.

<code><b>cutFillBgPeni: </b></code>fill background pen of the cut part of the current slice.

<code><b>cutFillOrigoXi: </b></code>X coordinate of the cut fill origin of the current slice.

<code><b>cutFillOrigoYi: </b></code>Y coordinate of the cut fill origin of the current slice.

<code><b>cutFillDirectioni: </b></code>direction angle of the cut fill of the current slice.

<code><b>cutLinePeni: </b></code>pen index of cut lines of the current slice.

<code><b>cutLineTypei: </b></code>line type of cut lines of the current slice.

<code><b>projectedFillIndexi: </b></code>fill type index of the projected part of the current slice.

<code><b>projectedFillFgPeni: </b></code>fill pen of the projected part of the current slice.

<code><b>projectedFillBgPeni: </b></code>fill background pen of the projected part of the current slice.

<code><b>projectedFillOrigoXi: </b></code>X coordinate of the projected fill origin of the current slice.

<code><b>projectedFillOrigoYi: </b></code>Y coordinate of the projected fill origin of the current slice.

<code><b>projectedFillDirectioni: </b></code>direction angle of the projected fill of the current slice.

<code><b>projectedLinePeni: </b></code>pen index of projected lines of the current slice.

<code><b>projectedLineTypei: </b></code>line type of projected lines of the current slice.
