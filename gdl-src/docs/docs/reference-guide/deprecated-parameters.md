---
title: Deprecated parameters
old_url: https://gdl.graphisoft.com/reference-guide/deprecated-parameters/
wp_id: 4156
---

# Deprecated parameters

<table>
<tbody>
<tr>
<td id="ac_useuniformtextformat_gdlglobal"><b>ac_useuniformtextformat</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Used by Drawing Title.<br/>
Use the fonts and style set on the Title tabpage.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: deprecated since ARCHICAD 22. Use AC_TextFont_1, AC_TextSize_1, AC_TextPen_1, AC_TextStyle_1 instead.</i></span></td>
</tr>
<tr>
<td id="ac_use_symb_display_option_gdlglobal"><b>ac_use_symb_display_option</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Use symbolic display for Skylights on floor plan. Read by Archicad. Value has to be true to allow ac_symb_display_option.</td>
</tr>
<tr>
<td colspan="2"></td>
</tr>
</tbody>
</table>

### Deprecated Beam/Column parameters – available for listing and labels only

From ARCHICAD 23 these values are available in [BEAM_SEGMENT_INFO](column-beam-and-slab-parameters.md#BEAM_SEGMENT_INFO_gdlglobal) and [COLU_SEGMENT_INFO](column-beam-and-slab-parameters.md#COLU_SEGMENT_INFO_gdlglobal) global variables with uniformized value references. See also [Deprecated Beam and Column globals section](deprecated-global-variables.md#DeprecatedBeamColumnGlobals_section). For compatibility, they are still available on homogeneous, straight or horizontally curved Beams and on homogeneous Columns ([GLOB_ELEM_TYPE](general-object-parameters.md#GLOB_ELEM_TYPE_gdlglobal) = 12 or 6)

<table>
<tbody>
<tr>
<td id="AC_COLU_CROSSSECTION_TYPE_gdlglobal"><b>ac_colu_crosssection_type</b></td>
<td>cross-section type of the column (integer)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td>1 – rectangular, 2 – round, 3 – complex profiled</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Column Segment (27)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Column (6)</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Multi-segment Column (6)</td>
</tr>
</tbody>
</table>

**ac_beam_crosssection_type**cross-section type of the beam (integer)

<table>
<tbody>
<tr>
<td>1 – rectangular, 2 – complex profiled</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Beam Segment (28)</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Single-segment Beam (12)</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Multi-segment Beam (12)</td>
</tr>
</tbody>
</table>

### Deprecated Zone Stamp parameters

<table>
<tbody>
<tr>
<td id="ROOM_LSIZE_gdlglobal"><b>ROOM_LSIZE</b></td>
<td>real</td>
</tr>
<tr>
<td colspan="2">Font size of text in mm.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: deprecated since ARCHICAD 22. Use AC_TextSize_1 instead.</i></span></td>
</tr>
<tr>
<td id="AC_DISABLE_CONTROLS_gdlglobal"><b>ac_disable_controls</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">This parameter controls the visibility of the Font Size input area of the Zone Stamp settings dialog: 0 or the object doesn’t have the parameter – show Font Size, 1 – hide Font Size (therefore allowing extra space for the parameter list)</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: inactive since ARCHICAD 22. The “Font Size” input control has moved to the “Text Style” panel, its visibility is controlled by LOCK/HIDEPARAMETER commands.</i></span></td>
</tr>
</tbody>
</table>

### Deprecated IFC add-on parameters

<table>
<tbody>
<tr>
<td id="ifc_predefinedtype_gdlglobal"><b>ifc_predefinedtype</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">IFC translators which use element type for export type mapping read the <code>IFCTypeObjectType</code> from this parameter for some MEP elements. The affected elements are defined in the MEP add-on. Classification-based export type mapping is not affected by this parameter.</td>
</tr>
</tbody>
</table>
