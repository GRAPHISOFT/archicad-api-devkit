---
title: Parameters for Labels
old_url: https://gdl.graphisoft.com/reference-guide/parameters-for-labels/
wp_id: 4154
---

# Parameters for Labels

### Parameters set or read by ARCHICAD

The following set of label parameters were all introduced in ARCHICAD 22, so the parallel global variables are considered deprecated. See [Deprecated Label Globals section](deprecated-global-variables.md#DepricatedLabelGlobals_section) for the full list of out-of-date label globals.

Starting from ARCHICAD 22, the locking/hiding of the corresponding ARCHICAD interface controls (if exist) is an option by using [LOCK](the-parameter-script.md#LOCK_gdlcommand) and [HIDEPARAMETER](the-parameter-script.md#HIDEPARAMETER_gdlcommand) commands via the parameter script of the library part, combined with “Enable hide/lock of specific fix named optional parameters” setting (see “Details/Compatibility Options” dialog of the object in the Library Part Editor).

<table>
<tbody>
<tr>
<td id="AC_bLabelAlwaysReadable_gdlglobal"><b>AC_bLabelAlwaysReadable</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">1 – “Always Readable” is checked on “Label Settings/Text Style” panel, 0 otherwise</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_ALWAYS_READABLE” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_bLabelTextWrap_gdlglobal"><b>AC_bLabelTextWrap</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">1 – “Wrap Text” is checked on “Label Settings/Text Style” panel, 0 otherwise</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_TEXT_WRAP” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_bLabelOpaqueFill_gdlglobal"><b>AC_bLabelOpaqueFill</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">1 – “Opaque” is checked on “Label Settings/Text Style” panel, 0 otherwise</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_TEXT_BG_PEN” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_LabelTextBgrPen_gdlglobal"><b>AC_LabelTextBgrPen</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Contains the index of the selected Text Fill Pen.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_TEXT_BG_PEN” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_bLabelFrame_gdlglobal"><b>AC_bLabelFrame</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">1 – “Frame” is checked, 0 – “Frame” is unchecked.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_FRAME_ON” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_LabelFrameOffset_gdlglobal"><b>AC_LabelFrameOffset</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Frame offset value according to “Label Settings/Text Style” panel.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_FRAME_OFFSET” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_LabelPointerPen_gdlglobal"><b>AC_LabelPointerPen</b></td>
<td>pen</td>
</tr>
<tr>
<td colspan="2">Contains the index of the selected Pointer Line Pen.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_ARROW_PEN” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_LabelPointerLineType_gdlglobal"><b>AC_LabelPointerLineType</b></td>
<td>linetype</td>
</tr>
<tr>
<td colspan="2">Contains the index of the selected Pointer Line Type.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_ARROW_LINETYPE” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_LabelPointerConnection_gdlglobal"><b>AC_LabelPointerConnection</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Pointer connection position.</td>
</tr>
<tr>
<td colspan="2">0 – middle, 1 – top, 2 – bottom, 3 – bottom right</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. The similar global variable “LABEL_ANCHOR_POS” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_LabelOrientation_gdlglobal"><b>AC_LabelOrientation</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Label orientation type value of “Label Orientation” settings in “Symbol Label” panel. “LABEL_ROTANGLE” value may change according to orientation settings.</td>
</tr>
<tr>
<td colspan="2">1 – parallel, 2 – perpendicular, 3 – vertical, 4 – horizontal, 5 – custom angle</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td colspan="2">Extended LOCK/HIDEPARAMETER feature is not available for this parameter. Masking of the corresponding interface control values is set by “AC_DisableLabelOrientationVal”. The parameter defines the library part default value.</td>
</tr>
</tbody>
</table>

### Parameters read by ARCHICAD

<table>
<tbody>
<tr>
<td id="AC_DisableLabelOrientationVal_gdlglobal"><b>AC_DisableLabelOrientationVal</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Label orientation (“AC_LabelOrientation) type value mask.</td>
</tr>
<tr>
<td colspan="2"><strong>bitset: </strong>Disable the following options in “Symbol Label” dialog panel for “Label Orientation”:</td>
</tr>
<tr>
<td colspan="2"><code>bitset = j1 + 2*j2 + 4*j3 + 8*j4</code>, where each j can be 0 or 1.</td>
</tr>
<tr>
<td colspan="2"><code>j1: </code>“Parallel”,</td>
</tr>
<tr>
<td colspan="2"><code>j2: </code>“Perpendicular”,</td>
</tr>
<tr>
<td colspan="2"><code>j3: </code>“Vertical”,</td>
</tr>
<tr>
<td colspan="2"><code>j4: </code>“Horizontal”.</td>
</tr>
<tr>
<td colspan="2">“Custom” type cannot be disabled.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_BDISABLELABELFRAMEDISPLAY_gdlglobal"><b>ac_bDisableLabelFrameDisplay</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 20</i></span><br/>
Hides the built-in rectangular frame drawing around the Label Symbol in case of the built-in Pointer and Frame is set, enabling the user to script custom shaped frame.</td>
</tr>
<tr>
<td id="AC_BCUSTOMPOINTERCONNECTION_gdlglobal"><b>ac_bCustomPointerConnection</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 20</i></span><br/>
Controls the automatic Pointer Connections of the Label Symbol in case of the built-in Pointer is set. If this parameter is set to ON, 6 hotspots can be defined in the 2D script for the custom pointer connection in accordance with the built-in types.<br/>
These hotspots should have fix ID-s from 1 to 6. The ID’s indicate the following connection positions:<br/>
if the Pointer is on the left side of the Label Symbol:
<ul>
<li>1: left top connection</li>
<li>3: left middle connection</li>
<li>5: left bottom connection</li>
<li>6: right bottom connection</li>
</ul>
<p>if the Pointer is on the right side of the Label Symbol:</p>
<ul>
<li>2: right top connection</li>
<li>4: right middle connection</li>
<li>6: right bottom connection</li>
<li>5: left bottom connection</li>
</ul>
</td>
</tr>
</tbody>
</table>

![FOP_LabelPointerPos](../../assets/img/FOP_LabelPointerPos.png)  
![FOP_LabelHotspots](../../assets/img/FOP_LabelHotspots.png)

The hostpot positions must be symmetrical to the vertical axis of the label symbol to support auto position snap (left-right direction).
