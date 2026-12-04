---
title: Door-window Parameters
old_url: https://gdl.graphisoft.com/reference-guide/dw-params/
wp_id: 1655
---

# Door-window Parameters

### Floor plan display

<table>
<tbody>
<tr>
<td id="AC_HOLE_CUT_LINETYPE_gdlglobal"><b>ac_hole_cut_linetype</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">pen of cut lines [floor plan and section]</td>
</tr>
<tr>
<td id="AC_HOLE_OVERHEAD_PEN_gdlglobal"><b>ac_hole_overhead_pen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">pen of the above view edges (overhead) [floor plan only]</td>
</tr>
<tr>
<td id="AC_HOLE_OVERHEAD_LINETYPE_gdlglobal"><b>ac_hole_overhead_linetype</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">line type of the above view edges (overhead) [floor plan only]</td>
</tr>
<tr>
<td id="AC_HOLE_UNCUT_PEN_gdlglobal"><b>ac_hole_uncut_pen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">pen of the below view edges (uncut) [floor plan only]</td>
</tr>
<tr>
<td id="AC_HOLE_UNCUT_LINETYPE_gdlglobal"><b>ac_hole_uncut_linetype</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">line type of the below view edges (uncut) [floor plan only]</td>
</tr>
<tr>
<td id="AC_HOLE_DISPLAY_OPTION_gdlglobal"><b>ac_hole_display_option</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">floor plan display option: 1 – Projected, 2 – Projected with Overhead, 3 – Symbolic, 5 – Overhead All</td>
</tr>
</tbody>
</table>

### Direction

<table>
<tbody>
<tr>
<td id="AC_HOLE_DIRECTION_TYPE_gdlglobal"><b>ac_hole_direction_type</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">opening plane direction: 1 – Associated to Wall, 2 – Vertical</td>
</tr>
<tr>
<td id="AC_WIDO_ROTATION_gdlglobal"><b>ac_wido_rotation</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">door/window rotation angle relative to the horizontal cut plane</td>
</tr>
<tr>
<td id="AC_OPENINGSIDE_gdlglobal"><b>ac_openingside</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">door/window orientation parameter for listing (L – left, R – right, Custom) according to orientation definition settings (Automatic, Custom).<br/>
ARCHICAD will disregard any settings of Compatibility Options/Orientation Displaying if this parameter is present.</td>
</tr>
</tbody>
</table>

### Polygonal wall data

<table>
<tbody>
<tr>
<td id="AC_WALLTYPE_gdlglobal"><b>ac_walltype</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">tells whether the window is in a polygonal wall or not.<br/>
1 – non polygonal, 2 – polygonal.</td>
</tr>
<tr>
<td id="AC_WALLCONTOURPOLYGON3_gdlglobal"><b>ac_wallContourPolygon[][3]</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The polygon of the wall in 2D points plus an extra angle value for arc sections.<br/>
[set only if <span><strong>ac_walltype</strong></span> equals 2]</td>
</tr>
<tr>
<td id="AC_WINDOWINWALLCONTOUR4_gdlglobal"><b>ac_windowInWallContour[4]</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Indices of the four vertices of the <span><strong>ac_wallContourPolygon</strong></span> polygon that part of the wall contour polygon as window corner points.<br/>
[set only if <span><strong>ac_walltype</strong></span> equals 2]</td>
</tr>
</tbody>
</table>

### Hole position

<table>
<tbody>
<tr>
<td><b>ac_hole_position_angle</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">In case of curved walls it gives the angle between the axis of the opening and the normal vector at the wall’s starting point.</td>
</tr>
</tbody>
</table>

### Anchor data

<table>
<tbody>
<tr>
<td id="AC_VERTANCHORPOS_gdlglobal"><b>ac_vertAnchorPos</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">vertical anchor of D/W: 1 – Sill, 2 – Header</td>
</tr>
<tr>
<td id="AC_REVEALANCHORPOS_gdlglobal"><b>ac_revealAnchorPos</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">reveal anchor of D/W: 1 – Face, 2 – Core</td>
</tr>
<tr>
<td id="AC_REVEALTOWALLCORE_gdlglobal"><b>ac_revealToWallCore</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">reveal depth measured from the reveal side of the wall core.</td>
</tr>
</tbody>
</table>
