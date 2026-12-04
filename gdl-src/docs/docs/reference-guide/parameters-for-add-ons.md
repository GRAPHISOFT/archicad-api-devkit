---
title: "Parameters for add-ons"
docbook_id: AddOnParameters_section
---

# Parameters for add-ons

Add-ons can get values from library parts through parameters with predefined name and function.
The list of such parameters related to Archicad package add-ons follows below.

## Parameters of Skylight add-on

#### Hole edge cut manipulation

<a id="AC_CUSTOM_3D_HOLE_gdlglobal"></a>

<table>
<tr><td><b>AC_Custom_3D_Hole</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    0 - Half infinite 3D hole, 1 - custom 3D hole.
                                </p>
</td></tr>
</table>

<a id="AC_EDGE_LOWER_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_edge_lower_type</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Cut type of the lower edge: 0 - Vertical, 1 - Perpendicular, 2 - Horizontal, 3 - Custom
                                </p>
</td></tr>
</table>

<a id="AC_EDGE_LOWER_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>ac_edge_lower_angle</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    Angle of the cut of the lower edge, if ac_edge_lower_type is 3.
                                    The value range is [1-179] degrees, 90 is the perpendicular case.
                                </p>
</td></tr>
</table>

<a id="AC_EDGE_UPPER_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_edge_upper_type</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Cut type of the upper edge: 0 - Vertical, 1 - Perpendicular, 2 - Horizontal, 3 - Custom
                                </p>
</td></tr>
</table>

<a id="AC_EDGE_UPPER_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>ac_edge_upper_angle</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    Angle of the cut of the upper edge, if ac_edge_upper_type is 3.
                                    The value range is [1-179] degrees, 90 is the perpendicular case.
                                </p>
</td></tr>
</table>

#### Miscellaneous settings from Skylight settings dialog / infobox

<a id="AC_CURB_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>ac_curb_height</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Curb height.
                                </p>
</td></tr>
</table>

<a id="AC_LOWER_MAT_gdlglobal"></a>

<table>
<tr><td><b>ac_lower_mat</b></td><td>material</td></tr>
<tr><td colspan="2">
<p>
                                    Roof / shell surface.
                                </p>
</td></tr>
</table>

<a id="AC_SIDE_MAT_gdlglobal"></a>

<table>
<tr><td><b>ac_side_mat</b></td><td>material</td></tr>
<tr><td colspan="2">
<p>
                                    Roof / shell surface.
                                </p>
</td></tr>
</table>

<a id="AC_UPPER_MAT_gdlglobal"></a>

<table>
<tr><td><b>ac_upper_mat</b></td><td>material</td></tr>
<tr><td colspan="2">
<p>
                                    Roof / shell surface.
                                </p>
</td></tr>
</table>

<a id="AC_ROOFANG_gdlglobal"></a>

<table>
<tr><td><b>ac_roofang</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    Roof / shell angle.
                                </p>
</td></tr>
</table>

<a id="AC_ROOFTHK_gdlglobal"></a>

<table>
<tr><td><b>ac_roofthk</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Roof / shell thickness.
                                </p>
</td></tr>
</table>

<a id="AC_SKYLIGHT_FUNCTION_gdlglobal"></a>

<table>
<tr><td><b>ac_skylight_function</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    1 - object is placed by Skylight tool, 0 - unplaced skylight in settings dialog. If placed by Object tool, the parameter default value is not modified.
                                </p>
</td></tr>
</table>

## Parameters of Corner Window add-on

#### Basic parameters of Corner Window objects

<a id="AC_CW_FUNCTION_gdlglobal"></a>

<table>
<tr><td><b>ac_cw_function</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Window place mode, controlled by the add-on. 0 - Window, 1 - Corner window
                                </p>
</td></tr>
</table>

<a id="AC_CORNER_WINDOW_gdlglobal"></a>

<table>
<tr><td><b>ac_corner_window</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Corner window mode selector, controlled by the object. 0 - Disable corner window mode, 1 - Enable corner window mode
                                </p>
</td></tr>
</table>

<a id="AC_CORNER_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>ac_corner_angle</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    Angle between the connected walls.
                                </p>
</td></tr>
</table>

<a id="AC_DIFF_CON_WALL_THK_gdlglobal"></a>

<table>
<tr><td><b>ac_diff_con_wall_thk</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    Always true (1).
                                    It is a historical feature showing whether the connected wall has a different thickness from the containing wall.
                                </p>
</td></tr>
</table>

<a id="AC_CON_WALL_THK_gdlglobal"></a>

<table>
<tr><td><b>ac_con_wall_thk</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Thickness of the connected wall.
                                </p>
</td></tr>
</table>

<a id="AC_CW_DEBUG_gdlglobal"></a>

<table>
<tr><td><b>ac_cw_debug</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                    For internal usage only. Aspect of GDL programmers have no interest.
                                </p>
</td></tr>
</table>

#### Wall skins data parameters of Corner Window objects (available from Archicad 12)

<a id="AC_CON_WALL_SKINS_NUMBER_gdlglobal"></a>

<table>
<tr><td><b>ac_con_wall_skins_number</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Number of skins in the connected wall. In case of solid walls it is zero.
                                </p>
</td></tr>
</table>

<a id="AC_CON_WALL_SKINS_PARAMS_gdlglobal"></a>

<table>
<tr><td><b>ac_con_wall_skins_params</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Parameters of the connected composite wall skins. Same as the WALL_SKINS_PARAMS GDL global parameter of the owner wall.
                                </p>
</td></tr>
</table>

<a id="AC_CON_WALL_DIRECTION_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_con_wall_direction_type</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Connected wall flipped state;
                                    the flipped state of the wall,
                                    which means the adjustment of the wall body and the reference line:
                                    0 - not flipped, 1 - flipped. (old meaning: 0 - Right, 1 - Left, 2 - Center (Right), 3 - Center (Left).)
                                </p>
</td></tr>
</table>

## Parameters of IFC add-on

#### Common basic parameters of Door and Window objects

<a id="IFC_LININGDEPTH_gdlglobal"></a>

<table>
<tr><td><b>ifc_LiningDepth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Thickness of the door/window frame.
                                </p>
</td></tr>
</table>

<a id="IFC_LININGTHICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ifc_LiningThickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Width of the door/window frame.
                                </p>
</td></tr>
</table>

<a id="IFC_TRANSOMTHICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ifc_TransomThickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Width of the transom.
                                </p>
</td></tr>
</table>

<a id="IFC2X_CONSTENUM_gdlglobal"></a>

<table>
<tr><td><b>IFC2x_ConstEnum</b></td><td>integer / string</td></tr>
<tr><td colspan="2">
<p>
                                    This parameter defines the basic types of construction of doors/windows.
                                    </p><div><table><colgroup><col/><col/><col/></colgroup><thead><tr><th rowspan="2">ifc_ConstEnum (integer) parameter value</th><th rowspan="2">IFC2x_ConstEnum (string) parameter value</th><th>IfcDoorStyleConstructionEnum category</th></tr><tr><th>IfcWindowStyleConstructionEnum category</th></tr></thead><tbody><tr><td>0</td><td>Not Defined</td><td>NOTDEFINED</td></tr><tr><td>1</td><td>Aluminum</td><td>ALUMINIUM</td></tr><tr><td>2</td><td>High Grade Steel</td><td>HIGH_GRADE_STEEL</td></tr><tr><td>3</td><td>Steel</td><td>STEEL</td></tr><tr><td>4</td><td>Wood</td><td>WOOD</td></tr><tr><td>5</td><td>Aluminum Wood</td><td>ALUMINIUM_WOOD</td></tr><tr><td>6</td><td>Aluminum Plastic</td><td>ALUMINIUM_PLASTIC</td></tr><tr><td>7</td><td>Plastic</td><td>PLASTIC</td></tr><tr><td>8</td><td>User Defined</td><td>USERDEFINED</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

#### Basic parameters of Door objects

<a id="IFC_OPTYPE-DOORS_gdlglobal"></a>

<table>
<tr><td><b>ifc_optype - Doors</b></td><td>integer / string</td></tr>
<tr><td colspan="2">
<p>
                                    Door Opening Type, controlled by the IFC_optype_door.gsm macro.
                                    </p><div><table><colgroup><col/><col/><col/></colgroup><thead><tr><th>ifc_optype (integer) parameter value</th><th>ifc_optypestr (string) parameter value</th><th>IfcDoorStyleOperationEnum category</th></tr></thead><tbody><tr><td>0</td><td>Not Defined</td><td>NOTDEFINED</td></tr><tr><td rowspan="2">1</td><td rowspan="2">Single Door Single Swing</td><td>SINGLE_SWING_LEFT</td></tr><tr><td>SINGLE_SWING_RIGHT</td></tr><tr><td>2</td><td>Double Door Single Swing</td><td>DOUBLE_DOOR_SINGLE_SWING</td></tr><tr><td rowspan="2">3</td><td rowspan="2">Single Door Double Swing</td><td>DOUBLE_SWING_LEFT</td></tr><tr><td>DOUBLE_SWING_RIGHT</td></tr><tr><td>4</td><td>Double Door Double Swing</td><td>DOUBLE_DOOR_DOUBLE_SWING</td></tr><tr><td rowspan="2">5</td><td rowspan="2">Double Door Single Swing Opposite</td><td>DOUBLE_DOOR_SINGLE_SWING_OPPOSITE_LEFT</td></tr><tr><td>DOUBLE_DOOR_SINGLE_SWING_OPPOSITE_RIGHT</td></tr><tr><td rowspan="2">6</td><td rowspan="2">Single Door Sliding</td><td>SLIDING_TO_LEFT</td></tr><tr><td>SLIDING_TO_RIGHT</td></tr><tr><td>7</td><td>Double Door Sliding</td><td>DOUBLE_DOOR_SLIDING</td></tr><tr><td rowspan="2">8</td><td rowspan="2">Single Door Folding</td><td>FOLDING_TO_LEFT</td></tr><tr><td>FOLDING_TO_RIGHT</td></tr><tr><td>9</td><td>Double Door Folding</td><td>DOUBLE_DOOR_FOLDING</td></tr><tr><td>10</td><td>Revolving</td><td>REVOLVING</td></tr><tr><td>11</td><td>Rolling Up</td><td>ROLLINGUP</td></tr><tr><td>12</td><td>Other</td><td>USERDEFINED</td></tr><tr><td>13</td><td>Swing Fixed</td><td>SWING_FIXED <span>Compatibility: introduced in Archicad 23.</span></td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="IFC_LININGOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ifc_LiningOffset</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Offset of the door frame.
                                </p>
</td></tr>
</table>

<a id="IFC_CASINGDEPTH_gdlglobal"></a>

<table>
<tr><td><b>ifc_CasingDepth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Thickness of the door casing.
                                </p>
</td></tr>
</table>

<a id="IFC_CASINGTHICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ifc_CasingThickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Width of the door casing.
                                </p>
</td></tr>
</table>

<a id="IFC_THRESHOLDDEPTH_gdlglobal"></a>

<table>
<tr><td><b>ifc_ThresholdDepth</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Depth of the door threshold.
                                </p>
</td></tr>
</table>

<a id="IFC_THRESHOLDTHICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ifc_ThresholdThickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Thickness of the door threshold.
                                </p>
</td></tr>
</table>

<a id="IFC_THRESHOLDOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ifc_ThresholdOffset</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Offset of the door threshold.
                                </p>
</td></tr>
</table>

<a id="IFC_TRANSOMOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ifc_TransomOffset</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Offset of the transom.
                                </p>
</td></tr>
</table>

<a id="IFC_DOORPANEL_gdlglobal"></a>

<table>
<tr><td><b>ifc_DoorPanel</b></td><td>length - array</td></tr>
<tr><td colspan="2">
<p>
                                    ifc_DoorPanel[x][1] - thickness of the door sash.
                                </p>
<p>
                                    ifc_DoorPanel[x][2] - width of the door sash.
                                </p>
<p>
</p><div><table><colgroup><col/><col/></colgroup><thead><tr><th>ifc_DoorPanel[x][3] parameter value</th><th>IfcDoorPanelOperationEnum category</th></tr></thead><tbody><tr><td>0</td><td>NOTDEFINED</td></tr><tr><td>1</td><td>SWINGING</td></tr><tr><td>2</td><td>DOUBLE_ACTING</td></tr><tr><td>3</td><td>SLIDING</td></tr><tr><td>4</td><td>FOLDING</td></tr><tr><td>5</td><td>REVOLVING</td></tr><tr><td>6</td><td>ROLLINGUP</td></tr><tr><td>7</td><td>USERDEFINED</td></tr></tbody></table></div><p>
</p>
<p>
</p><div><table><colgroup><col/><col/></colgroup><thead><tr><th>ifc_DoorPanel[x][4] parameter value</th><th>IfcDoorPanelPositionEnum category</th></tr></thead><tbody><tr><td>0</td><td>NOTDEFINED</td></tr><tr><td>1</td><td>LEFT</td></tr><tr><td>2</td><td>MIDDLE</td></tr><tr><td>3</td><td>RIGHT</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

#### Basic parameters of Window objects

<a id="IFC_OPTYPE-WINDOWS_gdlglobal"></a>

<table>
<tr><td><b>ifc_optype - Windows</b></td><td>integer / string</td></tr>
<tr><td colspan="2">
<p>
                                    Window Opening Type, controlled by the IFC_optype_window.gsm macro.
                                    </p><div><table><colgroup><col/><col/><col/></colgroup><thead><tr><th>ifc_optype (integer) parameter value</th><th>ifc_optypestr (string) parameter values</th><th>IfcWindowStyleOperationEnum category</th></tr></thead><tbody><tr><td>0</td><td>Not Defined</td><td>NOTDEFINED</td></tr><tr><td>1</td><td>Single</td><td>SINGLE_PANEL</td></tr><tr><td>2</td><td>Double Vertical</td><td>DOUBLE_PANEL_VERTICAL</td></tr><tr><td>3</td><td>Double Horizontal</td><td>DOUBLE_PANEL_HORIZONTAL</td></tr><tr><td>4</td><td>Triple Vertical</td><td>TRIPLE_PANEL_VERTICAL</td></tr><tr><td>5</td><td>Triple Horizontal</td><td>TRIPLE_PANEL_HORIZONTAL</td></tr><tr><td>6</td><td>Triple Bottom</td><td>TRIPLE_PANEL_BOTTOM</td></tr><tr><td>7</td><td>Triple Top</td><td>TRIPLE_PANEL_TOP</td></tr><tr><td rowspan="2">8</td><td rowspan="2">Triple Left</td><td>TRIPLE_PANEL_LEFT</td></tr><tr><td>TRIPLE_PANEL_RIGHT</td></tr><tr><td rowspan="2">9</td><td rowspan="2">Triple Right</td><td>TRIPLE_PANEL_RIGHT</td></tr><tr><td>TRIPLE_PANEL_RIGHT</td></tr><tr><td>10</td><td>Other</td><td>USERDEFINED</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="IFC_MULLIONTHICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ifc_MullionThickness</b></td><td>ifc_MullionThickness - length</td></tr>
<tr><td colspan="2">
<p>
                                    Width of the mullion.
                                </p>
</td></tr>
</table>

<a id="IFC_FIRSTMULLIONOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ifc_FirstMullionOffset</b></td><td>ifc_FirstMullionOffset - length</td></tr>
<tr><td colspan="2">
<p>
                                    Offset of the mullion centerline.
                                </p>
</td></tr>
</table>

<a id="IFC_SECONDMULLIONOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ifc_SecondMullionOffset</b></td><td>ifc_SecondMullionOffset - length</td></tr>
<tr><td colspan="2">
<p>
                                    Offset of the mullion centerline of the second mullion.
                                </p>
</td></tr>
</table>

<a id="IFC_FIRSTTRANSOMOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ifc_FirstTransomOffset</b></td><td>ifc_FirstTransomOffset - length</td></tr>
<tr><td colspan="2">
<p>
                                    Offset of the transom centerline.
                                </p>
</td></tr>
</table>

<a id="IFC_SECONDTRANSOMOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ifc_SecondTransomOffset</b></td><td>ifc_SecondTransomOffset - length</td></tr>
<tr><td colspan="2">
<p>
                                    Offset of the transom centerline for the second mullion.
                                </p>
</td></tr>
</table>

<a id="IFC_WINDOWPANEL_gdlglobal"></a>

<table>
<tr><td><b>ifc_WindowPanel</b></td><td>length - array</td></tr>
<tr><td colspan="2">
<p>
                                    ifc_WindowPanel[x][1] - thickness of the window sash.
                                </p>
<p>
                                    ifc_WindowPanel[x][2] - width of the window sash.
                                </p>
<p>
</p><div><table><colgroup><col/><col/></colgroup><thead><tr><th>ifc_WindowPanel[x][3] parameter value</th><th>IfcWindowPanelOperationEnum category</th></tr></thead><tbody><tr><td>0</td><td>NOTDEFINED</td></tr><tr><td>1</td><td>SIDEHUNGRIGHTHAND</td></tr><tr><td>2</td><td>SIDEHUNGLEFTHAND</td></tr><tr><td>3</td><td>TILTANDTURNRIGHTHAND</td></tr><tr><td>4</td><td>TILTANDTURNLEFTHAND</td></tr><tr><td>5</td><td>TOPHUNG</td></tr><tr><td>6</td><td>BOTTOMHUNG</td></tr><tr><td>7</td><td>PIVOTHORIZONTAL</td></tr><tr><td>8</td><td>PIVOTVERTICAL</td></tr><tr><td>9</td><td>SLIDINGHORIZONTAL</td></tr><tr><td>10</td><td>SLIDINGVERTICAL</td></tr><tr><td>11</td><td> REMOVABLECASEMENT</td></tr><tr><td>12</td><td>FIXEDCASEMENT</td></tr><tr><td>13</td><td>OTHEROPERATION</td></tr></tbody></table></div><p>
</p>
<p>
</p><div><table><colgroup><col/><col/></colgroup><thead><tr><th>ifc_WindowPanel[x][4] parameter value</th><th>IfcWindowPanelPositionEnum category</th></tr></thead><tbody><tr><td>0</td><td>NOTDEFINED</td></tr><tr><td>1</td><td>LEFT</td></tr><tr><td>2</td><td>MIDDLE</td></tr><tr><td>3</td><td>RIGHT</td></tr><tr><td>4</td><td>BOTTOM</td></tr><tr><td>5</td><td>TOP</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

#### Basic parameters of Transport Elements

<a id="IFC_OPTYPE-TRANSPORTELEMENTS_gdlglobal"></a>

<table>
<tr><td><b>ifc_optype - Transport Elements</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Type choice for Transport Element. <span>Compatibility: deprecated since Archicad 23.</span>
</p><div><table><colgroup><col/><col/></colgroup><thead><tr><th>ifc_optype (integer) parameter value</th><th>IfcTransportElementTypeEnum category</th></tr></thead><tbody><tr><td>0</td><td>NOTDEFINED</td></tr><tr><td>1</td><td>ELEVATOR</td></tr><tr><td>2</td><td>ESCALATOR</td></tr><tr><td>3</td><td>MOVINGWALKWAY</td></tr><tr><td>4</td><td>USERDEFINED</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

#### Basic parameters of Lift objects

<a id="IFC_CAPACITYBYWEIGHT_gdlglobal"></a>

<table>
<tr><td><b>ifc_CapacityByWeight</b></td><td>realnum</td></tr>
<tr><td colspan="2">
<p>
                                    Capacity of the transport element measured by weight. <span>Compatibility: deprecated since Archicad 23.</span>
</p>
</td></tr>
</table>

<a id="IFC_CAPACITYBYNUMBER_gdlglobal"></a>

<table>
<tr><td><b>ifc_CapacityByNumber</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Capacity of the transportation element measured in number of persons. <span>Compatibility: deprecated since Archicad 23.</span>
</p>
</td></tr>
</table>

#### Basic parameters of Stair objects

<a id="IFC_STAIRTYPE_gdlglobal"></a>

<table>
<tr><td><b>ifc_StairType</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    The basic configuration of the stair type in terms of the number of stair flights and the number of landings,
                                    controlled by the StairMaker add-on for the built-in stairs.
                                    </p><div><table><colgroup><col/><col/></colgroup><tbody><tr><td>0</td><td>Not Defined</td></tr><tr><td>1</td><td>StraightRunStair</td></tr><tr><td>2</td><td>TwoStraightRunStair</td></tr><tr><td>3</td><td>QuarterWindingStair</td></tr><tr><td>4</td><td>QuarterTurnStair</td></tr><tr><td>5</td><td>HalfWindingStair</td></tr><tr><td>6</td><td>HalfTurnStair</td></tr><tr><td>7</td><td>TwoQuarterWindingStair</td></tr><tr><td>8</td><td>TwoQuarterTurnStair</td></tr><tr><td>9</td><td>ThreeQuarterWindingStair</td></tr><tr><td>10</td><td>ThreeQuarterTurnStair</td></tr><tr><td>11</td><td>SpiralStair</td></tr><tr><td>12</td><td>DoubleReturnStair</td></tr><tr><td>13</td><td>CurvedRunStair</td></tr><tr><td>14</td><td>TwoCurvedRunStair</td></tr><tr><td>15</td><td>OtherOperation</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="IFC_NUMBEROFRISER_gdlglobal"></a>

<table>
<tr><td><b>ifc_NumberOfRiser</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Total number of risers in the stair.
                                </p>
</td></tr>
</table>

<a id="IFC_NUMBEROFTREADS_gdlglobal"></a>

<table>
<tr><td><b>ifc_NumberOfTreads</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Total number of treads in the stair.
                                </p>
</td></tr>
</table>

<a id="IFC_RISERHEIGHT_gdlglobal"></a>

<table>
<tr><td><b>ifc_RiserHeight</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Vertical distance from tread to tread. The riser height is supposed to be equal for all steps of a stair or stair flight.
                                </p>
</td></tr>
</table>

<a id="IFC_TREADLENGTH_gdlglobal"></a>

<table>
<tr><td><b>ifc_TreadLength</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Horizontal distance from the front of the tread to the front of the next tread.
                                    The tread length is supposed to be equal for all steps of the stair or stair flight at the walking line.
                                </p>
</td></tr>
</table>

#### Basic parameters of MEP elements

<a id="IFC_SUBTYPE_gdlglobal"></a>

<table>
<tr><td><b>ifc_subtype</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
</p><div><table><colgroup><col/><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>1</td><td>IfcAirTerminalBoxType</td><td>21</td><td>IfcHeatExchangerType</td><td>41</td><td>IfcElectricFlowStorageDeviceType</td><td>61</td><td>IfcUnitaryControlElementType</td></tr><tr><td>2</td><td>IfcAirTerminalType</td><td>22</td><td>IfcHumidifierType</td><td>42</td><td>IfcElectricGeneratorType</td><td>62</td><td>IfcBurnerType</td></tr><tr><td>3</td><td>IfcAirToAirHeatRecoveryType</td><td>23</td><td>IfcPipeFittingType</td><td>43</td><td>IfcSpaceHeaterType</td><td>63</td><td>IfcEngineType</td></tr><tr><td>4</td><td>IfcBoilerType</td><td>24</td><td>IfcPipeSegmentType</td><td>44</td><td>IfcElectricMotorType</td><td>64</td><td>IfcSolarDeviceType</td></tr><tr><td>5</td><td>IfcChillerType</td><td>25</td><td>IfcPumpType</td><td>45</td><td>IfcElectricTimeControlType</td><td>65</td><td>IfcElectricDistributionBoardType</td></tr><tr><td>6</td><td>IfcCoilType</td><td>26</td><td>IfcSpaceHeaterType</td><td>46</td><td>this value is skipped</td><td>66</td><td>IfcCableFittingType</td></tr><tr><td>7</td><td>IfcCompressorType</td><td>27</td><td>IfcTankType</td><td>47</td><td>IfcJunctionBoxType</td><td>67</td><td>IfcAudioVisualApplianceType</td></tr><tr><td>8</td><td>IfcCondenserType</td><td>28</td><td>IfcTubeBundleType</td><td>48</td><td>IfcLampType</td><td>68</td><td>IfcCommunicationsApplianceType</td></tr><tr><td>9</td><td>IfcCooledBeamType</td><td>29</td><td>IfcUnitaryEquipmentType</td><td>49</td><td>IfcLightFixtureType</td><td>69</td><td>IfcMedicalDeviceType</td></tr><tr><td>10</td><td>IfcCoolingTowerType</td><td>30</td><td>IfcValveType</td><td>50</td><td>IfcMotorConnectionType</td><td>70</td><td>IfcInterceptorType</td></tr><tr><td>11</td><td>IfcDamperType</td><td>31</td><td>IfcVibrationIsolatorType</td><td>51</td><td>IfcOutletType</td><td> </td><td> </td></tr><tr><td>12</td><td>IfcDuctFittingType</td><td>32</td><td>IfcFireSuppressionTerminalType</td><td>52</td><td>IfcProtectiveDeviceType</td><td> </td><td> </td></tr><tr><td>13</td><td>IfcDuctSegmentType</td><td>33</td><td>IfcSanitaryTerminalType</td><td>53</td><td>IfcSwitchingDeviceType</td><td> </td><td> </td></tr><tr><td>14</td><td>IfcDuctSilencerType</td><td>34</td><td>IfcStackTerminalType</td><td>54</td><td>IfcTransformerType</td><td> </td><td> </td></tr><tr><td>15</td><td>IfcEvaporativeCoolerType</td><td>35</td><td>IfcWasteTerminalType</td><td>55</td><td>IfcActuatorType</td><td> </td><td> </td></tr><tr><td>16</td><td>IfcEvaporatorType</td><td>36</td><td>IfcCableCarrierFittingType</td><td>56</td><td>IfcAlarmType</td><td> </td><td> </td></tr><tr><td>17</td><td>IfcFanType</td><td>37</td><td>IfcCableCarrierSegmentType</td><td>57</td><td>IfcControllerType</td><td> </td><td> </td></tr><tr><td>18</td><td>IfcFilterType</td><td>38</td><td>IfcCableSegmentType</td><td>58</td><td>IfcFlowInstrumentType</td><td> </td><td> </td></tr><tr><td>19</td><td>IfcFlowMeterType</td><td>39</td><td>IfcElectricApplianceType</td><td>59</td><td>IfcSensorType</td><td> </td><td> </td></tr><tr><td>20</td><td>IfcSpaceHeaterType</td><td>40</td><td>this value is skipped</td><td>60</td><td>IfcProtectiveDeviceTrippingUnitType</td><td> </td><td> </td></tr></tbody></table></div><p>
</p>
<p>
<span>Compatibility: changes in Archicad 23</span>
</p><div><ul><li><p>new types 60 to 70</p></li><li><p>20 IfcGasTerminalType renamed to IfcSpaceHeaterType</p></li><li><p>43 IfcElectricHeaterType renamed to IfcSpaceHeaterType</p></li></ul></div><p>
</p>
</td></tr>
</table>
