---
title: "Common Parameters for Shells and Roofs - available for listing and labels only"
docbook_id: ShellGlobals_section
---

# Common Parameters for Shells and Roofs - available for listing and labels only

<a id="SHELLBASE_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_THICKNESS</b></td><td>thickness of the shell/roof/slab</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_THICKNESS for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_MAT_REFERENCE_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_MAT_REFERENCE</b></td><td>surface attribute index of the bottom surface of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_MAT_BOTT for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_MAT_EDGE_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_MAT_EDGE</b></td><td>surface attribute index of the edges of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_MAT_EDGE for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_MAT_OPPOSITE_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_MAT_OPPOSITE</b></td><td>surface attribute index of the top surface of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_MAT_TOP for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_LINETYPE</b></td><td>line type of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            applied on the contours only in the floor plan window, equal to ROOF_LINETYPE for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_FILL_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_FILL</b></td><td>fill of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            fill index - its value is negative in case of a composite structure, equal to ROOF_FILL for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_FILL_PEN_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_FILL_PEN</b></td><td>pen of the fill of the roof shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_FILL_PEN for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_FBGD_PEN_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_FBGD_PEN</b></td><td>pen of the background of the fill of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_FBGD_PEN for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_COMPS_NAME_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_COMPS_NAME</b></td><td>name of the composite structure of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_COMPS_NAME for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_BMAT_NAME_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_BMAT_NAME</b></td><td>building material name of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_BMAT_NAME for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_BMAT_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_BMAT</b></td><td>building material index of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 21.</span>
</p>
<p>
                            equal to ROOF_BMAT for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_SKINS_NUMBER_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_SKINS_NUMBER</b></td><td>number of composite roof skins shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            range of 1 to 8, 0 if single fill applied, equal to ROOF_SKINS_NR for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_SKINS_PARAMS_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_SKINS_PARAMS</b></td><td>parameters of the composite roof skin shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            array with 18 columnswith arbitrary number of rows:
                        </p>
<div><ul><li><p>
                                    [1] fill
                                </p></li><li><p>
                                    [2] thickness
                                </p></li><li><p>
                                    [3] (old contour pen)
                                </p></li><li><p>
                                    [4] pen of fill
                                </p></li><li><p>
                                    [5] pen of fill background
                                </p></li><li><p>
                                    [6] core status
                                </p></li><li><p>
                                    [7] upper line pen
                                </p></li><li><p>
                                    [8] upper line type
                                </p></li><li><p>
                                    [9] lower line pen
                                </p></li><li><p>
                                    [10] lower line type
                                </p></li><li><p>
                                    [11] end face pen
                                </p></li><li><p>
                                    [12] fill orientation
                                </p></li><li><p>
                                    [13] skin type
                                </p></li><li><p>
                                    [14] end face line type
                                </p></li><li><p>
                                    [15] finish skin status
                                </p></li><li><p>
                                    [16] oriented fill status
                                </p></li><li><p>
                                    [17] core skin status (if no core skin exists, the thickest skin)
                                </p></li><li><p>
                                    [18] building material index.
                                </p></li></ul></div>
<p>
                            core status: 0 - not part, 1 - part, 3 - last skin of core, fill orientation: 0 - global, 1 - local;
                            skin type: in the current Archicad always 0 - cut, it can be used as in walls later; finish skin status: 0 not finish skin, 1: finish skin
                        </p>
<p>
                            equal to ROOF_SKINS_PARAMS for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_SKINS_BMAT_NAMES_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_SKINS_BMAT_NAMES</b></td><td>building material names of the composite roof skin shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            array with 1 column: building material name of the skin and with arbitrary number of rows.
                        </p>
<p>
                            equal to ROOF_SKINS_BMAT_NAMES for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_SECT_PEN_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_SECT_PEN</b></td><td>pen of the contours of the roof cut surfaces shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            applied on contours of cut surfaces both in floor plan and section/elevation windows, equal to ROOF_SECT_PEN for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_VIEW_PEN_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_VIEW_PEN</b></td><td>pen of the roof on view shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            applied on all edges in 3D window and on outline edges (edges on view below cutting plane) in floor plan and section/elevation windows,
                            equal to ROOF_VIEW_PEN for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_REFERENCE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_REFERENCE_SURF</b></td><td>reference side surface of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            not reduced by the surface of holes, equal to ROOF_BOTTOM_SURF for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_COND_REFERENCE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_COND_REFERENCE_SURF</b></td><td>conditional reference side surface of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_BOTTOM_SURF_CON for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_GROSS_REFERENCE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_GROSS_REFERENCE_SURF</b></td><td>gross surface of the shell/roof reference side</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface of the holes, equal to ROOF_GROSS_BOTTOM_SURF for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_OPPOSITE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_OPPOSITE_SURF</b></td><td>surface of the opposite side to the reference side of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            not reduced by the surface of holes, equal to ROOF_TOP_SURF for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_COND_OPPOSITE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_COND_OPPOSITE_SURF</b></td><td>conditional surface of the opposite side to the reference side of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface of the holes, which are bigger than the given value; equal to ROOF_TOP_SURF_CON for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_GROSS_OPPOSITE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_GROSS_OPPOSITE_SURF</b></td><td>gross surface of the opposite side to the reference side of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface of the holes, equal to ROOF_GROSS_TOP_SURF for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_EDGE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_EDGE_SURF</b></td><td>surface of the edge of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            not reduced by the surface of holes, equal to ROOF_EDGE_SURF for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_GROSS_EDGE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_GROSS_EDGE_SURF</b></td><td>gross surface of the shell/roof edges</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface of holes, equal to ROOF_GROSS_EDGE_SURF for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_PERIMETER_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_PERIMETER</b></td><td>perimeter of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_PERIMETER for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_VOLUME</b></td><td>volume of the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            not reduced by the volume of holes, equal to ROOF_VOLUME for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_COND_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_COND_VOLUME</b></td><td>conditional volume of the roof shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the volume of holes, which are bigger than the given value; equal to ROOF_VOLUME_CON for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_GROSS_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_GROSS_VOLUME</b></td><td>gross volume of the roof shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the volume of holes, equal to ROOF_GROSS_VOLUME for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_HOLES_NR_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_HOLES_NR</b></td><td>number of holes in the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_HOLES_NR for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_HOLES_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_HOLES_SURF</b></td><td>surface of holes in the shell/roof</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_HOLES_AREA for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_HOLES_PRM_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_HOLES_PRM</b></td><td>perimeter of holes in the shell</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_HOLES_PRM for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_OPENINGS_NR_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_OPENINGS_NR</b></td><td>number of openings in the shell</td></tr>
</table>

<a id="SHELLBASE_OPENINGS_SURF_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_OPENINGS_SURF</b></td><td>surface of openings in the shell</td></tr>
</table>

<a id="SHELLBASE_INSU_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_INSU_THICKNESS</b></td><td>shell/roof insulation skin thickness</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_INSU_THICKNESS for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_RIDGE_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_RIDGE</b></td><td>shell/roof ridges length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_RIDGE for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_VALLEY_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_VALLEY</b></td><td>shell/roof valleys length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_VALLEY for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_GABLE_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_GABLE</b></td><td>shell/roof gables length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_GABLE for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_HIP_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_HIP</b></td><td>shell/roof hips length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_HIP for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_EAVES_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_EAVES</b></td><td>shell/roof eaves length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_EAVES for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_PEAK_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_PEAK</b></td><td>shell/roof peaks length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_PEAK for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_SIDE_WALL_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_SIDE_WALL</b></td><td>shell/roof side wall connection length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_SIDE_WALL for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_END_WALL_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_END_WALL</b></td><td>shell/roof end wall connection length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_END_WALL for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_TRANSITION_DOME_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_TRANSITION_DOME</b></td><td>shell/roof dome connection length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_TRANSITION_DOME for roofs
                        </p>
</td></tr>
</table>

<a id="SHELLBASE_TRANSITION_HOLLOW_gdlglobal"></a>

<table>
<tr><td><b>SHELLBASE_TRANSITION_HOLLOW</b></td><td>shell/roof hollow connection length</td></tr>
<tr><td colspan="2">
<p>
                            equal to ROOF_TRANSITION_HOLLOW for roofs
                        </p>
</td></tr>
</table>
