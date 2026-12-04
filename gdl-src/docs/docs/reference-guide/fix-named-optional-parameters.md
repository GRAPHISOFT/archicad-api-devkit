---
title: "Fix named optional parameters"
docbook_id: FixNameParameters_section
---

# Fix named optional parameters

## Parameters set/read by Archicad

Archicad can synchronize values with library parts through parameters with predefined name and function.
The list of such parameters follows below.

<a id="AC_CEILING_PLAN_gdlglobal"></a>

<table>
<tr><td><b>AC_Ceiling_Plan</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                            If used in an MVO library part, AC synchronizes it with the setting that can be queried with <a href="../request-options/#FLOOR_PLAN_OPTION_gdlrequest">the "FLOOR_PLAN_OPTION" REQUEST</a>.
                        </p>
</td></tr>
</table>

#### Wall Ends

<a id="AC_CUTWIDTH_gdlglobal"></a>

<table>
<tr><td><b>AC_CutWidth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                Cut length (depth on UI) from the end of the wall.
                            </p>
</td></tr>
</table>

<a id="AC_FIT_TO_WALL_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>ac_fit_to_wall_height</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                "Fit to Wall Height" setting.
                            </p>
</td></tr>
</table>

#### Stair related parameters

###### Structure subtype

<a id="AC_STAIRSTRUCTUREWIDTH_gdlglobal"></a>

<table>
<tr><td><b>ac_stairStructureWidth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Width of the structure stringer, as set in the Stair Settings. Value is 0 for beam structure type.
                                </p>
</td></tr>
</table>

<a id="AC_STAIRSTRUCTURETHICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ac_stairStructureThickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
<a id="ac_stairStructureThickness"></a>
                                    Thickness/height of the beam or cantilevered structure, as set in the Stair Settings.
                                </p>
</td></tr>
</table>

#### MEP related parameters

###### Connection parameters

From AC29, these parameters can be set from the Edit Connection Settings dialog which can be opened for a specific port from the pet palette. This feature is not available for routes, branch elements and flexible segments.

<a id="CONSTATUS_N_gdlglobal"></a>

<table>
<tr><td><b>ConStatus_n</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Status of the connection identified by the index after the underscore <span>(marked by letter n in the parameter name).</span>
</p>
<p>
                                    If this boolean is set to false, the connection becomes disabled, and other related parameters of this connection become disabled.
                                </p>
<p>
                                    When this parameter is set from Archicad, the GDL should set the new value into MEP_NumConnectionData.
                                </p>
<p>
<span>Maximum value of n is 18.</span>
</p>
</td></tr>
</table>

<a id="CONSYSTEM_N_gdlglobal"></a>

<table>
<tr><td><b>ConSystem_n</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                    MEP System of the connection identified by the index after the underscore <span>(marked by letter n in the parameter name).</span>
</p>
<p>
                                    MEP Systems can be created, edited or deleted in the MEP Systems Dialog in Archicad. These systems are identified by their name, and are available for certain domains (ductwork, pipework, cable tray). Several MEP operations require the coincidence of the MEP Systems of the elements.
                                </p>
<p>
                                    When this parameter is set from Archicad, the GDL should set the new value into MEP_StrConnectionData.
                                </p>
<p>
<span>Maximum value of n is 18.</span>
</p>
</td></tr>
</table>

<a id="CONTYPE_N_gdlglobal"></a>

<table>
<tr><td><b>ConType_n</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                    Shape type of the connection identified by the index after the underscore <span>(marked by letter n in the parameter name).</span>
</p>
<p>
                                    The shape of the connection can be rectangular, circular or oval. Some objects allow only a specific shape for their ports, while some connection can be of all three types.
                                </p>
<p>
                                    When this parameter is set from Archicad, the GDL should set the new value into MEP_StrConnectionData.
                                </p>
<p>
<span>Maximum value of n is 18.</span>
</p>
</td></tr>
</table>

<a id="CONCONNECTORTYPE_N_gdlglobal"></a>

<table>
<tr><td><b>ConConnectorType_n</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                    Connector type of the connection identified by the index after the underscore <span>(marked by letter n in the parameter name).</span>
</p>
<p>
                                    The connector type shows whether the connection has a flange or it is simple (welded).
                                </p>
<p>
                                    When this parameter is set from Archicad, the GDL should set the new value into MEP_StrConnectionData.
                                </p>
<p>
<span>Maximum value of n is 18.</span>
</p>
</td></tr>
</table>

<a id="CONWIDTH_N_gdlglobal"></a>

<table>
<tr><td><b>ConWidth_n</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Width of the connection identified by the index after the underscore <span>(marked by letter n in the parameter name).</span>
</p>
<p>
                                    When this parameter is set from Archicad, the GDL should set the new value into MEP_NumConnectionData.
                                </p>
<p>
<span>Maximum value of n is 18.</span>
</p>
</td></tr>
</table>

<a id="CONDEPTH_N_gdlglobal"></a>

<table>
<tr><td><b>ConDepth_n</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Depth of the connection identified by the index after the underscore <span>(marked by letter n in the parameter name).</span>
</p>
<p>
                                    When this parameter is set from Archicad, the GDL should set the new value into MEP_NumConnectionData.
                                </p>
<p>
<span>Maximum value of n is 18.</span>
</p>
</td></tr>
</table>

###### MEP request related parameters

<a id="MEP_REQUESTBASED_gdlglobal"></a>

<table>
<tr><td><b>MEP_RequestBased</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
									Since AC29 some MEP elements use requests instead of parameters to get the necessary information from Arhcicad.
                                </p>
<p>
									If this parameter exists and is set to true, then the MEP element works this way.
								</p>
</td></tr>
</table>

## Parameters for Curtain Wall

Library parts can collaborate with Archicad through values of parameters with predefined name and function.
The list of such parameters related to the Curtain Wall Tool follows below.

#### Curtain Wall Parameters set and read by Archicad

###### Curtain Wall Frame parameters

<a id="AC_FRAMEWIDTH_gdlglobal"></a>

<table>
<tr><td><b>ac_frameWidth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The width of the curtain wall frame.
                                </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_FRAMEDEPTH_gdlglobal"></a>

<table>
<tr><td><b>ac_frameDepth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The depth of the curtain wall frame.
                                </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_FRAMEBACKDEPTH_gdlglobal"></a>

<table>
<tr><td><b>ac_frameBackDepth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The curtain wall frame's back offset from panel centerline.
                                </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_CLAMPWIDTH_gdlglobal"></a>

<table>
<tr><td><b>ac_clampWidth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The width of the curtain wall panel insertion gap.
                                </p>
<p>
<span>Compatibility: before Archicad 22 this parameter could only be set by Archicad.</span>
</p>
</td></tr>
</table>

<a id="AC_CLAMPDEPTH_gdlglobal"></a>

<table>
<tr><td><b>ac_clampDepth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The depth of the curtain wall panel insertion gap.
                                </p>
<p>
<span>Compatibility: before Archicad 22 this parameter could only be set by Archicad.</span>
</p>
</td></tr>
</table>

#### Curtain Wall Parameters set by Archicad

###### Curtain Wall Frame parameters

<a id="AC_NCONNECTINGPANELS_gdlglobal"></a>

<table>
<tr><td><b>ac_nConnectingPanels</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The number of panels connecting to the frame. In case of boundary frames this value is 1, otherwise 2.
                                </p>
</td></tr>
</table>

<a id="AC_CLAMPINGTOLERANCE_gdlglobal"></a>

<table>
<tr><td><b>ac_clampingtolerance</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    Reserved for future use.
                                </p>
</td></tr>
</table>

<a id="AC_CLAMPVECTOR_gdlglobal"></a>

<table>
<tr><td><b>ac_clampVector[2][2]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                    The direction vectors of the connecting curtain wall panels. The (ac_clampVector[1][1]; ac_clampVector[1][2]) vector contains the (X; Y) vector of the panel with the smaller rotation angle measured from local axis Y (counterclockwise, considering the positive direction of local axis X). In case of boundary frame the (ac_clampVector[2][1]; ac_clampVector[2][2]) vector contains the (X; Y) direction of the connecting panel, the other vector values are 0.
                                </p>
</td></tr>
</table>

###### Curtain Wall Panel parameters

<a id="AC_PANELCOORDS_gdlglobal"></a>

<table>
<tr><td><b>ac_panelCoords[][2]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                    The X and Y coordinates of the curtain wall panel polygon measured on the insertion gap of the connecting frames in the local coordinate system. If such polygon does not exist, the first dimension of this parameter is set to 1, containing values 0, 0.
                                </p>
<p>
<span>Compatibility: invalid polygon geometry fallback to one node is introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_CLAMPFREEREGIONCOORDS_gdlglobal"></a>

<table>
<tr><td><b>ac_clampFreeRegionCoords[][2]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                    The X and Y coordinates of the curtain wall panel polygon measured on the side of the connecting frames in the local coordinate system. If such polygon does not exist, the first dimension of this parameter is set to 1, containing values 0, 0.
                                </p>
<p>
<span>Compatibility: invalid polygon geometry fallback to one node is introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_FRAMEAXISCOORDS_gdlglobal"></a>

<table>
<tr><td><b>ac_frameAxisCoords[][2]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<p>
                                    The X and Y coordinates of the curtain wall panel polygon measured on the axis of the connecting frames in the local coordinate system.
                                </p>
</td></tr>
</table>

###### Curtain Wall Junction parameters

<a id="AC_FRAMEDIRS_gdlglobal"></a>

<table>
<tr><td><b>ac_frameDirs[][3]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                    The end coordinates of the connecting curtain wall frame axes.
                                </p>
</td></tr>
</table>

<a id="AC_PANELOFFSETS_gdlglobal"></a>

<table>
<tr><td><b>ac_panelOffsets[]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                    The clamp thicknesses of the connecting curtain wall panels.
                                </p>
<p>
<span>Note: total thickness of the panel for built-in panels.</span>
</p>
</td></tr>
</table>

<a id="AC_PANELPRESENCES_gdlglobal"></a>

<table>
<tr><td><b>ac_panelPresences[]</b></td><td>boolean, array</td></tr>
<tr><td colspan="2">
<p>
                                    Presence of the connecting curtain wall panels.
                                </p>
</td></tr>
</table>

###### Curtain Wall Accessory parameters

<a id="AC_FRAMEWIDTHLEFT_gdlglobal"></a>

<table>
<tr><td><b>ac_frameWidthLeft</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Reference frame contour width 1 (usually A/2)
                                </p>
</td></tr>
</table>

<a id="AC_FRAMEWIDTHRIGHT_gdlglobal"></a>

<table>
<tr><td><b>ac_frameWidthRight</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Reference frame contour width 2 (usually A/2)
                                </p>
</td></tr>
</table>

<a id="AC_FRAMEWIDTHFRONT_gdlglobal"></a>

<table>
<tr><td><b>ac_frameWidthFront</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Reference frame contour length 1 (usually B/2)
                                </p>
</td></tr>
</table>

<a id="AC_FRAMEWIDTHBACK_gdlglobal"></a>

<table>
<tr><td><b>ac_frameWidthBack</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Reference frame contour length 2 (usually B/2)
                                </p>
</td></tr>
</table>

<a id="AC_ACCESSORYFLIPPED_gdlglobal"></a>

<table>
<tr><td><b>ac_accessoryFlipped</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Accessory flipped state. 0 - not flipped, 1 - flipped
                                </p>
</td></tr>
</table>

<a id="AC_GLOBALZDIR_gdlglobal"></a>

<table>
<tr><td><b>ac_globalZDir[1][3]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                    Vector of local Z axis in the global coordinate system
                                </p>
</td></tr>
</table>

<a id="AC_VALIDCELLANGLE1_gdlglobal"></a>

<table>
<tr><td><b>ac_validCellAngle1</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    The accessory's frame can be connected to maximum 2 cells. These cells are cell1 and cell2.
                                    Cell1 is the cell with the smaller rotation angle measured from local axis Y (counterclockwise, considering the positive direction of local axis X).
                                    Shows whether cell1 exists, <a href="#AC_CELLANGLE1_gdlglobal">ac_cellAngle1</a> is set if yes.
                                </p>
</td></tr>
</table>

<a id="AC_VALIDCELLANGLE2_gdlglobal"></a>

<table>
<tr><td><b>ac_validCellAngle2</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    The accessory's frame can be connected to maximum 2 cells. These cells are cell1 and cell2.
                                    Cell2 is the cell with the greater rotation angle measured from local axis Y (counterclockwise, considering the positive direction of local axis X).
                                    Shows whether cell2 exists, <a href="#AC_CELLANGLE2_gdlglobal">ac_cellAngle2</a> is set if yes.
                                </p>
</td></tr>
</table>

<a id="AC_CELLANGLE1_gdlglobal"></a>

<table>
<tr><td><b>ac_cellAngle1</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    Angle between cell1 and local axis Y.
                                </p>
</td></tr>
</table>

<a id="AC_CELLANGLE2_gdlglobal"></a>

<table>
<tr><td><b>ac_cellAngle2</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    Angle between cell2 and local axis Y.
                                </p>
</td></tr>
</table>

<a id="AC_VALIDLEFTCELLNORMALDIR_gdlglobal"></a>

<table>
<tr><td><b>AC_validLeftCellNormalDir</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Shows whether there is a neighbor cell at start, <a href="#AC_LEFTCELLNORMALDIR_gdlglobal">ac_leftcellnormaldir</a> is set if yes.
                                </p>
</td></tr>
</table>

<a id="AC_VALIDRIGHTCELLNORMALDIR_gdlglobal"></a>

<table>
<tr><td><b>AC_validRightCellNormalDir</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Shows whether there is a neighbor cell at end, <a href="#AC_RIGHTCELLNORMALDIR_gdlglobal">ac_rightcellnormaldir</a> is set if yes.
                                </p>
</td></tr>
</table>

<a id="AC_LEFTCELLNORMALDIR_gdlglobal"></a>

<table>
<tr><td><b>ac_leftcellnormaldir</b></td><td>length, array[1][3]</td></tr>
<tr><td colspan="2">
<p>
                                    Normal vector of neighbor cell at start.
                                </p>
</td></tr>
</table>

<a id="AC_RIGHTCELLNORMALDIR_gdlglobal"></a>

<table>
<tr><td><b>ac_rightcellnormaldir</b></td><td>length, array[1][3]</td></tr>
<tr><td colspan="2">
<p>
                                    Normal vector of neighbor cell at end.
                                </p>
</td></tr>
</table>

###### Curtain Wall Frame Deprecated parameters

These parameters are still working in Archicad's environment for compatibility reasons, but avoiding them is recommended during new object creation.

<a id="GS_RIGHTOFFSET_gdlglobal"></a>

<table>
<tr><td><b>gs_rightOffset</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The distance of the curtain wall frame's inner side from the boundary. In case of Outside Boundary its value is the frame width, in case of Inside Boundary its value is 0.
                                </p>
</td></tr>
</table>

<a id="GS_ORIGINOFFSETX_gdlglobal"></a>

<table>
<tr><td><b>gs_originOffsetX</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The distance of the curtain wall frame's outer side from the boundary. In case of Outside Boundary its value is 0, in case of Inside Boundary its value is the frame width.
                                </p>
</td></tr>
</table>

<a id="GS_FRONTOFFSET_gdlglobal"></a>

<table>
<tr><td><b>gs_frontOffset</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The distance of the curtain wall frame's front side from the centerline of the panel.
                                </p>
</td></tr>
</table>

<a id="GS_ORIGINOFFSETY_gdlglobal"></a>

<table>
<tr><td><b>gs_originOffsetY</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The distance of the curtain wall frame's back side from the centerline of the panel.
                                </p>
</td></tr>
</table>

<a id="AC_TOPCONNPLANE_gdlglobal"></a>

<table>
<tr><td><b>ac_topConnPlane[4]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                    The top cutplane position of the frame, defined in the local coordinate system of the library part.
                                </p>
<p>
                                    ac_topConnPlane[1]: X component of the normal vector of top cutplane
                                </p>
<p>
                                    ac_topConnPlane[2]: Y component of the normal vector of top cutplane
                                </p>
<p>
                                    ac_topConnPlane[3]: Z component of the normal vector of top cutplane
                                </p>
<p>
                                    ac_topConnPlane[4]: distance of top cutplane from frame origo
                                </p>
</td></tr>
</table>

<a id="AC_BOTTOMCONNPLANE_gdlglobal"></a>

<table>
<tr><td><b>ac_bottomConnplane[4]</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                    The bottom cutplane position of the frame, defined in the local coordinate system of the library part.
                                </p>
<p>
                                    ac_bottomConnplane[1]: X component of the normal vector of bottom cutplane
                                </p>
<p>
                                    ac_bottomConnplane[2]: Y component of the normal vector of bottom cutplane
                                </p>
<p>
                                    ac_bottomConnplane[3]: Z component of the normal vector of bottom cutplane
                                </p>
<p>
                                    ac_bottomConnplane[4]: distance of bottom cutplane from frame origo
                                </p>
</td></tr>
</table>

#### Curtain Wall Parameters read by Archicad

###### Curtain Wall Panel and Frame parameters

<a id="AC_AUTOSCHEMATICMODEL_gdlglobal"></a>

<table>
<tr><td><b>AC_AutoSchematicModel</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Controls whether the Schematic representation of the Curtain Wall Panel or Frame set at Model View Options / Curtain Wall Options is handled by Archicad.
                                </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

###### Curtain Wall Frame parameters

<a id="AC_ICWFRAMETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_iCWFrameType</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Determines the type of frame
                                </p>
<div><ul><li><p>
                                        0 - Normal Frame
                                    </p></li><li><p>
                                         1 - Diagonal Corner
                                    </p></li><li><p>
                                         2 - Regular Double Corner
                                    </p></li><li><p>
                                         3 - Regular Block Corner
                                    </p></li><li><p>
                                         4 - Profiled Frame
                                    </p></li></ul></div>
<p>
                                 The value of this parameter affects the Frame Type and Geometry Dialog and in case of the Regular Corner types, the Symbolic representation of the frame.
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_BBUTTGLAZEDFRAME_gdlglobal"></a>

<table>
<tr><td><b>ac_bButtGlazedFrame</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Determines the type of frame
                                </p>
<div><ul><li><p>
                                        0 - frame with cap
                                    </p></li><li><p>
                                         1 - butt-glazed frame
                                    </p></li></ul></div>
<p>
                                 The value of this parameter affects the Frame Type and Geometry Dialog.
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_CAPPROFILEID_gdlglobal"></a>

<table>
<tr><td><b>ac_capProfileID</b></td><td>profile</td></tr>
<tr><td colspan="2">
<p>
                                Index of the selected profile used for the curtain wall frame cap. 
                                If this parameter and the ac_beamProfileID parameter exist in the curtain wall frame library part, the calculation of the frame and cap sizes is handled by Archicad. 
                            </p>
<p>
                                Note: This parameter only has effect on Archicad if the ac_beamProfileID parameter - see <a href="../parameters-read-by-archicad/#StairFixNamedParams_section">the section called “Stair related parameters”</a> - exists.
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_FRAMEOFFSETSIDE_gdlglobal"></a>

<table>
<tr><td><b>ac_frameOffsetSide</b></td><td>length</td></tr>
<tr><td colspan="2">
<p> 
                                    The distance of the frame side from the frame's origin measured on the panel centerline. The clamp depth is measured from this distance on the panel centerline.
                                </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_CWFRAMEBUILDMAT_gdlglobal"></a>

<table>
<tr><td><b>ac_CWFrameBuildMat</b></td><td>building material</td></tr>
<tr><td colspan="2">
<p> 
                                    The index of the frame's building material. The Symbolic representation of the frame is drawn with the fill attributes of this building material.
                                </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_CWFRAMECUTLINEPEN_gdlglobal"></a>

<table>
<tr><td><b>ac_CWFrameCutLinePen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                    The index of the frame's cut line pen. The contour line of the Symbolic representation of the frame is drawn with the set pen index.
                                </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_CWFRAMECUTLINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_CWFrameCutLineType</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p> 
                                    The index of the frame's cut line type. The contour line of the Symbolic representation of the frame is drawn with the set line type index.
                                </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

###### Curtain wall panel parameters

<a id="AC_PANEL_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_panel_type</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Determines the type of panel for listing. 0 - Fixed, 1 - Door, 2 - Window
                                </p>
</td></tr>
</table>

<a id="AC_OPENINGDIR_gdlglobal"></a>

<table>
<tr><td><b>ac_openingDir</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Determines the opening direction of doors and windows for listing. 0 - Fixed, 1 - Inside, 2 - Outside
                                </p>
</td></tr>
</table>

<a id="AC_WIDTH_gdlglobal"></a>

<table>
<tr><td><b>ac_width</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Panel width for listing.
                                </p>
</td></tr>
</table>

<a id="AC_NOMINALWIDTH_gdlglobal"></a>

<table>
<tr><td><b>ac_nominalWidth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Panel nominal width for listing.
                                </p>
</td></tr>
</table>

<a id="AC_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>ac_height</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Panel height for listing.
                                </p>
</td></tr>
</table>

<a id="AC_NOMINALHEIGHT_gdlglobal"></a>

<table>
<tr><td><b>ac_nominalHeight</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Panel nominal height for listing.
                                </p>
</td></tr>
</table>

<a id="AC_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ac_thickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Panel thickness for listing.
                                </p>
</td></tr>
</table>

<a id="AC_ORIGINISFRAMECENTER_gdlglobal"></a>

<table>
<tr><td><b>ac_originIsFrameCenter</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    If the parameter is present and its value is <code>true</code>,
                                    the panel origin is at the center point of the starting (left) frame.
                                    Otherwise, the origin is at the starting point of the left clamp.
                                </p>
</td></tr>
</table>

<a id="AC_ASIZEISWITHCLAMP_gdlglobal"></a>

<table>
<tr><td><b>ac_aSizeIsWithClamp</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    If the parameter is present and its value is <code>true</code>,
                                    Archicad sets the <code>A</code> size as the distance between the frames plus the clamps' size.
                                    Otherwise, the <code>A</code> size is measured between the frames.
                                </p>
</td></tr>
</table>

###### Curtain wall accessory parameters

<a id="AC_DELTAABEG_gdlglobal"></a>

<table>
<tr><td><b>ac_deltaabeg</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Length offset, used for property calculation.
                                </p>
</td></tr>
</table>

<a id="AC_DELTAAEND_gdlglobal"></a>

<table>
<tr><td><b>ac_deltaaend</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Length offset, used for property calculation.
                                </p>
</td></tr>
</table>

<a id="TextHandlingACParameters_section"></a>

## Parameters for Text Handling

Before Archicad 22, selected Text Style controls were available for annotation tools (therefore library parts) spread on various settings dialog panels.
Starting from Archicad 22, a standard set of text handling controls became part of every annotation dialog in form of a dedicated "Text Style" panel.

Library parts belonging to such tools have access to these functions by using the following fix named optional parameters.

Starting from Archicad 22, the locking/hiding of the corresponding Archicad interface controls (if exist) is an option by using [`LOCK`](the-parameter-script.md#LOCK_gdlcommand) and [`HIDEPARAMETER`](the-parameter-script.md#HIDEPARAMETER_gdlcommand) commands via the parameter script of the library part, combined with "Enable hide/lock of specific fix named optional parameters" setting (see "Details/Compatibility Options" dialog of the object in the Library Part Editor).

For tool/version history, refer to the compatibility notes of each parameter.

By default, the following parameters are considered available and compatible before Archicad 22, while exceptions are mentioned separately.

<a id="AC_TEXTFONT_1_gdlglobal"></a>

<table>
<tr><td><b>AC_TextFont_1</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                            Name of the currently selected/stored Font Type. 
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22 for Label objects. The similar global variable "LABEL_FONT_NAME" is considered deprecated since.</span>
</p>
</td></tr>
</table>

<a id="AC_TEXTSIZE_1_gdlglobal"></a>

<table>
<tr><td><b>AC_TextSize_1</b></td><td>real</td></tr>
<tr><td colspan="2">
<p>
                            Currently set/stored Font Size value in mm. 
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22 for Label and Zone objects.
                                The similar global variable "LABEL_TEXT_SIZE" is considered deprecated in Labels.
                                In Zone objects, the "ROOM_LSIZE" fix named optional parameter is also considered deprecated since.</span>
</p>
</td></tr>
</table>

<a id="AC_TEXTSTYLE_1_gdlglobal"></a>

<table>
<tr><td><b>AC_TextStyle_1</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                            Font Style value mask. Can be used as direct input parameter for <a href="../inline-attribute-definition/#DEFINESTYLE2_gdlcommand"><code>DEFINE STYLE{2}</code></a> or <a href="../the-user-interface-script/#UI_TEXTSTYLE_INFIELD_gdlcommand"><code>UI_TEXTSTYLE_INFIELD</code></a>.
                        </p>
<div>
<div><code><b>values: </b></code></div><div><code>values = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 128*j<sub>8</sub></code>, where each j can be 0 or 1.
	</div>
<div><code>j<sub>1</sub>: </code>bold,</div>
<div><code>j<sub>2</sub>: </code>italic,</div>
<div><code>j<sub>3</sub>: </code>underline,</div>
<div><code>j<sub>8</sub>: </code>strikethrough.</div>
<p>If AC_TextStyle_1 = 0, then style is normal.</p>
</div>
<p>
<span>Compatibility: introduced in Archicad 22 for Zone and Label objects. The similar global variable "LABEL_FONT_STYLE2" is considered deprecated in Labels.</span>
</p>
</td></tr>
</table>

<a id="AC_TEXTPEN_1_gdlglobal"></a>

<table>
<tr><td><b>AC_TextPen_1</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                            Index of the currently selected/stored Text Pen.
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22 for Zone and Label objects. The similar global variable "LABEL_TEXT_PEN" is considered deprecated since in Labels.</span>
</p>
</td></tr>
</table>

The following set of text handling parameters are available for all annotation-type library parts. In Labels, the corresponding global variables are considered deprecated.
See [the section called “Deprecated Label Global Variables”](deprecated-global-variables.md#DeprecatedLabelGlobals_section) for the full list of out-of-date label globals.

<a id="AC_TEXTALIGNMENT_1_gdlglobal"></a>

<table>
<tr><td><b>AC_TextAlignment_1</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                            Alignment of the text.
                        </p>
<p>
                                1 - left aligned, 2 - center aligned, 3 - right aligned, 4 - full justified
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. In Labels, the similar global variable "LABEL_TEXT_ALIGN" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_TEXTLEADING_1_gdlglobal"></a>

<table>
<tr><td><b>AC_TextLeading_1</b></td><td>real</td></tr>
<tr><td colspan="2">
<p>
                            Line spacing factor of the text.
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22. In Labels, the similar global variable "LABEL_TEXT_LEADING" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_TEXTCHARWIDTHFACTOR_1_gdlglobal"></a>

<table>
<tr><td><b>AC_TextCharWidthFactor_1</b></td><td>real</td></tr>
<tr><td colspan="2">
<p>
                            Character width factor of the text.
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22. In Labels, the similar global variable "LABEL_TEXT_WIDTH_FACT" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_TEXTCHARSPACEFACTOR_1_gdlglobal"></a>

<table>
<tr><td><b>AC_TextCharSpaceFactor_1</b></td><td>real</td></tr>
<tr><td colspan="2">
<p>
                            Character spacing factor of the text.
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22. In Labels, the similar global variable "LABEL_TEXT_CHARSPACE_FACT" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="LabelACParameters_section"></a>

## Parameters for Labels

#### Parameters set or read by Archicad

The following set of label parameters were all introduced in Archicad 22, so the parallel global variables are considered deprecated.
See [the section called “Deprecated Label Global Variables”](deprecated-global-variables.md#DeprecatedLabelGlobals_section) for the full list of out-of-date label globals.

Starting from Archicad 22, the locking/hiding of the corresponding Archicad interface controls (if exist) is an option by using [`LOCK`](the-parameter-script.md#LOCK_gdlcommand) and [`HIDEPARAMETER`](the-parameter-script.md#HIDEPARAMETER_gdlcommand) commands via the parameter script of the library part, combined with "Enable hide/lock of specific fix named optional parameters" setting (see "Details/Compatibility Options" dialog of the object in the Library Part Editor).

<a id="AC_BLABELALWAYSREADABLE_gdlglobal"></a>

<table>
<tr><td><b>AC_bLabelAlwaysReadable</b></td><td>Boolean</td></tr>
<tr><td colspan="2">
<p>
                                1 - "Always Readable" is checked on "Label Settings/Text Style" panel, 0 otherwise
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_ALWAYS_READABLE" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_BLABELTEXTWRAP_gdlglobal"></a>

<table>
<tr><td><b>AC_bLabelTextWrap</b></td><td>Boolean</td></tr>
<tr><td colspan="2">
<p>
                                1 - "Wrap Text" is checked on "Label Settings/Text Style" panel, 0 otherwise
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_TEXT_WRAP" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_BLABELOPAQUEFILL_gdlglobal"></a>

<table>
<tr><td><b>AC_bLabelOpaqueFill</b></td><td>Boolean</td></tr>
<tr><td colspan="2">
<p>
                                1 - "Opaque" is checked on "Label Settings/Text Style" panel, 0 otherwise
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_TEXT_BG_PEN" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_LABELTEXTBGRPEN_gdlglobal"></a>

<table>
<tr><td><b>AC_LabelTextBgrPen</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Contains the index of the selected Text Fill Pen.
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_TEXT_BG_PEN" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_BLABELFRAME_gdlglobal"></a>

<table>
<tr><td><b>AC_bLabelFrame</b></td><td>Boolean</td></tr>
<tr><td colspan="2">
<p>
                                1 - "Frame" is checked, 0 - "Frame" is unchecked.
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_FRAME_ON" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_LABELFRAMEOFFSET_gdlglobal"></a>

<table>
<tr><td><b>AC_LabelFrameOffset</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                Frame offset value according to "Label Settings/Text Style" panel.
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_FRAME_OFFSET" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_LABELPOINTERPEN_gdlglobal"></a>

<table>
<tr><td><b>AC_LabelPointerPen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                Contains the index of the selected Pointer Line Pen.
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_ARROW_PEN" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_LABELPOINTERLINETYPE_gdlglobal"></a>

<table>
<tr><td><b>AC_LabelPointerLineType</b></td><td>line type</td></tr>
<tr><td colspan="2">
<p>
                                Contains the index of the selected Pointer Line Type.
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_ARROW_LINETYPE" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_LABELPOINTERCONNECTION_gdlglobal"></a>

<table>
<tr><td><b>AC_LabelPointerConnection</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Pointer connection position.
                            </p>
<p>
                                0 - middle, 1 - top, 2 - bottom, 3 - bottom right
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22. The similar global variable "LABEL_ANCHOR_POS" is considered deprecated since Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_LABELORIENTATION_gdlglobal"></a>

<table>
<tr><td><b>AC_LabelOrientation</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Label orientation type value of "Label Orientation" settings in "Symbol Label" panel. "LABEL_ROTANGLE" value may change according to orientation settings.
                            </p>
<p>
                                1 - parallel, 2 - perpendicular, 3 - vertical, 4 - horizontal, 5 - custom angle
                            </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<p>
                                Extended LOCK/HIDEPARAMETER feature is not available for this parameter. Masking of the corresponding interface control values is set by "AC_DisableLabelOrientationVal".
                                The parameter defines the library part default value.
                            </p>
</td></tr>
</table>

#### Parameters read by Archicad

<a id="AC_CUSTOMREADABILITY_gdlglobal"></a>

<table>
<tr><td><b>ac_customreadability</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                0 - readability rotation is handled by Archicad, 1 - handled by the script
                            </p>
</td></tr>
</table>

<a id="AC_DISABLELABELORIENTATIONVAL_gdlglobal"></a>

<table>
<tr><td><b>AC_DisableLabelOrientationVal</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Label orientation ("AC_LabelOrientation) type value mask.
                            </p>
<div>
<div><code><b>bitset: </b></code>Disable the following options in "Symbol Label" dialog panel for "Label Orientation":</div><div><code>bitset = j<sub>1</sub> + 2*j<sub>2</sub> + 4*j<sub>3</sub> + 8*j<sub>4</sub></code>, where each j can be 0 or 1.
	</div>
<div><code>j<sub>1</sub>: </code>"Parallel",</div>
<div><code>j<sub>2</sub>: </code>"Perpendicular",</div>
<div><code>j<sub>3</sub>: </code>"Vertical",</div>
<div><code>j<sub>4</sub>: </code>"Horizontal".</div>
<p>"Custom" type cannot be disabled.</p>
</div>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="AC_BDISABLELABELFRAMEDISPLAY_gdlglobal"></a>

<table>
<tr><td><b>ac_bDisableLabelFrameDisplay</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 20.</span>
</p>
<p>
                                Hides the built-in rectangular frame drawing around the Label Symbol in case of the built-in Pointer and Frame is set, enabling the user to script custom shaped frame.
                            </p>
</td></tr>
</table>

<a id="AC_BCUSTOMPOINTERCONNECTION_gdlglobal"></a>

<table>
<tr><td><b>ac_bCustomPointerConnection</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 20.</span>
</p>
<p>
                                Controls the automatic Pointer Connections of the Label Symbol in case of the built-in Pointer is set. If this parameter is set to ON, 6 hotspots can be defined in the 2D script for the custom pointer connection in accordance with the built-in types.
                                These hotspots should have fix ID-s from 1 to 6. The ID's indicate the following connection positions:
                            </p>
<p>
                                If the Pointer is on the left side of the Label Symbol:
                                </p><div><ul><li><p>1: left top connection</p></li><li><p>3: left middle connection</p></li><li><p>5: left bottom connection</p></li><li><p>6: right bottom connection</p></li></ul></div><p>
                                If the Pointer is on the right side of the Label Symbol:
                                </p><div><ul><li><p>2: right top connection</p></li><li><p>4: right middle connection</p></li><li><p>6: right bottom connection</p></li><li><p>5: left bottom connection</p></li></ul></div><p>
</p>
</td></tr>
</table>

## Deprecated parameters

<a id="AC_USEUNIFORMTEXTFORMAT_gdlglobal"></a>

<table>
<tr><td><b>ac_useuniformtextformat</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                            Used by Drawing Title.
                        </p>
<p>
                            Use the fonts and style set on the Title tabpage.
                        </p>
<p>
<span>Compatibility: deprecated since Archicad 22. Use <a href="#AC_TEXTFONT_1_gdlglobal">AC_TextFont_1</a>, <a href="#AC_TEXTSIZE_1_gdlglobal">AC_TextSize_1</a>, <a href="#AC_TEXTPEN_1_gdlglobal">AC_TextPen_1</a>, <a href="#AC_TEXTSTYLE_1_gdlglobal">AC_TextStyle_1</a> instead.</span>
</p>
</td></tr>
</table>

<a id="AC_USE_SYMB_DISPLAY_OPTION_gdlglobal"></a>

<table>
<tr><td><b>ac_use_symb_display_option</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                            Use symbolic display for Skylights on floor plan. Read by Archicad. Value has to be true to allow <a href="../parameters-read-by-archicad/#AC_SYMB_DISPLAY_OPTION_gdlglobal">ac_symb_display_option</a>.
                        </p>
</td></tr>
</table>

<a id="DeprecatedBeamColumnParameters_section"></a>

#### Deprecated Beam/Column parameters - available for listing and labels only

From Archicad 23 these values are available in BEAM_SEGMENT_INFO and COLU_SEGMENT_INFO global variables with uniformized value references. See also [the section called “Deprecated Beam/Column Global Variables - available for listing and labels only”](deprecated-global-variables.md#DeprecatedBeamColumnGlobals_section). For compatibility, they are still available on homogeneous, straight or horizontally curved Beams and on homogeneous Columns (GLOB_ELEM_TYPE = 12 or 6).

<a id="AC_COLU_CROSSSECTION_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_crosssection_type</b></td><td>cross-section type of the column (integer)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
<p>
                                1 - rectangular, 2 - round, 3 - complex profiled
                            </p>
</td></tr>
</table>

<a id="AC_BEAM_CROSSSECTION_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_crosssection_type</b></td><td>cross-section type of the beam (integer)</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
<p>
                                1 - rectangular, 2 - complex profiled
                            </p>
</td></tr>
</table>

#### Deprecated Zone Stamp parameters

<a id="ROOM_LSIZE_gdlglobal"></a>

<table>
<tr><td><b>ROOM_LSIZE</b></td><td>real</td></tr>
<tr><td colspan="2">
<p>
                                Font size of text in mm.
                            </p>
<p>
<span>Compatibility: deprecated since Archicad 22. Use <a href="#AC_TEXTSIZE_1_gdlglobal">AC_TextSize_1</a> instead.</span>
</p>
</td></tr>
</table>

<a id="AC_DISABLE_CONTROLS_gdlglobal"></a>

<table>
<tr><td><b>ac_disable_controls</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                This parameter can control the visibility of the Font Size ("ROOM_LSIZE") input area of the Zone Stamp settings dialog: 0 or the object does not have the parameter - show Font Size, 1 - hide Font Size (therefore allowing extra space for the parameter list)
                            </p>
<p>
<span>Compatibility: inactive since Archicad 22. The "Font Size" input control has moved to the "Text Style" panel, its visibility is controlled by LOCK/HIDEPARAMETER commands.</span>
</p>
</td></tr>
</table>

#### Deprecated IFC add-on parameters

<a id="IFC_PREDEFINEDTYPE_gdlglobal"></a>

<table>
<tr><td><b>ifc_predefinedtype</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                IFC translators which use element type for export type mapping read the IFCTypeObjectType from this parameter for some MEP elements. The affected elements are defined in the MEP add-on. Classification-based export type mapping is not affected by this parameter.
                            </p>
</td></tr>
</table>

## In this section

- [Parameters set by Archicad](parameters-set-by-archicad.md)
- [Parameters read by Archicad](parameters-read-by-archicad.md)
- [Parameters for add-ons](parameters-for-add-ons.md)
- [Parameters for Markers](parameters-for-markers.md)
