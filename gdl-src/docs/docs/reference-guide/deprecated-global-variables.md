---
title: "Deprecated Global Variables"
docbook_id: DeprecatedGlobals_section
---

# Deprecated Global Variables

These globals are still working in Archicad's environment for compatibility reasons, but avoiding them is recommended during new object creation.

<a id="GLOB_CONTEXT_gdlglobal"></a>

<table>
<tr><td><b>GLOB_CONTEXT</b></td><td>context of appearance (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>2</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            1 - library part editor, 2 - floor plan, 3 - 3D view, 4 - section/elevation,
                            5 - settings dialog, 6 - list, 7 - detail drawing, 8 - layout,
                            22 - editing feedback mode from the floor plan, 23 - editing feedback mode from a 3D view,
                            24 - editing feedback mode from a section/elevation, 28 - editing feedback mode from a layout,
                            43 - generating as an operator from a 3D view, 44 - generating as an operator from a section/elevation, 46 - generating as an operator from a list.
                            See <a href="../../style-guide/general-scripting-issues/">the section called “GDL execution contexts”</a> for more details.
                        </p>
</td></tr>
</table>

<a id="DeprecatedBeamColumnGlobals_section"></a>

## Deprecated Beam/Column Global Variables - available for listing and labels only

From Archicad 23 these values are available in BEAM_SEGMENT_INFO and COLU_SEGMENT_INFO global variables with uniformized value references. See also [the section called “Deprecated Beam/Column parameters - available for listing and labels only”](fix-named-optional-parameters.md#DeprecatedBeamColumnParameters_section). For compatibility, they are still available on homogeneous, straight or horizontally curved Beams and on homogeneous Columns (GLOB_ELEM_TYPE = 12 or 6).

<a id="COLU_CROSSSECTION_TYPE_gdlglobal"></a>

<table>
<tr><td><b>COLU_CROSSSECTION_TYPE</b></td><td>cross-section type of the column</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
                                0 - complex profiled, 1 - rectangular, 4 - round
                            </p>
</td></tr>
</table>

<a id="BEAM_CROSSSECTION_TYPE_gdlglobal"></a>

<table>
<tr><td><b>BEAM_CROSSSECTION_TYPE</b></td><td>cross-section type of the beam</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
                                0 - complex profiled, 1 - rectangular
                            </p>
</td></tr>
</table>

<a id="DeprecatedLabelGlobals_section"></a>

## Deprecated Label Global Variables

These globals have been replaced by fix named optional parameters starting from Archicad 22 (see section). For compatibility reasons, the global variables are still maintained, so legacy object behaviour should not be affected.

Label text handling group of globals:

<a id="LABEL_ALWAYS_READABLE_gdlglobal"></a>

<table>
<tr><td><b>LABEL_ALWAYS_READABLE</b></td><td>label text is always readable</td></tr>
<tr><td colspan="2">
<p>
                                1 if Always Readable is checked, 0 otherwise
                            </p>
</td></tr>
</table>

<a id="LABEL_TEXT_WRAP_gdlglobal"></a>

<table>
<tr><td><b>LABEL_TEXT_WRAP</b></td><td>wrap label text</td></tr>
<tr><td colspan="2">
<p>
                                1 if Wrap Text is checked, 0 otherwise
                            </p>
</td></tr>
</table>

<a id="LABEL_TEXT_ALIGN_gdlglobal"></a>

<table>
<tr><td><b>LABEL_TEXT_ALIGN</b></td><td>text alignment</td></tr>
<tr><td colspan="2">
<p>
                                1 - left aligned, 2 - center aligned, 3 - right aligned, 4 - full justified
                            </p>
</td></tr>
</table>

<a id="LABEL_TEXT_LEADING_gdlglobal"></a>

<table>
<tr><td><b>LABEL_TEXT_LEADING</b></td><td>line spacing factor</td></tr>
</table>

<a id="LABEL_TEXT_WIDTH_FACT_gdlglobal"></a>

<table>
<tr><td><b>LABEL_TEXT_WIDTH_FACT</b></td><td>width factor</td></tr>
</table>

<a id="LABEL_TEXT_CHARSPACE_FACT_gdlglobal"></a>

<table>
<tr><td><b>LABEL_TEXT_CHARSPACE_FACT</b></td><td>spacing factor</td></tr>
</table>

<a id="LABEL_FONT_NAME_gdlglobal"></a>

<table>
<tr><td><b>LABEL_FONT_NAME</b></td><td>font name</td></tr>
</table>

<a id="LABEL_TEXT_SIZE_gdlglobal"></a>

<table>
<tr><td><b>LABEL_TEXT_SIZE</b></td><td>text size</td></tr>
</table>

<a id="LABEL_TEXT_PEN_gdlglobal"></a>

<table>
<tr><td><b>LABEL_TEXT_PEN</b></td><td>pen of the text</td></tr>
</table>

<a id="LABEL_TEXT_BG_PEN_gdlglobal"></a>

<table>
<tr><td><b>LABEL_TEXT_BG_PEN</b></td><td>text box background pen</td></tr>
<tr><td colspan="2">
<p>
                                0 if opaque is off, the background pen index otherwise
                            </p>
</td></tr>
</table>

<a id="LABEL_FONT_STYLE_gdlglobal"></a>

<table>
<tr><td><b>LABEL_FONT_STYLE</b></td><td>font style</td></tr>
<tr><td colspan="2">
<p>
                                0-normal, 1-bold, 2-italic, 4- underline
                            </p>
</td></tr>
</table>

<a id="LABEL_FONT_STYLE2_gdlglobal"></a>

<table>
<tr><td><b>LABEL_FONT_STYLE2</b></td><td>font style in the settings dialog box</td></tr>
<tr><td colspan="2">
<p>
                                0 - normal, otherwise j1 + 2*j2 + 4*j3 + 32*j6 + 64*j7 + 128*j8, j1 - bold, j2 - italic, j3 - underline, j6 - superscript,
                                j7 - subscript, j8 - strikethrough
                            </p>
</td></tr>
</table>

Label pointer/frame handling group of globals:

<a id="LABEL_CUSTOM_ARROW_gdlglobal"></a>

<table>
<tr><td><b>LABEL_CUSTOM_ARROW</b></td><td>use symbol arrow option on/off</td></tr>
<tr><td colspan="2">
<p>
                                1 if the Use symbol arrow checkbox is checked, 0 otherwise
                            </p>
</td></tr>
</table>

<a id="LABEL_ARROW_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>LABEL_ARROW_LINETYPE</b></td><td>line type of the line of the arrow</td></tr>
</table>

<a id="LABEL_ARROW_PEN_gdlglobal"></a>

<table>
<tr><td><b>LABEL_ARROW_PEN</b></td><td>pen of the arrow</td></tr>
</table>

<a id="LABEL_FRAME_ON_gdlglobal"></a>

<table>
<tr><td><b>LABEL_FRAME_ON</b></td><td>label frame on/off</td></tr>
<tr><td colspan="2">
<p>
                                1 if the label frame is checked, 0 otherwise
                            </p>
</td></tr>
</table>

<a id="LABEL_FRAME_OFFSET_gdlglobal"></a>

<table>
<tr><td><b>LABEL_FRAME_OFFSET</b></td><td>frame offset</td></tr>
</table>

<a id="LABEL_ANCHOR_POS_gdlglobal"></a>

<table>
<tr><td><b>LABEL_ANCHOR_POS</b></td><td>label anchor position</td></tr>
<tr><td colspan="2">
<p>
                                0 - middle, 1 - top, 2 - bottom, 3 - bottom right
                            </p>
</td></tr>
</table>

## Deprecated Curtain Wall Global Variables - available for listing and labels only

From Archicad 22 user-defined curtain wall frame and panel classes has been introduced instead of the predefined classes. For compatibility reasons these global variables are still maintained, but their values have changed.

<a id="CWFRAME_CLASS_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_CLASS</b></td><td>class of the frame</td></tr>
<tr><td colspan="2">
<p>
                                2 - boundary, 3 - other
                            </p>
<p>
<span>Compatibility: up to Archicad 21 the values can be 0 - mullion, 1 - transom, 2 - boundary, 3 - custom</span>
</p>
</td></tr>
</table>

<a id="CWPANEL_CLASS_gdlglobal"></a>

<table>
<tr><td><b>CWPANEL_CLASS</b></td><td>class of the panel</td></tr>
<tr><td colspan="2">
<p>
                                0
                            </p>
<p>
<span>Compatibility: up to Archicad 21 the values can be 0 - main, 1 - distinct, 2 - custom</span>
</p>
</td></tr>
</table>

<a id="CWPANEL_TYPE_gdlglobal"></a>

<table>
<tr><td><b>CWPANEL_TYPE</b></td><td>type of the panel</td></tr>
<tr><td colspan="2">
<p>
                                The name of the GDL object
                            </p>
<p>
<span>Compatibility: up to Archicad 21 the values can be "Generic" or the name of the GDL object</span>
</p>
</td></tr>
</table>

From Archicad 22 curtain wall frame and panel objects' surfaces cannot be overridden. They are completely defined by the GDL object, and should be accessed for listing as parameters.
For compatibility reasons these global variables still exist, but contain invalid data.

<a id="CWFRAME_MAT_gdlglobal"></a>

<table>
<tr><td><b>CWFRAME_MAT</b></td><td>surface attribute index of the frame</td></tr>
</table>

<a id="CWPANEL_MAT_OUTER_gdlglobal"></a>

<table>
<tr><td><b>CWPANEL_MAT_OUTER</b></td><td>surface attribute index for the exterior surface of the panel</td></tr>
</table>

<a id="CWPANEL_MAT_INNER_gdlglobal"></a>

<table>
<tr><td><b>CWPANEL_MAT_INNER</b></td><td>surface attribute index for the interior surface of the panel</td></tr>
</table>

<a id="CWPANEL_MAT_CUT_gdlglobal"></a>

<table>
<tr><td><b>CWPANEL_MAT_CUT</b></td><td>surface attribute index for the edge of the panel</td></tr>
</table>

## Old Global Variables

Old global variable names can be used; however, the use of the new names is recommended.
Each old global corresponds to a new variable with a long name.

```
A_      GLOB_SCALE
B_      GLOB_HSTORY_ELEV
C_      WALL_THICKNESS
D_      WALL_HEIGHT
E_      WALL_SECT_PEN
F_      WALL_FILL_PEN
G_      WALL_MAT_A
H_      WALL_MAT_B
I_      WALL_MAT_EDGE
J_      GLOB_ELEVATION
K_      WIDO_SILL
L_      SYMB_VIEW_PEN
M_      SYMB_MAT
N_      GLOB_FRAME_NR
O_      GLOB_FIRST_FRAME
P_      GLOB_LAST_FRAME
Q_      GLOB_HSTORY_HEIGHT
R_      WIDO_ORIG_DIST
S_      GLOB_USER_1
T_      GLOB_USER_2
U_      GLOB_USER_3
V_      GLOB_USER_4
W_      GLOB_USER_5
X_      GLOB_USER_6
Y_      GLOB_USER_7
Z_      GLOB_USER_8
```

```
A~      WALL_FILL
B~      WIDO_RIGHT_JAMB
C~      WIDO_THRES_DEPTH
D~      WIDO_HEAD_DEPTH
E~      WIDO_REVEAL_SIDE
F~      WIDO_FRAME_THICKNESS
G~      GLOB_USER_9
H~      WIDO_POSITION
I~      GLOB_USER_10
J~      WALL_RESOL
K~      GLOB_EYEPOS_X
L~      GLOB_EYEPOS_Y
M~      GLOB_EYEPOS_Z
N~      GLOB_TARGPOS_X
O~      GLOB_TARGPOS_Y
P~      GLOB_TARGPOS_Z
Q~      GLOB_CSTORY_ELEV
R~      GLOB_CSTORY_HEIGHT
S~      GLOB_CH_STORY_DIST
T~      GLOB_SCRIPT_TYPE
U~      GLOB_NORTH_DIR
V~      SYMB_MIRRORED
W~      SYMB_ROTANGLE
X~      SYMB_POS_X
Y~      SYMB_POS_Y
Z~      SYMB_POS_Z
```
