---
title: "Curtain Wall Frame parameters"
docbook_id: CWFrameGlobals_section
---

# Curtain Wall Frame parameters

## General Curtain Wall Frame variables - available for listing and labels only

<a id="CWFRAME_TYPE_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_TYPE</b></td><td>type of the frame</td></tr>
<tr><td colspan="2">
<p>
                                'Invisible' or the name of the GDL object
                            </p>
<p>
<span>Compatibility: up to Archicad 21 'Generic', 'Butt-glazed', 'Invisible' or the name of the GDL object</span>
</p>
</td></tr>
</table>

<a id="CWFRAME_POSITION_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_POSITION</b></td><td>location of the frame. From Archicad 22 the frame position definition is based on the frames relative coordinate values.</td></tr>
<tr><td colspan="2">
<p>
                                0 - vertical, 1 - horizontal, 2 - contour, 3 - diagonal
                            </p>
<p>
<span>Compatibility: up to Archicad 21 the frame position definition is based on the gridlines. The values refers to: 0 - primary gridline, 1 - secondary gridline, 2 - boundary, 3 - other </span>
</p>
</td></tr>
</table>

<a id="CWFRAME_DIRECTION_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_DIRECTION</b></td><td>slant angle of the frame</td></tr>
<tr><td colspan="2">
<p>
                                degree between 0 and 90
                            </p>
</td></tr>
</table>

<a id="CWFRAME_WIDTH_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_WIDTH</b></td><td>width of the frame</td></tr>
</table>

<a id="CWFRAME_DEPTH_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_DEPTH</b></td><td>depth of the frame</td></tr>
</table>

<a id="CWFRAME_LENGTH_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_LENGTH</b></td><td>length of the frame</td></tr>
</table>

## Curtain Wall Frame 3D variables

<a id="CWFRAME_TOP_CUTTYPE_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_TOP_CUTTYPE</b></td><td>Defines the cutting method at the curtain wall frame top connection.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<div>
<div><code><b>values: </b></code></div>
<div><code>0: </code>Plane - the frame should be cut by a plane defined in CWFRAME_TOP_CUTPLANE global</div>
<div><code>1: </code>Polyline - the frame should be cut along a polyline defined in CWFRAME_TOP_CUTPOLYLINE global</div>
</div>
</td></tr>
</table>

<a id="CWFRAME_TOP_CUTPLANE_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_TOP_CUTPLANE</b></td><td>array with one dimension ([4]), containing the top cutplane position of the frame, defined in the local coordinate system of the library part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0, 0, 0, 0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<div>
<div><code><b>values: </b></code></div>
<div><code>[1]: </code>X component of the normal vector of top cutplane</div>
<div><code>[2]: </code>Y component of the normal vector of top cutplane</div>
<div><code>[3]: </code>Z component of the normal vector of top cutplane</div>
<div><code>[4]: </code>distance of top cutplane from frame origo</div>
</div>
</td></tr>
</table>

<a id="CWFRAME_TOP_CUTPOLYLINE_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_TOP_CUTPOLYLINE</b></td><td>array with two dimensions ([n][2]), where n is the number of nodes of the cutting polyline. Contains the cutting polyline coordinates for the top connection of the frame, defined in the Y-Z plane of the local coordinate system of the library part. The first node of the polyline is on the minimal Y coordinate value, the last node is on the maximal Y coordinate value of the curtain wall frame.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0, 0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<div>
<div><code><b>values: </b></code></div>
<div><code>[n][1]: </code>coordinate X of node measured from curtain wall frame origin</div>
<div><code>[n][2]: </code>coordinate Y of node measured from curtain wall frame origin</div>
</div>
</td></tr>
</table>

<a id="CWFRAME_BOTTOM_CUTTYPE_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_BOTTOM_CUTTYPE</b></td><td>Defines the cutting method at the curtain wall frame bottom connection.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<div>
<div><code><b>values: </b></code></div>
<div><code>0: </code>Plane - the frame should be cut by a plane defined in CWFRAME_BOTTOM_CUTPLANE global</div>
<div><code>1: </code>Polyline - the frame should be cut along a polyline defined in CWFRAME_BOTTOM_CUTPOLYLINE global</div>
</div>
</td></tr>
</table>

<a id="CWFRAME_BOTTOM_CUTPLANE_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_BOTTOM_CUTPLANE</b></td><td>array with one dimension ([4]), containing the bottom cutplane position of the frame, defined in the local coordinate system of the library part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0, 0, 0, 0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<div>
<div><code><b>values: </b></code></div>
<div><code>[1]: </code>X component of the normal vector of bottom cutplane</div>
<div><code>[2]: </code>Y component of the normal vector of bottom cutplane</div>
<div><code>[3]: </code>Z component of the normal vector of bottom cutplane</div>
<div><code>[4]: </code>distance of bottom cutplane from frame origo</div>
</div>
</td></tr>
</table>

<a id="CWFRAME_BOTTOM_CUTPOLYLINE_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_BOTTOM_CUTPOLYLINE</b></td><td>array with two dimensions ([n][2]), where n is the number of nodes of the cutting polyline. Contains the cutting polyline coordinates for the bottom connection of the frame, defined in the Y-Z plane of the local coordinate system of the library part. The first node of the polyline is on the minimal Y coordinate value, the last node is on the maximal Y coordinate value of the curtain wall frame.</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>[0, 0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<div>
<div><code><b>values: </b></code></div>
<div><code>[n][1]: </code>coordinate X of node measured from curtain wall frame origin</div>
<div><code>[n][2]: </code>coordinate Y of node measured from curtain wall frame origin</div>
</div>
</td></tr>
</table>
