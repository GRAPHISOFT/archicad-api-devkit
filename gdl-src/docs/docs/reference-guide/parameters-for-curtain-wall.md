---
title: Parameters for Curtain Wall
old_url: https://gdl.graphisoft.com/reference-guide/parameters-for-curtain-wall/
wp_id: 4148
---

# Parameters for Curtain Wall

Library parts can collaborate with ARCHICAD through values of parameters with predefined name and function.  
The list of such parameters related to the Curtain Wall Tool follows below.

### Curtain Wall Parameters set and read by ARCHICAD

#### Curtain Wall Frame parameters

<table>
<tbody>
<tr>
<td id="ac_frameWidth_gdlglobal"><b>ac_frameWidth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The width of the curtain wall frame.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_frameDepth_gdlglobal"><b>ac_frameDepth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The depth of the curtain wall frame.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_frameBackDepth_gdlglobal"><b>ac_frameBackDepth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The curtain wall frame’s back offset from panel centerline.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_clampWidth_gdlglobal"><b>ac_clampWidth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The width of the curtain wall panel insertion gap.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: before ARCHICAD 22 this parameter could only be set by ARCHICAD.</i></span>
</td>
</tr>
<tr>
<td id="ac_clampDepth_gdlglobal"><b>ac_clampDepth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The depth of the curtain wall panel insertion gap.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: before ARCHICAD 22 this parameter could only be set by ARCHICAD.</i></span>
</td>
</tr>
</tbody>
</table>

### Curtain Wall Parameters set by ARCHICAD

#### Curtain Wall Frame parameters

<table>
<tbody>
<tr>
<td id="ac_nConnectingPanels_gdlglobal"><b>ac_nConnectingPanels</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">The number of panels connecting to the frame. In case of boundary frames this value is 1, otherwise 2.</td>
</tr>
<tr>
<td id="ac_clampVector_gdlglobal"><b>ac_clampVector[2][2]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2">The direction vectors of the connecting curtain wall panels.<br/>
The (ac_clampVector[1][1]; ac_clampVector[1][2]) vector contains the (X; Y) vector of the panel<br/>
with the smaller rotation angle measured from local axis Y (counterclockwise, considering the positive direction of local axis X).<br/>
In case of boundary frame the (ac_clampVector[2][1]; ac_clampVector[2][2]) vector contains the (X; Y) direction of the connecting panel,<br/>
the other vector values are 0.</td>
</tr>
</tbody>
</table>

#### Curtain Wall Panel parameters

<table>
<tr>
<td id="ac_panelCoords_gdlglobal"><b>ac_panelCoords[][2]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2">The X and Y coordinates of the curtain wall panel polygon measured on the insertion gap of the connecting frames in the local coordinate system.<br/>
If such polygon does not exist, the first dimension of this parameter is set to 1, containing values 0, 0.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: invalid polygon geometry fallback to one node is introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_clampFreeRegion_gdlglobal"><b>ac_clampFreeRegionCoords[][2]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2">The X and Y coordinates of the curtain wall panel polygon measured on the side of the connecting frames in the local coordinate system.<br/>
If such polygon does not exist, the first dimension of this parameter is set to 1, containing values 0, 0.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: invalid polygon geometry fallback to one node is introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_frameAxisCoords_gdlglobal"><b>ac_frameAxisCoords[][2]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td colspan="2">The X and Y coordinates of the curtain wall panel polygon measured on the axis of the connecting frames in the local coordinate system.</td>
</tr>

</table>

#### Curtain Wall Junction parameters

<table>
<tbody>
<tr>
<td id="ac_frameDirs_gdlglobal"><b>ac_frameDirs[][3]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2">The end coordinates of the connecting curtain wall frame axes.</td>
</tr>
<tr>
<td id="ac_frameDirs_gdlglobal"><b>ac_panelOffsets[]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2">The clamp thicknesses of the connecting curtain wall panels.</td>
</tr>
<tr>
<td colspan="2"><i>Note: total thickness of the panel for Built-in panels.</i></td>
</tr>
<tr>
<td id="ac_panelPresencess_gdlglobal"><b>ac_panelPresences[]</b></td>
<td>boolean, array</td>
</tr>
<tr>
<td colspan="2">Presence of the connecting curtain wall panels.</td>
</tr>
</tbody>
</table>

#### Curtain Wall Accessory parameters

<table>
<tbody>
<tr>
<td id="AC_FRAMEWIDTHLEFT_gdlglobal"><b>ac_frameWidthLeft</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Reference frame contour width 1 (usually A/2)</td>
</tr>
<tr>
<td id="AC_FRAMEWIDTHRIGHT_gdlglobal"><b>ac_frameWidthRight</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Reference frame contour width 2 (usually A/2)</td>
</tr>
<tr>
<td id="AC_FRAMEWIDTHFRONT_gdlglobal"><b>ac_frameWidthFront</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Reference frame contour length 1 (usually B/2)</td>
</tr>
<tr>
<td id="AC_FRAMEWIDTHBACK_gdlglobal"><b>ac_frameWidthBack</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Reference frame contour length 2 (usually B/2)</td>
</tr>
<tr>
<td id="AC_ACCESSORYFLIPPED_gdlglobal"><b>ac_accessoryFlipped</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Accessory flipped state. 0 – not flipped, 1 – flipped</td>
</tr>
<tr>
<td id="AC_GLOBALZDIR_gdlglobal"><b>ac_globalZDir[1][3]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2">Vector of local Z axis in the global coordinate system</td>
</tr>
<tr>
<td id="AC_CELLANGLE1_gdlglobal"><b>ac_cellAngle1</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">The accessory’s frame can be connected to maximum 2 cells. These cells are cell1 and cell2.<br/>
Cell1 is the cell with the smaller rotation angle measured from local axis Y (counterclockwise, considering the positive direction of local axis X).<br/>
Parameter ac_cellAngle1 is the angle between cell1 and local axis Y.</td>
</tr>
<tr>
<td id="AC_CELLANGLE2_gdlglobal"><b>ac_cellAngle2</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">The accessory’s frame can be connected to maximum 2 cells. These cells are cell1 and cell2.<br/>
Cell2 is the cell with the greater rotation angle measured from local axis Y (counterclockwise, considering the positive direction of local axis X).<br/>
Parameter ac_cellAngle2 is the angle between cell2 and local axis Y.</td>
</tr>
<tr>
<td id="AC_VALIDCELLANGLE1_gdlglobal"><b>ac_validCellAngle1</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Defines if there is cell 1 or not</td>
</tr>
<tr>
<td id="AC_VALIDCELLANGLE2_gdlglobal"><b>ac_validCellAngle2</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Defines if there is cell 2 or not</td>
</tr>
</tbody>
</table>

### Curtain Wall Parameters read by ARCHICAD

#### Curtain Wall Panel and Frame parameters

<table>
<tbody>
<tr>
<td id="AC_AutoSchematicModel_gdlglobal"><b>AC_AutoSchematicModel</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Controls whether the Schematic representation of the Curtain Wall Panel or Frame set at Model View Options / Curtain Wall Options is handled by ARCHICAD.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
</tbody>
</table>

#### Curtain Wall Frame parameters

<table>
<tbody>
<tr>
<td id="ac_iCWFrameType_gdlglobal"><b>ac_iCWFrameType</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Determines the type of frame</td>
</tr>
<tr>
<td colspan="2">0 – Normal Frame</td>
</tr>
<tr>
<td colspan="2">1 – Diagonal Corner</td>
</tr>
<tr>
<td colspan="2">2 – Regular Double Corner</td>
</tr>
<tr>
<td colspan="2">3 – Regular Block Corner</td>
</tr>
<tr>
<td colspan="2">4 – Profiled Frame</td>
</tr>
<tr>
<td colspan="2">The value of this parameter affects the Frame Type and Geometry Dialog and in case of the Regular Corner types, the Symbolic representation of the frame.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_bButtGlazedFrame_gdlglobal"><b>ac_bButtGlazedFrame</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Determines the type of frame</td>
</tr>
<tr>
<td colspan="2">0 – frame with cap</td>
</tr>
<tr>
<td colspan="2">1 – butt-glazed frame</td>
</tr>
<tr>
<td colspan="2">The value of this parameter affects the Frame Type and Geometry Dialog.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_capProfileID_gdlglobal"><b>ac_capProfileID</b></td>
<td>profile</td>
</tr>
<tr>
<td colspan="2">Index of the selected profile used for the curtain wall frame cap.<br/>
If this parameter and the <a href="parameters-for-stair.md#ac_beamProfileID_gdlglobal">ac_beamProfileID</a> parameter exist in the curtain wall frame library part,<br/>
the calculation of the frame and cap sizes is handled by ARCHICAD.</td>
</tr>
<tr>
<td colspan="2"><i>Note: This parameter only has effect on ARCHICAD if the ac_beamProfileID parameter – see Stair Fix Named optional parameters – exists.</i></td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_frameOffsetSide_gdlglobal"><b>ac_frameOffsetSide</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The distance of the frame side from the frame’s origin measured on the panel centerline.<br/>
The clamp depth is measured from this distance on the panel centerline.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_CWFrameBuildMat_gdlglobal"><b>ac_CWFrameBuildMat</b></td>
<td>building material</td>
</tr>
<tr>
<td colspan="2">The index of the frame’s building material.<br/>
The Symbolic representation of the frame is drawn with the fill attributes of this building material.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_CWFrameCutLinePen_gdlglobal"><b>ac_CWFrameCutLinePen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">The index of the frame’s cut line pen.<br/>
The contour line of the Symbolic representation of the frame is drawn with the set pen index.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_CWFrameCutLineType_gdlglobal"><b>ac_CWFrameCutLineType</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">The index of the frame’s cut line type.<br/>
The contour line of the Symbolic representation of the frame is drawn with the set line type index.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
</tbody>
</table>

#### Curtain Wall Panel parameters

<table>
<tbody>
<tr>
<td id="ac_panel_type_gdlglobal"><b>ac_panel_type</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Determines the type of panel for listing. 0 – Fixed, 1 – Door, 2 – Window</td>
</tr>
<tr>
<td id="ac_openingDir_gdlglobal"><b>ac_openingDir</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Determines the opening direction of doors and windows for listing. 0 – Fixed, 1 – Inside, 2 – Outside</td>
</tr>
<tr>
<td id="ac_width_gdlglobal"><b>ac_width</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Panel width for listing.</td>
</tr>
<tr>
<td id="ac_nominalWidth_gdlglobal"><b>ac_nominalWidth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Panel nominal width for listing.</td>
</tr>
<tr>
<td id="ac_height_gdlglobal"><b>ac_height</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Panel height for listing.</td>
</tr>
<tr>
<td id="ac_nominalHeight_gdlglobal"><b>ac_nominalHeight</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Panel nominal height for listing.</td>
</tr>
<tr>
<td id="ac_thickness_gdlglobal"><b>ac_thickness</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Panel thickness for listing.</td>
</tr>
<tr>
<td id="ac_originIsFrameCenter_gdlglobal"><b>ac_originIsFrameCenter</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">If the parameter is present and its value is <code>true</code>,<br/>
	the panel origin is at the center point of the starting (left) frame.<br/>
	Otherwise, the origin is at the starting point of the left clamp.</td>
</tr>
<tr>
<td id="ac_aSizeIsWithClamp_gdlglobal"><b>ac_aSizeIsWithClamp</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">If the parameter is present and its value is <code>true</code>,<br/>
	ARCHICAD sets the <code>A</code> size as the distance between the frames plus the clamps’ size.<br/>
	Otherwise, the <code>A</code> size is measured between the frames.</td>
</tr>
</tbody>
</table>

### Curtain Wall Frame Deprecated parameters

These parameters are still working in ARCHICAD’s environment for compatibility reasons, but avoiding them is recommended during new object creation.

<table>
<tbody>
<tr>
<td id="gs_rightOffset_gdlglobal"><b>gs_rightOffset</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The distance of the curtain wall frame’s inner side from the boundary.<br/>
In case of Outside Boundary its value is the frame width, in case of Inside Boundary its value is 0.</td>
</tr>
<tr>
<td id="gs_originOffsetX_gdlglobal"><b>gs_originOffsetX</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The distance of the curtain wall frame’s outer side from the boundary.<br/>
In case of Outside Boundary its value is 0, in case of Inside Boundary its value is the frame width.</td>
</tr>
<tr>
<td id="gs_frontOffset_gdlglobal"><b>gs_frontOffset</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The distance of the curtain wall frame’s front side from the centerline of the panel.</td>
</tr>
<tr>
<td id="gs_originOffsetY_gdlglobal"><b>gs_originOffsetY</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The distance of the curtain wall frame’s back side from the centerline of the panel.</td>
</tr>
<tr>
<td id="ac_topConnPlane_gdlglobal"><b>ac_topConnPlane[4]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2">The top cutplane position of the frame, defined in the local coordinate system of the library part.</td>
</tr>
<tr>
<td colspan="2">ac_topConnPlane[1]: X component of the normal vector of top cutplane</td>
</tr>
<tr>
<td colspan="2">ac_topConnPlane[2]: Y component of the normal vector of top cutplane</td>
</tr>
<tr>
<td colspan="2">ac_topConnPlane[3]: Z component of the normal vector of top cutplane</td>
</tr>
<tr>
<td colspan="2">ac_topConnPlane[4]: distance of top cutplane from frame origo</td>
</tr>
<tr>
<td id="ac_bottomConnplane_gdlglobal"><b>ac_bottomConnplane[4]</b></td>
<td>length, array</td>
</tr>
<tr>
<td colspan="2">The bottom cutplane position of the frame, defined in the local coordinate system of the library part.</td>
</tr>
<tr>
<td colspan="2">ac_bottomConnplane[1]: X component of the normal vector of bottom cutplane</td>
</tr>
<tr>
<td colspan="2">ac_bottomConnplane[2]: Y component of the normal vector of bottom cutplane</td>
</tr>
<tr>
<td colspan="2">ac_bottomConnplane[3]: Z component of the normal vector of bottom cutplane</td>
</tr>
<tr>
<td colspan="2">ac_bottomConnplane[4]: distance of bottom cutplane from frame origo</td>
</tr>
</tbody>
</table>
