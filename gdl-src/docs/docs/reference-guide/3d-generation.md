---
title: "3D Generation"
docbook_id: id327
---

# 3D Generation

3D modeling is based on floating point arithmetics, meaning that there is no limit imposed on the geometric size of the model.
Whatever size it is, it retains the same accuracy down to the smallest details.

The 3D model that you finally see on the screen is composed of geometric primitives.
These primitives are stored in the memory of your computer in binary format, and the 3D engine generates them according to the floor plan you created.
The metamorphosis between the architectural floor plan elements and the binary 3D data is called 3D conversion.

The primitives are the following:

- all the **vertices** of your building components
- all the **edges** linking the vertices
- all the surface **polygons** within the edges

Groups of these primitives are kept together as bodies. The bodies make up the 3D model.
All of the features of 3D visualization - smooth surfaces, cast shadows, glossy or transparent materials - are based on this data structure.

**The 3D Space**

The 3D model is created in three-dimensional space measured by the x, y and z axes of a master coordinate system whose origin is called the
**global origin**.

In Floor Plan view, you can see the global origin in the lower left corner of the worksheet if you open the program without reading a specific document.
In addition, the global origin defines the zero level of all the stories referred to in a floor plan document.

When you place an object into the design, the floor plan position will define its location along the x and y axes of this master coordinate system.
The location along the z axis can be set in the Object Settings dialog box or directly adjusted when placed in 3D.
This location will be the base and the default position of the **local coordinate system** of the object.
The shapes described in the script will be positioned with reference to this local coordinate system.

**Coordinate Transformations**

Every GDL shape is linked to the current position of the local coordinate system. For example, blocks are linked to the origin.
The length, width and height of the block are always measured in a positive direction along the three axes.
Thus, [the BLOCK command](basic-shapes.md#BLOCK_gdlcommand) requires only three parameters defining its dimensions along the axes.

How can you generate a shifted and rotated block?
With the parameter structure of the BLOCK there is no way to do this. It does not have parameters for shift and rotation.

The answer is to move the coordinate system to the correct position before issuing [the BLOCK command](basic-shapes.md#BLOCK_gdlcommand).
With the coordinate transformation commands, you can pre-define its position and rotation around the axes.
These transformations are not applied to the shapes already generated and are only effective on subsequent shapes.

**The GDL Interpreter**

When a GDL script is executed, the GDL interpreter engine will detect the location, size, rotation angle, user defined parameters
and the mirrored state of the library part.
It will then move the local coordinate system to the right position, ready to receive the GDL commands from the script of the library parts.
Every time a command for a basic shape is read by the interpreter, it will generate the geometric primitives that make up that particular shape.

When the interpreter has finished, the complete binary 3D model will be stored in the memory, and you can perform 3D projections,
fly-through renderings or sun studies on it.

Archicad contains a pre-compiler and an interpreter for GDL. Interpretation of a GDL script uses the pre-compiled code.
This feature increases speed of the analysis. If the GDL script is modified, a new code is generated.

Data structures converted from other file formats (e.g., DXF, Zoom, Alias Wavefront) are stored in a binary 3D section of the library parts.
This section is referenced by [the BINARY command](binary-3d.md#BINARY_gdlcommand) from the GDL script.

**The GDL Script Analysis**

Users have no control over the order in which library parts placed on the floor plan are analyzed.
The order of GDL script analysis is based on the internal data structure; moreover,
Undo and Redo operations as well as modifications may influence that order.
The only exceptions to this rule are special GDL scripts of the active library, whose names begin with
"**MASTER_GDL**" or "**MASTEREND_GDL**".

Scripts whose name begins with "MASTER_GDL" are executed before starting a list process and after loading the active library.

Scripts whose name begins with "MASTEREND_GDL" are executed when the active library is to be changed (Load Libraries, Open a project, New project, Quit).

These scripts are not executed when you edit library parts.
If your library contains one or more such scripts they will all be executed in an order that is not defined.

MASTER_GDL and MASTEREND_GDL scripts can include attribute definitions, initializations of GDL user global variables,
3D commands (effective only in the 3D model), value list definitions (see [the VALUES command](the-parameter-script.md#VALUES_gdlcommand)) and GDL extension-specific commands.
The attributes defined in these scripts will be merged into the current attribute set
(attributes with same names are not replaced, while attributes originated from GDL and not edited in the program are always replaced).
