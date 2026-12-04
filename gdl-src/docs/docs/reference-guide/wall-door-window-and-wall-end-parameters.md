---
title: Wall, Door, Window and Wall-end Parameters
old_url: https://gdl.graphisoft.com/reference-guide/wall-door-window-and-wall-end-parameters/
wp_id: 1717
---

# Wall, Door, Window and Wall-end Parameters

### Window, Door and Wall End parameters

<table>
<tbody>
<tr>
<td><b>WIDO_REVEAL_ON</b></td>
<td>window/door built-in reveal is on</td>
</tr>
<tr>
<td colspan="2">0-reveal is off, 1-reveal is on</td>
</tr>
<tr>
<td id="WIDO_SILL_gdlglobal"><b>WIDO_SILL</b></td>
<td>sill depth of the window/door – sometimes referred to as reveal depth</td>
</tr>
<tr>
<td colspan="2">for curved walls: in radial direction at nominal sized opening corner</td>
</tr>
<tr>
<td id="WIDO_SILL_HEIGHT_gdlglobal"><b>WIDO_SILL_HEIGHT</b></td>
<td>window/door nominal sill height</td>
</tr>
<tr>
<td><b>WIDO_RSIDE_SILL_HEIGHT</b></td>
<td>window/door sill height on the reveal side</td>
</tr>
<tr>
<td><b>WIDO_OPRSIDE_SILL_HEIGHT</b></td>
<td>window/door sill height on the side opposite to the reveal side</td>
</tr>
<tr>
<td><b>WIDO_RIGHT_JAMB</b></td>
<td>window/door built-in jamb on the right side</td>
</tr>
<tr>
<td><b>WIDO_LEFT_JAMB</b></td>
<td>window/door built-in jamb on the left side</td>
</tr>
<tr>
<td><b>WIDO_THRES_DEPTH</b></td>
<td>window/door built-in sill/threshold depth</td>
</tr>
<tr>
<td><b>WIDO_HEAD_DEPTH</b></td>
<td>window/door built-in head depth</td>
</tr>
<tr>
<td><b>WIDO_HEAD_HEIGHT</b></td>
<td>window/door nominal head height</td>
</tr>
<tr>
<td><b>WIDO_RSIDE_HEAD_HEIGHT</b></td>
<td>window/door head height on the reveal side</td>
</tr>
<tr>
<td><b>WIDO_OPRSIDE_HEAD_HEIGHT</b></td>
<td>window/door head height on the side opposite to the reveal side</td>
</tr>
<tr>
<td id="WIDO_REVEAL_SIDE_gdlglobal"><b>WIDO_REVEAL_SIDE</b></td>
<td>reveal side is opposite to the opening side</td>
</tr>
<tr>
<td colspan="2">1-yes, 0-no – when placing an element, the default value is 0 for windows, 1 for doors</td>
</tr>
<tr>
<td id="WIDO_FRAME_THICKNESS_gdlglobal"><b>WIDO_FRAME_THICKNESS</b></td>
<td>frame thickness of window/door</td>
</tr>
<tr>
<td colspan="2">when flipping doors/windows, they will be mirrored then relocated automatically by this value</td>
</tr>
<tr>
<td><b>WIDO_POSITION</b></td>
<td>offset of the door/window</td>
</tr>
<tr>
<td colspan="2">angle or distance between the axis of the opening or wall end and the normal vector at the wall’s starting point</td>
</tr>
<tr>
<td id="WIDO_ORIENTATION_gdlglobal"><b>WIDO_ORIENTATION</b></td>
<td>window/door opening orientation</td>
</tr>
<tr>
<td colspan="2">left/right – it will work fine only if the door/window was created according to local standards</td>
</tr>
<tr>
<td><b>WIDO_MARKER_TXT</b></td>
<td>window/door marker text</td>
</tr>
<tr>
<td><b>WIDO_SUBFL_THICKNESS</b></td>
<td>subfloor thickness (for sill height correction)</td>
</tr>
<tr>
<td><b>WIDO_PREFIX</b></td>
<td>window/door sill height prefix</td>
</tr>
<tr>
<td><b>WIDO_CUSTOM_MARKER</b></td>
<td>window/door custom marker switch</td>
</tr>
<tr>
<td colspan="2">1-parameters can be used in the 2D script while the automatic dimension is not present</td>
</tr>
<tr>
<td id="WIDO_ORIG_DIST_gdlglobal"><b>WIDO_ORIG_DIST</b></td>
<td>distance of the local origin from the center of curvature of the wall</td>
</tr>
<tr>
<td colspan="2">distance of the local origin from the centerpoint of the curved wall, 0 for straight walls.<br/>
Negative for wall ends at the ending point of the curved wall.</td>
</tr>
<tr>
<td><b>WIDO_PWALL_INSET</b></td>
<td>parapet wall inset</td>
</tr>
</tbody>
</table>

### Window, Door parameters – available for listing and labels only

<table>
<tbody>
<tr>
<td><b>WIDO_RSIDE_WIDTH</b></td>
<td>window/door opening width on the reveal side</td>
</tr>
<tr>
<td><b>WIDO_OPRSIDE_WIDTH</b></td>
<td>window/door opening width on the side opposite to the reveal side</td>
</tr>
<tr>
<td><b>WIDO_RSIDE_HEIGHT</b></td>
<td>window/door opening height on the reveal side</td>
</tr>
<tr>
<td><b>WIDO_OPRSIDE_HEIGHT</b></td>
<td>window/door opening height on the side opposite to the reveal side</td>
</tr>
<tr>
<td><b>WIDO_RSIDE_SURF</b></td>
<td>window/door opening surface area on the reveal side</td>
</tr>
<tr>
<td><b>WIDO_OPRSIDE_SURF</b></td>
<td>window/door opening surface area on the side opposite to the reveal side</td>
</tr>
<tr>
<td><b>WIDO_N_RSIDE_WIDTH</b></td>
<td>nominal window/door opening width on the reveal side</td>
</tr>
<tr>
<td><b>WIDO_N_OPRSIDE_WIDTH</b></td>
<td>nominal window/door opening width on the side opposite to the reveal side</td>
</tr>
<tr>
<td><b>WIDO_N_RSIDE_HEIGHT</b></td>
<td>nominal window/door opening height on the reveal side</td>
</tr>
<tr>
<td><b>WIDO_N_OPRSIDE_HEIGHT</b></td>
<td>nominal window/door opening height on the side opposite to the reveal side</td>
</tr>
<tr>
<td><b>WIDO_N_RSIDE_SURF</b></td>
<td>nominal window/door opening surface on the reveal side</td>
</tr>
<tr>
<td><b>WIDO_N_OPRSIDE_SURF</b></td>
<td>nominal window/door opening surface on the side opposite to the reveal side</td>
</tr>
<tr>
<td><b>WIDO_VOLUME</b></td>
<td>window/door opening volume</td>
</tr>
<tr>
<td><b>WIDO_GROSS_SURFACE</b></td>
<td>window/door opening nominal surface area</td>
</tr>
<tr>
<td><b>WIDO_GROSS_VOLUME</b></td>
<td>window/door opening nominal volume</td>
</tr>
</tbody>
</table>

### Wall parameters – available for Doors/Windows, listing and labels

<table>
<tbody>
<tr>
<td><b>WALL_ID</b></td>
<td>user ID of the wall</td>
</tr>
<tr>
<td><b>WALL_INTGUID</b></td>
<td>internal GUID of the wall</td>
</tr>
<tr>
<td colspan="2">the internal GUID generated by the program (cannot be controlled by the user)</td>
</tr>
<tr>
<td><b>WALL_RESOL</b></td>
<td>3D resolution of a curved wall</td>
</tr>
<tr>
<td colspan="2">effective in 3D only</td>
</tr>
<tr>
<td id="WALL_THICKNESS_gdlglobal"><b>WALL_THICKNESS</b></td>
<td>thickness of the wall</td>
</tr>
<tr>
<td colspan="2">in case of inclined walls: the wall thickness at the opening axis (local z axis)</td>
</tr>
<tr>
<td><b>WALL_START_THICKNESS</b></td>
<td>Start thickness of the wall</td>
</tr>
<tr>
<td><b>WALL_END_THICKNESS</b></td>
<td>End thickness of the wall</td>
</tr>
<tr>
<td id="WALL_INCL_gdlglobal"><b>WALL_INCL</b></td>
<td>inclination of the wall surfaces</td>
</tr>
<tr>
<td colspan="2">the angle between the two inclined wall surfaces – 0 for common straight walls</td>
</tr>
<tr>
<td id="WALL_FLIPPED_gdlglobal"><b>WALL_FLIPPED</b></td>
<td>boolean value set according to “Reference Line Location: Flip Wall on Reference Line” option of the wall</td>
</tr>
</tbody>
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
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Default</td>
<td align="center">0</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">information about the flipped state of the current wall</td>
</tr>
<tr>
<td colspan="2">0 – default wall position, 1 – wall is flipped on reference line</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span></td>
</tr>
<tr>
<td><b>WALL_HEIGHT</b></td>
<td>height of the wall</td>
</tr>
<tr>
<td><b>WALL_MAT_A</b></td>
<td>surface attribute index of the wall on the side opposite to the opening side</td>
</tr>
<tr>
<td><b>WALL_MAT_B</b></td>
<td>surface attribute index of the wall on the opening side</td>
</tr>
<tr>
<td colspan="2">this can vary from opening to opening placed in the same wall</td>
</tr>
<tr>
<td><b>WALL_MAT_EDGE</b></td>
<td>surface attribute index of the edges of the wall</td>
</tr>
<tr>
<td><b>WALL_LINETYPE</b></td>
<td>line type of the wall</td>
</tr>
<tr>
<td colspan="2">applied on the contours only in the floor plan window</td>
</tr>
<tr>
<td><b>WALL_FILL</b></td>
<td>fill type of the wall</td>
</tr>
<tr>
<td colspan="2">fill index, first skin of a composite structure</td>
</tr>
<tr>
<td><b>WALL_FILL_PEN</b></td>
<td>pen of the wall fill</td>
</tr>
<tr>
<td><b>WALL_COMPS_NAME</b></td>
<td>name of the composite or complex structure of the wall</td>
</tr>
<tr>
<td colspan="2">the name of the profile attribute for complex wall,<br/>
the name of the composite attribute for composite walls, empty string otherwise.</td>
</tr>
<tr>
<td><b>WALL_BMAT_NAME</b></td>
<td>name of the building material of the wall</td>
</tr>
<tr>
<td colspan="2">building material name of the wall, empty string for composite or complex walls.</td>
</tr>
<tr>
<td id="WALL_BMAT_gdlglobal"><b>WALL_BMAT</b></td>
<td>index of the building material of the wall</td>
</tr>
<tr>
<td colspan="2">building material index of the wall, 0 for composite or complex walls.<br/>
<em><span> Compatibility: introduced in ARCHICAD 21.</span></em></td>
</tr>
<tr>
<td id="WALL_SKINS_NUMBER_gdlglobal"><b>WALL_SKINS_NUMBER</b></td>
<td>number of composite or complex wall skins</td>
</tr>
<tr>
<td colspan="2">range of 1to 127, 0 if single fill applied</td>
</tr>
<tr>
<td id="WALL_SKINS_PARAMS_gdlglobal"><b>WALL_SKINS_PARAMS</b></td>
<td>parameters of the composite or complex wall skins</td>
</tr>
<tr>
<td colspan="2">array with 19 columns and with arbitrary number of rows:
<ul>
<li>[1] fill</li>
<li>[2] thickness</li>
<li>[3] (old contour pen)</li>
<li>[4] pen of fill</li>
<li>[5] pen of fill background</li>
<li>[6] core status</li>
<li>[7] upper line pen</li>
<li>[8] upper line type</li>
<li>[9] lower line pen</li>
<li>[10] lower line type</li>
<li>[11] end face pen</li>
<li>[12] fill orientation</li>
<li>[13] skin type</li>
<li>[14] end face line type</li>
<li>[15] finish skin status</li>
<li>[16] oriented fill status</li>
<li>[17] trapezoid/double slanted status</li>
<li>[18] building material index</li>
<li>[19] skin edge surface index (considering wall edge surface override). <span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span></li>
</ul>
<p>core status: 0 – not part, 1 – part, 3 – last core skin.<br/>
fill orientation: 0 – global, 1 – local.<br/>
skin type: 0 – cut, 1 – below cutplane, 2 – above cutplane (all skin types are 0 for simple walls).<br/>
trapezoid/double slanted: 0 – this skin has parallel faces in all circumstances, 1 – this skin <i>might have</i> non-parallel faces to adjust for the width difference of trapezoid walls or double slanted walls. Even if the wall faces are parallel, this flag can be turned on.<br/>
finish skin status: 0 – not finish skin, 1 – finish skin.<br/>
oriented fill status: 0 – global or local fill orientation as set in the “fill orientation” column, 1 – fill orientation and size match with the wall skin direction and thickness.</p>
<p>For complex walls this variable contains only the data of the skins that are cut on the floor plan (2D – regarding floor plan cut height), or cut at D/W sill / wall end bottom height (3D).</p></td>
</tr>
<tr>
<td id="WALL_SKINS_BMAT_NAMES_gdlglobal"><b>WALL_SKINS_BMAT_NAMES</b></td>
<td>building material names of the composite or complex wall skins</td>
</tr>
<tr>
<td colspan="2">array with 1 column: building material name of the skin and with arbitrary number of rows, can be used in 2D only</td>
</tr>
<tr>
<td><b>WALL_SECT_PEN</b></td>
<td>pen of the contours of the wall cut surfaces</td>
</tr>
<tr>
<td colspan="2">applied on contours of cut surfaces both in floor plan and section/elevation windows</td>
</tr>
<tr>
<td><b>WALL_VIEW_PEN</b></td>
<td>pen of the contours of the wall on view</td>
</tr>
<tr>
<td colspan="2">applied on all edges in 3D window and on outline edges<br/>
(edges on view below cutting plane) in floor plan and section/elevation window</td>
</tr>
<tr>
<td><b>WALL_FBGD_PEN</b></td>
<td>pen of the background of the fill of the wall</td>
</tr>
<tr>
<td><b>WALL_DIRECTION</b></td>
<td>direction of the wall</td>
</tr>
<tr>
<td colspan="2">straight walls: the direction of the reference line, curved walls: the direction of the chord of the arc</td>
</tr>
<tr>
<td><b>WALL_POSITION</b></td>
<td>absolute coordinates of the wall</td>
</tr>
<tr>
<td colspan="2">array with 3 columns: x, y, z, which means the position of the wall’s starting point relative to the project origin</td>
</tr>
<tr>
<td id="WALL_TEXTURE_WRAP_gdlglobal"><b>WALL_TEXTURE_WRAP</b></td>
<td>texture wrapping data of the wall to be used in VERT and COOR{2}, or COOR{3} commands. The coordinates are transformed to match the local coordinate system of the wall-connected object (no additional transformations needed).</td>
</tr>
<tr>
<td colspan="2">array with 14 rows:
<ul>
<li>[1]:<code>wrapping_method</code></li>
<li>[2]:<code>wrap_flags</code></li>
<li>[3]-[4]-[5]: <code>origin_X, origin_Y, origin_Z</code> (nodes of vert 1)</li>
<li>[6]-[7]-[8]: <code>endOfX_X, endOfX_Y, endOfX_Z</code> (nodes of vert 2)</li>
<li>[9]-[10]-[11]: <code>endOfY_X, endOfY_Y, endOfY_Z</code> (nodes of vert 3)</li>
<li>[12]-[13]-[14]: <code>endOfZ_X, endOfZ_Y, endOfZ_Z</code> (nodes of vert 4)</li>
</ul>
<p><span>Compatibility: introduced in ARCHICAD 20.</span><br/>
<em>Example:</em></p>
<pre data-enlighter-language="generic">vert WALL_TEXTURE_WRAP[3], WALL_TEXTURE_WRAP[4], WALL_TEXTURE_WRAP[5]
vert WALL_TEXTURE_WRAP[6], WALL_TEXTURE_WRAP[7], WALL_TEXTURE_WRAP[8]
vert WALL_TEXTURE_WRAP[9], WALL_TEXTURE_WRAP[10], WALL_TEXTURE_WRAP[11]
vert WALL_TEXTURE_WRAP[12], WALL_TEXTURE_WRAP[13], WALL_TEXTURE_WRAP[14]
coor{2} WALL_TEXTURE_WRAP[1], WALL_TEXTURE_WRAP[2], -1, -2, -3, -4

! with COOR{3}
coor{3} WALL_TEXTURE_WRAP[1], WALL_TEXTURE_WRAP[2],
        WALL_TEXTURE_WRAP[3], WALL_TEXTURE_WRAP[4], WALL_TEXTURE_WRAP[5],
        WALL_TEXTURE_WRAP[6], WALL_TEXTURE_WRAP[7], WALL_TEXTURE_WRAP[8],
        WALL_TEXTURE_WRAP[9], WALL_TEXTURE_WRAP[10], WALL_TEXTURE_WRAP[11],
        WALL_TEXTURE_WRAP[12], WALL_TEXTURE_WRAP[13], WALL_TEXTURE_WRAP[14]

! with COOR{3} array input
coor{3} WALL_TEXTURE_WRAP
</pre>
</td>
</tr>
</tbody>
</table>

### Wall parameters – available for listing and labels only

<table>
<tbody>
<tr>
<td><b>WALL_LENGTH_A</b></td>
<td>length of the wall on the reference line side</td>
</tr>
<tr>
<td><b>WALL_LENGTH_B</b></td>
<td>length of the wall on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_LENGTH_A_CON</b></td>
<td>conditional wall length on the reference line side</td>
</tr>
<tr>
<td><b>WALL_LENGTH_B_CON</b></td>
<td>conditional wall length on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_CENTER_LENGTH</b></td>
<td>length of the wall at the center</td>
</tr>
<tr>
<td><b>WALL_AREA</b></td>
<td>area of the wall</td>
</tr>
<tr>
<td><b>WALL_PERIMETER</b></td>
<td>perimeter of the wall</td>
</tr>
<tr>
<td><b>WALL_SURFACE_A</b></td>
<td>surface area of the wall on the reference line side</td>
</tr>
<tr>
<td><b>WALL_SURFACE_B</b></td>
<td>surface area of the wall on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_SURFACE_A_CON</b></td>
<td>conditional wall surface area on the reference line side</td>
</tr>
<tr>
<td><b>WALL_SURFACE_B_CON</b></td>
<td>conditional wall surface area on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_GROSS_SURFACE_A</b></td>
<td>gross surface area of the wall on the reference line side</td>
</tr>
<tr>
<td><b>WALL_GROSS_SURFACE_B</b></td>
<td>gross surface area of the wall on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_EDGE_SURF</b></td>
<td>surface area of the edge of the wall</td>
</tr>
<tr>
<td><b>WALL_VOLUME</b></td>
<td>volume of the wall</td>
</tr>
<tr>
<td><b>WALL_VOLUME_CON</b></td>
<td>conditional volume of the wall</td>
</tr>
<tr>
<td><b>WALL_GROSS_VOLUME</b></td>
<td>gross volume of the wall</td>
</tr>
<tr>
<td><b>WALL_VOLUME_A</b></td>
<td>wall skin volume on the reference line side</td>
</tr>
<tr>
<td><b>WALL_VOLUME_A_CON</b></td>
<td>conditional wall skin volume on the reference line side</td>
</tr>
<tr>
<td><b>WALL_VOLUME_B</b></td>
<td>wall skin volume on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_VOLUME_B_CON</b></td>
<td>conditional wall skin volume on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_DOORS_NR</b></td>
<td>number of doors in the wall</td>
</tr>
<tr>
<td><b>WALL_WINDS_NR</b></td>
<td>number of windows in the wall</td>
</tr>
<tr>
<td><b>WALL_HOLES_NR</b></td>
<td>number of empty openings</td>
</tr>
<tr>
<td><b>WALL_DOORS_SURF</b></td>
<td>surface area of doors in the wall</td>
</tr>
<tr>
<td><b>WALL_WINDS_SURF</b></td>
<td>surface area of windows in the wall</td>
</tr>
<tr>
<td><b>WALL_HOLES_SURF</b></td>
<td>surface area of empty openings in the wall</td>
</tr>
<tr>
<td><b>WALL_HOLES_SURF_A</b></td>
<td>analytic surface area of openings on the reference line side</td>
</tr>
<tr>
<td><b>WALL_HOLES_SURF_B</b></td>
<td>analytic surface area of openings on the opposite side</td>
</tr>
<tr>
<td><b>WALL_HOLES_VOLUME</b></td>
<td>analytic volume of openings in the wall</td>
</tr>
<tr>
<td><b>WALL_WINDS_WID</b></td>
<td>combined width of the windows in the wall</td>
</tr>
<tr>
<td><b>WALL_DOORS_WID</b></td>
<td>combined width of the doors in the wall</td>
</tr>
<tr>
<td><b>WALL_COLUMNS_NR</b></td>
<td>number of columns in the wall</td>
</tr>
<tr>
<td><b>WALL_CROSSSECTION_TYPE</b></td>
<td>cross-section type of the wall</td>
</tr>
<tr>
<td colspan="2">0 – complex profiled, 1 – rectangular, 2 – slanted, 3 – double slanted</td>
</tr>
<tr>
<td><b>WALL_MIN_HEIGHT</b></td>
<td>minimum height of the wall</td>
</tr>
<tr>
<td><b>WALL_MAX_HEIGHT</b></td>
<td>maximum height of the wall</td>
</tr>
<tr>
<td><b>WALL_SKIN_MIN_HEIGHT_A</b></td>
<td>minimum height of the wall skin on the reference line side</td>
</tr>
<tr>
<td><b>WALL_SKIN_MAX_HEIGHT_A</b></td>
<td>maximum height of the wall skin on the reference line side</td>
</tr>
<tr>
<td><b>WALL_SKIN_MIN_HEIGHT_B</b></td>
<td>minimum height of the wall skin on the reference line side</td>
</tr>
<tr>
<td><b>WALL_SKIN_MAX_HEIGHT_B</b></td>
<td>maximum height of the wall skin on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_SKIN_THICKNESS_A</b></td>
<td>wall skin thickness on the reference line side</td>
</tr>
<tr>
<td><b>WALL_SKIN_THICKNESS_B</b></td>
<td>wall skin thickness on the side opposite to the reference line</td>
</tr>
<tr>
<td><b>WALL_INSU_THICKNESS</b></td>
<td>wall insulation skin thickness</td>
</tr>
<tr>
<td><b>WALL_AIR_THICKNESS</b></td>
<td>wall air skin thickness</td>
</tr>
</tbody>
</table>
