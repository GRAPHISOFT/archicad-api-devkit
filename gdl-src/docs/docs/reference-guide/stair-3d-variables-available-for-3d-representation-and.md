---
title: "Stair 3D variables - available for 3D representation (and connecting viewpoints) only"
docbook_id: Stair3DGlobals_section
---

# Stair 3D variables - available for 3D representation (and connecting viewpoints) only

Compatibility: introduced in Archicad 21.

## Stair riser 3D variables

<a id="RISER_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>RISER_HEIGHT</b></td><td>3D height value of the selected riser</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="RISER_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>RISER_THICKNESS</b></td><td>3D thickness value of the selected riser</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_RISER_GEOMETRY_gdlglobal"></a>

<table>
<tr><td><b>STAIR_RISER_GEOMETRY</b></td><td>array with two dimensions ([n][3]), data triplets of stair riser polyline path nodes</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of nodes of the riser polyline path:
                                </p>
<div><ul><li><p>
                                            [n][1] - coordinate x of polyline node measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of polyline node measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - central angle of edge starting from the node (0 - straight, &gt; 0 - curved counter-clockwise, &lt; 0 - curved clockwise)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="RISER_CUT_gdlglobal"></a>

<table>
<tr><td><b>RISER_CUT</b></td><td>array with two dimensions ([2][2]), contains data of starting and closing points of the ideal TUBE (modeling the riser in 3D)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    The display segmentation of the tube does not affect the value of this variable. To achieve a correct model in all cases, this global can be used to calculate the actual starting and closing points of the tube following the segmented arc.
                                </p>
<div><ul><li><p>
                                            [1][1] - coordinate x of starting node measured from stair origin
                                        </p></li><li><p>
                                            [1][2] - coordinate y of starting node measured from stair origin
                                        </p></li><li><p>
                                            [2][1] - coordinate x of closing node measured from stair origin
                                        </p></li><li><p>
                                            [2][2] - coordinate y of closing node measured from stair origin
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="RISER_SLANT_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>RISER_SLANT_ANGLE</b></td><td>slant angle of the selected riser</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    In case Slanting is set to 0, the value of this global is 90 degrees.
                                </p>
</td></tr>
</table>

## Stair tread 2D-3D variables

<a id="TREAD_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>TREAD_THICKNESS</b></td><td>3D thickness value of the selected tread</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_TREAD_GEOMETRY_gdlglobal"></a>

<table>
<tr><td><b>STAIR_TREAD_GEOMETRY</b></td><td>array with two dimensions ([n][3]), data triplets of stair tread polygon nodes</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of nodes of the tread polygon:
                                </p>
<div><ul><li><p>
                                            [n][1] - coordinate x of node measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of node measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - central angle of edge starting from the node (0 - straight, &gt; 0 - curved counter-clockwise, &lt; 0 - curved clockwise)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR_TREAD_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_TREAD_FLAGS</b></td><td>array with two dimensions ([n][1]), additional data of the tread polygon edges (starting from nodes), in accordance with STAIR_TREAD_GEOMETRY</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of nodes of the tread polygon:
                                </p>
<div><ul><li><p>
                                            [n][1] - flag of the nth edge of the polygon
                                        </p></li></ul></div>
<div>
<div><code><b>flags: </b></code></div>
<div><code>0: </code>lead edge of tread polygon</div>
<div><code>1: </code>trail edge of tread polygon</div>
<div><code>2: </code>left edge of tread polygon</div>
<div><code>3: </code>right edge of tread polygon</div>
<div><code>-1: </code>closing node of tread polygon</div>
</div>
</td></tr>
</table>

<a id="TREAD_LOWER_RISER_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>TREAD_LOWER_RISER_THICKNESS</b></td><td>thickness of the riser below the current tread (measured between grid and structure)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="TREAD_LOWER_RISER_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>TREAD_LOWER_RISER_HEIGHT</b></td><td>height of the riser below the current tread (measured between the bottom plane of the current tread and the upper plane of the previous tread)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="TREAD_LOWER_RISER_SLANT_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>TREAD_LOWER_RISER_SLANT_ANGLE</b></td><td>slant angle of the riser below the current tread in degrees (is Slanting = 0, the value is 90 degrees)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="TREAD_UPPER_RISER_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>TREAD_UPPER_RISER_THICKNESS</b></td><td>thickness of the riser above the current tread (measured between grid and structure)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="TREAD_UPPER_RISER_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>TREAD_UPPER_RISER_HEIGHT</b></td><td>height of the riser above the current tread (measured between the top plane of the current tread and the bottom plane of the following tread)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="TREAD_UPPER_RISER_SLANT_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>TREAD_UPPER_RISER_SLANT_ANGLE</b></td><td>slant angle of the riser above the current tread in degrees (is Slanting = 0, the value is 90 degrees)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="TREAD_NOSING_METHOD_gdlglobal"></a>

<table>
<tr><td><b>TREAD_NOSING_METHOD</b></td><td>information about the nosing method of the current tread, as set on the Stair Settings dialog</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<div>
<div><code><b>values: </b></code></div>
<div><code>1: </code>nosing by value length</div>
<div><code>2: </code>nosing by slanting length</div>
</div>
</td></tr>
</table>

<a id="TREAD_NOSING_gdlglobal"></a>

<table>
<tr><td><b>TREAD_NOSING</b></td><td>contains tread nosing depth value of the selected tread (horizontal offset, as set on the Stair Settings dialog), in case TREAD_NOSING_METHOD = 1 (nosing by value length)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="TREAD_NOSING_BY_SLANTING_gdlglobal"></a>

<table>
<tr><td><b>TREAD_NOSING_BY_SLANTING</b></td><td>contains tread nosing length value (vertical offset to control riser intersection point, as set on the Stair Settings dialog), in case TREAD_NOSING_METHOD = 2 (nosing by slanting length)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

## Stair structure variables

<a id="STAIR_STRUCTURE_GEOMETRY_gdlglobal"></a>

<table>
<tr><td><b>STAIR_STRUCTURE_GEOMETRY</b></td><td>array with two dimensions ([n][14]), where n is the number of structure polygons points of the current flight/landing.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n][1] - coordinate x of structure polygon node n, measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of structure polygon node n, measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - coordinate z of structure polygon node n, measured from stair origin
                                        </p></li><li><p>
                                            [n][4] - central angle in degrees of the edge starting from node n (0 - straight edge, &lt; 0 - arc, counter-clockwise, &gt; 0 - arc, clockwise)
                                        </p></li><li><p>
                                            [n][5] - riser slant angle of the edge starting from node n. In case of leading edge, the angle belongs to the riser below the polygon. In case of trailing edge, the angle belongs to the riser above the polygon. Contains 0 for all other edge categories.
                                        </p></li><li><p>
                                            [n][6] - height of the riser below the structure polygon (returns 0 in case there is no riser, or if the polygon is a connection polygon)
                                        </p></li><li><p>
                                            [n][7] - height of the riser above the structure polygon (returns 0 in case there is no riser, or if the polygon is a connection polygon)
                                        </p></li><li><p>
                                            [n][8] - thickness of the tread of the structure polygon (returns 0 if the polygon is a connection polygon)
                                        </p></li><li><p>
                                            [n][9] - thickness of the gap below the tread of the structure polygon (returns 0 if the polygon is a connection polygon)
                                        </p></li><li><p>
                                            [n][10-14] - <span>Compatibility: introduced in Archicad 22.</span>
</p></li><li><p>
                                            [n][10] - Cantilevered structure height (read from its <a href="../fix-named-optional-parameters/#ac_stairStructureThickness">ac_stairStructureThickness</a> parameter) beneath the tread at this point. Zero in case of connection polygons.
                                        </p></li><li><p>
                                            [n][11] - Tread nosing at the edge starting from this point.
                                            </p><div><ul><li><p>Zero in case of connection polygons</p></li><li><p>Nosing of the tread above leading edges</p></li><li><p>Nosing of the next tread above trailing edges</p></li><li><p>Zero in case of other edges</p></li></ul></div><p>
</p></li><li><p>
                                            [n][12] - Riser thickness at the edge starting from this point.
                                            </p><div><ul><li><p>Zero in case of connection polygons</p></li><li><p>Thickness of the riser below leading edges</p></li><li><p>Thickness of the riser above trailing edges</p></li><li><p>Zero in case of other edges</p></li></ul></div><p>
</p></li><li><p>
                                            [n][13] - Riser gap thickness at the edge starting from this point.
                                            </p><div><ul><li><p>Zero in case of connection polygons</p></li><li><p>Gap thickness of the riser below leading edges</p></li><li><p>Gap thickness of the riser above trailing edges</p></li><li><p>Zero in case of other edges</p></li></ul></div><p>
</p></li><li><p>
                                            [n][14] - Cantilevered structure horizontal thickness (read from its <a href="../parameters-read-by-archicad/#ac_stairStructureHorizThick">ac_stairStructureHorizThick</a> parameter) at the edge starting from this point.
                                            </p><div><ul><li><p>Zero in case of connection polygons</p></li><li><p>Horizontal thickness of the cantilevered structure below leading edges</p></li><li><p>Horizontal thickness of the cantilevered structure above trailing edges</p></li><li><p>Zero in case of other edges</p></li></ul></div><p>
</p></li></ul></div>
</td></tr>
</table>

<a id="STAIR_STRUCTURE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_STRUCTURE_FLAGS</b></td><td>array with two dimensions ([n][3]), where n is the number of structure polygons points of the current flight/landing.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n][1] - polygon type of node n in the structure polygon: core or connection polygon
                                        </p></li><li><p>
                                            [n][2] - indicates which side node n belongs to: left or right structure polygon where the divide is the centerline of the stair: 0 - left, 1 - right
                                        </p></li><li><p>
                                            [n][3] - type of edge starting from node n. Possible values: 0 - leading edge, 1 - trailing edge, 2 - left edge, 3 - right edge, 4 - centerline edge, -1 - end edge.
                                        </p></li></ul></div>
<div>
<div><code><b>values: </b></code>indicators of node categories for [n][1]</div>
<div><code>-1: </code>No Connection (Whole Tread) Polygon: in case of landing, all points are in this category. No such value in case of flight polygons.</div>
<div><code>0: </code>No Connection (Core) Polygon: in case of landing, start-end connections may affect the geometry. In case of flight, the polygon is always complete.</div>
<div><code>1: </code>Start Connection Polygon: indicates the leftover polygon, or the enclosed polygon between core and connection polygons. Nodes necessary to define beam-path: startpoint or endpoint with boundary polygon points.</div>
<div><code>2: </code>Start Connection Position Polygon: indicates the position of the connection. This polygon is always a generic unit polygon, not part of beam-path, and only necessary for the cutting plane and end plate position.</div>
<div><code>3: </code>Start Connection Break Polygon: indicates the polygon containing the breakpoints in case of a vertical or horizontal connection. Points necessary for beam-path: startpoint or endpoint completed with boundary polygon points.</div>
<div><code>4: </code>Start Connection Direction Polygon: indicates the polygon needed to do the bisector cut in case of a bisector connection. This polygon is always a generic unit polygon, not part of beam-path, and only necessary to get the cutting plane position.</div>
<div><code>5: </code>Start Connection Extension Polygon: indicates points of beam extension to support cuttings. Points necessary for beam-path: startpoint or endpoint completed with boundary polygon points.</div>
<div><code>6: </code>Start Connection Structure Border Polygon: indicates the beam-boundary points at start. This polygon is always a generic unit polygon. Points necessary for beam-path: startpoint or endpoint.</div>
<div><code>101: </code>End Connection Polygon: indicates the leftover polygon, or the enclosed polygon between core and connection polygons. Nodes necessary to define beam-path: startpoint or endpoint with boundary polygon points.</div>
<div><code>102: </code>End Connection Position Polygon: indicates the position of the connection. This polygon is always a generic unit polygon, not part of beam-path, and only necessary for the cutting plane and end plate position.</div>
<div><code>103: </code>End Connection Break Polygon: indicates the polygon containing the breakpoints in case of a vertical or horizontal connection. Points necessary for beam-path: startpoint or endpoint completed with boundary polygon points.</div>
<div><code>104: </code>End Connection Direction Polygon: indicates the polygon needed to do the bisector cut in case of a bisector connection. This polygon is always a generic unit polygon, not part of beam-path, and only necessary to get the cutting plane position.</div>
<div><code>105: </code>End Connection Extension Polygon: indicates points of beam extension to support cuttings. Points necessary for beam-path: startpoint or endpoint completed with boundary polygon points.</div>
<div><code>106: </code>End Connection Structure Border Polygon: indicates the beam-boundary points at end. This polygon is always a generic unit polygon. Points necessary for beam-path: startpoint or endpoint.</div>
</div>
</td></tr>
</table>

<a id="STAIR_STRUCTURE_CONN_OFFSETS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_STRUCTURE_CONN_OFFSETS</b></td><td>array with two dimensions ([2][6]). Contains data of connection offset points.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [1][1] - Start connection horizontal offset (dx)
                                        </p></li><li><p>
                                            [1][2] - Start connection vertical offset (dy)
                                        </p></li><li><p>
                                            [1][3] - Start connection horizontal offset 2 (dx1)
                                        </p></li><li><p>
                                            [1][4] - Start connection vertical offset 2 (dy1)
                                        </p></li><li><p>
                                            [1][5] - Start connection horizontal offset (cx)
                                        </p></li><li><p>
                                            [1][6] - Start connection vertical offset (cy)
                                        </p></li><li><p>
                                            [2][1] - End connection horizontal offset (dx)
                                        </p></li><li><p>
                                            [2][2] - End connection vertical offset (dy)
                                        </p></li><li><p>
                                            [2][3] - End connection horizontal offset 2 (dx1)
                                        </p></li><li><p>
                                            [2][4] - End connection vertical offset 2 (dy1)
                                        </p></li><li><p>
                                            [2][5] - End connection horizontal offset (cx)
                                        </p></li><li><p>
                                            [2][6] - End connection vertical offset (cy)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR_STRUCTURE_CONN_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_STRUCTURE_CONN_FLAGS</b></td><td>array with two dimensions ([2][3]). Contains additional data of the structure connection.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [1][1] - Start connection type:  0 - vertical cut, 1 - Horizontal cut, 2 - cutout, 3 - vertical and horizontal cut, 4 - horizontal connection, 5 - horizontal connection and cutout, 6 - vertical connection, 7 - bisector, 8 - automatic.
                                        </p></li><li><p>
                                            [1][2] - Start connection role: 0 - run and start, 1 - run and landing, 2 - landing and run, 3 - run and run, 4 - run and end, 5 - landing and landing.
                                        </p></li><li><p>
                                            [1][3] - Tread or riser by start: 0 - riser by start, 1 - tread by start.
                                        </p></li><li><p>
                                            [2][1] - End connection type:  0 - vertical cut, 1 - Horizontal cut, 2 - cutout, 3 - vertical and horizontal cut, 4 - horizontal connection, 5 - horizontal connection and cutout, 6 - vertical connection, 7 - bisector, 8 - automatic.
                                        </p></li><li><p>
                                            [2][2] - End connection role: 0 - run and start, 1 - run and landing, 2 - landing and run, 3 - run and run, 4 - run and end, 5 - landing and landing.
                                        </p></li><li><p>
                                            [2][3] - Tread or riser by end: 0 - riser by end, 1 - tread by end.
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR_STRINGER_PATH_OFFSET_gdlglobal"></a>

<table>
<tr><td><b>STAIR_STRINGER_PATH_OFFSET</b></td><td>contains the value set in "Height above Treads" in Stair Settings dialog.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>
