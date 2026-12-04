---
title: Label Parameters
old_url: https://gdl.graphisoft.com/reference-guide/label-parameters/
wp_id: 1702
---

# Label Parameters

<table>
<tbody>
<tr>
<td id="LABEL_POSITION_gdlglobal"><b>LABEL_POSITION</b></td>
<td>position of the label</td>
</tr>
</tbody></table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Default</td>
<td align="center">0</td>
</tr>
</tbody>
</table>

<table>
<tr>
<td colspan="2">array[3][2] containing the coordinates of the 3 points defining the label position</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: parameter and property script restrictions are introduced in ARCHICAD 22.</i></span></td>
</tr>
<tr>
<td colspan="2">View-dependent value in case of “Fixed Angle” ON. Project-dependent in case “Label Orientation” is set to “Parallel” or “Perpendicular”, and the parent element is moved, thus changing the value of the variable while not running the parameter script of the label itself (can not be stored as parameter).</td>
</tr>
</table>

<table>
<tr>
<td id="LABEL_ASSOC_ELEM_ORIENTATION_gdlglobal"><b>LABEL_ASSOC_ELEM_ORIENTATION</b></td>
<td>orientation of the associated element</td>
</tr>
</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Default</td>
<td align="center">0</td>
</tr>
</tbody>
</table>

<table>
<tr>
<td colspan="2">
<div>
<ul>
<li>straight elements: the direction of the reference line</li>
<li>curved elements: the direction of the chord of the arc</li>
<li>point-like elements: the rotation angle of the element</li>
</ul>
</div>
</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: parameter and property script restrictions are introduced in ARCHICAD 22.</i></span></td>
</tr>
<tr>
<td colspan="2">Project-dependent: the parent element can be moved, thus changing the value of the variable while not running the parameter script of the label itself (can not be stored as parameter).</td>
</tr>
</table>

<table>
<tr>
<td id="LABEL_ASSOC_ELEM_GEOMETRY_gdlglobal"><b>LABEL_ASSOC_ELEM_GEOMETRY</b></td>
<td>reference line of the of the associated element</td>
</tr>
</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Default</td>
<td align="center">{}</td>
</tr>
</tbody>
</table>

<table>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 23.</i></span></td>
</tr>
<tr>
<td colspan="2">Only valid when the associated element is a wall.</td>
</tr>
<tr>
<td valign="top">.referenceLine2D{}</td>
<td valign="top">(dictionary) 2D reference line in the project coordinate system. Basic walls with Polygonal Geometry Method can have multiple edges. The same data format as <a href="polygon-operations-extension.md#Dictionary" rel="noopener noreferrer" target="_blank">PolyOperations</a> polylines, it can be sent directly to <a href="polygon-operations-extension.md#StoreDictPolyline" rel="noopener noreferrer" target="_blank">“StoreDictPolyline”</a>.</td>
</tr>
<tr>
<td valign="top">.referenceLine2D.isClosed</td>
<td valign="top">(boolean) 1 – closed polyline,  0 – open polyline (the last point given as an extra edge). Reference lines are always open polylines.</td>
</tr>
<tr>
<td valign="top">.referenceLine2D.contour{}</td>
<td valign="top">(dictionary) contains data of the polyline</td>
</tr>
<tr>
<td valign="top">.referenceLine2D.contour.edges[n]</td>
<td valign="top">(array) contains an embedded dictionary for each edge of the polyline.</td>
</tr>
<tr>
<td valign="top">.referenceLine2D.contour.edges[n].type</td>
<td valign="top">(integer) 0 – straight, 1 – curved (circular arc)</td>
</tr>
<tr>
<td valign="top">.referenceLine2D.contour.edges[n].begPoint{}</td>
<td valign="top">(dictionary) an embedded dictionary for the 2D coordinates of the beginning point of the edge</td>
</tr>
<tr>
<td valign="top">.referenceLine2D.contour.edges[n].begPoint.x</td>
<td valign="top">(float)</td>
</tr>
<tr>
<td valign="top">.referenceLine2D.contour.edges[n].begPoint.y</td>
<td valign="top">(float)</td>
</tr>
<tr>
<td valign="top">.referenceLine2D.contour.edges[n].arcAngle</td>
<td valign="top">(angle) central angle of the edge curve, positive counter-clockwise, negative clockwise (not set for straight edges)</td>
</tr>
</table>

<table>
<tbody>
<tr>
<td id="LABEL_ROTANGLE_gdlglobal"><b>LABEL_ROTANGLE</b></td>
<td>absolute rotation angle data for GDL symbol type labels</td>
</tr>
</tbody></table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Default</td>
<td align="center">0</td>
</tr>
</tbody>
</table>

<table>
<tr>
<td colspan="2">The angle is calculated according to Label Orientation, Fixed Angle, and readability settings.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: parameter and property script restrictions are introduced in ARCHICAD 22.</i></span></td>
</tr>
<tr>
<td colspan="2">View-dependent value in case of “Fixed Angle” ON. Project-dependent in case “Label Orientation” is set to “Parallel” or “Perpendicular”: the parent element can be moved, thus changing the value of the variable.</td>
</tr>
</table>

<table>
<tr>
<td id="LABEL_ARROWHEAD_PEN_gdlglobal"><b>LABEL_ARROWHEAD_PEN</b></td>
<td>pen of the arrowhead</td>
</tr>
</table>

<table>
<tr>
<td id="LABEL_HAS_POINTER_gdlglobal"><b>LABEL_HAS_POINTER</b></td>
<td>Boolean</td>
</tr>
<tr>
<td colspan="2">1 – “Add/Remove Pointer” is checked on “Label Settings/Pointer” panel, 0 otherwise.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar, reverse-working global variable “LABEL_CUSTOM_ARROW” is considered deprecated since ARCHICAD 22.</i></span></td>
</tr>
</table>
