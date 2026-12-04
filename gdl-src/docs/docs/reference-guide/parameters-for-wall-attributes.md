---
title: Parameters for Wall Attributes
old_url: https://gdl.graphisoft.com/reference-guide/parameters-for-wall-attributes/
wp_id: 1656
---

# Parameters for Wall Attributes

### Floor plan display

<table>
<tbody>
<tr>
<td id="AC_WALL_OVERHEAD_PEN_gdlglobal"><b>ac_wall_overhead_pen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">pen of the above view edges of the wall (overhead) [floor plan only]</td>
</tr>
<tr>
<td id="AC_WALL_OVERHEAD_LINETYPE_gdlglobal"><b>ac_wall_overhead_linetype</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">line type of the above view edges of the wall (overhead) [floor plan only]</td>
</tr>
<tr>
<td id="AC_WALL_UNCUT_LINETYPE_gdlglobal"><b>ac_wall_uncut_linetype</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">line type of the below view edges of the wall (uncut) [floor plan only]</td>
</tr>
<tr>
<td id="AC_WALL_DISPLAY_OPTION_gdlglobal"><b>ac_wall_display_option</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">floor plan display option of the wall:<br/>
1 – Projected, 2 – Projected with Overhead, 3 – Symbolic, 4 – OutLines Only, 5 – Overhead All</td>
</tr>
<tr>
<td id="AC_WALL_SHOW_PROJECTION_TO_gdlglobal"><b>ac_wall_show_projection_to</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">vertical view depth limitation of the wall:<br/>
1 – To Floor Plan Range, 2 – To Absolute Display Limit, 3 – Entire Element</td>
</tr>
</tbody>
</table>

### Geometric data

<table>
<tbody>
<tr>
<td id="AC_WALL_ELEVATION_gdlglobal"><b>ac_wall_elevation</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">elevation of the wall bottom, relative to home story of the wall</td>
</tr>
<tr>
<td id="AC_WALL_CROSSSECTION_TYPE_gdlglobal"><b>ac_wall_crosssection_type</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">wall cross section type:<br/>
1 – Simple, 2 – Complex, 3 – Slanted, 4 – Trapezoid</td>
</tr>
<tr>
<td id="AC_WALL_PROFILE_NAME_gdlglobal"><b>ac_wall_profile_name</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">profile name if the wall is complex with profile attribute, “Custom_Profile_i” if complex with custom profile<br/>
(<span><strong>i</strong></span> being the id of the placed wall) or “n/a” if the wall is simple, slanted or trapezoid</td>
</tr>
<tr>
<td id="AC_WALL_SLANT_ANGLE1_gdlglobal"><b>ac_wall_slant_angle1</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">first slant angle of the wall relative to the horizontal (90 degrees if the wall is vertical)</td>
</tr>
<tr>
<td id="AC_WALL_SLANT_ANGLE2_gdlglobal"><b>ac_wall_slant_angle2</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">second slant angle of the wall relative to the horizontal (90 degrees if the wall is vertical)</td>
</tr>
<tr>
<td id="AC_WALL_DIRECTION_TYPE_gdlglobal"><b>ac_wall_direction_type</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">wall direction type;<br/>
the construction method of the wall, which means the adjustment of the wall body and the reference line:<br/>
0 – Right, 1 – Left, 2 – Center (Right), 3 – Center (Left).<br/>
Center values mean that the wall is set to ‘Center’ in the user interface, but the side notation shows how the wall acts internally.</td>
</tr>
</tbody>
</table>
