---
title: Deprecated Global Variables
old_url: https://gdl.graphisoft.com/reference-guide/deprecated-global-variables/
wp_id: 1676
---

# Deprecated Global Variables

These globals are still working in ‘s environment for compatibility reasons, but we recommend avoiding them during new object creation.

### GLOB_CONTEXT

Due to compatibility issues with new requirements, GLOB_CONTEXT became deprecated in ARCHICAD 19. Instead of this global variable, please use GLOB_VIEW_TYPE combined with GLOB_PREVIEW_MODE, GLOB_FEEDBACK_MODE and GLOB_SEO_TOOL_MODE.

<table>
<tbody>
<tr>
<td><b>GLOB_CONTEXT</b></td>
<td>context of appearance (view dependent, do not use in parameter script)</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Default</td>
<td align="center">2</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">1 – library part editor, 2 – floor plan, 3 – 3D view, 4 – section/elevation,<br/>
5 – settings dialog, 6 – list, 7 – detail drawing, 8 – layout,<br/>
22 – editing feedback mode from the floor plan, 23 – editing feedback mode from a 3D view,<br/>
24 – editing feedback mode from a section/elevation, 28 – editing feedback mode from a layout,<br/>
43 – generating as an operator from a 3D view, 44 – generating as an operator from a section/elevation, 46 – generating as an operator from a list.<br/>
See <a href="../style-guide/general-scripting-issues.md#GDLExecutionContext_section" title="GDL execution contexts">the section called “GDL execution contexts”</a> for more details.</td>
</tr>
</tbody>
</table>

### Deprecated Beam/Column Global Variables – available for listing and labels only

From ARCHICAD 23 these values are available in [BEAM_SEGMENT_INFO](column-beam-and-slab-parameters.md#BEAM_SEGMENT_INFO_gdlglobal) and [COLU_SEGMENT_INFO](column-beam-and-slab-parameters.md#COLU_SEGMENT_INFO_gdlglobal) global variables with uniformized value references. See also [Deprecated Beam Column Parameters section](deprecated-parameters.md#DeprecatedBeamColumnParams_section). For compatibility, they are still available on homogeneous, straight or horizontally curved Beams and on homogeneous Columns ([GLOB_ELEM_TYPE](general-object-parameters.md#GLOB_ELEM_TYPE_gdlglobal) = 12 or 6).

<table>
<tbody>
<tr>
<td id="COLU_CROSSSECTION_TYPE_gdlglobal"><b>COLU_CROSSSECTION_TYPE</b></td>
<td>cross-section type of the column</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td>0 – complex profiled, 1 – rectangular, 4 – round</td>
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

**BEAM_CROSSSECTION_TYPE**cross-section type of the beam

<table>
<tbody>
<tr>
<td>0 – complex profiled, 1 – rectangular</td>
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

### Deprecated Label Global Variables

These globals have been replaced by fix named optional parameters starting from ARCHICAD 22 (see section).  
For compatibility reasons, the global variables are still maintained, so legacy object behaviour should not be affected.

#### Label text handling group of globals:

<table>
<tbody>
<tr>
<td id="LABEL_ALWAYS_READABLE_gdlglobal"><b>LABEL_ALWAYS_READABLE</b></td>
<td>label text is always readable</td>
</tr>
<tr>
<td colspan="2">1 if Always Readable is checked, 0 otherwise</td>
</tr>
<tr>
<td id="LABEL_TEXT_WRAP_gdlglobal"><b>LABEL_TEXT_WRAP</b></td>
<td>wrap label text</td>
</tr>
<tr>
<td colspan="2">1 if Wrap Text is checked, 0 otherwise</td>
</tr>
<tr>
<td id="LABEL_TEXT_ALIGN_gdlglobal"><b>LABEL_TEXT_ALIGN</b></td>
<td>text alignment</td>
</tr>
<tr>
<td colspan="2">1 – left aligned, 2 – center aligned, 3 – right aligned, 4 – full justified</td>
</tr>
<tr>
<td id="LABEL_TEXT_LEADING_gdlglobal"><b>LABEL_TEXT_LEADING</b></td>
<td>line spacing factor</td>
</tr>
<tr>
<td id="LABEL_TEXT_WIDTH_FACT_gdlglobal"><b>LABEL_TEXT_WIDTH_FACT</b></td>
<td>width factor</td>
</tr>
<tr>
<td id="LABEL_TEXT_CHARSPACE_FACT_gdlglobal"><b>LABEL_TEXT_CHARSPACE_FACT</b></td>
<td>spacing factor</td>
</tr>
<tr>
<td id="LABEL_FONT_NAME_gdlglobal"><b>LABEL_FONT_NAME</b></td>
<td>font name</td>
</tr>
<tr>
<td id="LABEL_TEXT_SIZE_gdlglobal"><b>LABEL_TEXT_SIZE</b></td>
<td>text size</td>
</tr>
<tr>
<td id="LABEL_TEXT_PEN_gdlglobal"><b>LABEL_TEXT_PEN</b></td>
<td>pen of the text</td>
</tr>
<tr>
<td id="LABEL_TEXT_BG_PEN_gdlglobal"><b>LABEL_TEXT_BG_PEN</b></td>
<td>text box background pen</td>
</tr>
<tr>
<td colspan="2">0 if opaque is off, the background pen otherwise</td>
</tr>
<tr>
<td id="LABEL_FONT_STYLE_gdlglobal"><b>LABEL_FONT_STYLE</b></td>
<td>font style</td>
</tr>
<tr>
<td colspan="2">0-normal, 1-bold, 2-italic, 4- underline</td>
</tr>
<tr>
<td id="LABEL_FONT_STYLE2_gdlglobal"><b>LABEL_FONT_STYLE2</b></td>
<td>font style in the settings dialog box</td>
</tr>
<tr>
<td colspan="2">0 – normal, otherwise j1 + 2*j2 + 4*j3 + 32*j6 + 64*j7 + 128*j8, j1 – bold, j2 – italic, j3 – underline, j6 – superscript,<br/>
j7 – subscript, j8 – strikethrough</td>
</tr>
<tr>
<td>
<h4>Label pointer/frame handling group of globals:</h4>
</td>
</tr>
<tr>
<td id="LABEL_CUSTOM_ARROW_gdlglobal"><b>LABEL_CUSTOM_ARROW</b></td>
<td>use symbol arrow option on/off</td>
</tr>
<tr>
<td colspan="2">0 if the Use symbol arrow checkbox is checked, 1 otherwise</td>
</tr>
<tr>
<td id="LABEL_ARROW_LINETYPE_gdlglobal"><b>LABEL_ARROW_LINETYPE</b></td>
<td>line type of the line of the arrow</td>
</tr>
<tr>
<td id="LABEL_ARROW_PEN_gdlglobal"><b>LABEL_ARROW_PEN</b></td>
<td>pen of the arrow</td>
</tr>
<tr>
<td id="LABEL_FRAME_ON_gdlglobal"><b>LABEL_FRAME_ON</b></td>
<td>label frame on/off</td>
</tr>
<tr>
<td colspan="2">1 if the label frame is checked, 0 otherwise</td>
</tr>
<tr>
<td id="LABEL_FRAME_OFFSET_gdlglobal"><b>LABEL_FRAME_OFFSET</b></td>
<td>frame offset</td>
</tr>
<tr>
<td id="LABEL_ANCHOR_POS_gdlglobal"><b>LABEL_ANCHOR_POS</b></td>
<td>label anchor position</td>
</tr>
<tr>
<td colspan="2">0 – middle, 1 – top, 2 – bottom left, 3 – bottom right</td>
</tr>
</tbody>
</table>

### Deprecated Curtain Wall Global Variables – available for listing and labels only

From ARCHICAD 22 user-defined curtain wall frame and panel classes has been introduced instead of the predefined classes.  
For compatibility reasons these global variables are still maintained, but their values have changed.

<table>
<tbody>
<tr>
<td id="CWFRAME_CLASS"><b>CWFRAME_CLASS</b></td>
<td>class of the frame</td>
</tr>
<tr>
<td colspan="2">2 – boundary, 3 – other</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: up to ARCHICAD 21 the values can be 0 – mullion, 1 – transom, 2 – boundary, 3 – custom.</i></span></td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="CWPANEL_CLASS"><b>CWPANEL_CLASS</b></td>
<td>class of the panel</td>
</tr>
<tr>
<td colspan="2">0</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: up to ARCHICAD 21 the values can be 0 – main, 1 – distinct, 2 – custom.</i></span></td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="CWPANEL_TYPE"><b>CWPANEL_TYPE</b></td>
<td>type of the panel</td>
</tr>
<tr>
<td colspan="2">The name of the GDL object</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>:  up to ARCHICAD 21 the values can be “Generic” or the name of the GDL object.</i></span></td>
</tr>
</tbody>
</table>

From ARCHICAD 22 curtain wall frame and panel objects’ surfaces can’t be overridden. They are completely defined by the GDL object, and  
should be accessed for listing as parameters. For compatibility reasons these global variables still exist, but contain invalid data.

<table>
<tbody>
<tr>
<td id="CWFRAME_MAT"><b>CWFRAME_MAT</b></td>
<td>surface attribute index of the frame</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="CWFRAME_MAT_OUTER"><b>CWFRAME_MAT_OUTER</b></td>
<td>surface attribute index for the exterior surface of the panel</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="CWPANEL_MAT_INNER"><b>CWPANEL_MAT_INNER</b></td>
<td>surface attribute index for the interior surface of the panel</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td id="CWPANEL_MAT_CUT"><b>CWPANEL_MAT_CUT</b></td>
<td>surface attribute index for the edge of the panel</td>
</tr>
</tbody>
</table>

### Old global variable names

Old global variable names can be used; however, the use of the new names is recommended.  
Each old global corresponds to a new variable with a long name.

<table>
<thead>
<tr>
<th>Old name</th>
<th>New name</th>
</tr>
</thead>
<tbody>
<tr>
<td>A_</td>
<td>GLOB_SCALE</td>
</tr>
<tr>
<td>B_</td>
<td>GLOB_HSTORY_ELEV</td>
</tr>
<tr>
<td>C_</td>
<td>WALL_THICKNESS</td>
</tr>
<tr>
<td>D_</td>
<td>WALL_HEIGHT</td>
</tr>
<tr>
<td>E_</td>
<td>WALL_SECT_PEN</td>
</tr>
<tr>
<td>F_</td>
<td>WALL_FILL_PEN</td>
</tr>
<tr>
<td>G_</td>
<td>WALL_MAT_A</td>
</tr>
<tr>
<td>H_</td>
<td>WALL_MAT_B</td>
</tr>
<tr>
<td>I_</td>
<td>WALL_MAT_EDGE</td>
</tr>
<tr>
<td>J_</td>
<td>GLOB_ELEVATION</td>
</tr>
<tr>
<td>K_</td>
<td>WIDO_SILL</td>
</tr>
<tr>
<td>L_</td>
<td>SYMB_VIEW_PEN</td>
</tr>
<tr>
<td>M_</td>
<td>SYMB_MAT</td>
</tr>
<tr>
<td>N_</td>
<td>GLOB_FRAME_NR</td>
</tr>
<tr>
<td>O_</td>
<td>GLOB_FIRST_FRAME</td>
</tr>
<tr>
<td>P_</td>
<td>GLOB_LAST_FRAME</td>
</tr>
<tr>
<td>Q_</td>
<td>GLOB_HSTORY_HEIGHT</td>
</tr>
<tr>
<td>R_</td>
<td>WIDO_ORIG_DIST</td>
</tr>
<tr>
<td>S_</td>
<td>GLOB_USER_1</td>
</tr>
<tr>
<td>T_</td>
<td>GLOB_USER_2</td>
</tr>
<tr>
<td>U_</td>
<td>GLOB_USER_3</td>
</tr>
<tr>
<td>V_</td>
<td>GLOB_USER_4</td>
</tr>
<tr>
<td>W_</td>
<td>GLOB_USER_5</td>
</tr>
<tr>
<td>X_</td>
<td>GLOB_USER_6</td>
</tr>
<tr>
<td>Y_</td>
<td>GLOB_USER_7</td>
</tr>
<tr>
<td>Z_</td>
<td>GLOB_USER_8</td>
</tr>
<tr>
<td>A~</td>
<td>WALL_FILL</td>
</tr>
<tr>
<td>B~</td>
<td>WIDO_RIGHT_JAMB</td>
</tr>
<tr>
<td>C~</td>
<td>WIDO_THRES_DEPTH</td>
</tr>
<tr>
<td>D~</td>
<td>WIDO_HEAD_DEPTH</td>
</tr>
<tr>
<td>E~</td>
<td>WIDO_REVEAL_SIDE</td>
</tr>
<tr>
<td>F~</td>
<td>WIDO_FRAME_THICKNESS</td>
</tr>
<tr>
<td>G~</td>
<td>GLOB_USER_9</td>
</tr>
<tr>
<td>H~</td>
<td>WIDO_POSITION</td>
</tr>
<tr>
<td>I~</td>
<td>GLOB_USER_10</td>
</tr>
<tr>
<td>J~</td>
<td>WALL_RESOL</td>
</tr>
<tr>
<td>K~</td>
<td>GLOB_EYEPOS_X</td>
</tr>
<tr>
<td>L~</td>
<td>GLOB_EYEPOS_Y</td>
</tr>
<tr>
<td>M~</td>
<td>GLOB_EYEPOS_Z</td>
</tr>
<tr>
<td>N~</td>
<td>GLOB_TARGPOS_X</td>
</tr>
<tr>
<td>O~</td>
<td>GLOB_TARGPOS_Y</td>
</tr>
<tr>
<td>P~</td>
<td>GLOB_TARGPOS_Z</td>
</tr>
<tr>
<td>Q~</td>
<td>GLOB_CSTORY_ELEV</td>
</tr>
<tr>
<td>R~</td>
<td>GLOB_CSTORY_HEIGHT</td>
</tr>
<tr>
<td>S~</td>
<td>GLOB_CH_STORY_DIST</td>
</tr>
<tr>
<td>T~</td>
<td>GLOB_SCRIPT_TYPE</td>
</tr>
<tr>
<td>U~</td>
<td>GLOB_NORTH_DIR</td>
</tr>
<tr>
<td>V~</td>
<td>SYMB_MIRRORED</td>
</tr>
<tr>
<td>W~</td>
<td>SYMB_ROTANGLE</td>
</tr>
<tr>
<td>X~</td>
<td>SYMB_POS_X</td>
</tr>
<tr>
<td>Y~</td>
<td>SYMB_POS_Y</td>
</tr>
<tr>
<td>Z~</td>
<td>SYMB_POS_Z</td>
</tr>
</tbody>
</table>

### Free users’ globals

<table>
<tbody>
<tr>
<td><b>GLOB_USER_1</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_2</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_3</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_4</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_5</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_6</b></td>
</tr>
<tr>
<td><b>GLOB_USER_7</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_8</b></td>
</tr>
<tr>
<td><b>GLOB_USER_9</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_10</b></td>
<td>free variables 1 to 10 are initialized to number by default</td>
</tr>
<tr>
<td><b>GLOB_USER_11</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_12</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_13</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_14</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_15</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_16</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_17</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_18</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_19</b></td>
<td></td>
</tr>
<tr>
<td><b>GLOB_USER_20</b></td>
<td>free variables 11 to 20 are initialized to string by default</td>
</tr>
</tbody>
</table>
