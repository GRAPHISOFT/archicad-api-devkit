---
title: "Column parameters - available for listing and labels only"
docbook_id: ColumnGlobals_section
---

# Column parameters - available for listing and labels only

Compatibility: From Archicad 23, the Column element is a collection of Column Segments. GLOB_ELEM_TYPE has a new value for Column segments: 27, the value of the Column element remains 6.

The availability of each global variable (whether it contains meaningful data) is shown in a table with icons, with the value of the GLOB_ELEM_TYPE global variable in parentheses.

<a id="COLU_SEGMENT_INDEX_gdlglobal"></a>

<table>
<tr><td><b>COLU_SEGMENT_INDEX</b></td><td>index of Column Segment in COLU_SEGMENT_INFO.segments[] array</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
</td></tr>
</table>

<a id="COLU_SEGMENT_INFO_gdlglobal"></a>

<table>
<tr><td><b>COLU_SEGMENT_INFO</b></td><td>dictionary, contains all the Column Segments' geometric settings which can determine the availability of other global variables. Not available in parameter and property scripts.</td></tr>
<tr><td colspan="2">
<p>
                            When placed on a Column Segment, COLU_SEGMENT_INFO.segments[COLU_SEGMENT_INDEX] contains the information about the labeled segment.
                        </p>
<div><ul><li><p>
<code>.segments[n].tapered</code>: (integer): 0 - uniform cross-section, 1 - tapered cross-section
                                </p></li><li><p>
<code>.segments[n].crossSection{}</code>: (dictionary) cross-section data of segment
                                </p></li><li><p>
<code>.segments[n].crossSection.type</code>: (integer) cross-section type: 1 - rectangular, 2 - circular, 3 - complex profile
                                </p></li><li><p>
<code>.segments[n].crossSection.startWidth</code>: (length) bounding cross-section width of the start of the segment. The direction of the segment is defined by its reference line.
                                </p></li><li><p>
<code>.segments[n].crossSection.startHeight</code>: (length) bounding cross-section height of the start of the segment. The direction of the segment is defined by its reference line.
                                </p></li><li><p>
<code>.segments[n].crossSection.endWidth</code>: (length) bounding cross-section width of the end of the segment. The direction of the segment is defined by its reference line.
                                </p></li><li><p>
<code>.segments[n].crossSection.endHeight</code>: (length) bounding cross-section height of the end of the segment. The direction of the segment is defined by its reference line.
                                </p></li></ul></div>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
</td></tr>
</table>

<a id="COLU_CORE_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE</b></td><td>core/veneer properties (0 in case of tapered column segment)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
                            serves compatibility: it is only effective in the properties script of .CPS (Column.Properties) files
                        </p>
</td></tr>
</table>

<a id="COLU_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>COLU_HEIGHT</b></td><td>height of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_MIN_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>COLU_MIN_HEIGHT</b></td><td>Minimum height of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_MAX_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>COLU_MAX_HEIGHT</b></td><td>Maximum height of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_WIDTH_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_WIDTH</b></td><td>thickness of the column veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_X_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_X</b></td><td>Width of the core (0 in case of tapered column segment)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_Y_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_Y</b></td><td>Depth of the core (0 in case of tapered column segment)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_DIM1_gdlglobal"></a>

<table>
<tr><td><b>COLU_DIM1</b></td><td>1st dimension of the column (0 in case of tapered column segment) - only for labels</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_DIM2_gdlglobal"></a>

<table>
<tr><td><b>COLU_DIM2</b></td><td>2nd dimension of the column (0 in case of tapered column segment) - only for labels</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_MAT_gdlglobal"></a>

<table>
<tr><td><b>COLU_MAT</b></td><td>surface attribute index of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
                            Wall wrapping will replace column surface with the surfaces of the connecting walls
                        </p>
</td></tr>
</table>

<a id="COLU_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>COLU_LINETYPE</b></td><td>line type of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
                            applied on the contours only in the floor plan window
                        </p>
</td></tr>
</table>

<a id="COLU_CORE_FILL_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_FILL</b></td><td>fill of the column core</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_BMAT_NAME_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_BMAT_NAME</b></td><td>building material name of the column core</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_BMAT_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_BMAT</b></td><td>building material index of the column core</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 21.</span>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_FILL_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_FILL</b></td><td>fill of the column veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_BMAT_NAME_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_BMAT_NAME</b></td><td>building material name of the column veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_BMAT_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_BMAT</b></td><td>building material index of the column veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 21.</span>
</p>
</td></tr>
</table>

<a id="COLU_SECT_PEN_gdlglobal"></a>

<table>
<tr><td><b>COLU_SECT_PEN</b></td><td>pen of the contours of the column cut surfaces</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
                            applied on contours of cut surfaces in both floor plan and section/elevation windows
                        </p>
</td></tr>
</table>

<a id="COLU_VIEW_PEN_gdlglobal"></a>

<table>
<tr><td><b>COLU_VIEW_PEN</b></td><td>pen of the column on view</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
                            applied on all edges in 3D window and on outline edges (edges on view below cutting plane) in floor plan and section/elevation windows
                        </p>
</td></tr>
</table>

<a id="COLU_CORE_FILL_PEN_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_FILL_PEN</b></td><td>pen of the fill of the column core</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_FBGD_PEN_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_FBGD_PEN</b></td><td>pen of the background of the fill of the column core</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_FILL_PEN_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_FILL_PEN</b></td><td>pen of the fill of the column veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_FBGD_PEN_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_FBGD_PEN</b></td><td>pen of the background of the fill of the column veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_PERIMETER_gdlglobal"></a>

<table>
<tr><td><b>COLU_PERIMETER</b></td><td>Perimeter of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_AREA_gdlglobal"></a>

<table>
<tr><td><b>COLU_AREA</b></td><td>Area of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>COLU_VOLUME</b></td><td>Volume of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_GROSS_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>COLU_GROSS_VOLUME</b></td><td>Gross volume of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_SURF</b></td><td>surface area of the column core</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_GROSS_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_GROSS_SURF</b></td><td>Gross surface area of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_VOL_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_VOL</b></td><td>volume of the column core</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_GROSS_VOL_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_GROSS_VOL</b></td><td>Gross volume of the core</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_SURF</b></td><td>surface area of the column veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_GROSS_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_GROSS_SURF</b></td><td>Gross surface area of the veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_VOL_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_VOL</b></td><td>volume of the column veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_GROSS_VOL_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_GROSS_VOL</b></td><td>Gross volume of the veneer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_TOP_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_TOP_SURF</b></td><td>Surface area of the core top</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_BOT_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_BOT_SURF</b></td><td>Surface area of the core bottom</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_TOP_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_TOP_SURF</b></td><td>Surface area of the veneer top</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_BOT_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_BOT_SURF</b></td><td>Surface area of the veneer bottom</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_CORE_GROSS_TOPBOT_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_CORE_GROSS_TOPBOT_SURF</b></td><td>Gross surface area of the core top and bottom</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_VENEER_GROSS_TOPBOT_SURF_gdlglobal"></a>

<table>
<tr><td><b>COLU_VENEER_GROSS_TOPBOT_SURF</b></td><td>Gross surface area of the veneer top and bottom</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="COLU_PROFILE_NAME_gdlglobal"></a>

<table>
<tr><td><b>COLU_PROFILE_NAME</b></td><td>name of the profile of the column, if complex</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>
