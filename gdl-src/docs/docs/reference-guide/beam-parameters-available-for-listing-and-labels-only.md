---
title: "Beam parameters - available for listing and labels only"
docbook_id: BeamGlobals_section
---

# Beam parameters - available for listing and labels only

Compatibility: From Archicad 23, the Beam element is a collection of Beam Segments. GLOB_ELEM_TYPE has a new value for Beam segments: 28, the value of the Beam element remains 12.

The availability of each global variable (whether it contains meaningful data) is shown in a table with icons, with the value of the GLOB_ELEM_TYPE global variable in parentheses.

<a id="BEAM_SEGMENT_INDEX_gdlglobal"></a>

<table>
<tr><td><b>BEAM_SEGMENT_INDEX</b></td><td>index of Beam Segment in BEAM_SEGMENT_INFO.segments[] array</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
</td></tr>
</table>

<a id="BEAM_SEGMENT_INFO_gdlglobal"></a>

<table>
<tr><td><b>BEAM_SEGMENT_INFO</b></td><td>dictionary, contains all the Beam Segments' geometric settings which can determine the availability of other global variables, and further Beam Segment geometric data. Not available in parameter and property scripts.</td></tr>
<tr><td colspan="2">
<p>
                            When placed on a Beam Segment, BEAM_SEGMENT_INFO.segments[BEAM_SEGMENT_INDEX] contains the information about the labeled segment.
                        </p>
<div><ul><li><p>
<code>.segments[n].curvature</code>: axis curvature (integer): 0 - straight, 1 - horizontally curved, 2 - vertically curved
                                </p></li><li><p>
<code>.segments[n].tapered</code>: (integer): 0 - uniform cross-section, 1 - tapered cross-section
                                </p></li><li><p>
<code>.segments[n].refLineLength</code>: 3D length of the beam segment reference line (length)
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
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
</td></tr>
</table>

<a id="BEAM_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>BEAM_THICKNESS</b></td><td>thickness of the beam (0 in case of tapered beam segment)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>BEAM_HEIGHT</b></td><td>height of the beam (0 in case of tapered beam segment)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_REFLINE_OFFSET_gdlglobal"></a>

<table>
<tr><td><b>BEAM_REFLINE_OFFSET</b></td><td>offset of the reference line relative to the axes of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_ELEVATION_TOP_gdlglobal"></a>

<table>
<tr><td><b>BEAM_ELEVATION_TOP</b></td><td>calculated elevation of the topmost point of the beam geometry</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="BEAM_ELEVATION_BOTTOM_gdlglobal"></a>

<table>
<tr><td><b>BEAM_ELEVATION_BOTTOM</b></td><td>calculated elevation of the lowest point of the beam geometry</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="BEAM_PRIORITY_gdlglobal"></a>

<table>
<tr><td><b>BEAM_PRIORITY</b></td><td>3D intersection priority index number</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_MAT_RIGHT_gdlglobal"></a>

<table>
<tr><td><b>BEAM_MAT_RIGHT</b></td><td>surface attribute index of the beam on the right side of the reference line</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_MAT_LEFT_gdlglobal"></a>

<table>
<tr><td><b>BEAM_MAT_LEFT</b></td><td>surface attribute index of the beam on the left side of the reference line</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_MAT_TOP_gdlglobal"></a>

<table>
<tr><td><b>BEAM_MAT_TOP</b></td><td>surface attribute index of the beam on the top</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_MAT_BOTTOM_gdlglobal"></a>

<table>
<tr><td><b>BEAM_MAT_BOTTOM</b></td><td>surface attribute index of the beam at the bottom</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_MAT_END_gdlglobal"></a>

<table>
<tr><td><b>BEAM_MAT_END</b></td><td>surface attribute index of the beam at both ends</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_OUTLINE_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>BEAM_OUTLINE_LINETYPE</b></td><td>line type of the beam outline</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_AXES_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>BEAM_AXES_LINETYPE</b></td><td>line type of the beam axes</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_FILL_gdlglobal"></a>

<table>
<tr><td><b>BEAM_FILL</b></td><td>fill type of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_BMAT_NAME_gdlglobal"></a>

<table>
<tr><td><b>BEAM_BMAT_NAME</b></td><td>building material name of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_BMAT_gdlglobal"></a>

<table>
<tr><td><b>BEAM_BMAT</b></td><td>building material index of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: introduced in Archicad 21.</span>
</p>
</td></tr>
</table>

<a id="BEAM_FILL_PEN_gdlglobal"></a>

<table>
<tr><td><b>BEAM_FILL_PEN</b></td><td>pen of the beam fill</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_SECT_PEN_gdlglobal"></a>

<table>
<tr><td><b>BEAM_SECT_PEN</b></td><td>pen of the contours of the beam cut surfaces</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_FBGD_PEN_gdlglobal"></a>

<table>
<tr><td><b>BEAM_FBGD_PEN</b></td><td>pen of the background of the fill of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_DIRECTION_gdlglobal"></a>

<table>
<tr><td><b>BEAM_DIRECTION</b></td><td>the direction of the beam reference line</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_POSITION_gdlglobal"></a>

<table>
<tr><td><b>BEAM_POSITION</b></td><td>absolute coordinates of the beam axis starting point</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_LENGTH_RIGHT_gdlglobal"></a>

<table>
<tr><td><b>BEAM_LENGTH_RIGHT</b></td><td>length of the beam on the right side of the reference line (0 in case of tapered or vertically curved beam)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: deprecated for listing in Archicad 23.</span>
</p>
</td></tr>
</table>

<a id="BEAM_LENGTH_LEFT_gdlglobal"></a>

<table>
<tr><td><b>BEAM_LENGTH_LEFT</b></td><td>length of the beam on the left side of the reference line (0 in case of tapered or vertically curved beam)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: deprecated for listing in Archicad 23.</span>
</p>
</td></tr>
</table>

<a id="BEAM_RIGHT_SURF_gdlglobal"></a>

<table>
<tr><td><b>BEAM_RIGHT_SURF</b></td><td>surface area of the beam on the right side of the reference line</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_LEFT_SURF_gdlglobal"></a>

<table>
<tr><td><b>BEAM_LEFT_SURF</b></td><td>surface area of the beam on the left side of the reference line</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_TOP_SURF_gdlglobal"></a>

<table>
<tr><td><b>BEAM_TOP_SURF</b></td><td>surface area of the top of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_BOTTOM_SURF_gdlglobal"></a>

<table>
<tr><td><b>BEAM_BOTTOM_SURF</b></td><td>surface area of the bottom of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_END_SURF_gdlglobal"></a>

<table>
<tr><td><b>BEAM_END_SURF</b></td><td>surface area of both ends of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>BEAM_VOLUME</b></td><td>volume of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_VOLUME_CON_gdlglobal"></a>

<table>
<tr><td><b>BEAM_VOLUME_CON</b></td><td>conditional volume of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_HOLES_NR_gdlglobal"></a>

<table>
<tr><td><b>BEAM_HOLES_NR</b></td><td>number of holes in the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_HOLES_SURF_gdlglobal"></a>

<table>
<tr><td><b>BEAM_HOLES_SURF</b></td><td>total surface area of holes in the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_HOLE_EDGE_SURF_gdlglobal"></a>

<table>
<tr><td><b>BEAM_HOLE_EDGE_SURF</b></td><td>total surface area of hole edges in the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_HOLES_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>BEAM_HOLES_VOLUME</b></td><td>total volume of holes in the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="BEAM_PROFILE_NAME_gdlglobal"></a>

<table>
<tr><td><b>BEAM_PROFILE_NAME</b></td><td>name of the profile of the beam, if complex</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>
