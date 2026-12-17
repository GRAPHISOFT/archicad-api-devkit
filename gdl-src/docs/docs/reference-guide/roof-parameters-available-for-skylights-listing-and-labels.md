---
title: "Roof parameters - available for skylights, listing and labels"
docbook_id: RoofGlobals_section
---

# Roof parameters - available for skylights, listing and labels

<a id="ROOF_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ROOF_THICKNESS</b></td><td>thickness of the roof</td></tr>
</table>

<a id="ROOF_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>ROOF_ANGLE</b></td><td>slope of the roof</td></tr>
</table>

<a id="ROOF_MAT_TOP_gdlglobal"></a>

<table>
<tr><td><b>ROOF_MAT_TOP</b></td><td>surface attribute index of the top surface of the roof</td></tr>
</table>

<a id="ROOF_MAT_EDGE_gdlglobal"></a>

<table>
<tr><td><b>ROOF_MAT_EDGE</b></td><td>surface attribute index of the edges of the roof</td></tr>
</table>

<a id="ROOF_MAT_BOTT_gdlglobal"></a>

<table>
<tr><td><b>ROOF_MAT_BOTT</b></td><td>surface attribute index of the bottom surface of the roof</td></tr>
</table>

<a id="ROOF_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ROOF_LINETYPE</b></td><td>line type of the roof</td></tr>
<tr><td colspan="2">
<p>
                            applied on the contours only in the floor plan window
                        </p>
</td></tr>
</table>

<a id="ROOF_FILL_gdlglobal"></a>

<table>
<tr><td><b>ROOF_FILL</b></td><td>fill of the roof</td></tr>
<tr><td colspan="2">
<p>
                            fill index - its value is negative in case of a composite structure
                        </p>
</td></tr>
</table>

<a id="ROOF_FILL_PEN_gdlglobal"></a>

<table>
<tr><td><b>ROOF_FILL_PEN</b></td><td>pen of the fill of the roof</td></tr>
</table>

<a id="ROOF_FBGD_PEN_gdlglobal"></a>

<table>
<tr><td><b>ROOF_FBGD_PEN</b></td><td>pen of the background of the fill of the roof</td></tr>
</table>

<a id="ROOF_COMPS_NAME_gdlglobal"></a>

<table>
<tr><td><b>ROOF_COMPS_NAME</b></td><td>name of the composite structure of the roof</td></tr>
</table>

<a id="ROOF_BMAT_NAME_gdlglobal"></a>

<table>
<tr><td><b>ROOF_BMAT_NAME</b></td><td>building material name of the roof, empty string for composite roofs</td></tr>
</table>

<a id="ROOF_BMAT_gdlglobal"></a>

<table>
<tr><td><b>ROOF_BMAT</b></td><td>building material index of the roof, 0 for composite roofs</td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 21.</span>
</p>
</td></tr>
</table>

<a id="ROOF_SKINS_NUMBER_gdlglobal"></a>

<table>
<tr><td><b>ROOF_SKINS_NUMBER</b></td><td>number of composite roof skins</td></tr>
<tr><td colspan="2">
<p>
                            range of 1 to 8, 0 if single fill applied
                        </p>
</td></tr>
</table>

<a id="ROOF_SKINS_PARAMS_gdlglobal"></a>

<table>
<tr><td><b>ROOF_SKINS_PARAMS</b></td><td>parameters of the composite roof skin</td></tr>
<tr><td colspan="2">
<p>
                            array with 18 columns with arbitrary number of rows:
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
</td></tr>
</table>

<a id="ROOF_SKINS_BMAT_NAMES_gdlglobal"></a>

<table>
<tr><td><b>ROOF_SKINS_BMAT_NAMES</b></td><td>building material names of the composite roof skin</td></tr>
<tr><td colspan="2">
<p>
                            array with 1 column: building material name of the skin and with arbitrary number of rows.
                        </p>
</td></tr>
</table>

<a id="ROOF_SECT_PEN_gdlglobal"></a>

<table>
<tr><td><b>ROOF_SECT_PEN</b></td><td>pen of the contours of the roof cut surfaces</td></tr>
<tr><td colspan="2">
<p>
                            applied on contours of cut surfaces both in floor plan and section/elevation windows
                        </p>
</td></tr>
</table>

<a id="ROOF_VIEW_PEN_gdlglobal"></a>

<table>
<tr><td><b>ROOF_VIEW_PEN</b></td><td>pen of the roof on view</td></tr>
<tr><td colspan="2">
<p>
                            applied on all edges in 3D window and on outline edges (edges on view below cutting plane) in floor plan and section/elevation windows
                        </p>
</td></tr>
</table>
