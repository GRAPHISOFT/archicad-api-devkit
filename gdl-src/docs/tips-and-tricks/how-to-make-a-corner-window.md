---
title: How to make a Corner Window?
old_url: https://gdl.graphisoft.com/tips-and-tricks/how-to-make-a-corner-window/
wp_id: 2164
---

# How to make a Corner Window?

Using the Corner Window Add-On is practical for simple corner cases: when only one corner connection should be handled, and Corner Window pairs do not have to be above each other in one wall. If the windows other side also needed to be handled as corner connections, or the Windows should be able to differ in not unique parameter values, then Custom Corner Option should be created.

The Corner Window Add-On calculates [fix named optional parameters](../docs/reference-guide/parameters-for-add-ons.md) for handling the corner connection. If a Custom Corner Option is created, these parameters have to be calculated manually.

### Corner Window Function with add-on

In order to create an object with the functionality of a Corner Window, the object should be classified under **Corner Window subtype**. This subtype contains the following [fix named optional parameters](../docs/reference-guide/parameters-for-add-ons.md) for the Corner Window add-on:

<table>
<tbody>
<tr>
<td><a href="../docs/reference-guide/parameters-for-add-ons.md#AC_CW_FUNCTION_gdlglobal">ac_cw_function</a></td>
<td>Placement type (0: Window, 1: Corner Window) – default value must be set to 0</td>
</tr>
<tr>
<td><a href="../docs/reference-guide/parameters-for-add-ons.md#AC_CORNER_WINDOW_gdlglobal">ac_corner_window</a></td>
<td>Enable/disable Corner Window function</td>
</tr>
<tr>
<td><a href="../docs/reference-guide/parameters-for-add-ons.md#AC_CORNER_ANGLE_gdlglobal">ac_corner_angle</a></td>
<td>Angle of the corner</td>
</tr>
<tr>
<td><a href="../docs/reference-guide/parameters-for-add-ons.md#AC_DIFF_CON_WALL_THK_gdlglobal">ac_con_wall_thk</a></td>
<td>Thickness of the connecting wall at the other side of the corner</td>
</tr>
</tbody>
</table>

The values of these parameters are set by the Corner Window add-on. In case of Corner Windows, the object is offset from the corner. The offset is calculated from the corner angle, sill depth and the frame thickness. As a consequence of the offset a wall piece appears at the corner.

[![TipsAndTricks_CornerWindow_Ex1](../assets/img/TipsAndTricks_CornerWindow_Ex1.png)](../assets/img/TipsAndTricks_CornerWindow_Ex1.png "TipsAndTricks_CornerWindow_Ex1")

This wall piece can be removed by using the opening oversizes at Compatibility Options. In order to get correct calculations the Nominal Frame Thickness should be set in Compatibility Options.

The Corner Window Add-On always belongs to the connecting side of the Corner Window objects. This side is always considered as the right side of both of the Corner Window objects. In the following example the oversize parameter of the connecting side is *“ac_right_oversize”*, the oversize parameter of the other side is *“ac_left_overside”*. The opening oversize parameters should be set in Compatibility Options.

[![TipsAndTricks_CornerWindow_Ex2](../assets/img/TipsAndTricks_CornerWindow_Ex2.png)](../assets/img/TipsAndTricks_CornerWindow_Ex2.png "TipsAndTricks_CornerWindow_Ex2")

The correct oversize at the connecting side (right side) can be calculated from the fix named parameters set by the Corner Window add-on:

```
bRightCornerFunction	= (ac_cw_function & ac_corner_window)
rightCornerAngle	= ac_corner_angle
rightConnWallThk	= ac_con_wall_thk

if bRightCornerFunction & abs(rightCornerAngle) > EPS then
    rx = 1 / tan(rightCornerAngle / 2)
    beta = atn((rightConnWallThk * sin(rightCornerAngle)) /\
               (WALL_THICKNESS + rightConnWallThk * cos(rightCornerAngle)))

    if rightCornerAngle > 180 then
        ac_right_oversize = max (0, WALL_THICKNESS / tan(360 - rightCornerAngle + beta)+\
                                    WIDO_SILL / tan(rightCornerAngle / 2))
    else
        ac_right_oversize = (WIDO_FRAME_THICKNESS + WIDO_SILL) * rx +\
                            max (0, WALL_THICKNESS * tan(rightCornerAngle - beta - 90))
    endif
endif
parameters ac_right_oversize = ac_right_oversize
```

![TipsAndTricks_CornerWindow_Ex4](../assets/img/TipsAndTricks_CornerWindow_Ex4.png)

All of the parameter values of the Corner Window objects have to be equal (except the unique parameters), otherwise the objects would become normal Window objects.

The Corner Window Add-On can only handle one Corner Window pair in each wall. If more Corner Windows are needed above each other then the walls should be divided by stories.

### Corner Window Function manually

If Custom Corner Option is needed at the left sides of the Corner Window, the corner function can be set manually. For this manual corner function four parameters are needed, which should be set by the user:

<table>
<tbody>
<tr>
<td><strong>bLeftCornerFunction</strong></td>
<td>Set corner function at the left side of the opening</td>
</tr>
<tr>
<td><strong>leftCornerAngle</strong></td>
<td>Angle of the corner</td>
</tr>
<tr>
<td><strong>bLeftDiffConnWall</strong></td>
<td>Connecting wall thickness is different (1) or same (0)</td>
</tr>
<tr>
<td><strong>leftConnWallThk</strong></td>
<td>Thickness of the connecting wall at the other side of the corner</td>
</tr>
</tbody>
</table>

Using the parameters above, the *“ac_left_oversize”* parameter can be calculated similarly to the right side of the Corner Window:

```
temp_leftCornerAngle	= leftCornerAngle
resize_Lca		= int ((abs(temp_leftCornerAngle))/360)
temp_leftCornerAngle	= temp_leftCornerAngle + resize_Lca * 360 -\
 			  (leftCornerAngle > 0) * 2 * resize_Lca * 360
leftCornerAngle		= temp_leftCornerAngle + 360 * (temp_leftCornerAngle < 0) 

! Set connected wall thickness if it is not different. 
if not (bLeftDiffConnWall) then leftConnWallThk = WALL_THICKNESS 

! Following calculation gives the correct oversize at the left side. 
if bLeftCornerFunction & abs(leftCornerAngle) > EPS then
    lx = 1 / tan(leftCornerAngle / 2)
        beta = atn((leftConnWallThk * sin(leftCornerAngle)) /\
 	       (WALL_THICKNESS + leftConnWallThk * cos(leftCornerAngle)))

    if leftCornerAngle > 180 then
        ac_left_oversize = max (0, WALL_THICKNESS / tan(360 - leftCornerAngle + beta) +\
  	        	           WIDO_SILL / tan(leftCornerAngle / 2))
    else
        ac_left_oversize = (WIDO_FRAME_THICKNESS + WIDO_SILL) * lx +\
   	        	   max (0, WALL_THICKNESS * tan(leftCornerAngle - beta - 90))
    endif
endif
parameters ac_left_oversize = ac_left_oversize
```

[![TipsAndTricks_CornerWindow_Ex3](../assets/img/TipsAndTricks_CornerWindow_Ex3.png)](../assets/img/TipsAndTricks_CornerWindow_Ex3.png "TipsAndTricks_CornerWindow_Ex3")

Command and function pool:  
[WALL_THICKNESS](../docs/reference-guide/wall-door-window-and-wall-end-parameters.md#WALL_THICKNESS_gdlglobal)  
[WIDO_SILL](../docs/reference-guide/wall-door-window-and-wall-end-parameters.md#WIDO_SILL_gdlglobal)  
[WIDO_FRAME_THICKNESS](../docs/reference-guide/wall-door-window-and-wall-end-parameters.md#WIDO_FRAME_THICKNESS_gdlglobal)  
[TAN](../docs/reference-guide/functions.md#TAN_gdlcommand)  
[ATN](../docs/reference-guide/functions.md#ATN_gdlcommand)  
[INT](../docs/reference-guide/functions.md#INT_gdlcommand)  
[MAX](../docs/reference-guide/functions.md#MAX_gdlcommand)
