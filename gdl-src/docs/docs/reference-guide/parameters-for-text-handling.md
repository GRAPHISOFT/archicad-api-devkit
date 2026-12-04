---
title: Parameters for Text Handling
old_url: https://gdl.graphisoft.com/reference-guide/parameters-for-text-handling/
wp_id: 4152
---

# Parameters for Text Handling

Before ARCHICAD 22, selected Text Style controls were available for annotation tools (therefore library parts) spread on various settings dialog panels. Starting from ARCHICAD 22, a standard set of text handling controls became part of every annotation dialog in form of a dedicated “Text Style” panel.

Library parts belonging to such tools have access to these functions by using the following fix named optional parameters.

Starting from ARCHICAD 22, the locking/hiding of the corresponding ARCHICAD interface controls (if exist) is an option by using [LOCK](the-parameter-script.md#LOCK_gdlcommand) and [HIDEPARAMETER](the-parameter-script.md#HIDEPARAMETER_gdlcommand) commands via the parameter script of the library part, combined with “Enable hide/lock of specific fix named optional parameters” setting (see “Details/Compatibility Options” dialog of the object in the Library Part Editor).

For tool/version history, refer to the compatibility notes of each parameter.

By default, the following parameters are considered available and compatible before ARCHICAD 22, while exceptions are mentioned separately.

<table>
<tbody>
<tr>
<td id="AC_TextFont_1_gdlglobal"><b>AC_TextFont_1</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">Name of the currently selected/stored Font Type.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22 for Label objects. The similar global variable “LABEL_FONT_NAME” is considered deprecated since.</i></span>
</td>
</tr>
<tr>
<td id="AC_TextSize_1_gdlglobal"><b>AC_TextSize_1</b></td>
<td>real</td>
</tr>
<tr>
<td colspan="2">Currently set/stored Font Size value in mm.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22 for Label and Zone objects. The similar global variable “LABEL_TEXT_SIZE” is considered deprecated in Labels. In Zone objects, the “ROOM_LSIZE” fix named optional parameter is also considered deprecated since.</i></span>
</td>
</tr>
<tr>
<td id="AC_TextStyle_1_gdlglobal"><b>AC_TextStyle_1</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Font Style value mask. Can be used as direct input parameter for <a href="inline-attribute-definition.md#DEFINESTYLE2_gdlcommand">DEFINE STYLE{2}</a> or <a href="the-user-interface-script.md#UI_TEXTSTYLE_INFIELD_gdlcommand">UI_TEXTSTYLE_INFIELD</a>.</td>
</tr>
<tr>
<td colspan="2"><strong>values:</strong></td>
</tr>
<tr>
<td colspan="2"><code>values = j1 + 2*j2 + 4*j3 + 128*j8</code>, where each j can be 0 or 1.</td>
</tr>
<tr>
<td colspan="2"><code>j1: </code>bold,</td>
</tr>
<tr>
<td colspan="2"><code>j2: </code>italic,</td>
</tr>
<tr>
<td colspan="2"><code>j3: </code>underline,</td>
</tr>
<tr>
<td colspan="2"><code>j4: </code>strikethrough.</td>
</tr>
<tr>
<td colspan="2">If AC_TextStyle_1 = 0, then style is normal.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22 for Zone and Label objects. The similar global variable “LABEL_FONT_STYLE2” is considered deprecated in Labels.</i></span>
</td>
</tr>
<tr>
<td id="AC_TextPen_1_gdlglobal"><b>AC_TextPen_1</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Index of the currently selected/stored Text Pen.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22 for Zone and Label objects. The similar global variable “LABEL_TEXT_PEN” is considered deprecated since in Labels.</i></span>
</td>
</tr>
</tbody>
</table>

The following set of text handling parameters are available for all annotation-type library parts. In Labels, the corresponding global variables are considered deprecated. See [Deprecated Label Globals section](deprecated-global-variables.md#DepricatedLabelGlobals_section) for the full list of out-of-date label globals.

<table>
<tbody>
<tr>
<td id="AC_TextAlignment_1_gdlglobal"><b>AC_TextAlignment_1</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Alignment of the text.</td>
</tr>
<tr>
<td colspan="2">1 – left aligned, 2 – center aligned, 3 – right aligned, 4 – full justified</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. In Labels, the similar global variable “LABEL_TEXT_ALIGN” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_TextLeading_1_gdlglobal"><b>AC_TextLeading_1</b></td>
<td>real</td>
</tr>
<tr>
<td colspan="2">Line spacing factor of the text.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. In Labels, the similar global variable “LABEL_TEXT_LEADING” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_TextCharWidthFactor_1_gdlglobal"><b>AC_TextCharWidthFactor_1</b></td>
<td>real</td>
</tr>
<tr>
<td colspan="2">Character width factor of the text.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. In Labels, the similar global variable “LABEL_TEXT_WIDTH_FACT” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="AC_TextCharSpaceFactor_1_gdlglobal"><b>AC_TextCharSpaceFactor_1</b></td>
<td>real</td>
</tr>
<tr>
<td colspan="2">Character spacing factor of the text.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22. In Labels, the similar global variable “LABEL_TEXT_CHARSPACE_FACT” is considered deprecated since ARCHICAD 22.</i></span>
</td>
</tr>
</tbody>
</table>
