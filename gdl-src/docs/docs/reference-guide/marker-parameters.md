---
title: Marker Parameters
old_url: https://gdl.graphisoft.com/reference-guide/marker-parameters/
wp_id: 4140
---

# Marker Parameters

### Detail, Worksheet and Change Markers

<table>
<tr>
<td id="MARKER_HEAD_ROT_MODE_gdlglobal" valign="bottom"><b>MARKER_HEAD_ROT_MODE</b></td>
<td valign="bottom">integer type global, set according to function “Marker Angle: Fixed Angle to Screen/Fixed Angle to Model” on Marker panel of the Settings Dialog</td>
</tr>

</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Default</td>
<td align="center">1</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">can be used to react to marker head rotation settings of ARCHICAD on GDL symbol side
</td>
</tr>
<tr>
<td colspan="2">1 – Fixed Angle to Screen, 2 – Fixed Angle to Model
</td>
</tr>
</tbody>
</table>

***Compatibility**: introduced in ARCHICAD 22.*

<table>
<tr>
<td id="MARKER_HEAD_ANGLE_gdlglobal" valign="bottom"><b>MARKER_HEAD_ANGLE</b></td>
<td valign="bottom">angle type global, set by the user on Marker panel of the Settings Dialog</td>
</tr>

</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Default</td>
<td align="center">0</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">marker head symbol rotation data for GDL symbol part of the marker
</td>
</tr>
<tr>
<td colspan="2">
<span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td colspan="2">In Detail/Worksheet marker objects, SYMB_ROTANGLE value stays compatible with this new angle data:
</td>
</tr>
</tbody>
</table>

- “Fixed Angle to Screen” mode: 1 – SYMB_ROTANGLE is the opposite of view rotation angle
- “Fixed Angle to Model” mode: 2 – SYMB_ROTANGLE equals MARKER_HEAD_ANGLE

In Change marker objects, SYMB_ROTANGLE value stays 0 as before in all cases.
