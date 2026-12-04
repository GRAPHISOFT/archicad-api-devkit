---
title: Parameters for Column, Beam and Roof Attributes
old_url: https://gdl.graphisoft.com/reference-guide/parameters-for-column-beam-and-roof-attributes/
wp_id: 1657
---

# Parameters for Column, Beam and Roof Attributes

## Parameters for column attributes

The availability of each parameter (whether it contains meaningful data) is shown in a table with icons, with the value of the [GLOB_ELEM_TYPE](general-object-parameters.md#GLOB_ELEM_TYPE_gdlglobal) global variable in parentheses.

### Floor plan display

<table>
<tbody>
<tr>
<td id="AC_COLU_OVERHEAD_PEN_gdlglobal"><b>ac_colu_overhead_pen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">pen of the above view edges of the column (overhead) [floor plan only]</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_COLU_OVERHEAD_LINETYPE_gdlglobal"><b>ac_colu_overhead_linetype</b></td>
<td>linetype</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">line type of the above view edges of the column (overhead) [floor plan only]</td>
</tr>
<tr>
<td id="AC_COLU_UNCUT_LINETYPE_gdlglobal"><b>ac_colu_uncut_linetype</b></td>
<td>linetype</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">line type of the below view edges of the column (uncut) [floor plan only]</td>
</tr>
<tr>
<td id="AC_COLU_DISPLAY_OPTION_gdlglobal"><b>ac_colu_display_option</b></td>
<td>integer</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">floor plan display option of the column:<br/>
1 – Projected, 2 – Projected with Overhead, 3 – Symbolic, 4 – OutLines Only, 5 – Overhead All</td>
</tr>
<tr>
<td id="AC_COLU_SHOW_PROJECTION_TO_gdlglobal"><b>ac_colu_show_projection_to</b></td>
<td>integer</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">vertical view depth limitation of the column:<br/>
1 – To Floor Plan Range, 2 – To Absolute Display Limit, 3 – Entire Element</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
</tbody>
</table>

### Geometric data

<table>
<tbody>
<tr>
<td id="AC_COLU_PROFILE_NAME_gdlglobal"><b>ac_colu_profile_name</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">profile name if the column is complex with profile attribute, “Custom_Profile_i” if complex with custom profile<br/>
(<span><strong>i</strong></span> being the id of the placed column) or “n/a” if the column is rectangular or round</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_COLU_INCLINATION_gdlglobal"><b>ac_colu_inclination</b></td>
<td>angle</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">inclination angle of the column relative to the horizontal line</td>
</tr>
<tr>
<td id="AC_COLU_TWIST_ANGLE_gdlglobal"><b>ac_colu_twist_angle</b></td>
<td>angle</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">twist angle of the cross section</td>
</tr>
</tbody>
</table>

## Parameters for beam attributes

### Floor plan display

<table>
<tbody>
<tr>
<td id="AC_BEAM_OVERHEAD_PEN_gdlglobal"><b>ac_beam_overhead_pen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">pen of the above view edges of the beam(overhead) [floor plan only]</td>
</tr>

</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_BEAM_CUT_LINETYPE_gdlglobal"><b>ac_beam_cut_linetype</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">line type of the cut edges of the beam [not valid for complex profile]</td>
</tr>

</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_BEAM_UNCUT_PEN_gdlglobal"><b>ac_beam_uncut_pen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">pen of the below view edges of the beam (uncut) [floor plan only]</td>
</tr>

</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_BEAM_UNCUT_LINETYPE_gdlglobal"><b>ac_beam_uncut_linetype</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">line type of the below view edges of the beam (uncut) [floor plan only]</td>
</tr>

</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_BEAM_DISPLAY_OPTION_gdlglobal"><b>ac_beam_display_option</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">floor plan display option of the beam:<br/>
1 – Projected, 2 – Projected with Overhead, 3 – Symbolic, 4 – OutLines Only, 5 – Overhead All</td>
</tr>

</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_BEAM_SHOW_PROJECTION_TO_gdlglobal"><b>ac_beam_show_projection_to</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">vertical view depth limitation of the beam:<br/>
1 – To Floor Plan Range, 2 – To Absolute Display Limit, 3 – Entire Element</td>
</tr>

</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
</tbody>
</table>

### Geometric data

<table>
<tbody>
<tr>
<td id="AC_BEAM_PROFILE_NAME_gdlglobal"><b>ac_beam_profile_name</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">profile name if complex with profile attribute, “Custom_Profile_i” if complex with custom profile<br/>
(<span><strong>i</strong></span> being the id of the placed beam) or “n/a” if the beam is rectangular</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_BEAM_INCLINATION_gdlglobal"><b>ac_beam_inclination</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">inclination angle of the beam relative to the horizontal line</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="AC_BEAM_TWIST_ANGLE_gdlglobal"><b>ac_beam_twist_angle</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">twist angle of the cross section (0.0 for non-complex beams)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
</tbody>
</table>

## Parameters for roof attributes

### Floor plan display

<table>
<tbody>
<tr>
<td id="AC_ROOF_OVERHEAD_PEN_gdlglobal"><b>ac_roof_overhead_pen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">pen of the above view edges of the roof (overhead) [floor plan only]</td>
</tr>
<tr>
<td id="AC_ROOF_OVERHEAD_LINETYPE_gdlglobal"><b>ac_roof_overhead_linetype</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">line type of the above view edges of the roof (overhead) [floor plan only]</td>
</tr>
<tr>
<td id="AC_ROOF_DISPLAY_OPTION_gdlglobal"><b>ac_roof_display_option</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">floor plan display option of the roof:<br/>
1 – Projected, 2 – Projected with Overhead, 3 – Symbolic, 4 – OutLines Only, 5 – Overhead All</td>
</tr>
<tr>
<td id="AC_ROOF_SHOW_PROJECTION_TO_gdlglobal"><b>ac_roof_show_projection_to</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">vertical view depth limitation of the roof:<br/>
1 – To Floor Plan Range, 2 – To Absolute Display Limit, 3 – Entire Element</td>
</tr>
</tbody>
</table>
