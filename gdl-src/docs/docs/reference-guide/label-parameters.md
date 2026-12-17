---
title: "Label parameters"
docbook_id: id8506
---

# Label parameters

<a id="LABEL_POSITION_gdlglobal"></a>

<table>
<tr><td><b>LABEL_POSITION</b></td><td>position of the label</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            array[3][2] containing the coordinates of the 3 points defining the label pointer and the starting position of the label GDL symbol.
                        </p>
<p>
<span>Compatibility: parameter and property script restrictions are introduced in Archicad 22.</span>
</p>
<p>
                            View-dependent value in case of "Fixed Angle" ON. Project-dependent in case "Label Orientation" is set to "Parallel" or "Perpendicular", and the parent element is moved, thus changing the value of the variable while not running the parameter script of the label itself (can not be stored as parameter).
                        </p>
</td></tr>
</table>

<a id="LABEL_ASSOC_ELEM_ORIENTATION_gdlglobal"></a>

<table>
<tr><td><b>LABEL_ASSOC_ELEM_ORIENTATION</b></td><td>orientation of the associated element</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                    straight elements: the direction of the reference line
                                </p></li><li><p>
                                    curved elements: the direction of the chord of the arc
                                </p></li><li><p>
                                    point-like elements: the rotation angle of the element
                                </p></li></ul></div>
<p>
<span>Compatibility: parameter and property script restrictions are introduced in Archicad 22.</span>
</p>
<p>
                            Project-dependent: the parent element can be moved, thus changing the value of the variable while not running the parameter script of the label itself (can not be stored as parameter).
                        </p>
</td></tr>
</table>

<a id="LABEL_ASSOC_ELEM_GEOMETRY_gdlglobal"></a>

<table>
<tr><td><b>LABEL_ASSOC_ELEM_GEOMETRY</b></td><td>reference line of the of the associated element</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>{}</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
<p>
                            Only valid when the associated element is a wall.
                        </p>
<div><ul><li><p>
<code>.referenceLine2D{}</code>: (dictionary) 2D reference line in the project coordinate system. Basic walls with Polygonal Geometry Method can have multiple edges. The same data format as <a href="../polygon-operations-extension/#PolygonOperationsExtension_PolyManagementDict_section">PolyOperations</a> polylines, it can be sent directly to <a href="../polygon-operations-extension/#PolygonOperationsExtension_StoreDictPolyline_section">"StoreDictPolyline"</a>.
                                </p></li><li><p>
<code>.referenceLine2D.isClosed</code>: (boolean) 1 - closed polyline,  0 - open polyline (the last point given as an extra edge). Reference lines are always open polylines.
                                </p></li><li><p>
<code>.referenceLine2D.contour{}</code>: (dictionary) contains data of the polyline
                                </p></li><li><p>
<code>.referenceLine2D.contour.edges[n]</code>: (array) contains an embedded dictionary for each edge of the polyline.
                                </p></li><li><p>
<code>.referenceLine2D.contour.edges[n].type</code>: (integer) 0 - straight, 1 - curved (circular arc)
                                </p></li><li><p>
<code>.referenceLine2D.contour.edges[n].begPoint{}</code>: (dictionary) an embedded dictionary for the 2D coordinates of the beginning point of the edge
                                </p></li><li><p>
<code>.referenceLine2D.contour.edges[n].begPoint.x</code>: (float)
                                </p></li><li><p>
<code>.referenceLine2D.contour.edges[n].begPoint.y</code>: (float)
                                </p></li><li><p>
<code>.referenceLine2D.contour.edges[n].arcAngle</code>: (angle) central angle of the edge curve, positive counter-clockwise, negative clockwise (not set for straight edges)
                                </p></li></ul></div>
</td></tr>
</table>

<a id="LABEL_ROTANGLE_gdlglobal"></a>

<table>
<tr><td><b>LABEL_ROTANGLE</b></td><td>absolute rotation angle data for GDL symbol type labels</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            The angle is calculated according to Label Orientation, Fixed Angle, and readability settings.
                        </p>
<p>
<span>Compatibility: parameter and property script restrictions are introduced in Archicad 22.</span>
</p>
<p>
                            View-dependent value in case of "Fixed Angle" ON. Project-dependent in case "Label Orientation" is set to "Parallel" or "Perpendicular": the parent element can be moved, thus changing the value of the variable.
                        </p>
</td></tr>
</table>

<a id="LABEL_ARROWHEAD_PEN_gdlglobal"></a>

<table>
<tr><td><b>LABEL_ARROWHEAD_PEN</b></td><td>pen of the arrowhead</td></tr>
</table>

<a id="LABEL_HAS_POINTER_gdlglobal"></a>

<table>
<tr><td><b>LABEL_HAS_POINTER</b></td><td>Boolean</td></tr>
<tr><td colspan="2">
<p>
                            1 - "Add/Remove Pointer" is checked on "Label Settings/Pointer" panel, 0 otherwise.
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar, reverse-working global variable "LABEL_CUSTOM_ARROW" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>
