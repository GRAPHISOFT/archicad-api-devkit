---
title: Parameters for add-ons
old_url: https://gdl.graphisoft.com/reference-guide/parameters-for-add-ons/
wp_id: 1653
---

# Parameters for add-ons

Add-ons can get values from library parts through parameters with predefined name and function.  
The list of such parameters related to package add-ons follows below.

## Parameters of Skylight add-on

### Hole edge cut manipulation

<table>
<tbody>
<tr>
<td id="AC_EDGE_LOWER_TYPE_gdlglobal"><b>ac_edge_lower_type</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Cut type of the lower edge: 0 – Vertical, 1 – Perpendicular, 2 – Horizontal, 3 – Custom</td>
</tr>
<tr>
<td id="AC_EDGE_LOWER_ANGLE_gdlglobal"><b>ac_edge_lower_angle</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">Angle of the cut of the lower edge, if ac_edge_lower_type is 3.<br/>
The value range is [1-179] degrees, 90 is the perpendicular case.</td>
</tr>
<tr>
<td id="AC_EDGE_UPPER_TYPE_gdlglobal"><b>ac_edge_upper_type</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Cut type of the upper edge: 0 – Vertical, 1 – Perpendicular, 2 – Horizontal, 3 – Custom</td>
</tr>
<tr>
<td id="AC_EDGE_UPPER_ANGLE_gdlglobal"><b>ac_edge_upper_angle</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">Angle of the cut of the upper edge, if ac_edge_upper_type is 3.<br/>
The value range is [1-179] degrees, 90 is the perpendicular case.</td>
</tr>
</tbody>
</table>

## Parameters of Corner Window add-on

### Basic parameters of Corner Window objects

<table>
<tbody>
<tr>
<td id="AC_CW_FUNCTION_gdlglobal"><b>ac_cw_function</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Window place mode, controlled by the add-on. 0 – Window, 1 – Corner window</td>
</tr>
<tr>
<td id="AC_CORNER_WINDOW_gdlglobal"><b>ac_corner_window</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Corner window mode selector, controlled by the object. 0 – Disable corner window mode, 1 – Enable corner window mode</td>
</tr>
<tr>
<td id="AC_CORNER_ANGLE_gdlglobal"><b>ac_corner_angle</b></td>
<td>angle</td>
</tr>
<tr>
<td colspan="2">Angle between the connected walls.</td>
</tr>
<tr>
<td id="AC_DIFF_CON_WALL_THK_gdlglobal"><b>ac_diff_con_wall_thk</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Always true (1).<br/>
It is a historical feature showing whether the connected wall has a different thickness from the containing wall.</td>
</tr>
<tr>
<td id="AC_CON_WALL_THK_gdlglobal"><b>ac_con_wall_thk</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Thickness of the connected wall.</td>
</tr>
<tr>
<td id="AC_CW_DEBUG_gdlglobal"><b>ac_cw_debug</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">For internal usage only. Aspect of GDL programmers have no interest.</td>
</tr>
</tbody>
</table>

### Wall skins data parameters of Corner Window objects (available from 12)

<table>
<tbody>
<tr>
<td><b>ac_con_wall_skins_number</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Number of skins in the connected wall. In case of solid walls it is zero.</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td><b>ac_con_wall_skins_params</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Parameters of the connected composite wall skins. Same as the WALL_SKINS_PARAMS GDL global parameter of the owner wall.</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td><b>ac_con_wall_direction_type</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Connected wall flipped state;<br/>
the flipped state of the wall, which means the adjustment of the wall body and the reference line:<br/>
0 – not flipped, 1 – flipped. (old meaning: 0 – Right, 1 – Left, 2 – Center (Right), 3 – Center (Left).)</td>
</tr>
</tbody>
</table>

## Parameters of IFC add-on

### Common basic parameters of Door and Window objects

<table>
<tbody>
<tr>
<td id="IFC_LININGDEPTH_gdlglobal"><b>ifc_LiningDepth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Thickness of the door/window frame.</td>
</tr>
<tr>
<td id="IFC_LININGTHICKNESS_gdlglobal"><b>ifc_LiningThickness</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Width of the door/window frame.</td>
</tr>
<tr>
<td id="IFC_TRANSOMTHICKNESS_gdlglobal"><b>ifc_TransomThickness</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Width of the transom.</td>
</tr>
<tr>
<td id="IFC2X_CONSTENUM_gdlglobal"><b>IFC2x_ConstEnum</b></td>
<td>integer / string</td>
</tr>
<tr>
<td colspan="2">This parameter defines the basic types of construction of doors/windows.
<div>
<table>
<colgroup>
<col/>
<col/>
<col/></colgroup>
<thead>
<tr>
<th rowspan="2" valign="middle">ifc_ConstEnum (integer) parameter value</th>
<th rowspan="2" valign="middle">IFC2x_ConstEnum (string) parameter value</th>
<th>IfcDoorStyleConstructionEnum category</th>
</tr>
<tr>
<th>IfcWindowStyleConstructionEnum category</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>Not Defined</td>
<td>NOTDEFINED</td>
</tr>
<tr>
<td>1</td>
<td>Aluminum</td>
<td>ALUMINIUM</td>
</tr>
<tr>
<td>2</td>
<td>High Grade Steel</td>
<td>HIGH_GRADE_STEEL</td>
</tr>
<tr>
<td>3</td>
<td>Steel</td>
<td>STEEL</td>
</tr>
<tr>
<td>4</td>
<td>Wood</td>
<td>WOOD</td>
</tr>
<tr>
<td>5</td>
<td>Aluminum Wood</td>
<td>ALUMINIUM_WOOD</td>
</tr>
<tr>
<td>6</td>
<td>Aluminum Plastic</td>
<td>ALUMINIUM_PLASTIC</td>
</tr>
<tr>
<td>7</td>
<td>Plastic</td>
<td>PLASTIC</td>
</tr>
<tr>
<td>8</td>
<td>User Defined</td>
<td>USERDEFINED</td>
</tr>
</tbody>
</table>
</div>
</td>
</tr>
</tbody>
</table>

### Basic parameters of Door objects

<table>
<tbody>
<tr>
<td id="IFC_OPTYPE- DOORS_gdlglobal"><b>ifc_optype – Doors</b></td>
<td>integer / string</td>
</tr>
<tr>
<td colspan="2">Door Opening Type, controlled by the IFC_optype_door.gsm macro.
<div>
<table>
<colgroup>
<col/>
<col/>
<col/></colgroup>
<thead>
<tr>
<th>ifc_optype (integer) parameter value</th>
<th>ifc_optypestr (string) parameter value</th>
<th>IfcDoorStyleOperationEnum category</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>Not Defined</td>
<td>NOTDEFINED</td>
</tr>
<tr>
<td rowspan="2" valign="middle">1</td>
<td rowspan="2" valign="middle">Single Door Single Swing</td>
<td>SINGLE_SWING_LEFT</td>
</tr>
<tr>
<td>SINGLE_SWING_RIGHT</td>
</tr>
<tr>
<td>2</td>
<td>Double Door Single Swing</td>
<td>DOUBLE_DOOR_SINGLE_SWING</td>
</tr>
<tr>
<td rowspan="2" valign="middle">3</td>
<td rowspan="2" valign="middle">Single Door Double Swing</td>
<td>DOUBLE_SWING_LEFT</td>
</tr>
<tr>
<td>DOUBLE_SWING_RIGHT</td>
</tr>
<tr>
<td>4</td>
<td>Double Door Double Swing</td>
<td>DOUBLE_DOOR_DOUBLE_SWING</td>
</tr>
<tr>
<td rowspan="2" valign="middle">5</td>
<td rowspan="2" valign="middle">Double Door Single Swing Opposite</td>
<td>DOUBLE_DOOR_SINGLE_SWING_OPPOSITE_LEFT</td>
</tr>
<tr>
<td>DOUBLE_DOOR_SINGLE_SWING_OPPOSITE_RIGHT</td>
</tr>
<tr>
<td rowspan="2" valign="middle">6</td>
<td rowspan="2" valign="middle">Single Door Sliding</td>
<td>SLIDING_TO_LEFT</td>
</tr>
<tr>
<td>SLIDING_TO_RIGHT</td>
</tr>
<tr>
<td>7</td>
<td>Double Door Sliding</td>
<td>DOUBLE_DOOR_SLIDING</td>
</tr>
<tr>
<td rowspan="2" valign="middle">8</td>
<td rowspan="2" valign="middle">Single Door Folding</td>
<td>FOLDING_TO_LEFT</td>
</tr>
<tr>
<td>FOLDING_TO_RIGHT</td>
</tr>
<tr>
<td>9</td>
<td>Double Door Folding</td>
<td>DOUBLE_DOOR_FOLDING</td>
</tr>
<tr>
<td>10</td>
<td>Revolving</td>
<td>REVOLVING</td>
</tr>
<tr>
<td>11</td>
<td>Rolling Up</td>
<td>ROLLINGUP</td>
</tr>
<tr>
<td>12</td>
<td>Other</td>
<td>USERDEFINED</td>
</tr>
<tr>
<td>13</td>
<td>Swing Fixed</td>
<td>SWING_FIXED <span><i><strong>Compatibility</strong>: introduced in ARCHICAD 23.</i></span></td>
</tr>
</tbody>
</table>
</div>
</td>
</tr>
<tr>
<td id="IFC_LININGOFFSET_gdlglobal"><b>ifc_LiningOffset</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Offset of the door frame.</td>
</tr>
<tr>
<td id="IFC_CASINGDEPTH_gdlglobal"><b>ifc_CasingDepth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Thickness of the door casing.</td>
</tr>
<tr>
<td id="IFC_CASINGTHICKNESS_gdlglobal"><b>ifc_CasingThickness</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Width of the door casing.</td>
</tr>
<tr>
<td id="IFC_THRESHOLDDEPTH_gdlglobal"><b>ifc_ThresholdDepth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Depth of the door threshold.</td>
</tr>
<tr>
<td id="IFC_THRESHOLDTHICKNESS_gdlglobal"><b>ifc_ThresholdThickness</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Thickness of the door threshold.</td>
</tr>
<tr>
<td id="IFC_THRESHOLDOFFSET_gdlglobal"><b>ifc_ThresholdOffset</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Offset of the door threshold.</td>
</tr>
<tr>
<td id="IFC_TRANSOMOFFSET_gdlglobal"><b>ifc_TransomOffset</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Offset of the transom.</td>
</tr>
<tr>
<td id="IFC_DOORPANEL_gdlglobal"><b>ifc_DoorPanel</b></td>
<td>length – array</td>
</tr>
<tr>
<td colspan="2">ifc_DoorPanel[x][1] – thickness of the door sash.
<p>ifc_DoorPanel[x][2] – width of the door sash.</p>
<div>
<table>
<colgroup>
<col/>
<col/></colgroup>
<thead>
<tr>
<th>ifc_DoorPanel[x][3] parameter value</th>
<th>IfcDoorPanelOperationEnum category</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>NOTDEFINED</td>
</tr>
<tr>
<td>1</td>
<td>SWINGING</td>
</tr>
<tr>
<td>2</td>
<td>DOUBLE_ACTING</td>
</tr>
<tr>
<td>3</td>
<td>SLIDING</td>
</tr>
<tr>
<td>4</td>
<td>FOLDING</td>
</tr>
<tr>
<td>5</td>
<td>REVOLVING</td>
</tr>
<tr>
<td>6</td>
<td>ROLLINGUP</td>
</tr>
<tr>
<td>7</td>
<td>USERDEFINED</td>
</tr>
</tbody>
</table>
</div>
<div>
<table>
<colgroup>
<col/>
<col/></colgroup>
<thead>
<tr>
<th>ifc_DoorPanel[x][4] parameter value</th>
<th>IfcDoorPanelPositionEnum category</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>NOTDEFINED</td>
</tr>
<tr>
<td>1</td>
<td>LEFT</td>
</tr>
<tr>
<td>2</td>
<td>MIDDLE</td>
</tr>
<tr>
<td>3</td>
<td>RIGHT</td>
</tr>
</tbody>
</table>
</div>
</td>
</tr>
</tbody>
</table>

### Basic parameters of Window objects

<table>
<tbody>
<tr>
<td id="IFC_OPTYPE-WINDOWS_gdlglobal"><b>ifc_optype – Windows</b></td>
<td>integer / string</td>
</tr>
<tr>
<td colspan="2">Window Opening Type, controlled by the IFC_optype_window.gsm macro.
<div>
<table>
<colgroup>
<col/>
<col/>
<col/></colgroup>
<thead>
<tr>
<th>ifc_optype (integer) parameter value</th>
<th>ifc_optypestr (string) parameter values</th>
<th>IfcWindowStyleOperationEnum category</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>Not Defined</td>
<td>NOTDEFINED</td>
</tr>
<tr>
<td>1</td>
<td>Single</td>
<td>SINGLE_PANEL</td>
</tr>
<tr>
<td>2</td>
<td>Double Vertical</td>
<td>DOUBLE_PANEL_VERTICAL</td>
</tr>
<tr>
<td>3</td>
<td>Double Horizontal</td>
<td>DOUBLE_PANEL_HORIZONTAL</td>
</tr>
<tr>
<td>4</td>
<td>Triple Vertical</td>
<td>TRIPLE_PANEL_VERTICAL</td>
</tr>
<tr>
<td>5</td>
<td>Triple Horizontal</td>
<td>TRIPLE_PANEL_HORIZONTAL</td>
</tr>
<tr>
<td>6</td>
<td>Triple Bottom</td>
<td>TRIPLE_PANEL_BOTTOM</td>
</tr>
<tr>
<td>7</td>
<td>Triple Top</td>
<td>TRIPLE_PANEL_TOP</td>
</tr>
<tr>
<td>8</td>
<td>Triple Left</td>
<td>TRIPLE_PANEL_LEFT</td>
</tr>
<tr>
<td>9</td>
<td>Triple Right</td>
<td>TRIPLE_PANEL_RIGHT</td>
</tr>
<tr>
<td>10</td>
<td>Other</td>
<td>USERDEFINED</td>
</tr>
</tbody>
</table>
</div>
</td>
</tr>
<tr>
<td id="IFC_MULLIONTHICKNESS_gdlglobal"><b>ifc_MullionThickness</b></td>
<td>ifc_MullionThickness – length</td>
</tr>
<tr>
<td colspan="2">Width of the mullion.</td>
</tr>
<tr>
<td id="IFC_FIRSTMULLIONOFFSET_gdlglobal"><b>ifc_FirstMullionOffset</b></td>
<td>ifc_FirstMullionOffset – length</td>
</tr>
<tr>
<td colspan="2">Offset of the mullion centerline.</td>
</tr>
<tr>
<td id="IFC_SECONDMULLIONOFFSET_gdlglobal"><b>ifc_SecondMullionOffset</b></td>
<td>ifc_SecondMullionOffset – length</td>
</tr>
<tr>
<td colspan="2">Offset of the mullion centerline of the second mullion.</td>
</tr>
<tr>
<td id="IFC_FIRSTTRANSOMOFFSET_gdlglobal"><b>ifc_FirstTransomOffset</b></td>
<td>ifc_FirstTransomOffset – length</td>
</tr>
<tr>
<td colspan="2">Offset of the transom centerline.</td>
</tr>
<tr>
<td id="IFC_SECONDTRANSOMOFFSET_gdlglobal"><b>ifc_SecondTransomOffset</b></td>
<td>ifc_SecondTransomOffset – length</td>
</tr>
<tr>
<td colspan="2">Offset of the transom centerline for the second mullion.</td>
</tr>
<tr>
<td id="IFC_WINDOWPANEL_gdlglobal"><b>ifc_WindowPanel</b></td>
<td>length – array</td>
</tr>
<tr>
<td colspan="2">ifc_WindowPanel[x][1] – thickness of the window sash.
<p>ifc_WindowPanel[x][2] – width of the window sash.</p>
<div>
<table>
<colgroup>
<col/>
<col/></colgroup>
<thead>
<tr>
<th>ifc_WindowPanel[x][3] parameter value</th>
<th>IfcWindowPanelOperationEnum category</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>NOTDEFINED</td>
</tr>
<tr>
<td>1</td>
<td>SIDEHUNGRIGHTHAND</td>
</tr>
<tr>
<td>2</td>
<td>SIDEHUNGLEFTHAND</td>
</tr>
<tr>
<td>3</td>
<td>TILTANDTURNRIGHTHAND</td>
</tr>
<tr>
<td>4</td>
<td>TILTANDTURNLEFTHAND</td>
</tr>
<tr>
<td>5</td>
<td>TOPHUNG</td>
</tr>
<tr>
<td>6</td>
<td>BOTTOMHUNG</td>
</tr>
<tr>
<td>7</td>
<td>PIVOTHORIZONTAL</td>
</tr>
<tr>
<td>8</td>
<td>PIVOTVERTICAL</td>
</tr>
<tr>
<td>9</td>
<td>SLIDINGHORIZONTAL</td>
</tr>
<tr>
<td>10</td>
<td>SLIDINGVERTICAL</td>
</tr>
<tr>
<td>11</td>
<td>REMOVABLECASEMENT</td>
</tr>
<tr>
<td>12</td>
<td>FIXEDCASEMENT</td>
</tr>
<tr>
<td>13</td>
<td>OTHEROPERATION</td>
</tr>
</tbody>
</table>
</div>
<div>
<table>
<colgroup>
<col/>
<col/></colgroup>
<thead>
<tr>
<th>ifc_WindowPanel[x][4] parameter value</th>
<th>IfcWindowPanelPositionEnum category</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>NOTDEFINED</td>
</tr>
<tr>
<td>1</td>
<td>LEFT</td>
</tr>
<tr>
<td>2</td>
<td>MIDDLE</td>
</tr>
<tr>
<td>3</td>
<td>RIGHT</td>
</tr>
<tr>
<td>4</td>
<td>BOTTOM</td>
</tr>
<tr>
<td>5</td>
<td>TOP</td>
</tr>
</tbody>
</table>
</div>
</td>
</tr>
</tbody>
</table>

### Basic parameters of Transport Elements

<table>
<tbody>
<tr>
<td id="IFC_OPTYPE-TRANSPORTELEMENTS_gdlglobal"><b>ifc_optype – Transport Elements</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Type choice for Transport Element.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: deprecated since ARCHICAD 23.</i></span></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col/>
<col/></colgroup>
<thead>
<tr>
<th>ifc_optype (integer) parameter value</th>
<th>IfcTransportElementTypeEnum category</th>
</tr>
</thead>
<tbody>
<tr>
<td>0</td>
<td>NOTDEFINED</td>
</tr>
<tr>
<td>1</td>
<td>ELEVATOR</td>
</tr>
<tr>
<td>2</td>
<td>ESCALATOR</td>
</tr>
<tr>
<td>3</td>
<td>MOVINGWALKWAY</td>
</tr>
<tr>
<td>4</td>
<td>USERDEFINED</td>
</tr>
</tbody>
</table>

### Basic parameters of Lift objects

<table>
<tbody>
<tr>
<td id="IFC_CAPACITYBYWEIGHT_gdlglobal"><b>ifc_CapacityByWeight</b></td>
<td>realnum</td>
</tr>
<tr>
<td colspan="2">Capacity of the transport element measured by weight.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: deprecated since ARCHICAD 23.</i></span></td>
</tr>
<tr>
<td id="IFC_CAPACITYBYNUMBER_gdlglobal"><b>ifc_CapacityByNumber</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Capacity of the transportation element measured in number of persons.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: deprecated since ARCHICAD 23.</i></span></td>
</tr>
</tbody>
</table>

### Basic parameters of Stair objects

<table>
<tbody>
<tr>
<td id="IFC_STAIRTYPE_gdlglobal"><b>ifc_StairType</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">The basic configuration of the stair type in terms of the number of stair flights and the number of landings, controlled by the StairMaker add-on for the built-in stairs.
<div>
<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>0</td>
<td>Not Defined</td>
</tr>
<tr>
<td>1</td>
<td>StraightRunStair</td>
</tr>
<tr>
<td>2</td>
<td>TwoStraightRunStair</td>
</tr>
<tr>
<td>3</td>
<td>QuarterWindingStair</td>
</tr>
<tr>
<td>4</td>
<td>QuarterTurnStair</td>
</tr>
<tr>
<td>5</td>
<td>HalfWindingStair</td>
</tr>
<tr>
<td>6</td>
<td>HalfTurnStair</td>
</tr>
<tr>
<td>7</td>
<td>TwoQuarterWindingStair</td>
</tr>
<tr>
<td>8</td>
<td>TwoQuarterTurnStair</td>
</tr>
<tr>
<td>9</td>
<td>ThreeQuarterWindingStair</td>
</tr>
<tr>
<td>10</td>
<td>ThreeQuarterTurnStair</td>
</tr>
<tr>
<td>11</td>
<td>SpiralStair</td>
</tr>
<tr>
<td>12</td>
<td>DoubleReturnStair</td>
</tr>
<tr>
<td>13</td>
<td>CurvedRunStair</td>
</tr>
<tr>
<td>14</td>
<td>TwoCurvedRunStair</td>
</tr>
<tr>
<td>15</td>
<td>OtherOperation</td>
</tr>
</tbody>
</table>
</div>
</td>
</tr>
<tr>
<td id="IFC_NUMBEROFRISER_gdlglobal"><b>ifc_NumberOfRiser</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Total number of risers in the stair.</td>
</tr>
<tr>
<td id="IFC_NUMBEROFTREADS_gdlglobal"><b>ifc_NumberOfTreads</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Total number of treads in the stair.</td>
</tr>
<tr>
<td id="IFC_RISERHEIGHT_gdlglobal"><b>ifc_RiserHeight</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Vertical distance from tread to tread. The riser height is supposed to be equal for all steps of a stair or stair flight.</td>
</tr>
<tr>
<td id="IFC_TREADLENGTH_gdlglobal"><b>ifc_TreadLength</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Horizontal distance from the front of the tread to the front of the next tread. The tread length is supposed to be equal for all steps of the stair or stair flight at the walking line.</td>
</tr>
</tbody>
</table>

### Basic parameters of MEP elements

<table>
<tbody>
<tr>
<td id="IFC_SUBTYPE_gdlglobal"><b>ifc_subtype</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">
<table>
<colgroup>
<col/>
<col/>
<col/>
<col/>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>1</td>
<td>IfcAirTerminalBoxType</td>
<td>25</td>
<td>IfcPumpType</td>
<td>49</td>
<td>IfcLightFixtureType</td>
</tr>
<tr>
<td>2</td>
<td>IfcAirTerminalType</td>
<td>26</td>
<td>IfcSpaceHeaterType</td>
<td>50</td>
<td>IfcMotorConnectionType</td>
</tr>
<tr>
<td>3</td>
<td>IfcAirToAirHeatRecoveryType</td>
<td>27</td>
<td>IfcTankType</td>
<td>51</td>
<td>IfcOutletType</td>
</tr>
<tr>
<td>4</td>
<td>IfcBoilerType</td>
<td>28</td>
<td>IfcTubeBundleType</td>
<td>52</td>
<td>IfcProtectiveDeviceType</td>
</tr>
<tr>
<td>5</td>
<td>IfcChillerType</td>
<td>29</td>
<td>IfcUnitaryEquipmentType</td>
<td>53</td>
<td>IfcSwitchingDeviceType</td>
</tr>
<tr>
<td>6</td>
<td>IfcCoilType</td>
<td>30</td>
<td>IfcValveType</td>
<td>54</td>
<td>IfcTransformerType</td>
</tr>
<tr>
<td>7</td>
<td>IfcCompressorType</td>
<td>31</td>
<td>IfcVibrationIsolatorType</td>
<td>55</td>
<td>IfcActuatorType</td>
</tr>
<tr>
<td>8</td>
<td>IfcCondenserType</td>
<td>32</td>
<td>IfcFireSuppressionTerminalType</td>
<td>56</td>
<td>IfcAlarmType</td>
</tr>
<tr>
<td>9</td>
<td>IfcCooledBeamType</td>
<td>33</td>
<td>IfcSanitaryTerminalType</td>
<td>57</td>
<td>IfcControllerType</td>
</tr>
<tr>
<td>10</td>
<td>IfcCoolingTowerType</td>
<td>34</td>
<td>IfcStackTerminalType</td>
<td>58</td>
<td>IfcFlowInstrumentType</td>
</tr>
<tr>
<td>11</td>
<td>IfcDamperType</td>
<td>35</td>
<td>IfcWasteTerminalType</td>
<td>59</td>
<td>IfcSensorType</td>
</tr>
<tr>
<td>12</td>
<td>IfcDuctFittingType</td>
<td>36</td>
<td>IfcCableCarrierFittingType</td>
<td>60</td>
<td>IfcProtectiveDeviceTrippingUnitType</td>
</tr>
<tr>
<td>13</td>
<td>IfcDuctSegmentType</td>
<td>37</td>
<td>IfcCableCarrierSegmentType</td>
<td>61</td>
<td>IfcUnitaryControlElementType</td>
</tr>
<tr>
<td>14</td>
<td>IfcDuctSilencerType</td>
<td>38</td>
<td>IfcCableSegmentType</td>
<td>62</td>
<td>IfcBurnerType</td>
</tr>
<tr>
<td>15</td>
<td>IfcEvaporativeCoolerType</td>
<td>39</td>
<td>IfcElectricApplianceType</td>
<td>63</td>
<td>IfcEngineType</td>
</tr>
<tr>
<td>16</td>
<td>IfcEvaporatorType</td>
<td>40</td>
<td>this value is skipped</td>
<td>64</td>
<td>IfcSolarDeviceType</td>
</tr>
<tr>
<td>17</td>
<td>IfcFanType</td>
<td>41</td>
<td>IfcElectricFlowStorageDeviceType</td>
<td>65</td>
<td>IfcElectricDistributionBoardType</td>
</tr>
<tr>
<td>18</td>
<td>IfcFilterType</td>
<td>42</td>
<td>IfcElectricGeneratorType</td>
<td>66</td>
<td>IfcCableFittingType</td>
</tr>
<tr>
<td>19</td>
<td>IfcFlowMeterType</td>
<td>43</td>
<td>IfcSpaceHeaterType</td>
<td>67</td>
<td>IfcAudioVisualApplianceType</td>
</tr>
<tr>
<td>20</td>
<td>IfcSpaceHeaterType</td>
<td>44</td>
<td>IfcElectricMotorType</td>
<td>68</td>
<td>IfcCommunicationsApplianceType</td>
</tr>
<tr>
<td>21</td>
<td>IfcHeatExchangerType</td>
<td>45</td>
<td>IfcElectricTimeControlType</td>
<td>69</td>
<td>IfcMedicalDeviceType</td>
</tr>
<tr>
<td>22</td>
<td>IfcHumidifierType</td>
<td>46</td>
<td>this value is skipped</td>
<td>70</td>
<td>IfcInterceptorType</td>
</tr>
<tr>
<td>23</td>
<td>IfcPipeFittingType</td>
<td>47</td>
<td>IfcJunctionBoxType</td>
</tr>
<tr>
<td>24</td>
<td>IfcPipeSegmentType</td>
<td>48</td>
<td>IfcLampType</td>
</tr>
</tbody>
</table>
</td>
</tr>
</tbody>
</table>

***Compatibility**: changes in ARCHICAD 23*

- new types 60 to 70
- 20 IfcGasTerminalType renamed to IfcSpaceHeaterType
- 43 IfcElectricHeaterType renamed to IfcSpaceHeaterType
