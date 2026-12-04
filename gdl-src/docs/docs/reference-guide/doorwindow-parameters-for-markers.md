---
title: Door and Window Parameters for Markers
old_url: https://gdl.graphisoft.com/reference-guide/doorwindow-parameters-for-markers/
wp_id: 1658
---

# Door and Window Parameters for Markers

<table>
<tbody>
<tr>
<td id="AC_WIDO_ID_gdlglobal"><b>ac_wido_id</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">ID of the opening</td>
</tr>
<tr>
<td id="AC_WIDO_A_SIZE_gdlglobal"><b>ac_wido_a_size</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">opening width</td>
</tr>
<tr>
<td id="AC_WIDO_B_SIZE_gdlglobal"><b>ac_wido_b_size</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">opening height</td>
</tr>
<tr>
<td id="AC_WIDO_Z_SIZE_gdlglobal"><b>ac_wido_z_size</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">opening depth/thickness</td>
</tr>
<tr>
<td id="AC_GLOB_ELEVATION_gdlglobal"><b>ac_glob_elevation</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">elevation of the base line of the opening</td>
</tr>
<tr>
<td id="AC_WIDO_SUBFL_THICKNESS_gdlglobal"><b>ac_wido_subfl_thickness</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">height of the subfloor wall part</td>
</tr>
<tr>
<td id="AC_WIDO_REVEAL_SIDE_gdlglobal"><b>ac_wido_reveal_side</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">legacy opening reveal side value, use ac_wido_reveal_side_2 instead</td>
</tr>
<tr>
<td id="AC_WIDO_REVEAL_SIDE_2_gdlglobal"><b>ac_wido_reveal_side_2</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">reveal side,<br/>
the value of the <span><strong>WIDO_REVEAL_SIDE</strong></span> global variable set for the opening</td>
</tr>
<tr>
<td id="AC_WIDO_MIRRORED_gdlglobal"><b>ac_wido_mirrored</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">mirrored state of the opening</td>
</tr>
<tr>
<td id="AC_WALL_THICKNESS_gdlglobal"><b>ac_wall_thickness</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">thickness of the wall at the origin of the opening</td>
</tr>
<tr>
<td id="AC_WIDO_OVERSIZE_L_gdlglobal"><b>ac_wido_oversize_l</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">left opening oversize</td>
</tr>
<tr>
<td id="AC_WIDO_OVERSIZE_R_gdlglobal"><b>ac_wido_oversize_r</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">right opening oversize</td>
</tr>
<tr>
<td id="AC_WIDO_OVERSIZE_T_gdlglobal"><b>ac_wido_oversize_t</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">top opening oversize</td>
</tr>
<tr>
<td id="AC_WIDO_OVERSIZE_B_gdlglobal"><b>ac_wido_oversize_b</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">bottom opening oversize</td>
</tr>
<tr>
<td id="AC_WIDO_ORIENTATION_gdlglobal"><b>ac_wido_orientation</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">marker position: “L” – Left, “R” – right, or any custom value set in the Details window of the library part editor according to the current mirrored state</td>
</tr>
<tr>
<td id="AC_WIDO_TYPE_gdlglobal"><b>ac_wido_type</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">1 – Door, 2 – Window</td>
</tr>
<tr>
<td id="AC_SYMB_ROTANGLE_gdlglobal"><b>ac_symb_rotangle</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">opening rotation in the wall</td>
</tr>
<tr>
<td id="AC_SILL_TO_CURR_STORY_gdlglobal"><b>ac_sill_to_curr_story</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">sill height of the opening measured from the start of the story linked to the window sill</td>
</tr>
<tr>
<td id="AC_SILL_TO_ANCHOR_LEVEL_gdlglobal"><b>ac_sill_to_anchor_level</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">sill height of the opening measured from the level of the anchor point; the anchor point may be the bottom of the wall or the selected story, accordingly</td>
</tr>
</tbody>
</table>
