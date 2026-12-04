---
title: NURBS Primitive Elements
old_url: https://gdl.graphisoft.com/reference-guide/nurbs-primitive-elements/
wp_id: 1893
---

# NURBS Primitive Elements

***Compatibility**: NURBS related commands and functionalities introduced in ARCHICAD 20.*  
The primitives of 3D data structure of NURBS bodies are:

- NURBSCURVE2D
- NURBSCURVE3D
- NURBSSURFACE
- NURBSVERT
- NURBSEDGE
- NURBSTRIM
- NURBSTRIMSINGULAR
- NURBSFACE
- NURBSLUMP
- NURBSBODY

[![GDL_Manual_NURBS_system](../../assets/img/GDL_Manual_NURBS_system.png)](../../assets/img/GDL_Manual_NURBS_system.png "GDL_Manual_NURBS_system")  
Solid NURBS bodies are represented by the boundary NURBS faces of the solid region(s), laminar surface NURBS bodies are represented by the NURBS faces themself, wire NURBS bodies are represented by the NURBS edges.

A NURBS body can have solid, laminar and wire part at the same time: a NURBS body itself is not classified into solid/surface/wire categories.  
NURBS primitives can not be used in planar face bodies and non-NURBS primitives can not be used in NURBS bodies.  
A non-NURBS primitive statement causes the NURBS body under construction to be finished and a new non-NURBS body to be started (implicit [BODY](primitive-elements.md#BODY_gdlcommand) and [NURBSBODY](nurbs-topology-commands.md#NURBSBODY_gdlcommand) statements).  
Similarly a NURBS primitive statement causes the non-NURBS body under construction to be finished and a new NURBS body to be started.  
A compound statement ([BRICK](basic-shapes.md#BRICK_gdlcommand), [CYLIND](basic-shapes.md#CYLIND_gdlcommand), [PRISM](basic-shapes.md#PRISM_gdlcommand), etc.) or a MODEL statement causes either NURBS or non-NURBS body under construction to be finished.  
If a [NURBSBODY](nurbs-topology-commands.md#NURBSBODY_gdlcommand) statement closes a non-NURBS body or a [BODY](primitive-elements.md#BODY_gdlcommand) statement closes a NURBS body, the given status value will have no effect.

Indexing of NURBS primitives starts from 1. Indexing of NURBS primitives and non-NURBS primitives ([VERT](primitive-elements.md#VERT_gdlcommand), [TEVE](primitive-elements.md#TEVE_gdlcommand), [EDGE](primitive-elements.md#EDGE_gdlcommand), [VECT](primitive-elements.md#VECT_gdlcommand), [PGON](primitive-elements.md#PGON_gdlcommand), [PIPG](primitive-elements.md#PIPG_gdlcommand)) are handled separately.  
The [BASE](primitive-elements.md#BASE_gdlcommand) statement resets counter for NURBS body primitives also.  
All primitives referenced by another primitive should be defined before the referencing one (e.g. vertices and 3D curve of edge should be defined before the edge).

The [NURBSCURVE2D](nurbs-geometry-commands.md#NURBSCURVE2D_gdlcommand), [NURBSCURVE3D](nurbs-geometry-commands.md#NURBSCURVE3D_gdlcommand) and [NURBSSURFACE](nurbs-geometry-commands.md#NURBSSURFACE_gdlcommand) statements create only geometric elements in the NURBS body which will not be visible themselves.  
A NURBS edge defines its geometric support by referencing a 3D NURBS curve, similarly a NURBS trim references a 2D NURBS curve and a NURBS face references a NURBS surface as its geometric support (the edge, trim and face may not extend to the whole geometric support, see details at each command description).

The NURBS edge, its 3D curve, its trims, and the 2D curves of the trims are always oriented consistently.  
The NURBS face and its surface are always oriented consistently.  
The NURBS faces may be organized into NURBS lumps. A lump defines a solid region bounded by one or more shells.  
A shell is a closed and connected set of faces which separates the space into two regions. A lump has an outer shell which separates the lump from the infinity and may have void shells which separate the lump from inner cavities.

Consistent orientation of faces in a shell is not necessary, two neighbouring face can refer to the same edge in the same direction. But shells of lump must have consistent orientations, the back side of a shell should look toward the interior of the lump, for this the lump can refer to the faces with negative prefix for reversed orientation.  
Faces which are not part of a lump will be treated as laminar surfaces, even if the faces form a closed shell. Edges which are not part of a face will be treated as wire edges. One NURBS body can contain solid lumps, laminar faces and wire edges at the same time.

The 2-manifold property is not required for NURBS bodies, a NURBS edge may be connected to more than two faces (by more than two trims). Even a shell of a NURBS lump can have more than two faces at an edge as long as the shell still separates the space into two regions (this means even number of faces of a given shell on each edge).  
The [RADIUS](directives.md#RADIUS_gdlcommand), [RESOL](directives.md#RESOL_gdlcommand) and [TOLER](directives.md#TOLER_gdlcommand) statements have no effect on the smoothness of the NURBS faces and edges. The smoothness of NURBS primitives is calculated automatically and may be limited for a NURBS body by the parameters of the NURBSBODY command (see details at [NURBSBODY](nurbs-topology-commands.md#NURBSBODY_gdlcommand)).

For correct texture setting for NURBS, see the the [COOR{3} command](primitive-elements.md#COOR3_gdlcommand).
