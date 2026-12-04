---
title: Polygon Operations Extension
old_url: https://gdl.graphisoft.com/reference-guide/polygon-operations-extension/
wp_id: 904
---

# Polygon Operations Extension

<a id="PolygonOperationsExtension_section"></a>This add-on calculates result polygons based on the input polygons and the operation that is carried out on them.

***Compatibility**: introduced in ARCHICAD 21:There are operations for polylines as well.*

Input polygons are identified by a name when passed to the add-on and are stored in a previously defined container.  
Result polygons are automatically named by the add-on and are stored in a second, target container.  
Input and result polygons are thus stored in different containers.

Multiple polygons, possibly with an even greater number of contours, can be created by a single operation.  
These will be administered as individual polygons in the target container.  
As a result, these polygons can be accessed in subsequent polygon operations.  
The principle is the same as with the Solid Geometry Commands (see in [the section called “Solid Geometry Commands”](solid-geometry-commands.md#SolidGeometryCommand_section "Solid Geometry Commands")).  
Input polygons must be contiguous.

A polygon is defined by several contours, each of which is an uninterrupted sequence of connected vertices.  
The first contour is the outer boundary.  
The subsequent contours must all be inside the first, they may not overlap, and they create cutouts of the first polygon.

Polylines don’t have to be closed, but can’t have multiple contours.

### <a id="idm7973179872"></a>Opening a channel

```
<a id="idm7973179872"></a>ch = INITADDONSCOPE ("PolyOperations", "", "")
```

<a id="idm7973179872"></a>Opens a channel. The return value is the ID of the opened channel.

### <a id="idm7973178624"></a>Container management

#### <a id="CreateContainer"></a>CreateContainer

<a id="idm7973178624"></a>Creates a new container.

```
<a id="idm7973178624"></a>PREPAREFUNCTION ch, "CreateContainer", "myContainer", ""
```

#### <a id="DeleteContainer"></a>DeleteContainer

<a id="idm7973178624"></a>Delete an existing container.

```
<a id="idm7973178624"></a>PREPAREFUNCTION ch, "DeleteContainer", "myContainer", ""
```

#### <a id="EmptyContainer"></a>EmptyContainer

<a id="idm7973178624"></a>Emptying an existing container.

```
<a id="idm7973178624"></a>PREPAREFUNCTION ch, "EmptyContainer", "myContainer", ""
```

#### <a id="SetSourceContainer"></a>SetSourceContainer

<a id="idm7973178624"></a>Set container as source container.

```
<a id="idm7973178624"></a>PREPAREFUNCTION ch, "SetSourceContainer", "mySourceContainer", ""
```

#### <a id="SetDestinationContainer"></a>SetDestinationContainer

<a id="idm7973178624"></a>Set container as destination container.

```
<a id="idm7973178624"></a>PREPAREFUNCTION ch, "SetDestinationContainer", "myDestinationContainer", ""
```

### <a id="idm7973173968"></a>Polygon / polyline management

The geometry can be communicated in two data formats: arrays or dictionaries. ***Compatibility**: introduced in ARCHICAD 23.*

The same exact geometry can be stored/retrieved in both ways.

#### <a id="Array"></a>Array

<a id="idm7973173968"></a>

`contourArray:` Only needed for polygons, not polylines. An array which contains the index of the last vertex of each contour in `vertArray`. Given with [“Store”](#Store), returned from [“GetContourEnds”](#GetContourEnds).

<a id="idm7973173968"></a>

`vertArray:` Array containing all vertices describing all contours of the polygon / polyline. Two-dimensional array to use with [“Store”](#Store) and [“StorePolyline”](#StorePolyline), one-dimensional (flattened two-dimensional) array returned from [“GetVertices”](#GetVertices) and [“GetPolylineVertices”](#GetPolylineVertices).

<a id="idm7973173968"></a>

`inhEdgeInfosArray:` Optional array containing information attached to edges, defined by the caller. It must contain the same number of vertices as vertArray. Given with [“Store”](#Store) and [“StorePolyline”](#StorePolyline), returned from [“GetInhEdgeInfos”](#GetInhEdgeInfos) and [“GetPolylineInhEdgeInfos”](#GetPolylineInhEdgeInfos).

#### <a id="Dictionary"></a>Dictionary

The dictionary format is more simple to handle (it can have any name, it is identified by its position in the function parameter list):

<a id="idm7973173968"></a>

`.isClosed:` (boolean) 1 – polygon or closed polyline, 0 – open polyline (the last point given as an extra edge)

<a id="idm7973173968"></a>

`.useEdgeInfo:` (boolean, optional) when set to 1, PolyOperations expects the `.edgeInfo` key, otherwise disregards it

<a id="idm7973173968"></a>

`.defaultInhEdgeInfo:` (integer, optional) corresponds to the `defaultInhEdgeInfo` parameter of [“Store”](#Store)

<a id="idm7973173968"></a>

`.contour:` (dictionary) contains data of the polygon contour, corresponding to `vertArray`

<a id="idm7973173968"></a>

`.contour.edges[n]:` (array) contains an embedded dictionary for each edge of the polygon

<a id="idm7973173968"></a>

`.contour.edges[n].type:` (integer) 0 – straight, 1 – curved (circular arc)

<a id="idm7973173968"></a>

`.contour.edges[n].begPoint:` (dictionary) an embedded dictionary for the beginning point of the edge

<a id="idm7973173968"></a>

`.contour.edges[n].begPoint.x:` (float)

<a id="idm7973173968"></a>

`.contour.edges[n].begPoint.y:` (float)

<a id="idm7973173968"></a>

`.contour.edges[n].arcAngle:` (angle) central angle of the edge curve, positive counter-clockwise, negative clockwise (not set for straight edges)

<a id="idm7973173968"></a>

`.contour.edges[n].edgeInfo:` (integer, optional) information attached to the edge

<a id="idm7973173968"></a>

`.contour.holes[m]:` (array, optional) contains data of inner holes, similar to `.contour`, only set when hole(s) exist

Some global variables use a dictionary structure that is compatible with PolyOperations (eg. `OPENING_SYMBOL_GEOMETRY.polygon2D`).

The same data format can be used for [“StoreDictPolygon”](#StoreDictPolygon) and [“StoreDictPolyline”](#StoreDictPolyline).

Polylines never have `.holes[]`, polygons are always `.isClosed = 1`

#### <a id="Store"></a>Store

<a id="idm7973173968"></a>Stores the polygon “poly1” with the given parameters in the actual source container.

```
<a id="idm7973173968"></a>PREPAREFUNCTION ch, "Store", "poly1", nVertices, nContours,
        vertArray, contourArray [, defaultInhEdgeInfo, inhEdgeInfosArray]
```

<a id="idm7973173968"></a>

`poly1:` name of the stored polygon

<a id="idm7973173968"></a>

`nVertices:` number of vertices

<a id="idm7973173968"></a>

`nContours:` number of contours

<a id="idm7973173968"></a>

`vertArray:` Array containing exactly nVertices items that describes all contours of the polygon. Two dimension array of (x, y, angle) records where x, y, and angle is real value. The angle parameter is the view-angle (deflection) in case of curved edges. This is a signed value, reflecting the orientation. Zero value means straight edge.

<a id="idm7973173968"></a>

`contourArray:` An array which contains the index of the last vertex of the i-th contour. It must have exactly nContours items.

<a id="idm7973173968"></a>

`defaultInhEdgeInfo:` One piece of inherited edge information.  
To the brand new edges (not created with split) this information will be attached in operations performed.  
This data helps tracing newly created edges after complex operations. (Optional)

<a id="idm7973173968"></a>

`inhEdgeInfosArray:` Array containing information attached to edges. It must of contain exactly nVertices integer type items.  
If an edge splits into more than one new edge in an operation, this information will be inherited without change to all new edges created.  
Can be used to store the side angles of a roof, for example. (Optional)

<a id="idm7973173968"></a>Remarks:

- <a id="idm7973173968"></a>Polygons can have holes and curved edges though these curved edges can be only circle-arcs.
- <a id="idm7973173968"></a>The polygon can link to additional data for every edge.
- <a id="idm7973173968"></a>The first vertex must be always repeated in the last for all contours.  
  So in this representation, a triangle have four vertices, where the first and the last vertex is identical.
- <a id="idm7973173968"></a>The first contour is the main contour, and it must contain the others.

#### <a id="StorePolyline"></a>StorePolyline

<a id="idm7973173968"></a>Stores the polyline “polyline1” with the given parameters in the actual source container.

```
<a id="idm7973173968"></a>PREPAREFUNCTION ch, "StorePolyline", "polyline1", nVertices,
            vertArray, [, defaultInhEdgeInfo, inhEdgeInfosArray]
```

<a id="idm7973173968"></a>

`polyline1:` name of the stored polyline

<a id="idm7973173968"></a>

`nVertices:` number of vertices

<a id="idm7973173968"></a>

`vertArray:` Array containing exactly nVertices items that describes the polyline. Two dimension array of (x, y, angle) records where x, y, and angle is real value. The angle parameter is the view-angle (deflection) in case of curved edges. This is a signed value, reflecting the orientation. Zero value means straight edge.

<a id="idm7973173968"></a>

`defaultInhEdgeInfo:` One piece of inherited edge information.  
To the brand new edges (not created with split) this information will be attached in operations performed.  
This data helps tracing newly created edges after complex operations. (Optional)

<a id="idm7973173968"></a>

`inhEdgeInfosArray:` Array containing information attached to edges. It must of contain exactly nVertices integer type items.  
If an edge splits into more than one new edge in an operation, this information will be inherited without change to all new edges created.  
Can be used to store the side angles of a roof, for example. (Optional)

<a id="idm7973173968"></a>Remarks:

- <a id="idm7973173968"></a>The polyline can link to additional data for every edge.
- <a id="idm7973173968"></a>To define a closed polyline, the last vertex coordinates has to be the same as the first. Open and closed polylines behave differently when being offset or split.

#### <a id="StoreDictPolygon"></a>StoreDictPolygon

<a id="idm7973173968"></a>Stores the polygon “poly1” described as a dictionary in the actual source container. ***Compatibility**: introduced in ARCHICAD 23.*

```
<a id="idm7973173968"></a>PREPAREFUNCTION ch, "StoreDictPolygon", "poly1", PolyOpPolygon
```

<a id="idm7973173968"></a>

`poly1:` name of the stored polygon

<a id="idm7973173968"></a>

`PolyOpPolygon:` polygon as dictionary

#### <a id="StoreDictPolyline"></a>StoreDictPolyline

<a id="idm7973173968"></a>Stores the polyline “polyline1” described as a dictionary in the actual source container. ***Compatibility**: introduced in ARCHICAD 23.*

```
<a id="idm7973173968"></a>PREPAREFUNCTION ch, "StoreDictPolyline", "polyline1", PolyOpPolyline
```

<a id="idm7973173968"></a>

`polyline1:` name of the stored polyline

<a id="idm7973173968"></a>

`PolyOpPolyline:` polyline as dictionary

#### <a id="Dispose"></a>Dispose

<a id="idm7973173968"></a>Deletes the polygon / polyline “poly1” from the container “myContainer”.

```
<a id="idm7973173968"></a>PREPAREFUNCTION ch, "Dispose", "poly1", "myContainer"
```

### <a id="idm7973162272"></a>Polygon / polyline operation settings

These commands work the same regardless whether data was given in dictionary or array format.

#### <a id="HalfPlaneParams"></a>HalfPlaneParams

<a id="idm7973162272"></a>Set the half plane in 2D to be used in the [“PolyCut”](#PolyCut) operation.

```
<a id="idm7973162272"></a>PREPAREFUNCTION ch, "HalfPlaneParams", "", ca, cb, cc
```

<a id="idm7973162272"></a>Defining inequality for the half plane: ca * x + cb * y > cc.

<a id="idm7973162272"></a>

`ca:` Coefficient of x

<a id="idm7973162272"></a>

`cb:` Coefficient of y

<a id="idm7973162272"></a>

`cc:` Constant

#### <a id="OffsetParams"></a>OffsetParams

<a id="idm7973162272"></a>Set the offset parameters used in [“OffsetEdge”](#OffsetEdge), [“ResizeContour”](#ResizeContour) and [“PolylineOffsetVectors”](#PolylineOffsetVectors) operations.

```
<a id="idm7973162272"></a>PREPAREFUNCTION ch, "OffsetParams", "", itemIdx, offsetValue
```

<a id="idm7973162272"></a>

`itemIdx:` Index of the edge to be translated for [“OffsetEdge”](#OffsetEdge) operation. Index of the resizable contour  
for [“ResizeContour”](#ResizeContour) operation. Always 1 for [“PolylineOffsetVectors”](#PolylineOffsetVectors) operation.

<a id="idm7973162272"></a>

`offsetValue:` Distance of the translation. Negative and positive offset values make the edge move inside and outside,  
respectively. If the offset is big, the neighboring vertices can be cut out.

#### <a id="MultipleEdgeOffsetParams"></a>MultipleEdgeOffsetParams

<a id="idm7973162272"></a>Set the offset parameters used in [“OffsetMultipleEdges”](#OffsetMultipleEdges) and [“PolylineOffsetVectors”](#PolylineOffsetVectors) operations.

```
<a id="idm7973162272"></a>PREPAREFUNCTION ch, "MultipleEdgeOffsetParams", "", nOffset, offsetArray
```

<a id="idm7973162272"></a>

`nOffset:` Number of edges to offset.

<a id="idm7973162272"></a>

`offsetArray:` Array containing nOffset items that describe edges to offset. Two dimensional array of (edgeIndex, offsetValue) records,  
where edgeIndex is 1-based index of the edge, offsetValue is the distance of translation.  
For open polylines, it is positive to the left, negative to the right (viewed in the direction of the edge).

#### <a id="PolylineOffsetVectors"></a>PolylineOffsetVectors

<a id="idm7973162272"></a>Set the end offset parameters used in [“OffsetPolylineWithVectors”](#OffsetPolylineWithVectors) operation. [“OffsetParams”](#OffsetParams) or [“MultipleEdgeOffsetParams”](#MultipleEdgeOffsetParams) have to be set separately.

```
<a id="idm7973162272"></a>PREPAREFUNCTION ch, "PolylineOffsetVectors", "", sx, sy, ex, ey
```

<a id="idm7973162272"></a>

`sx, sy:` Start vertex offset direction unit vector (length = 1.0 m).

<a id="idm7973162272"></a>

`ex, ey:` End vertex offset direction unit vector (length = 1.0 m).

### <a id="idm7973155104"></a>Polygon / polyline operations

These commands work the same regardless whether data was given in dictionary or array format.

<a id="idm7973155104"></a>In the following polygon operations the “poly1”, “poly2” source polygons and “polyline1” source polyline are located in the source container.  
The resulting polygons / polylines are stored in the destination container with an unique name started with “resPolygonID” or “resPolylineID”,  
where “ID” is a number. These names are generally returned in an array.

#### <a id="OP"></a>+ – /

<a id="idm7973155104"></a>Executes the “OP” operation with “poly1” and “poly2” polygons and puts the new values into the given parameters. The return value is the  
number of the generated polygons

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "poly1 OP poly2", "", resPolyIDArray)
```

<a id="idm7973155104"></a>

`OP:` can be:

`+:` Polygon addition

`-:` Polygon subtraction

`/:` Polygon intersection

<a id="idm7973155104"></a>

`resPolyIDArray:` Array of resulting polygon identifiers.

#### <a id="ClipPolyline"></a>ClipPolyline

<a id="idm7973155104"></a>Clip a polyline with a polygon

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPline = CALLFUNCTION (ch, "ClipPolyline", "polyline1 poly1", resPolyIDArray)
```

<a id="idm7973155104"></a>

`polyline1:` Name of the polyline in the source container.

<a id="idm7973155104"></a>

`poly1:` Name of the clip polygon in the source container.

<a id="idm7973155104"></a>

`resPolyIDArray:` Array of resulting polyline identifiers.

#### <a id="CopyPolygon"></a>CopyPolygon

<a id="idm7973155104"></a>Copying a polygon / polyline from the source container to the destination container

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "CopyPolygon", "poly1", resPolyIDArray)
```

#### <a id="Regularize"></a>Regularize

<a id="idm7973155104"></a>Regularizing a polygon – Making it geometrically valid.

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "Regularize", "poly1", resPolyIDArray)
```

<a id="idm7973155104"></a>A polygon is valid if

- <a id="idm7973155104"></a>Its first boundary contains all the others
- <a id="idm7973155104"></a>Is oriented correctly (the main contour is a positively oriented curve, the rest is oriented negatively)
- <a id="idm7973155104"></a>Has no self-intersections
- <a id="idm7973155104"></a>Its area is not zero
- <a id="idm7973155104"></a>Has no zero length edges

#### <a id="PolyCut"></a>PolyCut

<a id="idm7973155104"></a>Intersecting the polygon with a halfplane.

<a id="idm7973155104"></a>The halfplane must be set with a [“HalfPlaneParams”](#HalfPlaneParams) command. The result will be regularized.

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "PolyCut", "poly1", resPolyIDArray)
```

#### <a id="OffsetEdge"></a>OffsetEdge

<a id="idm7973155104"></a>Translating an edge of a polygon perpendicularly to its direction.

<a id="idm7973155104"></a>  
The edge index and translation offset must be set with an [“OffsetParams”](#OffsetParams) command. The result will be regularized.

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "OffsetEdge", "poly1", resPolyIDArray)
```

#### <a id="OffsetMultipleEdges"></a>OffsetMultipleEdges

<a id="idm7973155104"></a>Translating multiple edges of a polygon perpendicularly to its direction.

<a id="idm7973155104"></a>  
The edge indices and translation offsets must be set with an [“MultipleEdgeOffsetParams”](#MultipleEdgeOffsetParams) command. The result will be regularized.

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "OffsetMultipleEdges", "poly1", resPolyIDArray)
```

#### <a id="OffsetPolyline"></a>OffsetPolyline

<a id="idm7973155104"></a>Translating all edges of a polyline perpendicularly

<a id="idm7973155104"></a>  
The translation offset must be set with an [“OffsetParams”](#OffsetParams) command.

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPline = CALLFUNCTION (ch, "OffsetPolyline", "polyline1", resPolyIDArray)
```

#### <a id="OffsetPolylineWithVectors"></a>OffsetPolylineWithVectors

<a id="idm7973155104"></a>Translating all edges of an open polyline perpendicularly, and moving the endpoints along a vector

<a id="idm7973155104"></a>  
The translation vectors and offset must be set with [“PolylineOffsetVectors”](#PolylineOffsetVectors) and [“OffsetParams”](#OffsetParams) commands.

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPline = CALLFUNCTION (ch, "OffsetPolylineWithVectors", "polyline1", resPolyIDArray)
```

<a id="idm7973155104"></a>Gives *Input argument error* for closed polylines

#### <a id="ResizeContour"></a>ResizeContour

<a id="idm7973155104"></a>Enlarges or shrinks a contour of a polygon.

<a id="idm7973155104"></a>  
The contour index and translation offset must be set with an [“OffsetParams”](#OffsetParams) command. The result will be regularized.

```
<a id="idm7973155104"></a>dim resPolyIDArray[]
nPgon = CALLFUNCTION (ch, "ResizeContour", "poly1", resPolyIDArray)
```

#### <a id="CentreOfGravity"></a>CentreOfGravity

<a id="idm7973155104"></a>Computes the centre of gravity of a polygon. ***Compatibility**: introduced in ARCHICAD 22 update 5003*

```
<a id="idm7973155104"></a>n = CALLFUNCTION (ch, "CentreOfGravity", "poly1", x, y)
```

Returned values:

<a id="idm7973162272"></a>

`n:` 1 on success, 0 if the centre of gravity is not well-defined, eg. the polygon was self-intersecting.

<a id="idm7973162272"></a>

`x, y:` The coordinates of the centre of gravity.

### <a id="idm7973141504"></a>Get resulting polygons / polylines

#### Array

##### <a id="GetSourcePolygons"></a>GetSourcePolygons, GetSourcePolylines

<a id="idm7973141504"></a>Getting all polygon / polyline names from the actual source container.

```
<a id="idm7973141504"></a>dim resPolyIDArray[], resPolylineIDArray[]
nPgon = CALLFUNCTION (ch, "GetSourcePolygons", "", resPolyIDArray)
nPline = CALLFUNCTION (ch, "GetSourcePolylines", "", resPolylineIDArray)
```

##### <a id="GetDestinationPolygons"></a>GetDestinationPolygons, GetDestinationPolylines

<a id="idm7973141504"></a>Getting all polygon / polyline names from the actual destination container.

```
<a id="idm7973141504"></a>dim resPolyIDArray[], resPolylineIDArray[]
nPgon = CALLFUNCTION (ch, "GetDestinationPolygons", "", resPolyIDArray)
nPline = CALLFUNCTION (ch, "GetDestinationPolylines", "", resPolylineIDArray)
```

##### <a id="GetVertices"></a>GetVertices, GetPolylineVertices

<a id="idm7973141504"></a>Getting the resulting polygon / polyline vertices after any polygon operation call.

<a id="idm7973141504"></a>The polygon / polyline with name “polygonID” or “polylineID” is located in the destination container.

```
<a id="idm7973141504"></a>dim resVertices[], resPolylineVertices[]
nVertices = CALLFUNCTION (ch, "GetVertices", polygonID, resVertices)
nVertices = CALLFUNCTION (ch, "GetPolylineVertices", polylineID, resPolylineVertices)
```

##### <a id="GetContourEnds"></a>GetContourEnds

<a id="idm7973141504"></a>Getting the resulting polygon contour end indices after any polygon operation call.

<a id="idm7973141504"></a>The polygon with name “polygonID” is located in the destination container.

```
<a id="idm7973141504"></a>dim contArr[]
nContours = CALLFUNCTION (ch, "GetContourEnds", polygonID, contArr)
```

##### <a id="GetInhEdgeInfos"></a>GetInhEdgeInfos, GetPolylineInhEdgeInfos

<a id="idm7973141504"></a>Getting the resulting polygon / polyline contour information after any polygon / polyline operation call.

```
<a id="idm7973141504"></a>dim inhEdgeInfosArr[], polylineInhEdgeInfosArr[]
nEdgeInfos = CALLFUNCTION (ch, "GetInhEdgeInfos", polygonID, inhEdgeInfosArr)
nEdgeInfos = CALLFUNCTION (ch, "GetPolylineInhEdgeInfos",
                                polylineID, polylineInhEdgeInfosArr)
```

<a id="idm7973141504"></a>The polygon / polyline with name “polygonID” or “polylineID” is located in the destination container.

#### Dictionary

##### <a id="GetSourceDictPolygon"></a>GetSourceDictPolygon, GetSourceDictPolyline

Getting the source polygon / polyline as a dictionary. ***Compatibility**: introduced in ARCHICAD 23.*

The polygon / polyline with name “polygonID” or “polylineID” is located in the source container.

```
dict PolyOperationsPolygon, PolyOperationsPolyline
CALLFUNCTION (ch, "GetSourceDictPolygon", polygonID, PolyOperationsPolygon)
CALLFUNCTION (ch, "GetSourceDictPolyline", polylineID, PolyOperationsPolyline)
```

##### <a id="GetDestinationDictPolygon"></a>GetDestinationDictPolygon, GetDestinationDictPolyline

Getting the resulting polygon / polyline as a dictionary after any polygon / polyline operation call. ***Compatibility**: introduced in ARCHICAD 23.*

The polygon / polyline with name “polygonID” or “polylineID” is located in the destination container.

```
dict PolyOperationsPolygon, PolyOperationsPolyline
CALLFUNCTION (ch, "GetDestinationDictPolygon", polygonID, PolyOperationsPolygon)
CALLFUNCTION (ch, "GetDestinationDictPolyline", polylineID, PolyOperationsPolyline)
```

### <a id="idm7973135520"></a>Closing channel

<a id="idm7973135520"></a>Closes channel “ch”. Deletes all of the stored polygons / polylines.

```
<a id="idm7973135520"></a>CLOSEADDONSCOPE (ch)
```
