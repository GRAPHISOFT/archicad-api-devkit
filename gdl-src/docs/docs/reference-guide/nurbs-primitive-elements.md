---
title: "NURBS Primitive Elements"
docbook_id: NurbsPrimitiveElements_section
---

# NURBS Primitive Elements

The primitives of 3D data structure of NURBS bodies are [the NURBSCURVE2D command](#NURBSCURVE2D_gdlcommand), [the NURBSCURVE3D command](#NURBSCURVE3D_gdlcommand), [the NURBSSURFACE command](#NURBSSURFACE_gdlcommand), [the NURBSVERT command](#NURBSVERT_gdlcommand), [the NURBSEDGE command](#NURBSEDGE_gdlcommand), [the NURBSTRIM command](#NURBSTRIM_gdlcommand), [the NURBSTRIMSINGULAR command](#NURBSTRIMSINGULAR_gdlcommand), [the NURBSFACE command](#NURBSFACE_gdlcommand), [the NURBSLUMP command](#NURBSLUMP_gdlcommand), and [the NURBSBODY command](#NURBSBODY_gdlcommand).

Solid NURBS bodies are represented by the boundary NURBS faces of the solid region(s), laminar surface NURBS bodies are represented by the NURBS faces themself,
wire NURBS bodies are represented by the NURBS edges.
A NURBS body can have solid, laminar and wire part at the same time, a NURBS body itself is not classified into solid/surface/wire categories.

Nurbs primitives can not be used in planar face bodies and non-NURBS primitives can not be used in NURBS bodies.
A non-NURBS primitive statement causes the NURBS body under construction to be finished and a new non-NURBS body to be started (implicit BODY and NURBSBODY statements).

Similarly a NURBS primitive statement causes the non-NURBS body under construction to be finished and a new NURBS body to be started.
A compound statement (BRICK, CYLIND, PRISM, etc.) or a MODEL statement causes either NURBS or non-NURBS body under construction to be finished.
If a NURBSBODY statement closes a non-NURBS body or a BODY statement closes a NURBS body, the given status value will have no effect.

Indexing of NURBS primitives starts from 1. Indexing of NURBS primitives and non-NURBS primitives (VERT, TEVE, EDGE, VECT, PGON, PIPG) are handled separately.
The BASE statement resets counter for NURBS body primitives also.
All primitives referenced by another primitive should be defined before the referencing one (e.g. vertices and 3D curve of edge should be defined before the edge).

The NURBSCURVE2D, NURBSCURVE3D and NURBSSURFACE statements create only geometric elements in the NURBS body which will not be visible themselves.
A NURBS edge defines its geometric support by referencing a 3D NURBS curve, similarly a NURBS trim references a 2D NURBS curve and a NURBS face references a NURBS surface as its geometric support (the edge, trim and face may not extend to the whole geometric support, see details at each command description).

The NURBS edge, its 3D curve, its trims, and the 2D curves of the trims are always oriented consistently.
The NURBS face and its surface are always oriented consistently.

The NURBS faces may be organized into NURBS lumps. A lump defines a solid region bounded by one or more shells. A shell is a closed and connected set of faces which separates the space into two regions. A lump has an outer shell which separates the lump from the infinity and may have void shells which separate the lump from inner cavities.

Consistent orientation of faces in a shell is not necessary, two neighbouring face can refer to the same edge in the same direction. But shells of lump must have consistent orientations, the back side of a shell should look toward the interior of the lump, for this the lump can refer to the faces with negative prefix for reversed orientation.

Faces which are not part of a lump will be treated as laminar surfaces, even if the faces form a closed shell. Edges which are not part of a face will be treated as wire edges. One NURBS body can contain solid lumps, laminar faces and wire edges at the same time.

The 2-manifold property is not required for NURBS bodies, a NURBS edge may be connected to more than two faces (by more than two trims). Even a shell of a NURBS lump can have more than two faces at an edge as long as the shell still separates the space into two regions (this means even number of faces of a given shell on each edge).

The RADIUS, RESOL and TOLER statements have no effect on the smoothness of the NURBS faces and edges. The smoothness of NURBS primitives is calculated automatically and may be limited for a NURBS body by the parameters of the NURBSBODY command (see details at NURBSBODY).

For correct texture setting for NURBS, see the [the COOR{3} command](primitive-elements.md#COOR3_gdlcommand).

## NURBS Face trimming

A NURBS surface is a two dimensional sheet in the three dimensional space and is defined by a geometric function mapping a rectangle to the space.
The geometry of a NURBS face is always a part of a NURBS surface but may be more complex than that. This is made possible by trims.

A trim defines a cut on the domain rectangle of the surface, a cut with a two dimensional NURBS curve. This implies a cut on the three dimensional sheet of the surface. This cut lies along the bounding NURBS edge of the face and the geometry of the cut along the surface sheet must be consistent with the geometry of the NURBS edge.

A NURBS face has contours just like a traditional PGON, but the contours are not lists of NURBS edges but NURBS trims because the trims have the information needed to cut the face properly. (The 2d curve of trims may be computed from the 3d curve of the edge but it may be inaccurate or even ambiguous in case of surfaces with self-intersection or singularities or in case of erroneous data.)

## NURBS Geometry Commands

The following commands describe geometric parts of NURBS elements: curves and surface.

<a id="NURBSCURVE2D_gdlcommand"></a>

### NURBSCURVE2D

```
NURBSCURVE2D degree, nControlPoints,
                                knot_1, knot_2, ..., knot_m,
                                cPoint_1_x, cPoint_1_y, weight_1,
                                cPoint_2_x, cPoint_2_y, weight_2,
                                ...,
                                cPoint_n_x, cPoint_n_y, weight_n
```

<a id="NURBSCURVE3D_gdlcommand"></a>

### NURBSCURVE3D

```
NURBSCURVE3D degree, nControlPoints,
                                knot_1, knot_2, ..., knot_m,
                                cPoint_1_x, cPoint_1_y, cPoint_1_z, weight_1,
                                cPoint_2_x, cPoint_2_y, cPoint_2_z, weight_2,
                                ...,
                                cPoint_n_x, cPoint_n_y, cPoint_n_z, weight_n
```

2 and 3 dimensional NURBS curves with given degree, knotvector, controlpoints and weigths.

<code><b>degree: </b></code>degree of NURBS curve, one less than order of curve (order = degree + 1), positive

<code><b>nControlPoints: </b></code>number of control points (n), greater than the degree of the curve (not less than the order)

<code><b>knot&#95;i: </b></code>index i knot value

- number of knot values (m, the size of knot vector) is given by the following: m = degree + 1 + n
- knots are in non-descending order (knot_i <= knot_{i+1})
- equal knot values are allowed, with multiplicity up to degree, or with multiplicity up to degree+1 for the first and last knot.

<code><b>cPoint&#95;i&#95;x, cPoint&#95;i&#95;y, cPoint&#95;i&#95;z: </b></code>coordinates of index i control point

<code><b>weight&#95;i: </b></code>weigth of index i control point, positive

Periodic curves are not handled separately, but described as floating (not clamped) NURBS curves which are geometrically closed and have appropriately continuous connection at the the ends. This is ensured by repeating sufficient number of control points and knot-intervals at the end:

- the last degree many control points are duplicates of the first degree many control points (not in reverse order),
- the first twice-the-degree number of knot-differences (knot_1-knot_0, knot_2-knot_1, ...) are the same as the last ones in the knot vector (these are the knots which are in connection with the first (or last) degree many control points).

The usable domain of a curve is the closed interval between knot_{degree + 1} and knot_{m - degree}.

<a id="NURBSSURFACE_gdlcommand"></a>

### NURBSSURFACE

```
NURBSSURFACE degree_u, degree_v, nu, nv,
                            knot_u_1, knot_u_2, ..., knot_u_mu,
                            knot_v_1, knot_v_2, ..., knot_v_mv,
                            cPoint_1_1_x, cPoint_1_1_y, cPoint_1_1_z, weight_1_1,
                            cPoint_1_2_x, cPoint_1_2_y, cPoint_1_2_z, weight_1_2,
                            ...,
                            cPoint_1_nv_x, cPoint_1_nv_y, cPoint_1_nv_z, weight_1_nv,
                            cPoint_2_1_x, cPoint_2_1_y, cPoint_2_1_z, weight_2_1,
                            ...,
                            cPoint_nu_nv_x, cPoint_nu_nv_y, cPoint_nu_nv_z, weight_nu_nv
```

3-dimensional NURBS surface with u-v parameter space, given degree, knotvectors in u and v directions and given controlpoint, weigth net.
Degrees are one less than orders of surface (order_u = degree_u + 1), degrees are positive.

<code><b>degree&#95;u: </b></code>degree of surface in the u parameter direction

<code><b>degree&#95;v: </b></code>degree of surface in the v parameter direction

<code><b>nu, nv: </b></code>number of control points in u and v directions, greater than degree (not less than order) of then surface in given direction

<code><b>knot&#95;u&#95;i, knot&#95;v&#95;i: </b></code>index i knot value in u and v directions

- their number (the size of knot vector) is given by the following: mu = degree_u + 1 + nu
- knots are in non-descending order (knot_u_i <= knot_u_{i+1}, knot_v_i <= knot_v_{i+1})
- equal knot values are allowed, with multiplicity up to degree, or with multiplicity up to degree+1 for the first and last knot.

<code><b>cPoint&#95;i&#95;j&#95;x, cPoint&#95;i&#95;j&#95;y, cPoint&#95;i&#95;j&#95;z: </b></code>control point on the control point net, index i in the u direction, index j in the v direction

<code><b>weight&#95;i&#95;j: </b></code>weight for control point cPoint_ij, positive

Surfaces may be periodic in either (u or v) direction or in both directions.
Periodic surfaces are not handled separately, but described as floating (not clamped) NURBS surfaces which are geometrically closed and have appropriately continuous connection at the the ends. This is ensured the same way as in case of curves.

The usable domain of a surface is the cross product of the closed intervals between knot_u_{degree_u + 1}, knot_u_{mu - degree_u} and knot_v_{degree_v + 1}, knot_v_{mv - degree_v} respectively.

## NURBS Topology Commands

The following commands describe topological parts of NURBS elements.

<a id="NURBSVERT_gdlcommand"></a>

### NURBSVERT

```
NURBSVERT x, y, z, hard, tolerance
```

Vertex, a node of a NURBS body.
Different from any vertex created by [the VERT command](primitive-elements.md#VERT_gdlcommand), indexed separately from those.
Can be used in NURBS bodies only, excluding planar-face bodies.

<code><b>x, y, z: </b></code>coordinates of vertex

<code><b>hard: </b></code>

`1:`if the vertex should define a break when rendering smooth surfaces,

`0:`otherwise.

<code><b>tolerance: </b></code>maximum geometric distance between NURBS vertex and other entities (NURBS edge, NURBS face) which are topologically connected to it.
If negative, tolerance will be some predefined default.

<a id="NURBSEDGE_gdlcommand"></a>

### NURBSEDGE

```
NURBSEDGE vert1, vert2, curve, curveDomainBeg, curveDomainEnd, status, tolerance
```

Edge of a NURBS body.
Different from any edge created by [the EDGE command](primitive-elements.md#EDGE_gdlcommand), indexed separately from those.
Can be used in NURBS bodies only, excluding planar-face bodies.

<code><b>vert1, vert2: </b></code>gdl-index of begin and end NURBS vertices

- vert1 and vert2 can be equal. In this case the edge is a loop edge (and its curve is closed or has a closed part)
- vert1 and vert2 can be zero for a ring edge (which has no vertices and its curve is closed or has a closed part)

<code><b>curve: </b></code>gdl-index of NURBS curve for the geometry of edge. Positive index, orientation of edge always coincide with orientation of the curve.

<code><b>curveDomainBeg, curveDomainEnd: </b></code>definition of the part of curve which geometrically represents the edge.
The curveDomainEnd must be greater than curveDomainBeg, they must not coincide, and both value must be in the usable domain of the curve.

<code><b>status: </b></code>status control of the edge:

<code>status = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>invisible edge (may be set only if j2 is not set).

<code>j<sub>2</sub>: </code>edge only visible if contour (may be set only if j1 is not set).

<code>j<sub>3</sub>: </code>smooth edge (edge does not define a break when rendering smooth surfaces).

If both j1 and j2 are set, the edge will produce an error causing the whole NURBS-body to vanish.

<code><b>tolerance: </b></code>maximum geometric distance between NURBS edge and other entities (NURBS face) which are topologically connected to it.
If negative, tolerance will be some predefined default.

The curve evaluated at each endpoint should coincide with the position of the appropriate vertex.
The edge can be a ring edge with no vertex. In this case the edge restricted to [curveDomainBeg, curveDomainEnd] must be closed, i.e. it evaluates equally at each endpoints.
Any number of edges can be attached to a vertex.
The color of a NURBS edge is defined by the last [`PEN`](directives.md#PEN_gdlcommand) statement.

<a id="NURBSTRIM_gdlcommand"></a>

### NURBSTRIM

```
NURBSTRIM edge, curve, curveDomainBeg, curveDomainEnd, tolerance
```

<a id="NURBSTRIMSINGULAR_gdlcommand"></a>

### NURBSTRIMSINGULAR

```
NURBSTRIMSINGULAR vertex, curve, curveDomainBeg, curveDomainEnd, tolerance
```

A bounding edge of a face.
Used for trimming a face in the parameter space of the surface of the face.
NURBSTRIMSINGULAR is used along singular sides of the surface (which side is contracted to one point on the surface).
Connects the face to an edge (or to a vertex in singular case).

<code><b>edge: </b></code>gdl-index of NURBS edge to which this trim is attached. Positive index, edge and trim are always oriented consistently.

<code><b>vertex: </b></code>gdl-index of NURBS vertex to which this trim is attached (singular case).

<code><b>curve: </b></code>gdl-index of a 2D NURBS curve. Positive index, curve and trim are always oriented consistently.
It is defined on the domain (u-v parameter space) of the surface of the face.

<code><b>curveDomainBeg, curveDomainEnd: </b></code>definition of the part of curve which geometrically represents the trim.
The curveDomainEnd must be greater than curveDomainBeg, they must not coincide, and both value must be in the usable domain of the curve.

<code><b>tolerance: </b></code>maximum geometric distance between 2D curve of NURBS trim and other entities (other NURBS trims) which are topologically connected to it.
If negative, tolerance will be some predefined default.

The curve restricted to [curveDomainBeg, curveDomainEnd] interval should completely lie within the usable domain of the surface of the face (with given tolerance).
For NURBSTRIMSINGULAR the 2D curve must lie along a singular side of the usable domain (u-v parameter space) of the surface of the face.

The composition of the restricted 2D curve and the surface gives a 3D curve which should coincide with the restricted 3D curve of the edge.
Therefore the 2D curve evaluated at curveDomainBeg and curveDomainEnd should coincide with the position of the appropriate vertex.
In the singular case the composition of the 2D curve and the surface gives a 3D point, which should coincide with the given vertex.

Indexing of singular and non-singular trims is common.

Any number of trims can refer to each edge (so indirectly any number of face can be attached to an edge).
The edge can be non-2-manifold.

Two trims on one edge may belong to the same face, in this case edge is called a seam edge.
For example a mantle of a cylinder can be one face with a seam edge.

<a id="NURBSFACE_gdlcommand"></a>

### NURBSFACE

```
NURBSFACE n, surface, tolerance,
                                trim1, trim2, ..., trimn
```

Face of a NURBS body.
Different from any polygon created by [the PGON command](primitive-elements.md#PGON_gdlcommand), indexed separately from those.
Can be used in NURBS bodies only, excluding planar-face bodies.

<code><b>n: </b></code>number of bounding edges (including optional hole-separator zeros).

<code><b>surface: </b></code>gdl-index of a NURBS surface supporting the face.
Positive index, orientation of face is always identical to the orientation of surface.

<code><b>trimi: </b></code>gdl-index of NURBS trim bounding the face.

- The trims are listed in a counter-clocwise (mathematical positive) order on the surface for the outer contour loop and clockwise (negative) for hole contour loop(s).
- May be zero, which indicates end of contour (hole-separator).
- Negative index means trim and the contour (of face) have opposite orientation.

<code><b>tolerance: </b></code>if negative, tolerance will be some predefined default.

The trims must connect at common vertices: the end vertex of a trim is the same as the begin vertex of the next trim in the face.
(The vertices of a trim are the vertices of the edge of the trim for a non-singular trim.)

The consecutive trims - as 2D curves - also connect in the domain (parameter space) of the face, defining one or more closed contour loops on it.
The first loop is always an outer loop which separates an infinite outer and a finite inner region on the plane.
The potential subsequent loops are hole contours.

The 2D curve of each trim should completely lie inside the usable domain of the surface of the face and should not intersect itself or curves of other trims of the face.
Each trim must be used in only one face.

The material and section attributes of a face are determined by the last MATERIAL and [`SECT_ATTRS`](directives.md#SECT_ATTRS_gdlcommand) (or SECT_FILL) statements respectively.
The color of the edges inside the face created for polygonal segmentations is defined by the last [`PEN`](directives.md#PEN_gdlcommand) statement.
This is practically visible on silhouettes coming from the internal of this face.

<a id="NURBSFACE2_gdlcommand"></a>

### NURBSFACE{2}

```
NURBSFACE{2} n, surface, tolerance,
                                wrap_method, wrap_flags,
                                x1, y1, z1,
                                x2, y2, z2,
                                x3, y3, z3,
                                x4, y4, z4,
                                 trim1, trim2, ..., trimn
```

Similar to [the NURBSFACE command](#NURBSFACE_gdlcommand), extended with the ability to describe texture mapping on the NURBS face like in [the PGON{3} command](primitive-elements.md#PGON3_gdlcommand).

<code><b>n, surface, tolerance: </b></code>same as [the NURBSFACE command](#NURBSFACE_gdlcommand).

<code><b>wrap&#95;method: </b></code>same as [the PGON{3} command](primitive-elements.md#PGON3_gdlcommand).

- 0: the global wrapping mode is applied (x1 ... z4 parameters are required but will be ignored)
- > 0: same as [the PGON{3} command](primitive-elements.md#PGON3_gdlcommand)

<code><b>wrap&#95;flags: </b></code>similar to the [the PGON{3} command](primitive-elements.md#PGON3_gdlcommand), except that projection type flags (j3, j4 and j5) are ignored (texture coordinates can not be applied on NURBS faces).

<code><b>x1, y1, z1 ... x4, y4, z4: </b></code>coordinates defining the coordinate system of the texture mapping for the NURBS face (these parameters are effective only if wrap_method > 0).

<code><b>trim1 ... trimn: </b></code>same as [the NURBSFACE command](#NURBSFACE_gdlcommand).

<a id="NURBSLUMP_gdlcommand"></a>

### NURBSLUMP

```
NURBSLUMP n, face1, face2, ..., facen
```

Defines a solid part - a geometrically connected subset - of a solid NURBS body.

<code><b>n: </b></code>number of bounding faces (including optional void-separator zeros).

<code><b>facei: </b></code>gdl-index of NURBS face bounding the lump

- May be zero, indicating the end of shell and the beginning of another shell (void-separator).
- Negative index means face is used in opposite direction. For positive index the backward side of the face correspond to the interior of the lump, for negative index the front side looks to the interior.

The boundary of a lump may fall to several closed shells: one outer shell which separates the lump from the infinite outer region of the space; and zero or more inner - void - shells which separate the lump from cavity regions.
The faces of one shell must compose a continuous part of the face list. These different parts for different shells must be separated by a 0 value. The first shell must be the outer shell.
The faces of a shell must connect at common edges, but no ordering is assumed in the list.

Note that the faces of a shell may be connected to other faces which are not in the shell or are in another shell (because edges can have more than two faces).
Each face must be used in only one lump.
Neither shell of a lump can be open - open bodies have no lumps and no shells.

<a id="NURBSBODY_gdlcommand"></a>

### NURBSBODY

```
NURBSBODY shadowStatus, smoothnessMin, smoothnessMax
```

Composes a NURBS body defined with the above NURBS primitives.

<code><b>shadowStatus: </b></code>status for shadow control:

<code>shadowStatus = 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub></code>, where each j can be 0 or 1.

<code>j<sub>6</sub>: </code>NURBS body always casts shadow independently from automatic preselection algorithm,

<code>j<sub>7</sub>: </code>NURBS body never casts shadow.

If neither j6 nor j7 are set, the automatic shadow preselection is performed.
See the SHADOW command.

<code><b>smoothnessMin, smoothnessMax: </b></code>limits of automatically calculated smoothness parameter for tessellation of the surfaces and curves of body.
The automatically calculated parameter will be always in the range 0 to 1 inclusive, so that smoothnessMin <= 0 means no lower limit and smoothnessMax >= 1 means no upper limit.
If smoothnessMin > smoothnessMax, values will not affect the automatically calculated smoothness.

Any non-NURBS primitive statement (VERT, TEVE, EDGE, VECT, PGON, PIPG, BODY) or any compound statement (BRICK, CYLIND, PRISM, REVOLVE, etc.) causes the NURBS body under construction to be finished (implicit NURBSBODY statement). In this case smoothness limits will not be set and shadowStatus will be zero (status parameter of BODY statement will not be passed).
