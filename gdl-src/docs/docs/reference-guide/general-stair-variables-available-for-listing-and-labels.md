---
title: "General stair variables - available for listing and labels"
docbook_id: StairGlobalsGeneral_section
---

# General stair variables - available for listing and labels

Compatibility: introduced in Archicad 21.

<a id="STAIR_AREA_gdlglobal"></a>

<table>
<tr><td><b>STAIR_AREA</b></td><td>projected 2D area of the stair</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_BREAKMARK_GEOMETRY_gdlglobal"></a>

<table>
<tr><td><b>STAIR_BREAKMARK_GEOMETRY</b></td><td>geometry of the breakmarks</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>{}</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
<div><ul><li><p>
<code>.breakMarks[m]</code>: (array) All shown breakmarks' geometry. The array size depends on the Floor Plan Display Layout of the Stair.
                                    </p></li><li><p>
<code>.breakMarks[m].isVisible</code>: (boolean) Visibility attribute of the part of the stair that this break mark cuts.
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D{}</code>: (dictionary) 2D polyline in the project coordinate system. Contains only the part between the stair's boundaries (without the extensions). The same data format as <a href="../polygon-operations-extension/#PolygonOperationsExtension_PolyManagementDict_section">PolyOperations</a> polylines, it can be sent directly to <a href="../polygon-operations-extension/#PolygonOperationsExtension_StoreDictPolyline_section">"StoreDictPolyline"</a>.
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D.isClosed</code>: (boolean) 1 - closed polyline,  0 - open polyline (the last point given as an extra edge). Breakmarks are always open polylines.
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D.contour{}</code>: (dictionary) contains data of the polyline
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D.contour.edges[n]</code>: (array) contains an embedded dictionary for each edge of the polyline.
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D.contour.edges[n].type</code>: (integer) 0 - straight, 1 - curved (circular arc)
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D.contour.edges[n].begPoint{}</code>: (dictionary) an embedded dictionary for the 2D coordinates of the beginning point of the edge
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D.contour.edges[n].begPoint.x</code>: (float)
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D.contour.edges[n].begPoint.y</code>: (float)
                                    </p></li><li><p>
<code>.breakMarks[m].polyline2D.contour.edges[n].arcAngle</code>: (angle) central angle of the edge curve, positive counter-clockwise, negative clockwise (not set for straight edges)
                                    </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>STAIR_VOLUME</b></td><td>area of the stair including all 3D parts</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>STAIR_HEIGHT</b></td><td>difference between maximum and minimum of Z coordinates</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_WALKLINE_LENGTH_gdlglobal"></a>

<table>
<tr><td><b>STAIR_WALKLINE_LENGTH</b></td><td>projected 2D length of the stair's walking line</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_DEFAULT_WIDTH_gdlglobal"></a>

<table>
<tr><td><b>STAIR_DEFAULT_WIDTH</b></td><td>default width of stair (as set in the Stair Default Settings/Geometry and Positioning panel)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_DEFAULT_GOING_DEPTH_gdlglobal"></a>

<table>
<tr><td><b>STAIR_DEFAULT_GOING_DEPTH</b></td><td>default depth of going (as set in the Stair Default Settings/Geometry and Positioning panel)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_DEFAULT_RISER_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>STAIR_DEFAULT_RISER_HEIGHT</b></td><td>default width of riser (as set in the Stair Default Settings/Geometry and Positioning panel)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_DEFAULT_TREAD_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_DEFAULT_TREAD_THICKNESS</b></td><td>default tread thickness of stair (as set in the Stair Default Settings/Geometry and Positioning panel)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_NR_OF_TREADS_IN_FLIGHTS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_NR_OF_TREADS_IN_FLIGHTS</b></td><td>integer array with one dimension ([n]) number of treads in each flight of the stair (n = number of flights)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_NR_OF_RISERS_IN_FLIGHTS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_NR_OF_RISERS_IN_FLIGHTS</b></td><td>integer array with one dimension ([n]) number of risers in each flight of the stair (n = number of flights)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_NR_OF_RISERS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_NR_OF_RISERS</b></td><td>number of risers regarding the whole stair</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_NR_OF_TREADS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_NR_OF_TREADS</b></td><td>number of treads regarding the whole stair</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_LANDING_NUMBER_gdlglobal"></a>

<table>
<tr><td><b>STAIR_LANDING_NUMBER</b></td><td>number of landing sections regarding the whole stair</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_STAIR_GRADIENT_gdlglobal"></a>

<table>
<tr><td><b>STAIR_STAIR_GRADIENT</b></td><td>stair inclination: the angle of the riser/going ratio in radian</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
</table>

<a id="STAIR_RULE_LIMITS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_RULE_LIMITS</b></td><td>length/angle array with two dimensions ([6][2]), collection of minimum and maximum values set in Stair Default Settings/Rules and Standards/Treads and Risers panel</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                Project Preferences setting of the visibility of these values does not affect the variable.
                            </p>
<div><ul><li><p>
                                            [1][1] - [1][2]: Riser height (R) minimum and maximum value
                                        </p></li><li><p>
                                            [2][1] - [2][2]: Going (G) minimum and maximum value
                                        </p></li><li><p>
                                            [3][1] - [3][2]: 2 Riser + 1 Going (2*R + G) minimum and maximum value
                                        </p></li><li><p>
                                            [4][1] - [4][2]: Riser / Going ratio (R / G) minimum and maximum value
                                        </p></li><li><p>
                                            [5][1] - [5][2]: Riser + Going (R + G) minimum and maximum value
                                        </p></li><li><p>
                                            [6][1] - [6][2]: Stair pitch minimum and maximum value
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="STAIR_RULE_FLAGS_gdlglobal"></a>

<table>
<tr><td><b>STAIR_RULE_FLAGS</b></td><td>boolean array with two dimensions ([6][2]), enable/disable status collection of limits in accordance with STAIR_RULE_LIMITS, set in Stair Default Settings/Rules and Standards/Treads and Risers panel</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                                Value indexes are parallel to STAIR_RULE_LIMITS. Possible values:
                            </p>
<div><ul><li><p>
                                            0 - limit option of the same index in STAIR_RULE_LIMITS is currently not used
                                        </p></li><li><p>
                                            1 - limit option of the same index in STAIR_RULE_LIMITS is currently in use
                                        </p></li></ul></div>
</td></tr>
</table>
