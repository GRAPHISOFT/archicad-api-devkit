---
title: "Slab parameters - available for listing and labels only"
docbook_id: SlabGlobals_section
---

# Slab parameters - available for listing and labels only

<a id="SLAB_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>SLAB_THICKNESS</b></td><td>thickness of the slab</td></tr>
</table>

<a id="SLAB_ELEVATION_TOP_gdlglobal"></a>

<table>
<tr><td><b>SLAB_ELEVATION_TOP</b></td><td>top elevation of the slab</td></tr>
</table>

<a id="SLAB_ELEVATION_BOTTOM_gdlglobal"></a>

<table>
<tr><td><b>SLAB_ELEVATION_BOTTOM</b></td><td>bottom elevation of the slab</td></tr>
</table>

<a id="SLAB_MAT_TOP_gdlglobal"></a>

<table>
<tr><td><b>SLAB_MAT_TOP</b></td><td>surface attribute index of the top surface of the slab</td></tr>
</table>

<a id="SLAB_MAT_EDGE_gdlglobal"></a>

<table>
<tr><td><b>SLAB_MAT_EDGE</b></td><td>surface attribute index of the edges of the slab</td></tr>
</table>

<a id="SLAB_MAT_BOTT_gdlglobal"></a>

<table>
<tr><td><b>SLAB_MAT_BOTT</b></td><td>surface attribute index of the bottom surface of the slab</td></tr>
</table>

<a id="SLAB_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>SLAB_LINETYPE</b></td><td>line type of the slab</td></tr>
</table>

<a id="SLAB_FILL_gdlglobal"></a>

<table>
<tr><td><b>SLAB_FILL</b></td><td>fill of the slab</td></tr>
<tr><td colspan="2">
<p>
                            fill index - its value is negative in case of a composite structure
                        </p>
</td></tr>
</table>

<a id="SLAB_FILL_PEN_gdlglobal"></a>

<table>
<tr><td><b>SLAB_FILL_PEN</b></td><td>pen of the fill of the slab</td></tr>
</table>

<a id="SLAB_FBGD_PEN_gdlglobal"></a>

<table>
<tr><td><b>SLAB_FBGD_PEN</b></td><td>pen of the background of the fill of the slab</td></tr>
</table>

<a id="SLAB_COMPS_NAME_gdlglobal"></a>

<table>
<tr><td><b>SLAB_COMPS_NAME</b></td><td>name of the composite structure of the slab</td></tr>
</table>

<a id="SLAB_BMAT_NAME_gdlglobal"></a>

<table>
<tr><td><b>SLAB_BMAT_NAME</b></td><td>building material name of the slab, empty string for composite slabs</td></tr>
</table>

<a id="SLAB_BMAT_gdlglobal"></a>

<table>
<tr><td><b>SLAB_BMAT</b></td><td>building material index of the slab, 0 for composite slabs</td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 21.</span>
</p>
</td></tr>
</table>

<a id="SLAB_SKINS_NUMBER_gdlglobal"></a>

<table>
<tr><td><b>SLAB_SKINS_NUMBER</b></td><td>number of composite slab skins</td></tr>
<tr><td colspan="2">
<p>
                            range of 1 to 8, 0 if single fill applied
                        </p>
</td></tr>
</table>

<a id="SLAB_SKINS_PARAMS_gdlglobal"></a>

<table>
<tr><td><b>SLAB_SKINS_PARAMS</b></td><td>parameters of the composite slab skins</td></tr>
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

<a id="SLAB_SKINS_BMAT_NAMES_gdlglobal"></a>

<table>
<tr><td><b>SLAB_SKINS_BMAT_NAMES</b></td><td>building material names of the composite slab skins</td></tr>
<tr><td colspan="2">
<p>
                            array with 1 column: building material name of the skin and with arbitrary number of rows.
                        </p>
</td></tr>
</table>

<a id="SLAB_SECT_PEN_gdlglobal"></a>

<table>
<tr><td><b>SLAB_SECT_PEN</b></td><td>pen of the contours of the slab in section</td></tr>
<tr><td colspan="2">
<p>
                            applied on contours of cut surfaces in both floor plan and section/elevation windows
                        </p>
</td></tr>
</table>

<a id="SLAB_VIEW_PEN_gdlglobal"></a>

<table>
<tr><td><b>SLAB_VIEW_PEN</b></td><td>pen of the slab</td></tr>
<tr><td colspan="2">
<p>
                            applied on all edges in 3D window and on visible edges in section/elevation windows
                        </p>
</td></tr>
</table>

<a id="SLAB_TOP_SURF_gdlglobal"></a>

<table>
<tr><td><b>SLAB_TOP_SURF</b></td><td>top surface area of the slab</td></tr>
<tr><td colspan="2">
<p>
                            not reduced by the surface area of holes
                        </p>
</td></tr>
</table>

<a id="SLAB_GROSS_TOP_SURF_gdlglobal"></a>

<table>
<tr><td><b>SLAB_GROSS_TOP_SURF</b></td><td>gross surface area of the slab top without hole</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface area of holes
                        </p>
</td></tr>
</table>

<a id="SLAB_TOP_SURF_CON_gdlglobal"></a>

<table>
<tr><td><b>SLAB_TOP_SURF_CON</b></td><td>conditional top surface area of the slab</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface area of holes, which are bigger than the given value
                        </p>
</td></tr>
</table>

<a id="SLAB_BOT_SURF_gdlglobal"></a>

<table>
<tr><td><b>SLAB_BOT_SURF</b></td><td>bottom surface area of the slab without hole</td></tr>
<tr><td colspan="2">
<p>
                            not reduced by the surface area of holes
                        </p>
</td></tr>
</table>

<a id="SLAB_GROSS_BOT_SURF_gdlglobal"></a>

<table>
<tr><td><b>SLAB_GROSS_BOT_SURF</b></td><td>gross surface area of the slab bottom</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface area of holes
                        </p>
</td></tr>
</table>

<a id="SLAB_BOT_SURF_CON_gdlglobal"></a>

<table>
<tr><td><b>SLAB_BOT_SURF_CON</b></td><td>conditional bottom surface area of the slab</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface area of holes, which are bigger than the given value
                        </p>
</td></tr>
</table>

<a id="SLAB_EDGE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SLAB_EDGE_SURF</b></td><td>surface area of the edges of the slab</td></tr>
<tr><td colspan="2">
<p>
                            not reduced by the surface area of holes
                        </p>
</td></tr>
</table>

<a id="SLAB_GROSS_EDGE_SURF_gdlglobal"></a>

<table>
<tr><td><b>SLAB_GROSS_EDGE_SURF</b></td><td>gross surface area of the slab edges without hole</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the surface area of holes
                        </p>
</td></tr>
</table>

<a id="SLAB_PERIMETER_gdlglobal"></a>

<table>
<tr><td><b>SLAB_PERIMETER</b></td><td>perimeter of the slab</td></tr>
</table>

<a id="SLAB_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>SLAB_VOLUME</b></td><td>volume of the slab</td></tr>
<tr><td colspan="2">
<p>
                            not reduced by the volume of holes
                        </p>
</td></tr>
</table>

<a id="SLAB_GROSS_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>SLAB_GROSS_VOLUME</b></td><td>gross volume of the slab without hole</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the volume of holes
                        </p>
</td></tr>
</table>

<a id="SLAB_VOLUME_CON_gdlglobal"></a>

<table>
<tr><td><b>SLAB_VOLUME_CON</b></td><td>conditional volume of the slab</td></tr>
<tr><td colspan="2">
<p>
                            reduced by the volume of holes, which are bigger than the given value
                        </p>
</td></tr>
</table>

<a id="SLAB_SEGMENTS_NR_gdlglobal"></a>

<table>
<tr><td><b>SLAB_SEGMENTS_NR</b></td><td>number of segments of the slab</td></tr>
</table>

<a id="SLAB_HOLES_NR_gdlglobal"></a>

<table>
<tr><td><b>SLAB_HOLES_NR</b></td><td>number of holes in the slab</td></tr>
</table>

<a id="SLAB_HOLES_AREA_gdlglobal"></a>

<table>
<tr><td><b>SLAB_HOLES_AREA</b></td><td>area of holes in the slab</td></tr>
</table>

<a id="SLAB_HOLES_PRM_gdlglobal"></a>

<table>
<tr><td><b>SLAB_HOLES_PRM</b></td><td>perimeter of holes in the slab</td></tr>
</table>

<a id="SLAB_GROSS_TOP_SURF_WITH_HOLES_gdlglobal"></a>

<table>
<tr><td><b>SLAB_GROSS_TOP_SURF_WITH_HOLES</b></td><td>gross surface area of the slab top</td></tr>
</table>

<a id="SLAB_GROSS_BOT_SURF_WITH_HOLES_gdlglobal"></a>

<table>
<tr><td><b>SLAB_GROSS_BOT_SURF_WITH_HOLES</b></td><td>gross surface area of the slab bottom</td></tr>
</table>

<a id="SLAB_GROSS_EDGE_SURF_WITH_HOLES_gdlglobal"></a>

<table>
<tr><td><b>SLAB_GROSS_EDGE_SURF_WITH_HOLES</b></td><td>gross surface area of the slab edges</td></tr>
</table>

<a id="SLAB_GROSS_VOLUME_WITH_HOLES_gdlglobal"></a>

<table>
<tr><td><b>SLAB_GROSS_VOLUME_WITH_HOLES</b></td><td>gross volume of the slab</td></tr>
</table>
