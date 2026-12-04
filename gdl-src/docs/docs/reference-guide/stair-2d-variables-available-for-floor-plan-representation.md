---
title: "Stair 2D variables - available for floor plan representation only"
docbook_id: Stair2DGlobals_section
---

# Stair 2D variables - available for floor plan representation only

Compatibility: introduced in Archicad 21.

## Stair grid variables

<a id="STAIR2D_FULL_TPOLYGON_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_TPOLYGON_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of tread polygon nodes</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of treads * 5 nodes for each tread (in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - coordinate x of polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - central angle of edge starting from the node (0 - straight, &gt; 0 - curved counter-clockwise, &lt; 0 - curved clockwise)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_FULL_TPOLYGON_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_TPOLYGON_FLAGS</b></td><td>array with two dimensions ([n][4]), additional data of the tread polygons, in accordance with STAIR2D_FULL_TPOLYGON_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of treads * 5 nodes for each tread (in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - index of tread
                                        </p></li><li><p>
                                            [n][2] - edge type starting from node (0 - leading, 1 - trailing, 2 - left, 3 - right, 4 - breakline, -1 - closing)
                                        </p></li><li><p>
                                            [n][3] - visibility of the edge starting from the node (1 - visible, 0 - omitted)
                                        </p></li><li><p>
                                            [n][4] - type of tread (0 - flight, 1 - landing)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_FULL_RPOLYLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_RPOLYLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of riser polyline nodes</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of risers * 2 nodes for each tread (in general):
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

<a id="STAIR2D_FULL_RPOLYLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_RPOLYLINE_FLAGS</b></td><td>array with two dimensions ([n][1]), additional data of the riser polylines, in accordance with STAIR2D_FULL_RPOLYLINE_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of risers * 2 nodes for each tread (in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - index of riser
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_FULL_BOUNDARY_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_BOUNDARY_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of stair boundary polygon nodes</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of boundary nodes (5 in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - coordinate x of polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - central angle of edge starting from the node (0 - straight, &gt; 0 - curved counter-clockwise, &lt; 0 - curved clockwise)
                                        </p></li></ul></div>
</td></tr>
</table>

The following globals are used to define the parts of the stair represented below the first breakmark.

<a id="STAIR2D_LOWER_TPOLYGON_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_LOWER_TPOLYGON_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of tread polygon nodes of lower part, similar to STAIR2D_FULL_TPOLYGON_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_LOWER_TPOLYGON_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_LOWER_TPOLYGON_FLAGS</b></td><td>array with two dimensions ([n][4]), additional data of tread polygon nodes of lower part, similar to STAIR2D_FULL_TPOLYGON_FLAGS</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_LOWER_RPOLYLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_LOWER_RPOLYLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of riser polyline nodes of lower part, similar to STAIR2D_FULL_RPOLYLINE_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_LOWER_RPOLYLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_LOWER_RPOLYLINE_FLAGS</b></td><td>array with two dimensions ([n][1]), additional data of riser polyline nodes of lower part, similar to STAIR2D_FULL_RPOLYLINE_FLAGS</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_LOWER_BOUNDARY_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_LOWER_BOUNDARY_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of stair boundary polygon nodes of lower part, similar to STAIR2D_FULL_BOUNDARY_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

The following globals are used to define the parts of the stair represented between two breakmarks.

<a id="STAIR2D_MIDDLE_TPOLYGON_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_MIDDLE_TPOLYGON_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of tread polygon nodes of middle part, similar to STAIR2D_FULL_TPOLYGON_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_MIDDLE_TPOLYGON_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_MIDDLE_TPOLYGON_FLAGS</b></td><td>array with two dimensions ([n][4]), additional data of tread polygon nodes of middle part, similar to STAIR2D_FULL_TPOLYGON_FLAGS</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_MIDDLE_RPOLYLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_MIDDLE_RPOLYLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of riser polyline nodes of middle part, similar to STAIR2D_FULL_RPOLYLINE_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_MIDDLE_RPOLYLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_MIDDLE_RPOLYLINE_FLAGS</b></td><td>array with two dimensions ([n][1]), additional data of riser polyline nodes of middle part, similar to STAIR2D_FULL_RPOLYLINE_FLAGS</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_MIDDLE_BOUNDARY_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_MIDDLE_BOUNDARY_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of stair boundary polygon nodes of middle part, similar to STAIR2D_FULL_BOUNDARY_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

The following globals are used to define the parts of the stair represented above the last breakmark.

<a id="STAIR2D_UPPER_TPOLYGON_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_UPPER_TPOLYGON_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of tread polygon nodes of upper part, similar to STAIR2D_FULL_TPOLYGON_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_UPPER_TPOLYGON_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_UPPER_TPOLYGON_FLAGS</b></td><td>array with two dimensions ([n][4]), additional data of tread polygon nodes of upper part, similar to STAIR2D_FULL_TPOLYGON_FLAGS</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_UPPER_RPOLYLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_UPPER_RPOLYLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of riser polyline nodes of upper part, similar to STAIR2D_FULL_RPOLYLINE_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_UPPER_RPOLYLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_UPPER_RPOLYLINE_FLAGS</b></td><td>array with two dimensions ([n][1]), additional data of riser polyline nodes of upper part, similar to STAIR2D_FULL_RPOLYLINE_FLAGS</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

<a id="STAIR2D_UPPER_BOUNDARY_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_UPPER_BOUNDARY_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of stair boundary polygon nodes of upper part, similar to STAIR2D_FULL_BOUNDARY_GEOM</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
</table>

## Stair walking line symbol variables

<a id="STAIR2D_FULL_WALKLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_WALKLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of stair walking line nodes, full length</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of polyline nodes for the full length of the walking line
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

<a id="STAIR2D_FULL_WALKLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_WALKLINE_FLAGS</b></td><td>array with two dimensions ([n][2]), additional data of stair walking line nodes, full length</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of polyline nodes for the full length of the walking line
                                </p>
<div>
<div><code><b>mask: </b></code>returns information about the node position</div><div><code>mask = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub></code>, where each j can be 0 or 1.
	</div>
<div><code>j<sub>1</sub>: </code>node is on trail end of first tread</div>
<div><code>j<sub>2</sub>: </code>node is on lead end of landing</div>
<div><code>j<sub>3</sub>: </code>node is on trail end of landing</div>
<div><code>j<sub>4</sub>: </code>node is on lead end of last tread</div>
</div>
<div><ul><li><p>
                                            [n][1] - location mask of the node
                                        </p></li><li><p>
                                            [n][2] - index of tread where the node is on trail end or above
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_LOWER_WALKLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_LOWER_WALKLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of stair walking line nodes, lower part (same logic as stair polygon slicing)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of polyline nodes for the lower part of the walking line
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

<a id="STAIR2D_LOWER_WALKLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_LOWER_WALKLINE_FLAGS</b></td><td>integer array with two dimensions ([n][2]), additional data of stair walking line nodes, lower part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of polyline nodes for the lower part of the walking line
                                </p>
<div>
<div><code><b>mask: </b></code>returns information about the node position</div><div><code>mask = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub></code>, where each j can be 0 or 1.
	</div>
<div><code>j<sub>1</sub>: </code>node is on trail end of first tread</div>
<div><code>j<sub>2</sub>: </code>node is on lead end of landing</div>
<div><code>j<sub>3</sub>: </code>node is on trail end of landing</div>
<div><code>j<sub>4</sub>: </code>node is on lead end of last tread</div>
</div>
<div><ul><li><p>
                                            [n][1] - location mask of the node
                                        </p></li><li><p>
                                            [n][2] - index of tread where the node is on trail end or above
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_MIDDLE_WALKLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_MIDDLE_WALKLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of stair walking line nodes, middle part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of polyline nodes for the middle part of the walking line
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

<a id="STAIR2D_MIDDLE_WALKLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_MIDDLE_WALKLINE_FLAGS</b></td><td>integer array with two dimensions ([n][2]), additional data of stair walking line nodes, middle part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of polyline nodes for the middle part of the walking line
                                </p>
<div>
<div><code><b>mask: </b></code>returns information about the node position</div><div><code>mask = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub></code>, where each j can be 0 or 1.
	</div>
<div><code>j<sub>1</sub>: </code>node is on trail end of first tread</div>
<div><code>j<sub>2</sub>: </code>node is on lead end of landing</div>
<div><code>j<sub>3</sub>: </code>node is on trail end of landing</div>
<div><code>j<sub>4</sub>: </code>node is on lead end of last tread</div>
</div>
<div><ul><li><p>
                                            [n][1] - location mask of the node
                                        </p></li><li><p>
                                            [n][2] - index of tread where the node is on trail end or above
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_UPPER_WALKLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_UPPER_WALKLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of stair walking line nodes, upper part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of polyline nodes for the upper part of the walking line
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

<a id="STAIR2D_UPPER_WALKLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_UPPER_WALKLINE_FLAGS</b></td><td>array with two dimensions ([n][2]), additional data of stair walking line nodes, upper part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of polyline nodes for the upper part of the walking line
                                </p>
<div>
<div><code><b>mask: </b></code>returns information about the node position</div><div><code>mask = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub></code>, where each j can be 0 or 1.
	</div>
<div><code>j<sub>1</sub>: </code>node is on trail end of first tread</div>
<div><code>j<sub>2</sub>: </code>node is on lead end of landing</div>
<div><code>j<sub>3</sub>: </code>node is on trail end of landing</div>
<div><code>j<sub>4</sub>: </code>node is on lead end of last tread</div>
</div>
<div><ul><li><p>
                                            [n][1] - location mask of the node
                                        </p></li><li><p>
                                            [n][2] - index of tread where the node is on trail end or above
                                        </p></li></ul></div>
</td></tr>
</table>

## Stair break mark symbol variables

<a id="STAIR2D_BREAKMARK_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_BREAKMARK_GEOM</b></td><td>array with two dimensions ([n][9]), data of breakmark polyline nodes</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of breakmarks * 9 nodes-data for each breakmark (maximum number of displayed breakmarks is 4):
                                </p>
<div><ul><li><p>
                                            [n][1] - coordinate x of polyline start measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of polyline start measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - coordinate x of polyline end measured from stair origin
                                        </p></li><li><p>
                                            [n][4] - coordinate y of polyline end measured from stair origin
                                        </p></li><li><p>
                                            [n][5] - break mark angle calculated from the perpendicular of the walking line, in degrees (value updates with editing). See also STAIR2D_BREAKMARK_ANGLE.
                                        </p></li><li><p>
                                            [n][6] - coordinate x of start extension measured from stair origin
                                            <span>Compatibility: introduced in Archicad 22.</span>
</p></li><li><p>
                                            [n][7] - coordinate y of start extension measured from stair origin
                                            <span>Compatibility: introduced in Archicad 22.</span>
</p></li><li><p>
                                            [n][8] - coordinate x of end extension measured from stair origin
                                            <span>Compatibility: introduced in Archicad 22.</span>
</p></li><li><p>
                                            [n][9] - coordinate y of end extension measured from stair origin
                                            <span>Compatibility: introduced in Archicad 22.</span>
</p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_BREAKMARK_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_BREAKMARK_FLAGS</b></td><td>integer array with two dimensions ([n][1]), additional data for breakmark polyline visibility</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of breakmarks visible in the current settings (maximum 4)
                                </p>
<div>
<div><code><b>Attribute Set Index: </b></code></div>
<div><code>1: </code>break mark visible,</div>
<div><code>2: </code>break mark hidden</div>
</div>
</td></tr>
</table>

<a id="STAIR2D_BREAKMARK_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_BREAKMARK_ANGLE</b></td><td>break mark angle in degrees (Real type value) as set in the Stair Settings dialog. Keeps the preset value even if the break mark is edited.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

## Rise and Run description variables

<a id="STAIR2D_DESCRIPTION_POSITION_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_DESCRIPTION_POSITION</b></td><td>array with two dimensions ([n][4]), containing information about the position and direction of the Description text</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div>
<div><code><b>n: </b></code>position definition:</div>
<div><code>1: </code>center of first flight,</div>
<div><code>2: </code>center of first landing,</div>
<div><code>3: </code>center of last flight,</div>
<div><code>4: </code>center of last landing,</div>
<div><code>5: </code>center of stair.</div>
</div>
<div><ul><li><p>
                                            [n][1] - coordinate x of description position measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of description position measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - walking line normal vector x coordinate in description position
                                        </p></li><li><p>
                                            [n][4] - walking line normal vector y coordinate in description position
                                        </p></li></ul></div>
</td></tr>
</table>

## Stair draining 2D variables

No slicing with breakmarks is present in the geometry of the following globals.

<a id="STAIR2D_EXT_TPOLYGON_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_EXT_TPOLYGON_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of extended tread polygon nodes (including draining). Similar structure as STAIR2D_FULL_TPOLYGON_GEOM.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of treads * 5 nodes for each tread (in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - coordinate x of extended tread polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of extended tread polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - central angle of edge starting from the node (0 - straight, &gt; 0 - curved counter-clockwise, &lt; 0 - curved clockwise)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_EXT_TPOLYGON_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_EXT_TPOLYGON_FLAGS</b></td><td>array with two dimensions ([n][4]), additional data of the tread extended polygons, in accordance with STAIR2D_EXT_TPOLYGON_GEOM. Similar structure as STAIR2D_FULL_TPOLYGON_FLAGS.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of treads * 5 nodes for each tread (in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - index of tread
                                        </p></li><li><p>
                                            [n][2] - edge type starting from node (0 - leading, 1 - trailing, 2 - left, 3 - right, -1 - closing)
                                        </p></li><li><p>
                                            [n][3] - visibility of the edge starting from the node (1 - visible, 0 - omitted)
                                        </p></li><li><p>
                                            [n][4] - type of tread (0 - flight, 1 - landing)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_EXT_RPOLYLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_EXT_RPOLYLINE_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of extended riser polyline nodes (including draining). Similar structure as STAIR2D_FULL_RPOLYLINE_GEOM.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of risers * 2 nodes for each tread (in general):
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

<a id="STAIR2D_EXT_RPOLYLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_EXT_RPOLYLINE_FLAGS</b></td><td>array with two dimensions ([n][1]), additional data of the riser polylines, in accordance with STAIR2D_EXT_RPOLYLINE_GEOM. Similar structure as STAIR2D_FULL_RPOLYLINE_FLAGS.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of risers * 2 nodes for each tread (in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - index of riser
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_DRAIN_TPOLYGON_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_DRAIN_TPOLYGON_GEOM</b></td><td>array with two dimensions ([n][3]), data triplets of drain polygon nodes. Similar structure as STAIR2D_FULL_TPOLYGON_GEOM.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of treads * 5 nodes for each tread (in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - coordinate x of extended tread polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of extended tread polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - central angle of edge starting from the node (0 - straight, &gt; 0 - curved counter-clockwise, &lt; 0 - curved clockwise)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_DRAIN_TPOLYGON_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_DRAIN_TPOLYGON_FLAGS</b></td><td>array with two dimensions ([n][4]), additional data of the drain polygons, in accordance with STAIR2D_DRAIN_TPOLYGON_GEOM. Similar structure as STAIR2D_FULL_TPOLYGON_FLAGS.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    n = number of treads * 5 nodes for each tread (in general):
                                </p>
<div><ul><li><p>
                                            [n][1] - index of tread
                                        </p></li><li><p>
                                            [n][2] - edge type starting from node
                                        </p><div><ul><li><p>
                                                    0 - leading
                                                </p></li><li><p>
                                                    1 - trailing
                                                </p></li><li><p>
                                                    2 - left (+100 - draining side left, +200 - draining side left and "Stepped" type)
                                                </p></li><li><p>
                                                    3 - right (+100 - draining side right, +200 - draining side right and "Stepped" type)
                                                </p></li><li><p>
                                                    -1 - closing
                                                </p></li></ul></div></li><li><p>
                                            [n][3] - visibility of the edge starting from the node (1 - visible, 0 - omitted)
                                        </p></li><li><p>
                                            [n][4] - type of tread (0 - flight, 1 - landing)
                                        </p></li></ul></div>
</td></tr>
</table>

## Stair structure 2D variables - Beam Structures

<a id="STAIR2D_POLYLINES_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_POLYLINES_GEOM</b></td><td>array with two dimensions ([n][3]), where n is the number of structure polyline nodes of the current flight/landing in 2D, contains geometric data of the polyline nodes derived from the stair boundary: left boundary line, right boundary line and centerline.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n][1] - coordinate x of structure polyline node measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of structure polyline node measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - central angle of edge starting from the node (0 - straight, &gt; 0 - curved counter-clockwise, &lt; 0 - curved clockwise)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_POLYLINES_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_POLYLINES_FLAGS</b></td><td>array with two dimensions ([n][1]), where n is the number of structure polyline nodes of the current flight/landing in 2D, contains group data of the polyline nodes.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n][1] - position flags, point n belongs to: 0 - left boundary, 1 - right boundary, 2 - center line
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_STRUCT_ATTRIBUTES_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_STRUCT_ATTRIBUTES</b></td><td>array with two dimensions ([2][7]), containing attributes settings of the visible ([1][n]) and invisible ([2][n]) parts of the structure.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0, 0, 0, 0, 0, 0, 0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n][1] - boundary line type index
                                        </p></li><li><p>
                                            [n][2] - boundary pen index
                                        </p></li><li><p>
                                            [n][3] - symbol fill type
                                        </p></li><li><p>
                                            [n][4] - symbol fill pen
                                        </p></li><li><p>
                                            [n][5] - symbol fill background pen
                                        </p></li><li><p>
                                            [n][6] - symbol fill ON/OFF boolean control for Custom display only (STAIR2D_CUSTOMDISPLAY = 1)
                                        </p></li><li><p>
                                            [n][7] - symbol part enable ON/OFF boolean control for Custom display only (STAIR2D_CUSTOMDISPLAY = 1).
                                        </p></li></ul></div>
</td></tr>
</table>

## Stair structure 2D variables - Monolithic Structure

Compatibility: introduced in Archicad 22.

These globals are filled with values with respect to actual Floor Plan/Reflected Ceiling Plan View.

<a id="STAIR2D_FULL_SPOLYGON_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_SPOLYGON_GEOM</b></td><td>array with two dimensions ([n][3]), containing sub-polygons of the stair 2D projection.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n][1] - coordinate x of structure polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][2] - coordinate y of structure polygon node measured from stair origin
                                        </p></li><li><p>
                                            [n][3] - central angle of edge starting from the node (0 - straight, &gt; 0 - curved counter-clockwise, &lt; 0 - curved clockwise)
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_FULL_SPOLYGON_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_SPOLYGON_FLAGS</b></td><td>array with two dimensions ([n][2]), where n is the number of polygon nodes.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n][1] - index of sub-polygon
                                        </p></li><li><p>
                                            [n][2] - type of sub-polygon
                                            </p><div><ul><li><p>
                                                        1: Flight boundary - without connection
                                                    </p></li><li><p>
                                                        2: Flight boundary - with connection
                                                    </p></li><li><p>
                                                        3: Landing boundary - without connection
                                                    </p></li><li><p>
                                                        4: Landing boundary - with connection
                                                    </p></li><li><p>
                                                        5: Connection
                                                    </p></li><li><p>
                                                        6: Draining
                                                    </p></li></ul></div><p>
</p></li><li><p>
                                            [n][3] - type of sub-polygon edge
                                            </p><div><ul><li><p>
                                                        -1: closing point (next point is new sub-polygon)
                                                    </p></li><li><p>
                                                        0: invisible edge (only bounds area)
                                                    </p></li><li><p>
                                                        1: visible monolith edge (visible or hidden attribute set by STAIR2D_VISIBILITY)
                                                    </p></li><li><p>
                                                        2: visible connection edge (visible or hidden attribute set by STAIR2D_VISIBILITY)
                                                    </p></li><li><p>
                                                        3: visible connection detail edge (visible or hidden attribute set by STAIR2D_VISIBILITY)
                                                    </p></li></ul></div><p>
                                            A sub-polygon of type Connection can have mixed monolith and connection edges.
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_FULL_SPOLYLINE_GEOM_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_SPOLYLINE_GEOM</b></td><td>array with two dimensions ([n][2]), containing edges within the boundary.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [2*i][1] - coordinate x of starting node measured from stair origin
                                        </p></li><li><p>
                                            [2*i][2] - coordinate y of starting node measured from stair origin
                                        </p></li><li><p>
                                            [2*i + 1][1] - coordinate x of end node measured from stair origin
                                        </p></li><li><p>
                                            [2*i + 1][2] - coordinate y of end node measured from stair origin
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_FULL_SPOLYLINE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_FULL_SPOLYLINE_FLAGS</b></td><td>array with one dimension [n], where n is the number of nodes in STAIR2D_FULL_SPOLYLINE_GEOM.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n] - type of edge
                                            </p><div><ul><li><p>
                                                        1: Going, cut with drain
                                                    </p></li><li><p>
                                                        2: Going, full
                                                    </p></li><li><p>
                                                        3: Going Nosing (slanted risers), cut with drain
                                                    </p></li><li><p>
                                                        4: Going Nosing (slanted risers), full
                                                    </p></li><li><p>
                                                        5: Landing Line, cut with drain
                                                    </p></li><li><p>
                                                        6: Landing Line, full
                                                    </p></li><li><p>
                                                        7: Connection
                                                    </p></li><li><p>
                                                        8: Connection Detail
                                                    </p></li><li><p>
                                                        9: Draining (stepped draining)
                                                    </p></li><li><p>
                                                        10: Draining Nosing (draining with slanted steps)
                                                    </p></li></ul></div><p>
</p></li></ul></div>
</td></tr>
</table>

<a id="STAIR2D_MONOLITH_ATTRIBUTES_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_MONOLITH_ATTRIBUTES</b></td><td>array with two dimensions ([2][23]), containing attributes and visibility settings of the visible ([1][n]) and invisible ([2][n]) parts of the monolithic structure.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [n][1] - Structure visibility (bool)
                                        </p></li><li><p>
                                            [n][2] - Draining visibility (bool)
                                        </p></li><li><p>
                                            [n][3] - Contour line type
                                        </p></li><li><p>
                                            [n][4] - Contour line pen
                                        </p></li><li><p>
                                            [n][5] - Structure Going visibility (bool)
                                        </p></li><li><p>
                                            [n][6] - Landing Line visibility (bool)
                                        </p></li><li><p>
                                            [n][7] - Going Line Type
                                        </p></li><li><p>
                                            [n][8] - Going Line Pen
                                        </p></li><li><p>
                                            [n][9] - Structure Going Nosing visibility (bool)
                                        </p></li><li><p>
                                            [n][10] - Going Nosing line type
                                        </p></li><li><p>
                                            [n][11] - Going Nosing line pen
                                        </p></li><li><p>
                                            [n][12] - Connection visibility (bool)
                                        </p></li><li><p>
                                            [n][13] - Connection line type
                                        </p></li><li><p>
                                            [n][14] - Connection line pen
                                        </p></li><li><p>
                                            [n][15] - Connection Detail line type
                                        </p></li><li><p>
                                            [n][16] - Connection Detail line pen
                                        </p></li><li><p>
                                            [n][17] - Draining Fill and Structure Fill visibility (bool)
                                        </p></li><li><p>
                                            [n][18] - Structure fill type
                                        </p></li><li><p>
                                            [n][19] - Structure fill pen
                                        </p></li><li><p>
                                            [n][20] - Structure fill background pen
                                        </p></li><li><p>
                                            [n][21] - Draining fill type
                                        </p></li><li><p>
                                            [n][22] - Draining fill pen
                                        </p></li><li><p>
                                            [n][23] - Draining fill background pen
                                        </p></li></ul></div>
</td></tr>
</table>

## General 2D related variables

<a id="STAIR2D_CURRSTORY_LOCATION_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_CURRSTORY_LOCATION</b></td><td>information about the current story visibility of the stair</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<div>
<div><code><b>values: </b></code></div>
<div><code>1: </code>below relevant story,</div>
<div><code>2: </code>first relevant story,</div>
<div><code>3: </code>inter-relevant story,</div>
<div><code>4: </code>top-last relevant story,</div>
<div><code>5: </code>above relevant story.</div>
</div>
</td></tr>
</table>

<a id="STAIR2D_LAYOUT_TYPES_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_LAYOUT_TYPES[5]</b></td><td>array with one dimension ([5]), information about the display layout types of the stair according to STAIR2D_CURRSTORY_LOCATION</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                            [1] - below relevant story layout setting
                                        </p></li><li><p>
                                            [2] - first relevant story layout setting
                                        </p></li><li><p>
                                            [3] - inter-relevant story layout setting
                                        </p></li><li><p>
                                            [4] - top-last relevant story layout setting
                                        </p></li><li><p>
                                            [5] - above relevant story layout setting
                                        </p></li></ul></div>
<div>
<div><code><b>Layout setting values: </b></code></div>
<div><code>0: </code>invalid</div>
<div><code>1: </code>With Break Mark: Visible - Hidden</div>
<div><code>2: </code>No Break Mark: Visible</div>
<div><code>3: </code>Below Break Mark: Visible</div>
<div><code>4: </code>Above Break Mark: Visible</div>
<div><code>7: </code>No Break Mark: Hidden</div>
<div><code>8: </code>Above Break Mark: Hidden</div>
<div><code>9: </code>Below Break Mark: Hidden</div>
<div><code>13: </code>With Break Mark: All Visible</div>
<div><code>14: </code>With Break Mark: Hidden - Visible</div>
<div><code>5: </code>Multistory 2D: Visible Inbetween Break Marks</div>
<div><code>6: </code>Multistory 2D: Hidden - Visible - Hidden</div>
<div><code>10: </code>Multistory 2D: All Visible</div>
<div><code>11: </code>Multistory 2D: Hidden - Visible - None</div>
<div><code>12: </code>Multistory 2D: None - Visible - Hidden</div>
</div>
</td></tr>
</table>

<a id="STAIR2D_VISIBILITY_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_VISIBILITY</b></td><td>type of the active attribute set of the current drawing</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                    Usable in connection with Grid and Tread 2D symbol only.
                                </p>
<div>
<div><code><b>values: </b></code></div>
<div><code>1: </code>'Visible' attribute set is in effect</div>
<div><code>0: </code>'Hidden' attribute set is in effect</div>
</div>
</td></tr>
</table>

<a id="STAIR2D_CUSTOMDISPLAY_gdlglobal"></a>

<table>
<tr><td><b>STAIR2D_CUSTOMDISPLAY</b></td><td>contains information about the model view settings of the stair</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<div>
<div><code><b>values: </b></code></div>
<div><code>0: </code>stair is displayed according to Model View Option settings</div>
<div><code>1: </code>stair is displayed with custom settings</div>
</div>
</td></tr>
</table>

<a id="STAIR_START_WITH_RISER_gdlglobal"></a>

<table>
<tr><td><b>STAIR_START_WITH_RISER</b></td><td>Boolean telling whether the stair starts with a riser.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="STAIR_END_WITH_RISER_gdlglobal"></a>

<table>
<tr><td><b>STAIR_END_WITH_RISER</b></td><td>Boolean telling whether the stair ends with a riser.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="STAIR_TREAD_EXIST_gdlglobal"></a>

<table>
<tr><td><b>STAIR_TREAD_EXIST</b></td><td>Boolean array ([2]) telling whether the stair has a Tread component.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<p>
                                    Treads customized in Edit mode do not have effect on these values.
                                </p>
<div><ul><li><p>
                                            [1] - on Flight
                                        </p></li><li><p>
                                            [2] - on Landing
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR_RISER_EXIST_gdlglobal"></a>

<table>
<tr><td><b>STAIR_RISER_EXIST</b></td><td>Boolean array ([2]) telling whether the stair has a Riser component.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<p>
                                    Risers customized in Edit mode do not have effect on these values.
                                </p>
<div><ul><li><p>
                                            [1] - on Flight
                                        </p></li><li><p>
                                            [2] - on Landing
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR_NOSING_EXIST_gdlglobal"></a>

<table>
<tr><td><b>STAIR_NOSING_EXIST</b></td><td>Boolean array ([2]) telling whether the stair has a Tread nosing (length &gt; 0) set.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<p>
                                    Treads customized in Edit mode do not have effect on these values.
                                </p>
<div><ul><li><p>
                                            [1] - on Flight
                                        </p></li><li><p>
                                            [2] - on Landing
                                        </p></li></ul></div>
</td></tr>
</table>
