---
title: "Polygon Operations Extension"
docbook_id: PolygonOperationsExtension_section
---

# Polygon Operations Extension

This add-on calculates result polygons based on the input polygons and the operation that is carried out on them.

Compatibility: introduced in Archicad 21: There are operations for polylines as well.

Input polygons are identified by a name when passed to the add-on and are stored in a previously defined container.
Result polygons are automatically named by the add-on and are stored in a second, target container.
Input and result polygons are thus stored in different containers.

Multiple polygons, possibly with an even greater number of contours, can be created by a single operation.
These will be administered as individual polygons in the target container.
As a result, these polygons can be accessed in subsequent polygon operations.
The principle is the same as with the Solid Geometry Commands (see in [the section called “Solid Geometry Commands”](solid-geometry-commands.md)).
Input polygons must be contiguous.

A polygon is defined by several contours, each of which is an uninterrupted sequence of connected vertices.
The first contour is the outer boundary.
The subsequent contours must all be inside the first, they may not overlap, and they create cutouts of the first polygon.

Polylines do not have to be closed, but cannot have multiple contours.

## Opening a channel

```
ch = INITADDONSCOPE ("PolyOperations", "", "")
```

Opens a channel. The return value is the ID of the opened channel.

## Container management

#### CreateContainer

Creates a new container.

```
PREPAREFUNCTION ch, "CreateContainer", "myContainer", ""
```

#### DeleteContainer

Delete an existing container.

```
PREPAREFUNCTION ch, "DeleteContainer", "myContainer", ""
```

#### EmptyContainer

Emptying an existing container.

```
PREPAREFUNCTION ch, "EmptyContainer", "myContainer", ""
```

#### SetDestinationContainer

Set container as destination container.

```
PREPAREFUNCTION ch, "SetDestinationContainer", "myDestinationContainer", ""
```

#### SetSourceContainer

Set container as source container.

```
PREPAREFUNCTION ch, "SetSourceContainer", "mySourceContainer", ""
```

## Polygon / polyline management

The geometry can be communicated in two data formats: arrays or dictionaries. Compatibility: introduced in Archicad 23.

The same exact geometry can be stored/retrieved in both ways.

#### Dispose

Deletes the polygon / polyline "poly1" from the container "myContainer".

```
PREPAREFUNCTION ch, "Dispose", "poly1", "myContainer"
```

<a id="PolygonOperationsExtension_PolyManagementDict_section"></a>

#### Dictionary

The dictionary format is more simple to handle (it can have any name, it is identified by its position in the function parameter list):

<code><b>.isClosed: </b></code>(boolean) 1 - polygon or closed polyline, 0 - open polyline (the last point given as an extra edge)

<code><b>.useEdgeInfo: </b></code>(boolean, optional) when set to 1, PolyOperations expects the .edgeInfo key, otherwise disregards it

<code><b>.defaultInhEdgeInfo: </b></code>(integer, optional) corresponds to the defaultInhEdgeInfo parameter of ["Store"](#PolygonOperationsExtension_Store_section)

<code><b>.contour: </b></code>(dictionary) contains data of the polygon contour, corresponding to **vertArray**

<code><b>.contour.edges[n]: </b></code>(array) contains an embedded dictionary for each edge of the polygon

<code><b>.contour.edges[n].type: </b></code>(integer) 0 - straight, 1 - curved (circular arc)

<code><b>.contour.edges[n].begPoint: </b></code>(dictionary) an embedded dictionary for the beginning point of the edge

<code><b>.contour.edges[n].begPoint.x: </b></code>(float)

<code><b>.contour.edges[n].begPoint.y: </b></code>(float)

<code><b>.contour.edges[n].arcAngle: </b></code>(angle) central angle of the edge curve, positive counter-clockwise, negative clockwise (not set for straight edges)

<code><b>.contour.edges[n].edgeInfo: </b></code>(integer, optional) information attached to the edge

<code><b>.holes[m]: </b></code>(array, optional) contains data of inner holes, similar to .contour, only set when hole(s) exist

Some global variables use a dictionary structure that is compatible with PolyOperations (e.g. [OPENING_SYMBOL_GEOMETRY.polygon2D](opening-symbol-parameters.md#OPENING_SYMBOL_GEOMETRY_gdlglobal))

The same data format can be used for ["StoreDictPolygon"](#PolygonOperationsExtension_StoreDictPolygon_section) and ["StoreDictPolyline"](#PolygonOperationsExtension_StoreDictPolygon_section).

Polylines never have .holes[], polygons are always .isClosed = 1

<a id="PolygonOperationsExtension_StoreDictPolygon_section"></a>

#### StoreDictPolygon

Stores the polygon "poly1" described as a dictionary in the actual source container. Compatibility: introduced in Archicad 23.

```
PREPAREFUNCTION ch, "StoreDictPolygon", "poly1", PolyOpPolygon
```

<code><b>poly1: </b></code>name of the stored polygon

<code><b>PolyOpPolygon: </b></code>polygon as dictionary

<a id="PolygonOperationsExtension_StoreDictPolyline_section"></a>

#### StoreDictPolyline

Stores the polyline "polyline1" described as a dictionary in the actual source container. Compatibility: introduced in Archicad 23.

```
PREPAREFUNCTION ch, "StoreDictPolyline", "polyline1", PolyOpPolyline
```

<code><b>polyline1: </b></code>name of the stored polyline

<code><b>PolyOpPolyline: </b></code>polyline as dictionary

<a id="PolygonOperationsExtension_StorePolyline_section"></a>

#### StorePolyline

Stores the polyline "polyline1" with the given parameters in the actual source container.

```
PREPAREFUNCTION ch, "StorePolyline", "polyline1", nVertices,
vertArray, [, defaultInhEdgeInfo, inhEdgeInfosArray]
```

<code><b>polyline1: </b></code>name of the stored polyline

<code><b>nVertices: </b></code>number of vertices

<code><b>vertArray: </b></code>Array containing exactly nVertices items that describes the polyline. Two dimension array of (x, y, angle)
records where x, y, and angle is real value. The angle parameter is the view-angle (deflection) in case of curved edges.
This is a signed value, reflecting the orientation. Zero value means straight edge.

<code><b>defaultInhEdgeInfo: </b></code>One piece of inherited edge information.
To the brand new edges (not created with split) this information will be attached in operations performed.
This data helps tracing newly created edges after complex operations. (Optional)

<code><b>inhEdgeInfosArray: </b></code>Array containing information attached to edges. It must contain exactly nVertices integer type items.
If an edge splits into more than one new edge in an operation, this information will be inherited without change to all new edges created.
Can be used to store the side angles of a roof, for example. (Optional)

Remarks:

- The polyline can link to additional data for every edge.
- To define a closed polyline, the last vertex coordinates has to be the same as the first. Open and closed polylines behave differently when being offset or split.

<a id="PolygonOperationsExtension_Store_section"></a>

#### Store

Stores the polygon "poly1" with the given parameters in the actual source container.

```
PREPAREFUNCTION ch, "Store", "poly1", nVertices, nContours,
vertArray, contourArray [, defaultInhEdgeInfo, inhEdgeInfosArray]
```

<code><b>poly1: </b></code>name of the stored polygon

<code><b>nVertices: </b></code>number of vertices

<code><b>nContours: </b></code>number of contours

<code><b>vertArray: </b></code>Array containing exactly nVertices items that describes all contours of the polygon. Two dimension array of (x, y, angle)
records where x, y, and angle is real value. The angle parameter is the view-angle (deflection) in case of curved edges.
This is a signed value, reflecting the orientation. Zero value means straight edge.

<code><b>contourArray: </b></code>An array which contains the index of the last vertex of the i-th contour. It must have exactly nContours items.

<code><b>defaultInhEdgeInfo: </b></code>One piece of inherited edge information.
To the brand new edges (not created with split) this information will be attached in operations performed.
This data helps tracing newly created edges after complex operations. (Optional)

<code><b>inhEdgeInfosArray: </b></code>Array containing information attached to edges. It must contain exactly nVertices integer type items.
If an edge splits into more than one new edge in an operation, this information will be inherited without change to all new edges created.
Can be used to store the side angles of a roof, for example. (Optional)

Remarks:

- Polygons can have holes and curved edges though these curved edges can be only circle-arcs.
- The polygon can link to additional data for every edge.
- The first vertex must be always repeated in the last for all contours.
  So in this representation, a triangle have four vertices, where the first and the last vertex is identical.
- The first contour is the main contour, and it must contain the others.

#### Array

The array format is three separate arrays (they can have any name, they are identified by their position in the function parameter list):

<code><b>contourArray: </b></code>Only needed for polygons, not polylines.
An array which contains the index of the last vertex of each contour in **vertArray**.
Given with ["Store"](#PolygonOperationsExtension_Store_section), returned from ["GetContourEnds"](#PolygonOperationsExtension_GetContourEnds_section).

<code><b>vertArray: </b></code>Array containing all vertices describing all contours of the polygon / polyline.
Two-dimensional array to use with ["Store"](#PolygonOperationsExtension_Store_section) and ["StorePolyline"](#PolygonOperationsExtension_StorePolyline_section),
one-dimensional (flattened two-dimensional) array returned from ["GetVertices"](#PolygonOperationsExtension_GetVertices_section) and ["GetPolylineVertices"](#PolygonOperationsExtension_GetVertices_section).

<code><b>inhEdgeInfosArray: </b></code>Optional array containing information attached to edges, defined by the caller.
It must contain the same number of vertices as **vertArray**.
Given with ["Store"](#PolygonOperationsExtension_Store_section) and ["StorePolyline"](#PolygonOperationsExtension_StorePolyline_section), returned from ["GetInhEdgeInfos"](#PolygonOperationsExtension_GetInhEdgeInfos_section) and ["GetPolylineInhEdgeInfos"](#PolygonOperationsExtension_GetInhEdgeInfos_section).

## Polygon / polyline operation settings

These commands work the same regardless whether data was given in dictionary or array format.

<a id="PolygonOperationsExtension_HalfPlaneParams_section"></a>

#### HalfPlaneParams

Set the half plane in 2D to be used in the ["PolyCut"](#PolygonOperationsExtension_PolyCut_section) operation.

```
PREPAREFUNCTION ch, "HalfPlaneParams", "", ca, cb, cc
```

Defining inequality for the half plane: ca * x + cb * y > cc.

<code><b>ca: </b></code>Coefficient of x

<code><b>cb: </b></code>Coefficient of y

<code><b>cc: </b></code>Constant

<a id="PolygonOperationsExtension_MultipleEdgeOffsetParams_section"></a>

#### MultipleEdgeOffsetParams

Set the offset parameters used in ["OffsetMultipleEdges"](#PolygonOperationsExtension_OffsetMultipleEdges_section) and ["PolylineOffsetVectors"](#PolygonOperationsExtension_PolylineOffsetVectors_section) operations.

```
PREPAREFUNCTION ch, "MultipleEdgeOffsetParams", "", nOffset, offsetArray
```

<code><b>nOffset: </b></code>Number of edges to offset.

<code><b>offsetArray: </b></code>Array containing nOffset items that describe edges to offset. Two dimensional array of (edgeIndex, offsetValue) records,
where edgeIndex is 1-based index of the edge, offsetValue is the distance of translation.
For open polylines, it is positive to the left, negative to the right (viewed in the direction of the edge).

<a id="PolygonOperationsExtension_OffsetParams_section"></a>

#### OffsetParams

Set the offset parameters used in ["OffsetEdge"](#PolygonOperationsExtension_OffsetEdge_section), ["ResizeContour"](#PolygonOperationsExtension_ResizeContour_section) and ["PolylineOffsetVectors"](#PolygonOperationsExtension_PolylineOffsetVectors_section) operations.

```
PREPAREFUNCTION ch, "OffsetParams", "", itemIdx, offsetValue
```

<code><b>itemIdx: </b></code>Index of the edge to be translated for ["OffsetEdge"](#PolygonOperationsExtension_OffsetEdge_section) operation. Index of the resizable contour
for ["ResizeContour"](#PolygonOperationsExtension_ResizeContour_section) operation. Always 1 for ["PolylineOffsetVectors"](#PolygonOperationsExtension_PolylineOffsetVectors_section) operation.

<code><b>offsetValue: </b></code>Distance of the translation. Negative and positive offset values make the edge move inside and outside,
respectively. If the offset is big, the neighboring vertices can be cut out.

<a id="PolygonOperationsExtension_PolylineOffsetVectors_section"></a>

#### PolylineOffsetVectors

Set the end offset parameters used in ["OffsetPolylineWithVectors"](#PolygonOperationsExtension_OffsetPolylineWithVectors_section) operation. ["OffsetParams"](#PolygonOperationsExtension_OffsetParams_section) or ["MultipleEdgeOffsetParams"](#PolygonOperationsExtension_MultipleEdgeOffsetParams_section) have to be set separately.

```
PREPAREFUNCTION ch, "PolylineOffsetVectors", "", sx, sy, ex, ey
```

<code><b>sx, sy: </b></code>Start vertex offset direction vector. (Compatibility: has to be a unit vector up till version Archicad 21.)

<code><b>ex, ey: </b></code>End vertex offset direction vector. (Compatibility: has to be a unit vector up till version Archicad 21.)

## Polygon / polyline operations

These functions work the same regardless whether data was given in dictionary or array format.

In the following polygon operations the "poly1", "poly2" source polygons and "polyline1" source polyline are located in the source container.
The resulting polygons / polylines are stored in the destination container with a unique name started with "resPolygonID" or "resPolylineID",
where "ID" is a number. These names are generally returned in an array.

#### CentreOfGravity

Computes the centre of gravity of a polygon. Compatibility: introduced in Archicad 22.

```
n = CALLFUNCTION (ch, "CentreOfGravity", "poly1", x, y)
```

Returned values:

<code><b>n: </b></code>1 on success, 0 if the centre of gravity is not well-defined, e.g. the polygon was self-intersecting.

<code><b>x, y: </b></code>The coordinates of the centre of gravity.

#### ClipPolyline

Clip a polyline with a polygon

```
dim resPolyIDArray[]
nPline = CALLFUNCTION (ch, "ClipPolyline", "polyline1 poly1", resPolyIDArray)
```

<code><b>polyline1: </b></code>Name of the polyline in the source container.

<code><b>poly1: </b></code>Name of the clip polygon in the source container.

<code><b>resPolyIDArray: </b></code>Array of resulting polyline identifiers.

#### CopyPolygon

Copying a polygon / polyline from the source container to the destination container

```
dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "CopyPolygon", "poly1", resPolyIDArray)
```

#### + - /

Executes the "OP" operation with "poly1" and "poly2" polygons and puts the new values into the given parameters. The return value is the
number of the generated polygons

```
dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "poly1 OP poly2", "", resPolyIDArray)
```

<code><b>OP: </b></code>can be:

`+:`Polygon addition

`-:`Polygon subtraction

`/:`Polygon intersection

<code><b>resPolyIDArray: </b></code>Array of resulting polygon identifiers.

<a id="PolygonOperationsExtension_OffsetEdge_section"></a>

#### OffsetEdge

Translating an edge of a polygon perpendicularly to its direction.

The edge index and translation offset must be set with an ["OffsetParams"](#PolygonOperationsExtension_OffsetParams_section) command. The result will be regularized.

```
dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "OffsetEdge", "poly1", resPolyIDArray)
```

<a id="PolygonOperationsExtension_OffsetMultipleEdges_section"></a>

#### OffsetMultipleEdges

Translating multiple edges of a polygon perpendicularly to its direction.

The edge indices and translation offsets must be set with an ["MultipleEdgeOffsetParams"](#PolygonOperationsExtension_MultipleEdgeOffsetParams_section) command. The result will be regularized.

```
dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "OffsetMultipleEdges", "poly1", resPolyIDArray)
```

<a id="PolygonOperationsExtension_OffsetPolylineWithVectors_section"></a>

#### OffsetPolylineWithVectors

Translating all edges of an open polyline perpendicularly, and moving the endpoints along a vector

The translation vectors and offset must be set with ["PolylineOffsetVectors"](#PolygonOperationsExtension_PolylineOffsetVectors_section) and ["OffsetParams"](#PolygonOperationsExtension_OffsetParams_section) commands.

```
dim resPolyIDArray[]
nPline = CALLFUNCTION (ch, "OffsetPolylineWithVectors", "polyline1", resPolyIDArray)
```

Gives `Input argument error` for closed polylines

#### OffsetPolyline

Translating all edges of a polyline perpendicularly

The translation offset must be set with an ["OffsetParams"](#PolygonOperationsExtension_OffsetParams_section) command.

```
dim resPolyIDArray[]
nPline = CALLFUNCTION (ch, "OffsetPolyline", "polyline1", resPolyIDArray)
```

<a id="PolygonOperationsExtension_PolyCut_section"></a>

#### PolyCut

Intersecting the polygon with a halfplane.

The halfplane must be set with a ["HalfPlaneParams"](#PolygonOperationsExtension_HalfPlaneParams_section) command. The result will be regularized.

```
dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "PolyCut", "poly1", resPolyIDArray)
```

#### Regularize

Regularizing a polygon - Making it geometrically valid.

```
dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "Regularize", "poly1", resPolyIDArray)
```

A polygon is valid if

- Its first boundary contains all the others
- Is oriented correctly (the main contour is a positively oriented curve, the rest is oriented negatively)
- Has no self-intersections
- Its area is not zero
- Has no zero length edges

<a id="PolygonOperationsExtension_ResizeContour_section"></a>

#### ResizeContour

Enlarges or shrinks a contour of a polygon.

The contour index and translation offset must be set with an ["OffsetParams"](#PolygonOperationsExtension_OffsetParams_section) command. The result will be regularized.

```
dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "ResizeContour", "poly1", resPolyIDArray)
```

## Get resulting polygons / polylines

#### Array

<a id="PolygonOperationsExtension_GetContourEnds_section"></a>

###### GetContourEnds

Getting the resulting polygon contour end indices after any polygon operation call.

The polygon with name "polygonID" is located in the destination container.

```
dim contArr[]
nContours = CALLFUNCTION (ch, "GetContourEnds", polygonID, contArr)
```

###### GetDestinationPolygons, GetDestinationPolylines

Getting all polygon / polyline names from the actual destination container.

```
dim resPolyIDArray[], resPolylineIDArray[]
nPgon = CALLFUNCTION (ch, "GetDestinationPolygons", "", resPolyIDArray)
nPline = CALLFUNCTION (ch, "GetDestinationPolylines", "", resPolylineIDArray
```

<a id="PolygonOperationsExtension_GetInhEdgeInfos_section"></a>

###### GetInhEdgeInfos, GetPolylineInhEdgeInfos

Getting the resulting polygon contour / polyline information after any polygon / polyline operation call.

```
dim inhEdgeInfosArr[], polylineInhEdgeInfosArr[]
nEdgeInfos = CALLFUNCTION (ch, "GetInhEdgeInfos", polygonID, inhEdgeInfosArr)
nEdgeInfos = CALLFUNCTION (ch, "GetPolylineInhEdgeInfos",
                                    polylineID, polylineInhEdgeInfosArr)
```

The polygon / polyline with name "polygonID" or "polylineID" is located in the destination container.

###### GetSourcePolygons, GetSourcePolylines

Getting all polygon / polyline names from the actual source container.

```
dim resPolyIDArray[], resPolylineIDArray[]
nPgon = CALLFUNCTION (ch, "GetSourcePolygons", "", resPolyIDArray
nPline = CALLFUNCTION (ch, "GetSourcePolylines", "", resPolylineIDArray
```

<a id="PolygonOperationsExtension_GetVertices_section"></a>

###### GetVertices, GetPolylineVertices

Getting the resulting polygon / polyline vertices after any polygon / polyline operation call.

The polygon / polyline with name "polygonID" or "polylineID" is located in the destination container.

```
dim resVertices[], resPolylineVertices[]
nVertices = CALLFUNCTION (ch, "GetVertices", polygonID, resVertices)
nVertices = CALLFUNCTION (ch, "GetPolylineVertices", polylineID, resPolylineVertices)
```

#### Dictionary

###### GetDestinationDictPolygon, GetDestinationDictPolyline

Getting the resulting polygon / polyline as a dictionary after any polygon / polyline operation call. Compatibility: introduced in Archicad 23.

The polygon / polyline with name "polygonID" or "polylineID" is located in the destination container.

```
dict PolyOperationsPolygon, PolyOperationsPolyline
CALLFUNCTION (ch, "GetDestinationDictPolygon", polygonID, PolyOperationsPolygon)
CALLFUNCTION (ch, "GetDestinationDictPolyline", polylineID, PolyOperationsPolyline
```

###### GetSourceDictPolygon, GetSourceDictPolyline

Getting the source polygon / polyline as a dictionary. Compatibility: introduced in Archicad 23.

The polygon / polyline with name "polygonID" or "polylineID" is located in the source container.

```
dict PolyOperationsPolygon, PolyOperationsPolyline
CALLFUNCTION (ch, "GetSourceDictPolygon", polygonID, PolyOperationsPolygon
CALLFUNCTION (ch, "GetSourceDictPolyline", polylineID, PolyOperationsPolyline
```

## Closing channel

Closes channel "ch". Deletes all of the stored polygons / polylines.

```
CLOSEADDONSCOPE (ch)
```
