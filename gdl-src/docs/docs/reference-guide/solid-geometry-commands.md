---
title: "Solid Geometry Commands"
docbook_id: SolidGeometryCommand_section
---

# Solid Geometry Commands

GDL is capable of performing specialized 3D operations between
solids represented by groups. These operations can be one of the
following:

<table><colgroup><col/><col/><col/></colgroup><tbody><tr><td>
<code>ADDGROUP</code>
</td><td>
                                forming the Boolean union of two solids
                            </td><td>
<div><img alt="" src="../../../assets/gdl-img/3Dshapes_addgroup.svg"/></div>
</td></tr><tr><td>
<code>SUBGROUP</code>
</td><td>
                                forming the Boolean difference of two solids
                            </td><td>
<div><img alt="" src="../../../assets/gdl-img/3Dshapes_subgroup.svg"/></div>
</td></tr><tr><td>
<code>ISECTGROUP</code>
</td><td>
                                forming the Boolean intersection of two solids
                            </td><td>
<div><img alt="" src="../../../assets/gdl-img/3Dshapes_isectgroup.svg"/></div>
</td></tr><tr><td>
<code>ISECTLINES</code>
</td><td>
                                calculating the intersection lines of two solids
                            </td><td>
<div><img alt="" src="../../../assets/gdl-img/3Dshapes_isectlines.svg"/></div>
</td></tr><tr><td>
<code>SWEEPGROUP</code>
</td><td>
                                sweeping a solid along a vector
                            </td><td>
<div><img alt="" src="../../../assets/gdl-img/3Dshapes_sweepgroup.svg"/></div>
</td></tr></tbody></table>

A GDL solid is composed of one or more lumps that appear as separated bodies in the model.
A lump has exactly one outer shell and may contain voids. (Voids can be described as "negative" inner shells inside a lump.)
The solid in the drawing below is composed of two lumps in such a way that one of them contains a void.

![](../../assets/gdl-img/3Dshapes_GDL_solid.svg)

GDL bodies such as BLOCK, SPHERE, etc., appear as outer shells in groups.
By means of the following construction the user is capable of putting more than one shell in a solid (note the BODY -1 statement):

```
GROUP "myGroup"
    BLOCK 1,1,1
    BODY -1
    ADDX 1
    BLOCK 1,1,1
ENDGROUP
```

The above solid contains two lumps; each of them is composed of one shell.
Voids can be defined by means of primitives, or can occur as a result of a Boolean difference
(e.g. subtracting a small cube from the middle of a big one).

See also [the section called “Primitive Elements”](primitive-elements.md).

Although group operations are intended to work with solid objects, they can be applied to surfaces, wireframes or hybrid models, too.
(Hybrid models are basically surfaces that may contain edges without neighboring faces.)
The result of the operations on such models are summarized in the following tables:

**Table 4.1. Union (base » tool)**

<table><colgroup><col/><col/><col/><col/><col/></colgroup><tbody><tr><td> </td><td>solid base</td><td>surface base</td><td>wireframe base</td><td>hybrid base</td></tr><tr><td>solid tool</td><td>solid result</td><td>surface result (merging)</td><td>wireframe result (merging)</td><td>hybrid result (merging)</td></tr><tr><td>surface tool</td><td>surface result (merging)</td><td>surface result (merging)</td><td>hybrid result (merging)</td><td>hybrid result (merging)</td></tr><tr><td>wireframe tool</td><td>wireframe result (merging)</td><td>hybrid result (merging)</td><td>wireframe result (merging)</td><td>hybrid result (merging)</td></tr><tr><td>hybrid tool</td><td>hybrid result (merging)</td><td>hybrid result (merging)</td><td>hybrid result (merging)</td><td>hybrid result (merging)</td></tr></tbody></table>

**Table 4.2. Difference (base\tool)**

<table><colgroup><col/><col/><col/><col/><col/></colgroup><tbody><tr><td> </td><td>solid base</td><td>surface base</td><td>wireframe base</td><td>hybrid base</td></tr><tr><td>solid tool</td><td>solid result</td><td>surface result</td><td>wireframe result</td><td>hybrid result</td></tr><tr><td>surface tool</td><td>surface base (no effect)</td><td>surface base (no effect)</td><td>hybrid base (no effect)</td><td>hybrid base (no effect)</td></tr><tr><td>wireframe tool</td><td>wireframe base (no effect)</td><td>hybrid base (no effect)</td><td>wireframe base (no effect)</td><td>hybrid base (no effect)</td></tr><tr><td>hybrid tool</td><td>hybrid base (no effect)</td><td>hybrid base (no effect)</td><td>hybrid base (no effect)</td><td>hybrid base (no effect)</td></tr></tbody></table>

**Table 4.3. Intersection (base « tool)**

<table><colgroup><col/><col/><col/><col/><col/></colgroup><tbody><tr><td> </td><td>solid base</td><td>surface base</td><td>wireframe base</td><td>hybrid base</td></tr><tr><td>solid tool</td><td>solid result</td><td>surface result</td><td>wireframe result</td><td>hybrid result</td></tr><tr><td>surface tool</td><td>surface result</td><td>empty result</td><td>empty result</td><td>empty result</td></tr><tr><td>wireframe tool</td><td>wireframe result</td><td>empty result</td><td>empty result</td><td>empty result</td></tr><tr><td>hybrid tool</td><td>hybrid result</td><td>empty result</td><td>empty result</td><td>empty result</td></tr></tbody></table>

**Table 4.4. Intersection lines (base « tool)**

<table><colgroup><col/><col/><col/><col/><col/></colgroup><tbody><tr><td> </td><td>solid base</td><td>surface base</td><td>wireframe base</td><td>hybrid base</td></tr><tr><td>solid tool</td><td>wireframe result</td><td>wireframe result</td><td>empty result</td><td>wireframe result</td></tr><tr><td>surface tool</td><td>wireframe result</td><td>empty result</td><td>empty result</td><td>empty result</td></tr><tr><td>wireframe tool</td><td>empty result</td><td>empty result</td><td>empty result</td><td>empty result</td></tr><tr><td>hybrid tool</td><td>wireframe result</td><td>empty result</td><td>empty result</td><td>empty result</td></tr></tbody></table>

**Table 4.5. Sweeping**

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td>solid</td><td>surface</td><td>wireframe</td><td>hybrid</td></tr><tr><td>valid result</td><td>surface base (no effect)</td><td>wireframe base (no effect)</td><td>hybrid base (no effect)</td></tr></tbody></table>

Surfaces can be explicitly generated by using the MODEL SURFACE command,
or implicitly by leaving out non-neighboring face polygons from the model.
Wireframes are produced either by using the MODEL WIRE statement or by defining objects without face polygons.
Hybrid models can only be generated indirectly by leaving out neighboring face polygons from the model.

In the majority of the cases the required model is solid.
GDL bodies appear as shells in group definitions, so in order to achieve fast and reliable operation,
the geometric correctness of the generated shells is a critical issue.
Handling degenerated objects loads the GDL engine and causes the desired operation to take more time to complete.
The main rule to be considered regarding the efficient use of GDL group operations can be summarized as follows:
model by conforming to existing physical presence of spatial objects. In practice this can be expressed by the following guidelines:

- Avoid self-intersecting objects.
- Avoid self-touching objects (apply small gaps).
- Avoid zero-sized portions of objects (apply small
  thickness).

According to the above, these rules are to be followed for shells (defined by bodies), not for solids (defined by groups).
(The solid produced by the script in the Group construction above is modeled properly,
since the constituent shells touch each other but the shells, themselves, are geometrically correct.)

<a id="GROUP-ENDGROUP_gdlcommand"></a>

## GROUP - ENDGROUP

```
GROUP "name"
    [statement1 ... statementn]
ENDGROUP
```

Group definition. All bodies between the corresponding GROUP - ENDGROUP statements will be part of the "name" group.
Groups are not actually generated (placed), they can be used in group operations or placed explicitly using [the PLACEGROUP command](#PLACEGROUP_gdlcommand).
Group definitions cannot be nested, but macro calls containing group definitions and PLACEGROUP commands using other groups can be included.

Group names must be unique inside the current script.
Transformations, cutplanes outside the group definition have no effect on the group parts;
transformations, cutplanes used inside have no effect on the bodies outside the definition.
Group definitions are transparent to attribute DEFINEs and SETs (pens, materials, fills);
attributes defined/set before the definition and those defined/set inside the definition are all effective.

<a id="ADDGROUP_gdlcommand"></a>

## ADDGROUP

```
ADDGROUP (g_expr1, g_expr2)
```

```
ADDGROUP{2} (g_expr1, g_expr2, edgeColor, materialId, materialColor [, operationStatus])
```

```
ADDGROUP{3} (g_expr1, g_expr2, edgeColor, materialId, materialColor [, operationStatus])
```

<a id="SUBGROUP_gdlcommand"></a>

## SUBGROUP

```
SUBGROUP (g_expr1, g_expr2)
```

```
SUBGROUP{2} (g_expr1, g_expr2, edgeColor, materialId, materialColor [, operationStatus])
```

```
SUBGROUP{3} (g_expr1, g_expr2, edgeColor, materialId, materialColor [, operationStatus])
```

<a id="ISECTGROUP_gdlcommand"></a>

## ISECTGROUP

```
ISECTGROUP (g_expr1, g_expr2)
```

```
ISECTGROUP{2} (g_expr1, g_expr2, edgeColor, materialId, materialColor [, operationStatus])
```

```
ISECTGROUP{3} (g_expr1, g_expr2, edgeColor, materialId, materialColor [, operationStatus])
```

<code><b>g&#95;expr1: </b></code>identifier of the base group.

<code><b>g&#95;expr2: </b></code>identifier of the tool group.

<code><b>edgeColor: </b></code>the color of the new edge when it differs from 0.

<code><b>materialId: </b></code>the material of the new face when it differs from 0.

<code><b>materialColor: </b></code>the color of the new face when the materialId is 0 and it differs from 0.

<code><b>operationStatus: </b></code>status control of the operation.

<code>operationStatus = j<sub>1</sub> + 2&#42;j<sub>2</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>generated new edges will be invisible.

<code>j<sub>2</sub>: </code>cut polygons of the result inherit material and texture projection from the corresponding polygons of the tool group.

<a id="ISECTLINES_gdlcommand"></a>

## ISECTLINES

```
ISECTLINES (g_expr1, g_expr2)
```

Group operations: addition, subtraction, intersection, intersection lines.
The return value is a new group, which can be placed using [the PLACEGROUP command](#PLACEGROUP_gdlcommand),
stored in a variable or used as a parameter in another group operation.
Group operations can be performed between previously defined groups or groups result from any other group operation.
g_expr1, g_expr2 are group type expressions.
Group type expressions are either group names (string expressions)
or group type variables or any combination of these in operations which result in groups.
Note that the operations ADDGROUP, ISECTGROUP and ISECTLINES are symmetric in their parameterization while the order of parameter matters for SUBGROUP.

<a id="PLACEGROUP_gdlcommand"></a>

## PLACEGROUP

```
PLACEGROUP g_expr
```

Placing a group is the operation in which bodies are actually generated.
Cutplanes and transformations are effective, the group expression is evaluated and the resulting bodies are stored in the 3D data structure.

<a id="KILLGROUP_gdlcommand"></a>

## KILLGROUP

```
KILLGROUP g_expr
```

Clears the bodies of the specified group from the memory.
After a KILLGROUP operation the group becomes empty. The names of killed groups cannot be reused in the same script.
Clearing is executed automatically at the end of the interpretation or when returning from macro calls.
For performance reasons this command should be used when a group is no longer needed.

**Example:**

<table><colgroup><col/><col/></colgroup><tbody><tr><td>
<pre>GROUP "box"
    BRICK 1, 1, 1
ENDGROUP
GROUP "sphere"
    ADDZ 1
    SPHERE 0.45
    DEL 1
ENDGROUP
GROUP "semisphere"
    ELLIPS 0.45, 0.45
ENDGROUP
GROUP "brick"
    ADD -0.35, -0.35, 0
    BRICK 0.70, 0.70, 0.35
    DEL 1
ENDGROUP
! Subtracting the "sphere" from the "box"
result_1=SUBGROUP("box", "sphere")
! Intersecting the "semisphere" and the "brick"
result_2=ISECTGROUP("semisphere", "brick")
! Adding the generated bodies
result_3=ADDGROUP(result_1, result_2)
PLACEGROUP result_3
KILLGROUP "box"
KILLGROUP "sphere"
KILLGROUP "semisphere"
KILLGROUP "brick"</pre>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/3Dshapes_group_ex.svg"/></div>
</td></tr></tbody></table>

<a id="SWEEPGROUP_gdlcommand"></a>

## SWEEPGROUP

```
SWEEPGROUP (g_expr, x, y, z)
```

Returns a group that is created by sweeping the group parameter along the given direction.
The command works for solid models only.

```
SWEEPGROUP{2} (g_expr, x, y, z)
```

The difference between SWEEPGROUP and SWEEPGROUP{2} is that in the former case the actual transformation matrix is applied again
to the direction vector of the sweeping operation with respect to the current coordinate system.
(In the case of SWEEPGROUP, the current transformation is applied to the direction vector twice with respect to the global coordinate system.)

```
SWEEPGROUP{3} (g_expr, x, y, z, edgeColor, materialId, materialColor, method)
```

This version adds a new method selection to SWEEPGROUP{2} and works for surface models also.

<code><b>edgeColor: </b></code>the color of the new edge when it differs from 0.

<code><b>materialId: </b></code>the material of the new face when it differs from 0.

<code><b>materialColor: </b></code>the color of the new face when the materialId is 0 and it differs from 0.

<code><b>method: </b></code>controls the ending shape of the resulting body.

`0:`same as SWEEPGROUP{2}, both ends come from the originating body,

`1:`the start comes from the originating body, the sweep end is flat

```
SWEEPGROUP{4} (g_expr, x, y, z, edgeColor, materialId, materialColor, method, status)
```

This version adds a new status parameter to SWEEPGROUP{3}.

<code><b>status: </b></code>Controls attributes of the result.

<code>status = 2&#42;j<sub>2</sub></code>, where each j can be 0 or 1.

<code>j<sub>2</sub>: </code>Keep per-polygon texture mapping parameters on the sweeped result (see [the PGON command](primitive-elements.md#PGON_gdlcommand) for details).

```
SWEEPGROUP{5} (g_expr, x, y, z, edgeColor, materialId, materialColor, method, status)
```

SWEEPGROUP{5} is an extension of the SWEEPGROUP{4} command with the possibility of using inline material definition, that means materials defined
in GDL script locally also can be used next to materials defined in global material definitions.

Compatibility: introduced in Archicad 22.

**Example:**

![](../../assets/gdl-img/3Dshapes_sweepgroup_ex.svg)

```
GROUP "the_sphere"
    SPHERE 1
ENDGROUP
PLACEGROUP SWEEPGROUP{2} ("the_sphere", 2, 0, 0)
ADDX 5
PLACEGROUP SWEEPGROUP{3} ("the_sphere", 2, 0, 0, 4, 0, 4, 1)
del 1
```

<a id="CREATEGROUPWITHMATERIAL_gdlcommand"></a>

## CREATEGROUPWITHMATERIAL

```
CREATEGROUPWITHMATERIAL (g_expr, repl_directive, pen, material)
```

Returns a group that is created by replacing all pens and/or materials in group g_expr.

<code><b>g&#95;expr: </b></code>group expression identifying the base group.

<code><b>repl&#95;directive: </b></code>

<code>repl&#95;directive = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>replace pen,

<code>j<sub>2</sub>: </code>replace material,

<code>j<sub>4</sub>: </code>make edges invisible.

<code><b>pen: </b></code> replacement pen index.

<code><b>material: </b></code>replacement material index.
