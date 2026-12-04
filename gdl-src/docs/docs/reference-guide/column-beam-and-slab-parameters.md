---
title: Column, Beam and Slab Parameters
old_url: https://gdl.graphisoft.com/reference-guide/column-beam-and-slab-parameters/
wp_id: 1703
---

# Column, Beam and Slab Parameters

### Column parameters – available for listing and labels only

***Compatibility**: From ARCHICAD 23, the Column element is a collection of Column Segments. GLOB_ELEM_TYPE has a new value for Column segments: 27, the value of the Column element remains 6.*  
The availability of each global variable (whether it contains meaningful data) is shown in a table with icons, with the value of the [GLOB_ELEM_TYPE](general-object-parameters.md#GLOB_ELEM_TYPE_gdlglobal) global variable in parentheses.

<table>
<tbody>
<tr>
<td id="COLU_SEGMENT_INDEX_gdlglobal"><b>COLU_SEGMENT_INDEX</b></td>
<td>index of Column Segment in COLU_SEGMENT_INFO.segments[] array</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

***Compatibility**: Introduced in ARCHICAD 23.*

<table>
<tbody>
<tr>
<td id="COLU_SEGMENT_INFO_gdlglobal"><b>COLU_SEGMENT_INFO</b></td>
</tr>
<tr>
<td>dictionary, contains all the Column Segments’ geometric settings which can determine the availability of other global variables. Not available in parameter and property scripts.
<p>When placed on a Column Segment, COLU_SEGMENT_INFO.segments[COLU_SEGMENT_INDEX] contains the information about the labeled segment.
</p></td>
</tr>
</tbody>
</table>

<table></table>

|  |
| --- |
|

 - **.segments[n].tapered** (integer): |
| 0 – uniform cross-section,  1 – tapered cross-section |
|

 - **.segments[n].crossSection{}** (dictionary): | cross-section data of segment |
|

 - **.segments[n].crossSection.type** (integer): |

1 – rectangular,  
2 – circular,  
3 – complex profile

|

 - **.segments[n].crossSection.startWidth** (length): |

bounding cross-section width of the start of the segment. The direction of the segment is defined by its reference line.

|

 - **.segments[n].crossSection.startHeight** (length): |

bounding cross-section height of the start of the segment. The direction of the segment is defined by its reference line.

|

 - **.segments[n].crossSection.endWidth** (length): |

bounding cross-section width of the end of the segment. The direction of the segment is defined by its reference line.

|

 - **.segments[n].crossSection.endHeight** (length): |

bounding cross-section height of the end of the segment. The direction of the segment is defined by its reference line.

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

***Compatibility**: Introduced in ARCHICAD 23.*

<table>
<tbody>
<tr>
<td id="COLU_CORE_gdlglobal"><b>COLU_CORE</b></td>
<td>core/veneer properties (0 in case of tapered column segment)</td>
</tr>
<tr>
<td colspan="2">serves compatibility: it is only effective in the properties script of .CPS (Column.Properties) files</td>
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
<td id="COLU_HEIGHT_gdlglobal"><b>COLU_HEIGHT</b></td>
<td>height of the column</td>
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
<td id="COLU_MIN_HEIGHT_gdlglobal"><b>COLU_MIN_HEIGHT</b></td>
<td>Minimum height of the column</td>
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
<td id="COLU_MAX_HEIGHT_gdlglobal"><b>COLU_MAX_HEIGHT</b></td>
<td>Maximum height of the column</td>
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
<td id="COLU_VENEER_WIDTH_gdlglobal"><b> COLU_VENEER_WIDTH </b></td>
<td>thickness of the column veneer</td>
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
<td id="COLU_CORE_X_gdlglobal"><b>COLU_CORE_X</b></td>
<td>Width of the core</td>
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
<td id="COLU_CORE_Y_gdlglobal"><b> COLU_CORE_Y </b></td>
<td>Depth of the core</td>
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
<td id="COLU_DIM1_gdlglobal"><b>COLU_DIM1</b></td>
<td>1st dimension of the column</td>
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
<td id="COLU_DIM2_gdlglobal"><b>COLU_DIM2</b></td>
<td>2nd dimension of the column</td>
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
<td id="COLU_MAT_gdlglobal"><b>COLU_MAT</b></td>
<td>surface attribute index of the column</td>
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
<td colspan="2">Wall wrapping will replace column surface with the surfaces of the connecting walls</td>
</tr>
<tr>
<td id="COLU_LINETYPE_gdlglobal"><b>COLU_LINETYPE</b></td>
<td>line type of the column</td>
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
<td colspan="2">applied on the contours only in the floor plan window</td>
</tr>
<tr>
<td id="COLU_CORE_FILL_gdlglobal"><b>COLU_CORE_FILL</b></td>
<td>fill of the column core</td>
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
<td id="COLU_CORE_BMAT_NAME_gdlglobal"><b>COLU_CORE_BMAT_NAME</b></td>
<td>building material name of the column core</td>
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
<td id="COLU_CORE_BMAT_gdlglobal"><b>COLU_CORE_BMAT</b></td>
<td>building material index of the column core<br/>
</td></tr>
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
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span></td>
</tr>
<tr>
<td id="COLU_VENEER_FILL_gdlglobal"><b>COLU_VENEER_FILL</b></td>
<td>fill of the column veneer</td>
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
<td id="COLU_VENEER_BMAT_NAME_gdlglobal"><b>COLU_VENEER_BMAT_NAME</b></td>
<td>building material name of the column veneer</td>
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
<td id="COLU_VENEER_BMAT_gdlglobal"><b>COLU_VENEER_BMAT</b></td>
<td>building material index of the column veneer<br/>
</td></tr>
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
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span></td>
</tr>
<tr>
<td id="COLU_SECT_PEN_gdlglobal"><b>COLU_SECT_PEN</b></td>
<td>pen of the contours of the column cut surfaces</td>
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
<td colspan="2">applied on contours of cut surfaces in both floor plan and section/elevation windows</td>
</tr>
<tr>
<td id="COLU_VIEW_PEN_gdlglobal"><b>COLU_VIEW_PEN</b></td>
<td>pen of the column on view</td>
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
<td colspan="2">applied on all edges in 3D window and on outline edges (edges on view below cutting plane) in floor plan and section/elevation windows</td>
</tr>
<tr>
<td id="COLU_CORE_FILL_PEN_gdlglobal"><b>COLU_CORE_FILL_PEN</b></td>
<td>pen of the fill of the column core</td>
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
<td id="COLU_CORE_FBGD_PEN_gdlglobal"><b>COLU_CORE_FBGD_PEN</b></td>
<td>pen of the background of the fill of the column core</td>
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
<td id="COLU_VENEER_FILL_PEN_gdlglobal"><b>COLU_VENEER_FILL_PEN</b></td>
<td>pen of the fill of the column veneer</td>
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
<td id="COLU_VENEER_FBGD_PEN_gdlglobal"><b>COLU_VENEER_FBGD_PEN</b></td>
<td>pen of the background of the fill of the column veneer</td>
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
<td id="COLU_PERIMETER_gdlglobal"><b>COLU_PERIMETER</b></td>
<td>Perimeter of the column</td>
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
<td id="COLU_AREA_gdlglobal"><b>COLU_AREA</b></td>
<td>Area of the column</td>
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
<td id="COLU_VOLUME_gdlglobal"><b>COLU_VOLUME</b></td>
<td>Volume of the column</td>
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
<td id="COLU_GROSS_VOLUME_gdlglobal"><b>COLU_GROSS_VOLUME</b></td>
<td>Gross volume of the column</td>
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
<td id="COLU_CORE_SURF_gdlglobal"><b>COLU_CORE_SURF</b></td>
<td>surface area of the column core</td>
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
<td id="COLU_CORE_GROSS_SURF_gdlglobal"><b>COLU_CORE_GROSS_SURF</b></td>
<td>Gross surface area of the column</td>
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
<td id="COLU_CORE_VOL_gdlglobal"><b> COLU_CORE_VOL </b></td>
<td>volume of the column core</td>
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
<td id="COLU_CORE_GROSS_VOL_gdlglobal"><b>COLU_CORE_GROSS_VOL</b></td>
<td>Gross volume of the core</td>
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
<td id="COLU_VENEER_SURF_gdlglobal"><b>COLU_VENEER_SURF</b></td>
<td>surface area of the column veneer</td>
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
<td id="COLU_VENEER_GROSS_SURF_gdlglobal"><b>COLU_VENEER_GROSS_SURF</b></td>
<td>Gross surface area of the veneer</td>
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
<td id="COLU_VENEER_VOL_gdlglobal"><b>COLU_VENEER_VOL</b></td>
<td>volume of the column veneer</td>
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
<td id="COLU_VENEER_GROSS_VOL_gdlglobal"><b>COLU_VENEER_GROSS_VOL</b></td>
<td>Gross volume of the veneer</td>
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
<td id="COLU_CORE_TOP_SURF_gdlglobal"><b>COLU_CORE_TOP_SURF</b></td>
<td>Surface area of the core top</td>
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
<td id="COLU_CORE_BOT_SURF_gdlglobal"><b>COLU_CORE_BOT_SURF</b></td>
<td>Surface area of the core bottom</td>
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
<td id="COLU_VENEER_TOP_SURF_gdlglobal"><b>COLU_VENEER_TOP_SURF</b></td>
<td>Surface area of the veneer top</td>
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
<td id="COLU_VENEER_BOT_SURF_gdlglobal"><b>COLU_VENEER_BOT_SURF</b></td>
<td>Surface area of the veneer bottom</td>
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
<td id="COLU_CORE_GROSS_TOPBOT_SURF_gdlglobal"><b>COLU_CORE_GROSS_TOPBOT_SURF</b></td>
<td>Gross surface area of the core top and bottom</td>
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
<td id="COLU_VENEER_GROSS_TOPBOT_SURF_gdlglobal"><b>COLU_VENEER_GROSS_TOPBOT_SURF</b></td>
<td>Gross surface area of the veneer top and bottom</td>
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
<td id="COLU_PROFILE_NAME_gdlglobal"><b>COLU_PROFILE_NAME</b></td>
<td>name of the profile of the column, if complex</td>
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
</tbody>
</table>

### Beam parameters – available for listing and labels only

***Compatibility**: From ARCHICAD 23, the Beam element is a collection of Beam Segments. GLOB_ELEM_TYPE has a new value for Beam segments: 28, the value of the Beam element remains 12.*  
The availability of each global variable (whether it contains meaningful data) is shown in a table with icons, with the value of the [GLOB_ELEM_TYPE](general-object-parameters.md#GLOB_ELEM_TYPE_gdlglobal) global variable in parentheses.

<table>
<tbody>
<tr>
<td id="BEAM_SEGMENT_INDEX_gdlglobal"><b>BEAM_SEGMENT_INDEX</b></td>
<td>index of Beam Segment in BEAM_SEGMENT_INFO.segments[] array</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

***Compatibility**: Introduced in ARCHICAD 23.*

<table>
<tbody>
<tr>
<td id="BEAM_SEGMENT_INFO_gdlglobal"><b>BEAM_SEGMENT_INFO</b></td>
</tr>
<tr>
<td>dictionary, contains all the Beam Segments’ geometric settings which can determine the availability of other global variables, and further Beam Segment geometric data. Not available in parameter and property scripts.
<p>When placed on a Beam Segment, BEAM_SEGMENT_INFO.segments[BEAM_SEGMENT_INFO] contains the information about the labeled segment.
</p></td>
</tr>
</tbody>
</table>

<table></table>

|  |
| --- |
|

 - **.segments[n].curvature** (integer): |
| axis curvature  0 – straight,  1 – horizontally curved,  2 – vertically curved |
|

 - **.segments[n].tapered** (integer): |
| 0 – uniform cross-section,  1 – tapered cross-section |
|

 - **.segments[n].refLineLength** (length): | 3D length of the beam segment reference line |
|

 - **.segments[n].crossSection{}** (dictionary): | cross-section data of segment |
|

 - **.segments[n].crossSection.type** (integer): |

1 – rectangular,  
2 – circular,  
3 – complex profile

|

 - **.segments[n].crossSection.startWidth** (length): |

bounding cross-section width of the start of the segment. The direction of the segment is defined by its reference line.

|

 - **.segments[n].crossSection.startHeight** (length): |

bounding cross-section height of the start of the segment. The direction of the segment is defined by its reference line.

|

 - **.segments[n].crossSection.endWidth** (length): |

bounding cross-section width of the end of the segment. The direction of the segment is defined by its reference line.

|

 - **.segments[n].crossSection.endHeight** (length): |

bounding cross-section height of the end of the segment. The direction of the segment is defined by its reference line.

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

***Compatibility**: Introduced in ARCHICAD 23.*

<table>
<tbody>
<tr>
<td id="BEAM_THICKNESS_gdlglobal"><b>BEAM_THICKNESS</b></td>
<td>thickness of the beam (0 in case of tapered beam segment)</td>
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
<td id="BEAM_HEIGHT_gdlglobal"><b>BEAM_HEIGHT</b></td>
<td>height of the beam (0 in case of tapered beam segment)</td>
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
<td id="BEAM_REFLINE_OFFSET_gdlglobal"><b>BEAM_REFLINE_OFFSET</b></td>
<td>offset of the reference line relative to the axes of the beam</td>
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
<td id="BEAM_ELEVATION_TOP_gdlglobal"><b>BEAM_ELEVATION_TOP</b></td>
<td>calculated elevation of the topmost point of the beam geometry</td>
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
<td><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span></td>
</tr>
<tr>
<td id="BEAM_ELEVATION_BOTTOM_gdlglobal"><b>BEAM_ELEVATION_BOTTOM</b></td>
<td>calculated elevation of the lowest point of the beam geometry</td>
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
<td><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span></td>
</tr>
<tr>
<td id="BEAM_PRIORITY_gdlglobal"><b>BEAM_PRIORITY</b></td>
<td>3D intersection priority index number</td>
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
<td id="BEAM_MAT_RIGHT_gdlglobal"><b>BEAM_MAT_RIGHT</b></td>
<td>surface attribute index of the beam on the right side of the reference line</td>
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
<td id="BEAM_MAT_LEFT_gdlglobal"><b>BEAM_MAT_LEFT</b></td>
<td>surface attribute index of the beam on the left side of the reference line</td>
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
<td id="BEAM_MAT_TOP_gdlglobal"><b>BEAM_MAT_TOP</b></td>
<td>surface attribute index of the beam on the top</td>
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
<td id="BEAM_MAT_BOTTOM_gdlglobal"><b>BEAM_MAT_BOTTOM</b></td>
<td>surface attribute index of the beam at the bottom</td>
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
<td id="BEAM_MAT_END_gdlglobal"><b>BEAM_MAT_END</b></td>
<td>surface attribute index of the beam at both ends</td>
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
<td id="BEAM_OUTLINE_LINETYPE_gdlglobal"><b>BEAM_OUTLINE_LINETYPE</b></td>
<td>line type of the beam outline</td>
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
<td id="BEAM_AXES_LINETYPE_gdlglobal"><b>BEAM_AXES_LINETYPE</b></td>
<td>line type of the beam axes</td>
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
<td id="BEAM_FILL_gdlglobal"><b>BEAM_FILL</b></td>
<td>fill type of the beam</td>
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
<td id="BEAM_BMAT_NAME_gdlglobal"><b>BEAM_BMAT_NAME</b></td>
<td>building material name of the beam</td>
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
<td id="BEAM_BMAT_gdlglobal"><b>BEAM_BMAT</b></td>
<td>building material index of the beam</td>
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
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span></td>
</tr>
<tr>
<td id="BEAM_FILL_PEN_gdlglobal"><b>BEAM_FILL_PEN</b></td>
<td>pen of the beam fill</td>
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
<td id="BEAM_SECT_PEN_gdlglobal"><b>BEAM_SECT_PEN</b></td>
<td>pen of the contours of the beam cut surfaces</td>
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
<td id="BEAM_FBGD_PEN_gdlglobal"><b>BEAM_FBGD_PEN</b></td>
<td>pen of the background of the fill of the beam</td>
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
<td id="BEAM_DIRECTION_gdlglobal"><b>BEAM_DIRECTION</b></td>
<td>the direction of the beam reference line</td>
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
<td id="BEAM_POSITION_gdlglobal"><b>BEAM_POSITION</b></td>
<td>absolute coordinates of the beam axis starting point</td>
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
<td id="BEAM_LENGTH_RIGHT_gdlglobal"><b>BEAM_LENGTH_RIGHT</b></td>
<td>length of the beam on the right side of the reference line (0 in case of tapered or vertically curved beam)</td>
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

***Compatibility**: depricated for listing in ARCHICAD 23.*

<table>
<tbody>
<tr>
<td id="BEAM_LENGTH_LEFT_gdlglobal"><b>BEAM_LENGTH_LEFT</b></td>
<td>length of the beam on the left side of the reference line (0 in case of tapered or vertically curved beam)</td>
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

***Compatibility**: depricated for listing in ARCHICAD 23.*

<table>
<tbody>
<tr>
<td id="BEAM_RIGHT_SURF_gdlglobal"><b>BEAM_RIGHT_SURF</b></td>
<td>surface area of the beam on the right side of the reference line</td>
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
<td id="BEAM_LEFT_SURF_gdlglobal"><b>BEAM_LEFT_SURF</b></td>
<td>surface area of the beam on the left side of the reference line</td>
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
<td id="BEAM_TOP_SURF_gdlglobal"><b>BEAM_TOP_SURF</b></td>
<td>surface area of the top of the beam</td>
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
<td id="BEAM_BOTTOM_SURF_gdlglobal"><b>BEAM_BOTTOM_SURF</b></td>
<td>surface area of the bottom of the beam</td>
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
<td id="BEAM_END_SURF_gdlglobal"><b>BEAM_END_SURF</b></td>
<td>surface area of both ends of the beam</td>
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
<td id="BEAM_VOLUME_gdlglobal"><b>BEAM_VOLUME</b></td>
<td>volume of the beam</td>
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
<td id="BEAM_VOLUME_CON_gdlglobal"><b>BEAM_VOLUME_CON</b></td>
<td>conditional volume of the beam</td>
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
<td id="BEAM_HOLES_NR_gdlglobal"><b>BEAM_HOLES_NR</b></td>
<td>number of holes in the beam</td>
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
<td id="BEAM_HOLES_SURF_gdlglobal"><b>BEAM_HOLES_SURF</b></td>
<td>total surface area of holes in the beam</td>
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
<td id="BEAM_HOLE_EDGE_SURF_gdlglobal"><b>BEAM_HOLE_EDGE_SURF</b></td>
<td>total surface area of hole edges in the beam</td>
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
<td id="BEAM_HOLES_VOLUME_gdlglobal"><b>BEAM_HOLES_VOLUME</b></td>
<td>total volume of holes in the beam</td>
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
<td id="BEAM_PROFILE_NAME_gdlglobal"><b>BEAM_PROFILE_NAME</b></td>
<td>name of the profile of the beam, if complex</td>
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

### Slab parameters – available for listing and labels only

<table>
<tbody>
<tr>
<td id="SLAB_THICKNESS_gdlglobal"><b>SLAB_THICKNESS</b></td>
<td>thickness of the slab</td>
</tr>
<tr>
<td id="SLAB_ELEVATION_TOP_gdlglobal"><b>SLAB_ELEVATION_TOP</b></td>
<td>top elevation of the slab</td>
</tr>
<tr>
<td id="SLAB_ELEVATION_BOTTOM_gdlglobal"><b>SLAB_ELEVATION_BOTTOM</b></td>
<td>bottom elevation of the slab</td>
</tr>
<tr>
<td id="SLAB_MAT_TOP_gdlglobal"><b>SLAB_MAT_TOP</b></td>
<td>surface attribute index of the top surface of the slab</td>
</tr>
<tr>
<td id="SLAB_MAT_EDGE_gdlglobal"><b>SLAB_MAT_EDGE</b></td>
<td>surface attribute index of the edges of the slab</td>
</tr>
<tr>
<td id="SLAB_MAT_BOTT_gdlglobal"><b>SLAB_MAT_BOTT</b></td>
<td>surface attribute index of the bottom surface of the slab</td>
</tr>
<tr>
<td id="SLAB_LINETYPE_gdlglobal"><b>SLAB_LINETYPE</b></td>
<td>line type of the slab</td>
</tr>
<tr>
<td id="SLAB_FILL_gdlglobal"><b>SLAB_FILL</b></td>
<td>fill of the slab</td>
</tr>
<tr>
<td colspan="2">fill index – its value is negative in case of a composite structure</td>
</tr>
<tr>
<td id="SLAB_FILL_PEN_gdlglobal"><b>SLAB_FILL_PEN</b></td>
<td>pen of the fill of the slab</td>
</tr>
<tr>
<td id="SLAB_FBGD_PEN_gdlglobal"><b>SLAB_FBGD_PEN</b></td>
<td>pen of the background of the fill of the slab</td>
</tr>
<tr>
<td id="SLAB_COMPS_NAME_gdlglobal"><b>SLAB_COMPS_NAME</b></td>
<td>name of the composite structure of the slab</td>
</tr>
<tr>
<td id="SLAB_BMAT_NAME_gdlglobal"><b>SLAB_BMAT_NAME</b></td>
<td>building material name of the slab, empty string for composite slabs</td>
</tr>
<tr>
<td id="SLAB_BMAT_gdlglobal"><b>SLAB_BMAT</b></td>
<td>building material index of the slab, 0 for composite slabs</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span></td>
</tr>
<tr>
<td id="SLAB_SKINS_NUMBER_gdlglobal"><b>SLAB_SKINS_NUMBER</b></td>
<td>number of composite slab skins</td>
</tr>
<tr>
<td colspan="2">range of 1 to 8, 0 if single fill applied</td>
</tr>
<tr>
<td id="SLAB_SKINS_PARAMS_gdlglobal"><b>SLAB_SKINS_PARAMS</b></td>
<td>parameters of the composite slab skins</td>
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
<td id="SLAB_SKINS_BMAT_NAMES_gdlglobal"><b>SLAB_SKINS_BMAT_NAMES</b></td>
<td>building material names of the composite slab skins</td>
</tr>
<tr>
<td colspan="2">array with 1 column: building material name of the skin and with arbitrary number of rows.</td>
</tr>
<tr>
<td id="SLAB_SECT_PEN_gdlglobal"><b>SLAB_SECT_PEN</b></td>
<td>pen of the contours of the slab in section</td>
</tr>
<tr>
<td colspan="2">applied on contours of cut surfaces in both floor plan and section/elevation windows</td>
</tr>
<tr>
<td id="SLAB_VIEW_PEN_gdlglobal"><b>SLAB_VIEW_PEN</b></td>
<td>pen of the slab</td>
</tr>
<tr>
<td colspan="2">applied on all edges in 3D window and on visible edges in section/elevation windows</td>
</tr>
<tr>
<td id="SLAB_TOP_SURF_gdlglobal"><b>SLAB_TOP_SURF</b></td>
<td>top surface area of the slab</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface area of holes</td>
</tr>
<tr>
<td id="SLAB_GROSS_TOP_SURF_gdlglobal"><b>SLAB_GROSS_TOP_SURF</b></td>
<td>gross surface area of the slab top without hole</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of holes</td>
</tr>
<tr>
<td id="SLAB_TOP_SURF_CON_gdlglobal"><b>SLAB_TOP_SURF_CON</b></td>
<td>conditional top surface area of the slab</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of holes, which are bigger than the given value</td>
</tr>
<tr>
<td id="SLAB_BOT_SURF_gdlglobal"><b>SLAB_BOT_SURF</b></td>
<td>bottom surface area of the slab without hole</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface area of holes</td>
</tr>
<tr>
<td id="SLAB_GROSS_BOT_SURF_gdlglobal"><b>SLAB_GROSS_BOT_SURF</b></td>
<td>gross surface area of the slab bottom</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of holes</td>
</tr>
<tr>
<td id="SLAB_BOT_SURF_CON_gdlglobal"><b>SLAB_BOT_SURF_CON</b></td>
<td>conditional bottom surface area of the slab</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of holes, which are bigger than the given value</td>
</tr>
<tr>
<td id="SLAB_EDGE_SURF_gdlglobal"><b>SLAB_EDGE_SURF</b></td>
<td>surface area of the edges of the slab</td>
</tr>
<tr>
<td colspan="2">not reduced by the surface area of holes</td>
</tr>
<tr>
<td id="SLAB_GROSS_EDGE_SURF_gdlglobal"><b>SLAB_GROSS_EDGE_SURF</b></td>
<td>gross surface area of the slab edges without hole</td>
</tr>
<tr>
<td colspan="2">reduced by the surface area of holes</td>
</tr>
<tr>
<td id="SLAB_PERIMETER_gdlglobal"><b>SLAB_PERIMETER</b></td>
<td>perimeter of the slab</td>
</tr>
<tr>
<td id="SLAB_VOLUME_gdlglobal"><b>SLAB_VOLUME</b></td>
<td>volume of the slab</td>
</tr>
<tr>
<td colspan="2">not reduced by the volume of holes</td>
</tr>
<tr>
<td id="SLAB_GROSS_VOLUME_gdlglobal"><b>SLAB_GROSS_VOLUME</b></td>
<td>gross volume of the slab without hole</td>
</tr>
<tr>
<td colspan="2">reduced by the volume of holes</td>
</tr>
<tr>
<td id="SLAB_VOLUME_CON_gdlglobal"><b>SLAB_VOLUME_CON</b></td>
<td>conditional volume of the slab</td>
</tr>
<tr>
<td colspan="2">reduced by the volume of holes, which are bigger than the given value</td>
</tr>
<tr>
<td id="SLAB_SEGMENTS_NR_gdlglobal"><b>SLAB_SEGMENTS_NR</b></td>
<td>number of segments of the slab</td>
</tr>
<tr>
<td id="SLAB_HOLES_NR_gdlglobal"><b>SLAB_HOLES_NR</b></td>
<td>number of holes in the slab</td>
</tr>
<tr>
<td id="SLAB_HOLES_AREA_gdlglobal"><b>SLAB_HOLES_AREA</b></td>
<td>area of holes in the slab</td>
</tr>
<tr>
<td id="SLAB_HOLES_PRM_gdlglobal"><b>SLAB_HOLES_PRM</b></td>
<td>perimeter of holes in the slab</td>
</tr>
<tr>
<td id="SLAB_GROSS_TOP_SURF_WITH_HOLES_gdlglobal"><b>SLAB_GROSS_TOP_SURF_WITH_HOLES</b></td>
<td>gross surface area of the slab top</td>
</tr>
<tr>
<td id="SLAB_GROSS_BOT_SURF_WITH_HOLES_gdlglobal"><b>SLAB_GROSS_BOT_SURF_WITH_HOLES</b></td>
<td>gross surface area of the slab bottom</td>
</tr>
<tr>
<td id="SLAB_GROSS_EDGE_SURF_WITH_HOLES_gdlglobal"><b>SLAB_GROSS_EDGE_SURF_WITH_HOLES</b></td>
<td>gross surface area of the slab edges</td>
</tr>
<tr>
<td id="SLAB_GROSS_VOLUME_WITH_HOLES_gdlglobal"><b>SLAB_GROSS_VOLUME_WITH_HOLES</b></td>
<td>gross volume of the slab</td>
</tr>
</tbody>
</table>
