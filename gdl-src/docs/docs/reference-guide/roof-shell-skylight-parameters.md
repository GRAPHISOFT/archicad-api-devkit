---
title: Roof, Shell and Skylight Parameters
old_url: https://gdl.graphisoft.com/reference-guide/roof-shell-skylight-parameters/
wp_id: 1681
---

# Roof, Shell and Skylight Parameters

### Skylight parameters – available for listing and labels only

<table>
<tbody>
<tr>
<td id="SKYL_MARKER_TXT_gdlglobal"><b>SKYL_MARKER_TXT</b></td>
<td>skylight marker text</td>
</tr>
<tr>
<td id="SKYL_OPENING_SURF_gdlglobal"><b>SKYL_OPENING_SURF</b></td>
<td>skylight opening surface</td>
</tr>
<tr>
<td id="SKYL_OPENING_VOLUME_gdlglobal"><b>SKYL_OPENING_VOLUME</b></td>
<td>volume of the opening cut by the skylight</td>
</tr>
<tr>
<td id="SKYL_OPENING_HEIGHT_gdlglobal"><b>SKYL_OPENING_HEIGHT</b></td>
<td>skylight opening height</td>
</tr>
<tr>
<td id="SKYL_OPENING_WIDTH_gdlglobal"><b>SKYL_OPENING_WIDTH</b></td>
<td>skylight opening width</td>
</tr>
<tr>
<td id="SKYL_HEADER_HEIGHT_gdlglobal"><b>SKYL_HEADER_HEIGHT</b></td>
<td>skylight header height</td>
</tr>
<tr>
<td id="SKYL_SILL_HEIGHT_gdlglobal"><b>SKYL_SILL_HEIGHT</b></td>
<td>skylight sill height</td>
</tr>
</tbody>
</table>

### Roof parameters – available for skylights, listing and labels

<table>
<tbody>
<tr>
<td id="ROOF_THICKNESS_gdlglobal"><b>ROOF_THICKNESS</b></td>
<td>thickness of the roof</td>
</tr>
<tr>
<td id="ROOF_ANGLE_gdlglobal"><b>ROOF_ANGLE</b></td>
<td>slope of the roof</td>
</tr>
<tr>
<td id="ROOF_MAT_TOP_gdlglobal"><b>ROOF_MAT_TOP</b></td>
<td>surface attribute index of the top surface of the roof</td>
</tr>
<tr>
<td id="ROOF_MAT_EDGE_gdlglobal"><b>ROOF_MAT_EDGE</b></td>
<td>surface attribute index of the edges of the roof</td>
</tr>
<tr>
<td id="ROOF_MAT_BOTT_gdlglobal"><b>ROOF_MAT_BOTT</b></td>
<td>surface attribute index of the bottom surface of the roof</td>
</tr>
<tr>
<td id="ROOF_LINETYPE_gdlglobal"><b>ROOF_LINETYPE</b></td>
<td>line type of the roof</td>
</tr>
<tr>
<td colspan="2">applied on the contours only in the floor plan window</td>
</tr>
<tr>
<td id="ROOF_FILL_gdlglobal"><b>ROOF_FILL</b></td>
<td>fill of the roof</td>
</tr>
<tr>
<td colspan="2">fill index – its value is negative in case of a composite structure</td>
</tr>
<tr>
<td id="ROOF_FILL_PEN_gdlglobal"><b>ROOF_FILL_PEN</b></td>
<td>pen of the fill of the roof</td>
</tr>
<tr>
<td id="ROOF_FBGD_PEN_gdlglobal"><b>ROOF_FBGD_PEN</b></td>
<td>pen of the background of the fill of the roof</td>
</tr>
<tr>
<td id="ROOF_COMPS_NAME_gdlglobal"><b>ROOF_COMPS_NAME</b></td>
<td>name of the composite structure of the roof</td>
</tr>
<tr>
<td id="ROOF_BMAT_NAME_gdlglobal"><b>ROOF_BMAT_NAME</b></td>
<td>building material name of the roof, empty string for composite roofs</td>
</tr>
<tr>
<td id="ROOF_BMAT_gdlglobal"><b>ROOF_BMAT</b></td>
<td>building material index of the roof, 0 for composite roofs</td>
</tr>
<tr>
<td colspan="2"><em><span> Compatibility: introduced in ARCHICAD 21.</span></em></td>
</tr>
<td id="ROOF_SKINS_NUMBER_gdlglobal"><b>ROOF_SKINS_NUMBER</b></td>
<td>number of composite roof skins</td>

<tr>
<td colspan="2">range of 1 to 8, 0 if single fill applied</td>
</tr>
<tr>
<td id="ROOF_SKINS_PARAMS_gdlglobal"><b>ROOF_SKINS_PARAMS</b></td>
<td>parameters of the composite roof skin</td>
</tr>
<tr>
<td colspan="2">array with 18 columns with arbitrary number of rows:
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
<li>[17] core skin status (if no core skin exists, the thickest skin)</li>
<li>[18] building material index</li>
</ul>
<p>core status: 0 – not part, 1 – part, 3 – last skin of core, fill orientation: 0 – global, 1 – local;<br/>
skin type: in the current always 0 – cut, it can be used as in walls later; finish skin status: 0 not finish skin, 1: finish skin</p></td>
</tr>
<tr>
<td id="ROOF_SKINS_BMAT_NAMES_gdlglobal"><b>ROOF_SKINS_BMAT_NAMES</b></td>
<td>building material names of the composite roof skin</td>
</tr>
<tr>
<td colspan="2">array with 1 column: building material name of the skin and with arbitrary number of rows.</td>
</tr>
<tr>
<td id="ROOF_SECT_PEN_gdlglobal"><b>ROOF_SECT_PEN</b></td>
<td>pen of the contours of the roof cut surfaces</td>
</tr>
<tr>
<td colspan="2">applied on contours of cut surfaces both in floor plan and section/elevation windows</td>
</tr>
<tr>
<td id="ROOF_VIEW_PEN_gdlglobal"><b>ROOF_VIEW_PEN</b></td>
<td>pen of the roof on view</td>
</tr>
<tr>
<td colspan="2">applied on all edges in 3D window and on outline edges (edges on view below cutting plane) in floor plan and section/elevation windows</td>
</tr>
</tbody>
</table>

### Roof parameters – available for listing and labels only

<table>
<tbody>
<tr>
<td id="ROOF_BOTTOM_SURF_gdlglobal"><b>ROOF_BOTTOM_SURF</b></td>
<td>bottom surface area of the roof</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface area of the holes, which are bigger than the given value</td>
</tr>
<tr>
<td id="ROOF_GROSS_BOTTOM_SURF_gdlglobal"><b>ROOF_GROSS_BOTTOM_SURF</b></td>
<td>gross surface area of the roof bottom</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of the holes</td>
</tr>
<tr>
<td id="ROOF_BOTTOM_SURF_CON_gdlglobal"><b>ROOF_BOTTOM_SURF_CON</b></td>
<td>conditional bottom surface area of the roof</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of the holes, which are bigger than the given value</td>
</tr>
<tr>
<td id="ROOF_TOP_SURF_gdlglobal"><b>ROOF_TOP_SURF</b></td>
<td>top surface area of the roof</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface area of the holes, which are bigger than the given value</td>
</tr>
<tr>
<td id="ROOF_GROSS_TOP_SURF_gdlglobal"><b>ROOF_GROSS_TOP_SURF</b></td>
<td>gross surface area of the roof top</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of the holes</td>
</tr>
<tr>
<td id="ROOF_TOP_SURF_CON_gdlglobal"><b>ROOF_TOP_SURF_CON</b></td>
<td>conditional surface area of the roof</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of the holes, which are bigger than the given value</td>
</tr>
<tr>
<td id="ROOF_EDGE_SURF_gdlglobal"><b>ROOF_EDGE_SURF</b></td>
<td>surface area of the edge of the roof</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface area of the holes</td>
</tr>
<tr>
<td id="ROOF_GROSS_EDGE_SURF_gdlglobal"><b>ROOF_GROSS_EDGE_SURF</b></td>
<td>gross surface area of the roof edges</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of the holes</td>
</tr>
<tr>
<td id="ROOF_CONTOUR_AREA_gdlglobal"><b>ROOF_CONTOUR_AREA</b></td>
<td>area covered by the roof</td>
</tr>
<tr>
<td id="ROOF_PERIMETER_gdlglobal"><b>ROOF_PERIMETER</b></td>
<td>perimeter of the roof</td>
</tr>
<tr>
<td id="ROOF_VOLUME_gdlglobal"><b>ROOF_VOLUME</b></td>
<td>volume of the roof</td>
</tr>
<tr>
<td colspan="2">not reduced by the volume of holes</td>
</tr>
<tr>
<td id="ROOF_GROSS_VOLUME_gdlglobal"><b>ROOF_GROSS_VOLUME</b></td>
<td>gross volume of the roof</td>
</tr>
<tr>
<td colspan="2">reduced by the volume of holes</td>
</tr>
<tr>
<td id="ROOF_VOLUME_CON_gdlglobal"><b>ROOF_VOLUME_CON</b></td>
<td>conditional volume of the roof</td>
</tr>
<tr>
<td colspan="2">reduced by the volume of holes, which are bigger than the given value</td>
</tr>
<tr>
<td id="ROOF_SEGMENTS_NR_gdlglobal"><b>ROOF_SEGMENTS_NR</b></td>
<td>number of segments of the roof</td>
</tr>
<tr>
<td id="ROOF_HOLES_NR_gdlglobal"><b>ROOF_HOLES_NR</b></td>
<td>number of holes in the roof</td>
</tr>
<tr>
<td id="ROOF_HOLES_AREA_gdlglobal"><b>ROOF_HOLES_AREA</b></td>
<td>area of holes in the roof</td>
</tr>
<tr>
<td id="ROOF_HOLES_PRM_gdlglobal"><b>ROOF_HOLES_PRM</b></td>
<td>perimeter of holes in the roof</td>
</tr>
<tr>
<td id="ROOF_INSU_THICKNESS_gdlglobal"><b>ROOF_INSU_THICKNESS</b></td>
<td>roof insulation skin thickness</td>
</tr>
<tr>
<td id="ROOF_RIDGE_gdlglobal"><b>ROOF_RIDGE</b></td>
<td>roof ridges length</td>
</tr>
<tr>
<td id="ROOF_VALLEY_gdlglobal"><b>ROOF_VALLEY</b></td>
<td>roof valleys length</td>
</tr>
<tr>
<td id="ROOF_GABLE_gdlglobal"><b>ROOF_GABLE</b></td>
<td>roof gables length</td>
</tr>
<tr>
<td id="ROOF_HIP_gdlglobal"><b>ROOF_HIP</b></td>
<td>roof hips length</td>
</tr>
<tr>
<td id="ROOF_EAVES_gdlglobal"><b>ROOF_EAVES</b></td>
<td>roof eaves length</td>
</tr>
<tr>
<td id="ROOF_PEAK_gdlglobal"><b>ROOF_PEAK</b></td>
<td>roof peaks length</td>
</tr>
<tr>
<td id="ROOF_SIDE_WALL_gdlglobal"><b>ROOF_SIDE_WALL</b></td>
<td>roof side wall connection length</td>
</tr>
<tr>
<td id="ROOF_END_WALL_gdlglobal"><b>ROOF_END_WALL</b></td>
<td>roof end wall connection length</td>
</tr>
<tr>
<td id="ROOF_TRANSITION_DOME_gdlglobal"><b>ROOF_TRANSITION_DOME</b></td>
<td>roof dome connection length</td>
</tr>
<tr>
<td id="ROOF_TRANSITION_HOLLOW_gdlglobal"><b>ROOF_TRANSITION_HOLLOW</b></td>
<td>roof hollow connection length</td>
</tr>
</tbody>
</table>

### Common Parameters for Shells and Roofs – available for listing and labels only

<table>
<tbody>
<tr>
<td id="SHELLBASE_THICKNESS_gdlglobal"><b>SHELLBASE_THICKNESS</b></td>
<td>thickness of the shell/roof/slab</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_THICKNESS for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_MAT_REFERENCE_gdlglobal"><b>SHELLBASE_MAT_REFERENCE</b></td>
<td>surface attribute index of the bottom surface of the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_MAT_BOTT for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_MAT_EDGE_gdlglobal"><b>SHELLBASE_MAT_EDGE</b></td>
<td>surface attribute index of the edges of the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_MAT_EDGE for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_MAT_OPPOSITE_gdlglobal"><b>SHELLBASE_MAT_OPPOSITE</b></td>
<td>surface attribute index of the top surface of the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_MAT_TOP for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_LINETYPE_gdlglobal"><b>SHELLBASE_LINETYPE</b></td>
<td>line type of the shell/roof</td>
</tr>
<tr>
<td colspan="2">applied on the contours only in the floor plan window, equal to ROOF_LINETYPE for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_FILL_gdlglobal"><b>SHELLBASE_FILL</b></td>
<td>fill of the shell/roof</td>
</tr>
<tr>
<td colspan="2">fill index – its value is negative in case of a composite structure, equal to ROOF_FILL for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_FILL_PEN_gdlglobal"><b>SHELLBASE_FILL_PEN</b></td>
<td>pen of the fill of the roof shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_FILL_PEN for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_FBGD_PEN_gdlglobal"><b>SHELLBASE_FBGD_PEN</b></td>
<td>pen of the background of the fill of the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_FBGD_PEN for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_COMPS_NAME_gdlglobal"><b>SHELLBASE_COMPS_NAME</b></td>
<td>name of the composite structure of the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_COMPS_NAME for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_BMAT_NAME_gdlglobal"><b>SHELLBASE_BMAT_NAME</b></td>
<td>building material name of the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_BMAT_NAME for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_BMAT_gdlglobal"><b>SHELLBASE_BMAT</b></td>
<td>building material index of the shell/roof</td>
</tr>
<tr>
<td colspan="2"><em><span>Compatibility: introduces in ARCHICAD 21.</span></em></td>
</tr>
<tr>
<td colspan="2">equal to ROOF_BMAT for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_SKINS_NUMBER_gdlglobal"><b>SHELLBASE_SKINS_NUMBER</b></td>
<td>number of composite roof skins shell/roof</td>
</tr>
<tr>
<td colspan="2">range of 1 to 8, 0 if single fill applied, equal to ROOF_SKINS_NR for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_SKINS_PARAMS_gdlglobal"><b>SHELLBASE_SKINS_PARAMS</b></td>
<td>parameters of the composite roof skin shell/roof</td>
</tr>
<tr>
<td colspan="2">array with 18 columns with arbitrary number of rows:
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
<li>[17] core skin status (if no core skin exists, the thickest skin)</li>
<li>[18] building material index</li>
</ul>
<p>core status: 0 – not part, 1 – part, 3 – last skin of core, fill orientation: 0 – global, 1 – local;<br/>
skin type: in the current always 0 – cut, it can be used as in walls later; finish skin status: 0 not finish skin, 1: finish skinequal to ROOF_SKINS_PARAMS for roofs</p></td>
</tr>
<tr>
<td id="SHELLBASE_SKINS_BMAT_NAMES_gdlglobal"><b>SHELLBASE_SKINS_BMAT_NAMES</b></td>
<td>building material names of the composite roof skin shell/roof</td>
</tr>
<tr>
<td colspan="2">array with 1 column: building material name of the skin and with arbitrary number of rows.
<p>equal to ROOF_SKINS_BMAT_NAMES for roofs</p></td>
</tr>
<tr>
<td id="SHELLBASE_SECT_PEN_gdlglobal"><b>SHELLBASE_SECT_PEN</b></td>
<td>pen of the contours of the roof cut surfaces shell/roof</td>
</tr>
<tr>
<td colspan="2">applied on contours of cut surfaces both in floor plan and section/elevation windows, equal to ROOF_SECT_PEN for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_VIEW_PEN_gdlglobal"><b>SHELLBASE_VIEW_PEN</b></td>
<td>pen of the roof on view shell/roof</td>
</tr>
<tr>
<td colspan="2">applied on all edges in 3D window and on outline edges (edges on view below cutting plane) in floor plan and section/elevation windows,<br/>
equal to ROOF_VIEW_PEN for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_REFERENCE_SURF_gdlglobal"><b>SHELLBASE_REFERENCE_SURF</b></td>
<td>reference side surface of the shell/roof</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface of holes, equal to ROOF_BOTTOM_SURF for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_COND_REFERENCE_SURF_gdlglobal"><b>SHELLBASE_COND_REFERENCE_SURF</b></td>
<td>conditional reference side surface of the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_BOTTOM_SURF_CON for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_GROSS_REFERENCE_SURF_gdlglobal"><b>SHELLBASE_GROSS_REFERENCE_SURF</b></td>
<td>gross surface of the shell/roof reference side</td>
</tr>
<tr>
<td colspan="2">reduced by the surface of the holes, equal to ROOF_GROSS_BOTTOM_SURF for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_OPPOSITE_SURF_gdlglobal"><b>SHELLBASE_OPPOSITE_SURF</b></td>
<td>surface of the opposite side to the reference side of the shell/roof</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface of holes, equal to ROOF_TOP_SURF for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_COND_OPPOSITE_SURF_gdlglobal"><b>SHELLBASE_COND_OPPOSITE_SURF</b></td>
<td>conditional surface of the opposite side to the reference side of the shell/roof</td>
</tr>
<tr>
<td colspan="2">reduced by the surface of the holes, which are bigger than the given value; equal to ROOF_TOP_SURF_CON for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_GROSS_OPPOSITE_SURF_gdlglobal"><b>SHELLBASE_GROSS_OPPOSITE_SURF</b></td>
<td>gross surface of the opposite side to the reference side of the shell/roof</td>
</tr>
<tr>
<td colspan="2">reduced by the surface of the holes, equal to ROOF_GROSS_TOP_SURF for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_EDGE_SURF_gdlglobal"><b>SHELLBASE_EDGE_SURF</b></td>
<td>surface of the edge of the shell/roof</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface of holes, equal to ROOF_EDGE_SURF for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_GROSS_EDGE_SURF_gdlglobal"><b>SHELLBASE_GROSS_EDGE_SURF</b></td>
<td>gross surface of the shell/roof edges</td>
</tr>
<tr>
<td colspan="2">reduced by the surface of holes, equal to ROOF_GROSS_EDGE_SURF for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_PERIMETER_gdlglobal"><b>SHELLBASE_PERIMETER</b></td>
<td>perimeter of the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_PERIMETER for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_VOLUME_gdlglobal"><b>SHELLBASE_VOLUME</b></td>
<td>volume of the shell/roof</td>
</tr>
<tr>
<td colspan="2">not reduced by the volume of holes, equal to ROOF_VOLUME for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_COND_VOLUME_gdlglobal"><b>SHELLBASE_COND_VOLUME</b></td>
<td>conditional volume of the roof shell/roof</td>
</tr>
<tr>
<td colspan="2">reduced by the volume of holes, which are bigger than the given value; equal to ROOF_VOLUME_CON for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_GROSS_VOLUME_gdlglobal"><b>SHELLBASE_GROSS_VOLUME</b></td>
<td>gross volume of the roof shell/roof</td>
</tr>
<tr>
<td colspan="2">reduced by the volume of holes, equal to ROOF_GROSS_VOLUME for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_HOLES_NR_gdlglobal"><b>SHELLBASE_HOLES_NR</b></td>
<td>number of holes in the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_HOLES_NR for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_HOLES_SURF_gdlglobal"><b>SHELLBASE_HOLES_SURF</b></td>
<td>surface of holes in the shell/roof</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_HOLES_AREA for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_HOLES_PRM_gdlglobal"><b>SHELLBASE_HOLES_PRM</b></td>
<td>perimeter of holes in the shell</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_HOLES_PRM for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_OPENINGS_NR_gdlglobal"><b>SHELLBASE_OPENINGS_NR</b></td>
<td>number of openings in the shell</td>
</tr>
<tr>
<td><b>SHELLBASE_OPENINGS_SURF</b></td>
<td>surface of openings in the shell</td>
</tr>
<tr>
<td id="SHELLBASE_INSU_THICKNESS_gdlglobal"><b>SHELLBASE_INSU_THICKNESS</b></td>
<td>shell/roof insulation skin thickness</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_INSU_THICKNESS for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_RIDGE_gdlglobal"><b>SHELLBASE_RIDGE</b></td>
<td>shell/roof ridges length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_RIDGE for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_VALLEY_gdlglobal"><b>SHELLBASE_VALLEY</b></td>
<td>shell/roof valleys length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_VALLEY for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_GABLE_gdlglobal"><b>SHELLBASE_GABLE</b></td>
<td>shell/roof gables length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_GABLE for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_HIP_gdlglobal"><b>SHELLBASE_HIP</b></td>
<td>shell/roof hips length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_HIP for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_EAVES_gdlglobal"><b>SHELLBASE_EAVES</b></td>
<td>shell/roof eaves length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_EAVES for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_PEAK_gdlglobal"><b>SHELLBASE_PEAK</b></td>
<td>shell/roof peaks length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_PEAK for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_SIDE_WALL_gdlglobal"><b>SHELLBASE_SIDE_WALL</b></td>
<td>shell/roof side wall connection length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_SIDE_WALL for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_END_WALL_gdlglobal"><b>SHELLBASE_END_WALL</b></td>
<td>shell/roof end wall connection length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_END_WALL for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_TRANSITION_DOME_gdlglobal"><b>SHELLBASE_TRANSITION_DOME</b></td>
<td>shell/roof dome connection length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_TRANSITION_DOME for roofs</td>
</tr>
<tr>
<td id="SHELLBASE_TRANSITION_HOLLOW_gdlglobal"><b>SHELLBASE_TRANSITION_HOLLOW</b></td>
<td>shell/roof hollow connection length</td>
</tr>
<tr>
<td colspan="2">equal to ROOF_TRANSITION_HOLLOW for roofs</td>
</tr>
</tbody>
</table>
