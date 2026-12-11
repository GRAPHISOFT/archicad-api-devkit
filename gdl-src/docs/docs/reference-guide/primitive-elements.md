---
title: "Primitive Elements"
docbook_id: PrimitiveElements_section
---

# Primitive Elements

The primitives of the 3D data structure are VERT, VECT, EDGE, PGON and BODY.
The bodies are represented by their surfaces and the connections between them.
The information to execute a 3D cutaway comes from the connection information.

Indexing starts with 1, and a BASE statement or any new body (implicit BASE statement) resets indices to 1.
For each edge, the indices of the adjacent polygons (maximum 2) are stored.
Edges’ orientations are defined by the two vertices determined first and second.

Polygons are lists of edges with an orientation including the indices of the edges. These numbers can have a negative prefix.
This means that the given edge is used in the opposite direction. Polygons can include holes.
In the list of edges, a zero index indicates a new hole. Holes must not include other holes. One edge may belong to 0 to 2 polygons.
In the case of closed bodies, the polygon’s orientation is correct if the edge has different prefixes in the edge list of the two polygons.

The normal vectors of the polygons are stored separately.
In the case of closed bodies, they point from the inside to the outside of the body.
The orientation of the edge list is counterclockwise (mathematical positive), if you are looking at it from the outside.
The orientation of the holes is opposite to that of the parent polygon. Normal vectors of an open body must point to the same side of the body.

To determine the inside and outside of bodies they must be closed. A simple definition for a closed body is the following:
each edge has exactly two adjacent polygons.

The efficiency of the cutting, hidden line removal or rendering algorithms is lower for open bodies.
Each compound three-dimensional element with regular parameters is a closed body in the internal 3D data structure.

Contour line searching is based on the status bits of edges and on their adjacent polygons.
This is automatically set for compound curved elements but it is up to you to specify these bits correctly in the case of primitive elements.

In the case of a simplified definition (vect = 0 or status < 0 in a PGON) the primitives that are referred to by others must precede
their reference. In this case, the recommended order is:

```
VERT (TEVE)
EDGE
(VECT)
PGON (PIPG)
COOR
BODY
```

Searching for adjacent polygons by the edges is done during the execution of [the BODY command](#BODY_gdlcommand).

The numbering of VERTs, EDGEs, VECTs and PGONs is relative to the last (explicit or implicit) BASE statement.

Status values are used to store special information about primitives.
Each single bit usually has an independent meaning in the status, but there are some exceptions.

Given values can be added together. Other bit combinations than the ones given below are strictly reserved for internal use.
The default for each status is zero.

<a id="VERT_gdlcommand"></a>

## VERT

```
VERT x, y, z
```

A node in the x-y-z space, defined by three coordinates.

<a id="VERT2_gdlcommand"></a>

## VERT{2}

```
VERT x, y, z, hard
```

Extension of [the VERT command](#VERT_gdlcommand) including a possibility to declare a node to be hard vertex.
A hard vertex defines a break when rendering smooth surfaces.

<code><b>x, y, z: </b></code>coordinates of the node.

<code><b>hard: </b></code>

`1:`if the vertex should define a break when rendering smooth surfaces

`0:`otherwise

<a id="TEVE_gdlcommand"></a>

## TEVE

```
TEVE x, y, z, u, v
```

Extension of [the VERT command](#VERT_gdlcommand) including a texture coordinate definition.
Can be used instead of [the VERT command](#VERT_gdlcommand) if user-defined texture coordinates are required
instead of the automatic texture wrapping (see [the COOR command](#COOR_gdlcommand)).

<code><b>x, y, z: </b></code>coordinates of a node.

<code><b>u, v: </b></code>
texture coordinates of the node (u, v)
coordinates for each vertex of the current body must be specified and each vertex should have only one texture coordinate.
If VERT and TEVE statements are mixed inside a body definition, (u, v) coordinates are ineffective.

> **Note**
>
> The (u, v) texture coordinates are only effective in photorenderings, and not for vectorial fill mapping.

<a id="VECT_gdlcommand"></a>

## VECT

```
VECT x, y, z
```

Definition of the normal vector of a polygon by three coordinates.
In case of a simplified definition (vect=0 in a PGON), these statements can be omitted.

<a id="EDGE_gdlcommand"></a>

## EDGE

```
EDGE vert1, vert2, pgon1, pgon2, status
```

Definition of an edge.

<code><b>vert1, vert2: </b></code>index of the endpoints. The vert1 and vert2 indices must be different and referenced to previously defined VERTs.

<code><b>pgon1, pgon2: </b></code>indices of the neighboring polygons. Zero and negative values have special meanings:

`0:`terminal or standalone edge,

`< 0:`possible neighbors will be searched for,

<code><b>status: </b></code>Status bits:

<code>status = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub> + 262144&#42;j<sub>19</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>invisible edge,

<code>j<sub>2</sub>: </code>edge of a curved surface.

Reserved status bits for future use:

<code>j<sub>3</sub>: </code>first edge of a curved surface (effective only when j2=1),

<code>j<sub>4</sub>: </code>last edge of a curved surface (effective only when j2=1),

<code>j<sub>5</sub>: </code>the edge is an arc segment,

<code>j<sub>6</sub>: </code>first segment of an arc (effective only when j4=1),

<code>j<sub>7</sub>: </code>last segment of an arc (effective only when j4=1),

<code>j<sub>19</sub>: </code>render sharp edge between 2 curved polygons (effective only when j2=1).

<a id="PGON_gdlcommand"></a>

## PGON

```
PGON n, vect, status, edge1, edge2, ..., edgen
```

Polygon definition.

<code><b>n: </b></code>number of edges in the edge list.

<code><b>vect: </b></code>index of the normal vector. It must refer to a previously defined VECT.

> **Note**
>
> If vect = 0, the program will calculate the normal vector during the analysis.

<code><b>edge1, edge2, ..., edgen: </b></code>
these indices must refer to previously defined EDGEs.
A zero value means the beginning or the end of a hole definition.
A negative index changes the direction of the stored normal vector or edge to the opposite in the polygon.
(The stored vector or edge does not change; other polygons can refer to it using the original orientation with a positive index.)

<code><b>status: </b></code>Status bits:

<code>status = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub> + 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>invisible polygon,

<code>j<sub>2</sub>: </code>polygon of a curved surface,

<code>j<sub>5</sub>: </code>concave polygon,

<code>j<sub>6</sub>: </code>polygon with hole(s),

<code>j<sub>7</sub>: </code>hole(s) are convex (effective only when j6=1),

Reserved status bits for future use:

<code>j<sub>3</sub>: </code>first polygon of a curved surface (effective only when j2=1),

<code>j<sub>4</sub>: </code>last polygon of a curved surface (effective only when j2=1).

If the status value is negative, the engine will calculate the status of the polygon (like concave polygon or polygon with hole).

n = 0 is allowed for special purposes.

<a id="PGON2_gdlcommand"></a>

## PGON{2}

```
PGON{2} n, vect, status, wrap, edge_or_wrap1, ..., edge_or_wrapn
```

The first three parameters are similar to the ones at [the PGON command](#PGON_gdlcommand).

<code><b>wrap: </b></code>wrapping mode + projection type.

`0:`the global wrapping mode is applied,

`> 0:`the meaning is the same as it is in [the COOR command](#COOR_gdlcommand).

<code><b>edge&#95;or&#95;wrap1, ..., edge&#95;or&#95;wrapn: </b></code>The number and meaning of these parameters are based on the wrap definition:

`edge1, ..., edgen:`
if wrap is 0; in this case `edgen` means the same as at [the PGON command](#PGON_gdlcommand),
and globally defined texture mapping will be applied;

`x1, y1, z1, x2, y2, z2, x3, y3, z3, x4, y4, z4, edge1, ..., edgen:`
if wrapping mode is not 0 in wrap;
in this case `xi, yi, zi` coordinates defining the coordinate system of the texture mapping for the polygon;

`edge1, u1, v1, ..., edgen, un, vn:`
if wrapping mode is 0 but projection type is not 0 in wrap;
in this case `ui, vi` texture space coordinates are the same as at [the TEVE command](#TEVE_gdlcommand);
the mapping will affect the currently defined polygon only.

<a id="PGON3_gdlcommand"></a>

## PGON{3}

```
PGON{3} n, vect, status, wrap_method, wrap_flags, edge_or_wrap1, ..., edge_or_wrapn
```

The parameters are similar to the [the PGON{2} command](#PGON2_gdlcommand), except `wrap`, which is split into two parameters `wrap_method` and `wrap_flags`. The meaning of these is the same as in [the COOR{2} command](#COOR2_gdlcommand).

<a id="PIPG_gdlcommand"></a>

## PIPG

```
PIPG expression, a, b, mask, n, vect, status,
     edge1, edge2, ..., edgen
```

Picture polygon definition.
The first four parameters are the same as in [the PICTURE command](elements-for-visualization.md#PICTURE_gdlcommand); the remaining ones are the same as in [the PGON command](#PGON_gdlcommand).

<a id="COOR_gdlcommand"></a>

## COOR

```
COOR wrap, vert1, vert2, vert3, vert4
```

Deprecated. See [the COOR{3} command](#COOR3_gdlcommand).

Local coordinate system of a BODY for the fill and texture mapping.

<code><b>wrap: </b></code>wrapping mode + projection type

<code><b>Wrapping modes: </b></code>

`1:`planar box (deprecated),

`2:`box,

`3:`cylindrical,

`4:`spherical,

`5:`same as the cylindrical fill mapping, but in rendering the top and the bottom surface will get a circular mapping,

`6:`planar

<code><b>Projection types: </b></code>

`256:`the fill always starts at the origin of the local coordinate system,

`1024:`quadratic texture projection (recommended),

`2048:`linear texture projection based on the average distance,

`4096:`linear texture projection based on normal triangulation.

> **Note**
>
> The last three values are only effective with custom texture coordinate definitions
> (see [the TEVE command](#TEVE_gdlcommand)).

<code><b>vert1: </b></code>index of a VERT, representing the origin of the local coordinate system.

<code><b>vert2, vert3, vert4: </b></code>indices of VERTs defining the three coordinate axes.

Use a minus sign (-) before VERT indices if they are used only for defining the local coordinate system.

![](../../assets/gdl-img/3Dshapes_coor.svg)

**Example:
For custom texture axes:**

```
CSLAB_ "Brick-White", "Brick-White", "Brick-White",
        4, 0.5,
        0, 0, 0, 15,
        1, 0, 0, 15,
        1, 1, 1, 15,
        0, 1, 1, 15
BASE
VERT 1, 0, 0 !#1
VERT 1, 1, 1 !#2
VERT 0, 0, 0 !#3
VERT 1, 0, 1 !#4
COOR 2, -1, -2, -3, -4
BODY 1
```

![](../../assets/gdl-img/3Dshapes_coor_ex.svg)

<a id="COOR2_gdlcommand"></a>

## COOR{2}

```
COOR{2} wrap_method, wrap_flags, vert1, vert2, vert3, vert4
```

Deprecated. See [the COOR{3} command](#COOR3_gdlcommand).

Similar to [the COOR command](#COOR_gdlcommand), changing `wrap` to two parameters `wrap_method` and `wrap_flags`, and also extending the possibilities of it.

<code><b>wrap&#95;method: </b></code>Wrapping modes are the same as described in the [the COOR command](#COOR_gdlcommand). Projection types do not apply, use `wrap_flags` instead.

<code><b>wrap&#95;flags: </b></code>Wrapping flags

<code>wrap&#95;flags = 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub> + 128&#42;j<sub>8</sub></code>, where each j can be 0 or 1.

<code>j<sub>3</sub>: </code>quadratic texture projection (recommended),

<code>j<sub>4</sub>: </code>linear texture projection based on the average distance,

<code>j<sub>5</sub>: </code>linear texture projection based on normal triangulation,

<code>j<sub>8</sub>: </code>translate the origin of the texture coordinate system closest to the global origin in the direction of the X, Y or Z axis respectively. For example, `j6` makes the origin translating in the direction of the X axis (along `v2 - v1` vector) so that it will be the orthogonal projection of the global origin to the line of the X axis. That is, if all `j6`, `j7` and `j8` are `1`, the origin is translated into the global origin (same as if projection type is `256` in the [the COOR command](#COOR_gdlcommand)).

> **Note**
>
> The `j3`, `j4` and `j5` flags are only effective if `wrap_method` is `0` and only one of them can be `1`. The `j6`, `j7` and `j8` flags are only effective if `wrap_method` is not `0`. These can be `1` at the same time in any combination.

<code><b>vert1, vert2, vert3, vert4: </b></code>like in [the COOR command](#COOR_gdlcommand).

<a id="COOR3_gdlcommand"></a>

## COOR{3}

```
COOR{3} wrapping_method, wrap_flags,
                                origin_X, origin_Y, origin_Z,
                                endOfX_X, endOfX_Y, endOfX_Z,
                                endOfY_X, endOfY_Y, endOfY_Z,
                                endOfZ_X, endOfZ_Y, endOfZ_Z
```

Compatibility: introduced in Archicad 20.

Similar to [the COOR{2} command](#COOR2_gdlcommand). Can be used with array parameter input (see WALL_TEXTURE_WRAP global in [the section called “Wall parameters - available for Doors/Windows, listing and labels”](wall-parameters-available-for-doors-windows-listing-and.md) for more).

The coordinate system of the projection body is included in the COOR{3} command itself, no need to define additional vertexes in the current BODY.
Compatible with NURBS bodies (no non-NURBS primitives are needed to set up the texture coordinate system).

<code><b>wrap&#95;method: </b></code>
Wrapping modes are the same as described in the [the COOR command](#COOR_gdlcommand) supplemented by NURBS based wrapping mode. Projection types do not apply, use `wrap_flags` instead.

`1:`planar box (deprecated),

`2:`box,

`3:`cylindrical,

`4:`spherical,

`5:`same as the cylindrical fill mapping, but in rendering the top and the bottom surface will get a circular mapping,

`6:`planar,

`7:`NURBS based, the vertices' texture coordinates are from their surface parameters, only in case of NURBS bodies.

<code><b>wrap&#95;flags: </b></code>Wrapping flags

<code>wrap&#95;flags = 4&#42;j<sub>3</sub> + 8&#42;j<sub>4</sub> + 16&#42;j<sub>5</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub> + 128&#42;j<sub>8</sub></code>, where each j can be 0 or 1.

<code>j<sub>3</sub>: </code>quadratic texture projection (recommended),

<code>j<sub>4</sub>: </code>linear texture projection based on the average distance,

<code>j<sub>5</sub>: </code>linear texture projection based on normal triangulation,

<code>j<sub>8</sub>: </code>translate the origin of the texture coordinate system closest to the global origin in the direction of the X, Y or Z axis respectively. For example, `j6` makes the origin translating in the direction of the X axis so that it will be the orthogonal projection of the global origin to the line of the X axis. That is, if all `j6`, `j7` and `j8` are `1`, the origin is translated into the global origin (opposite effect of projection type `256` in the [the COOR command](#COOR_gdlcommand)).

> **Note**
>
> The `j3`, `j4` and `j5` flags are only effective if `wrap_method` is `0` and only one of them can be `1`. The `j6`, `j7` and `j8` flags are only effective if `wrap_method` is not `0`. These can be `1` at the same time in any combination.

<code><b>origin&#95;X, origin&#95;Y, origin&#95;Z: </b></code>node in the x-y-z space, defined by three coordinates, texture origin.

<code><b>endOfX&#95;X, endOfX&#95;Y, endOfX&#95;Z: </b></code>node in the x-y-z space, defined by three coordinates, texture mapping X direction.

<code><b>endOfY&#95;X, endOfY&#95;Y, endOfY&#95;Z: </b></code>node in the x-y-z space, defined by three coordinates, texture mapping Y direction.

<code><b>endOfZ&#95;X, endOfZ&#95;Y, endOfZ&#95;Z: </b></code>node in the x-y-z space, defined by three coordinates, texture mapping Z direction.

**Example:
COOR{3} and equivalent COOR{2} parametrisation**

```
COOR{3} wrapping_method, wrap_flags,
        origin_X, origin_Y, origin_Z,
        endOfX_X, endOfX_Y, endOfX_Z,
        endOfY_X, endOfY_Y, endOfY_Z,
        endOfZ_X, endOfZ_Y, endOfZ_Z

! COOR{2} equivalent
BASE
VERT    origin_X, origin_Y, origin_Z,
VERT    endOfX_X, endOfX_Y, endOfX_Z
VERT    endOfY_X, endOfY_Y, endOfY_Z
VERT    endOfZ_X, endOfZ_Y, endOfZ_Z
COOR{2} wrapping_method, wrap_flags, -1, -2, -3, -4
                    
```

<a id="BODY_gdlcommand"></a>

## BODY

```
BODY status
```

Composes a body defined with the above primitives.

<code><b>status: </b></code>Status bits:

<code>status = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>closed body (deprecated),

<code>j<sub>2</sub>: </code>body including curved surface(s) (deprecated),

<code>j<sub>3</sub>: </code>surface model: when the body is cut, no surface originates on the cutting plane,

<code>j<sub>6</sub>: </code>body always casts shadow independently from automatic preselection algorithm,

<code>j<sub>7</sub>: </code>body never casts shadow.

If neither j6 nor j7 are set, the automatic shadow preselection is performed.

See [the SHADOW command](directives.md#SHADOW_gdlcommand).

If the status value is negative, the engine will calculate the status of the body.

**Example:**

![](../../assets/gdl-img/3Dshapes_body_ex.svg)

1: Complete description

```
VERT 0.0, 0.0, 0.0    !#1
VERT 1.0, 0.0, 0.0    !#2
VERT 1.0, 1.0, 0.0    !#3
VERT 0.0, 1.0, 0.0    !#4
VERT 0.0, 0.0, 1.0    !#5
VERT 1.0, 0.0, 1.0    !#6
VERT 1.0, 1.0, 1.0    !#7
VERT 0.0, 1.0, 1.0    !#8
EDGE 1, 2, 1, 3, 0    !#1
EDGE 2, 3, 1, 4, 0    !#2
EDGE 3, 4, 1, 5, 0    !#3
EDGE 4, 1, 1, 6, 0    !#4
EDGE 5, 6, 2, 3, 0    !#5
EDGE 6, 7, 2, 4, 0    !#6
EDGE 7, 8, 2, 5, 0    !#7
EDGE 8, 5, 2, 6, 0    !#8
EDGE 1, 5, 6, 3, 0    !#9
EDGE 2, 6, 3, 4, 0    !#10
EDGE 3, 7, 4, 5, 0    !#11
EDGE 4, 8, 5, 6, 0    !#12
VECT 1.0, 0.0, 0.0    !#1
VECT 0.0, 1.0, 0.0    !#2
VECT 0.0, 0.0, 1.0    !#3
PGON 4, -3, 0, -1, -4, -3, -2    !#1    !VERT1,2,3,4
PGON 4, 3, 0, 5, 6, 7, 8         !#2    !VERT5,6,7,8
PGON 4, -2, 0, 1, 10, -5, -9     !#3    !VERT1,2,5,6
PGON 4, 1, 0, 2, 11, -6, -10     !#4    !VERT2,3,6,7
PGON 4, 2, 0, 3, 12, -7, -11     !#5    !VERT3,4,7,8
PGON 4, -1, 0, 4, 9, -8, -12     !#6    !VERT1,4,5,8
BODY 1                                  !CUBE
```

2: (no direct reference to the polygons or the vectors, they
will be calculated)

```
VERT 0.0, 0.0, 0.0     !#1
VERT 1.0, 0.0, 0.0     !#2
VERT 1.0, 1.0, 0.0     !#3
VERT 0.0, 1.0, 0.0     !#4
VERT 0.0, 0.0, 1.0     !#5
VERT 1.0, 0.0, 1.0     !#6
VERT 1.0, 1.0, 1.0     !#7
VERT 0.0, 1.0, 1.0     !#8
EDGE 1, 2, -1, -1, 0   !#1
EDGE 2, 3, -1, -1, 0   !#2
EDGE 3, 4, -1, -1, 0   !#3
EDGE 4, 1, -1, -1, 0   !#4
EDGE 5, 6, -1, -1, 0   !#5
EDGE 6, 7, -1, -1, 0   !#6
EDGE 7, 8, -1, -1, 0   !#7
EDGE 8, 5, -1, -1, 0   !#8
EDGE 1, 5, -1, -1, 0   !#9
EDGE 2, 6, -1, -1, 0   !#10
EDGE 3, 7, -1, -1, 0   !#11
EDGE 4, 8, -1, -1, 0   !#12
PGON 4, 0, -1, -1, -4, -3, -2   !#1
!VERT1,2,3,4
PGON 4, 0, -1, 5, 6, 7, 8       !#2
!VERT5,6,7,8
PGON 4, 0, -1, 1, 10, -5, -9    !#3
!VERT1,2,5,6
PGON 4, 0, -1, 2, 11, -6, -10   !#4
!VERT2,3,6,7
PGON 4, 0, -1, 3, 12, -7, -11   !#5
!VERT3,4,7,8
PGON 4, 0, -1, 4, 9, -8, -12    !#6
!VERT1,4,5,8
BODY -1                               !CUBE
```

<a id="BASE_gdlcommand"></a>

## BASE

```
BASE
```

Resets counters for low-level geometric elements (VERT, TEVE, VECT, EDGE, PGON and PIPG) statements.
Implicitly issued after every compound element definition.
