---
title: "Coordinate Transformations in General"
docbook_id: CoordinateTransformations_chapter
---

# Coordinate Transformations in General

This chapter tells you about the types of transformations available in GDL (moving, scaling and rotating the coordinate system)
and the way they are interpreted and managed.

**About Transformations**

In GDL, all the geometric elements are linked strictly to the local coordinate system.
GDL uses a right-handed coordinate system. For example, one corner of a block is in the origin and its sides are in the x-y, x-z and y-z planes.

Placing a geometric element in the desired position requires two steps. First, move the coordinate system to the desired position.
Second, generate the element. Every movement, rotation or stretching of the coordinate system along or around an axis is called a transformation.
Transformations are stored in a stack; interpretation starts from the last one backwards.
Scripts inherit this stack; they can insert new elements onto it but can only delete the locally defined ones.
It is possible to delete one, more or all of the transformations defined in the current script.
After returning from a script, the locally defined transformations are removed from the stack.
