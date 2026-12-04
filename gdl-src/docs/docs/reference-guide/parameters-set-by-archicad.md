---
title: "Parameters set by Archicad"
docbook_id: ACSetParameters_section
---

# Parameters set by Archicad

The new method of Archicad for providing information is the method of fixed named optional parameters.
If a given library part has a parameter matching a fix named optional parameter in name and in type,
Archicad sets its value according to its function.

## Parameters for D/W attributes (available for Door, Window, Label, Listing)

#### Floor plan display

<a id="AC_HOLE_CUT_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_cut_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    pen of cut lines [floor plan and section]
                                </p>
</td></tr>
</table>

<a id="AC_HOLE_OVERHEAD_PEN_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_overhead_pen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                    pen of the above view edges (overhead) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_HOLE_OVERHEAD_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_overhead_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the above view edges (overhead) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_HOLE_UNCUT_PEN_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_uncut_pen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                    pen of the below view edges (uncut) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_HOLE_UNCUT_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_uncut_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the below view edges (uncut) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_HOLE_DISPLAY_OPTION_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_display_option</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    floor plan display option: 1 - Projected, 2 - Projected with Overhead, 3 - Symbolic, 5 - Overhead All
                                </p>
</td></tr>
</table>

#### Direction

<a id="AC_HOLE_DIRECTION_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_direction_type</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    opening plane direction: 1 - Associated to Wall, 2 - Vertical
                                </p>
</td></tr>
</table>

<a id="AC_HOLE_WIDO_ROTATION_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_wido_rotation</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    door/window slant angle: slanted or profiled wall can be non-vertical (vertical = 90°)
                                </p>
</td></tr>
</table>

<a id="AC_WIDO_ROTATION_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_rotation</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    door/window rotation angle relative to the horizontal cut plane
                                </p>
</td></tr>
</table>

<a id="AC_OPENINGSIDE_gdlglobal"></a>

<table>
<tr><td><b>ac_openingside</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                    door/window orientation parameter for listing (L - left, R - right, Custom) according to orientation definition settings (Automatic, Custom).
                                    Archicad will disregard any settings of Compatibility Options/Orientation Displaying if this parameter is present.
                                </p>
</td></tr>
</table>

#### Polygonal wall data

<a id="AC_WALLTYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_walltype</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    tells whether the window is in a polygonal wall or not.
                                    1 - non polygonal, 2 - polygonal.
                                </p>
</td></tr>
</table>

<a id="AC_WALLCONTOURPOLYGON_gdlglobal"></a>

<table>
<tr><td><b>ac_wallContourPolygon[][3]</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    The polygon of the wall in 2D points plus an extra angle value for arc sections.
                                    [set only if <span><strong>ac_walltype</strong></span> equals 2]
                                </p>
</td></tr>
</table>

<a id="AC_WINDOWINWALLCONTOUR_gdlglobal"></a>

<table>
<tr><td><b>ac_windowInWallContour[4]</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    Indices of the four vertices of the <span><strong>ac_wallContourPolygon</strong></span> polygon
                                    that part of the wall contour polygon as window corner points.
                                    [set only if <span><strong>ac_walltype</strong></span> equals 2]
                                </p>
</td></tr>
</table>

#### Hole position

<a id="AC_HOLE_POSITION_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>ac_hole_position_angle</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    In case of curved walls it gives the angle between the axis of the opening
                                    and the normal vector at the wall's starting point.
                                </p>
</td></tr>
</table>

#### Anchor data

<a id="AC_VERTANCHORPOS_gdlglobal"></a>

<table>
<tr><td><b>ac_vertAnchorPos</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    vertical anchor of D/W: 1 - Sill, 2 - Header
                                </p>
</td></tr>
</table>

<a id="AC_REVEALANCHORPOS_gdlglobal"></a>

<table>
<tr><td><b>ac_revealAnchorPos</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    reveal anchor of D/W: 1 - Face, 2 - Core
                                </p>
</td></tr>
</table>

<a id="AC_REVEALTOWALLCORE_gdlglobal"></a>

<table>
<tr><td><b>ac_revealToWallCore</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    reveal depth measured from the reveal side of the wall core.
                                </p>
</td></tr>
</table>

## Parameters for WALL attributes (available for Door, Window, Label, Listing)

#### Floor plan display

<a id="AC_WALL_OVERHEAD_PEN_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_overhead_pen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                    pen of the above view edges of the wall (overhead) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_WALL_OVERHEAD_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_overhead_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the above view edges of the wall (overhead) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_WALL_UNCUT_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_uncut_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the below view edges of the wall (uncut) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_WALL_DISPLAY_OPTION_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_display_option</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    floor plan display option of the wall:
                                    1 - Projected, 2 - Projected with Overhead, 3 - Symbolic, 4 - OutLines Only, 5 - Overhead All
                                </p>
</td></tr>
</table>

<a id="AC_WALL_SHOW_PROJECTION_TO_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_show_projection_to</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    vertical view depth limitation of the wall:
                                    1 - To Floor Plan Range, 2 - To Absolute Display Limit, 3 - Entire Element
                                </p>
</td></tr>
</table>

#### Geometric data

<a id="AC_WALL_ELEVATION_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_elevation</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    elevation of the wall bottom, relative to home story of the wall
                                </p>
</td></tr>
</table>

<a id="AC_WALL_CROSSSECTION_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_crosssection_type</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    wall cross section type:
                                    1 - Simple, 2 - Complex, 3 - Slanted, 4 - Trapezoid
                                </p>
</td></tr>
</table>

<a id="AC_WALL_PROFILE_NAME_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_profile_name</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                    profile name if the wall is complex with profile attribute,
                                    "Custom_Profile_i" if complex with custom profile
                                    (<span><strong>i</strong></span> being the id of the placed wall) or "n/a" if the wall is simple, slanted or trapezoid
                                </p>
</td></tr>
</table>

<a id="AC_WALL_SLANT_ANGLE1_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_slant_angle1</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    first slant angle of the wall relative to the horizontal (90 degrees if the wall is vertical)
                                </p>
</td></tr>
</table>

<a id="AC_WALL_SLANT_ANGLE2_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_slant_angle2</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    second slant angle of the wall relative to the horizontal (90 degrees if the wall is vertical)
                                </p>
</td></tr>
</table>

<a id="AC_WALL_DIRECTION_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_direction_type</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    wall direction type;
                                    the construction method of the wall, which means the adjustment of the wall body and the reference line:
                                    0 - Right, 1 - Left, 2 - Center (Right), 3 - Center (Left).
                                    Center values mean that the wall is set to 'Center' in the user interface, but the side notation shows how the wall acts internally.
                                </p>
</td></tr>
</table>

## Parameters for COLUMN attributes (available for Label, Listing)

The availability of each parameter (whether it contains meaningful data) is shown in a table with icons, with the value of the GLOB_ELEM_TYPE global variable in parentheses.

#### Floor plan display

<a id="AC_COLU_OVERHEAD_PEN_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_overhead_pen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                    pen of the above view edges of the column (overhead) [floor plan only]
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_COLU_OVERHEAD_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_overhead_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the above view edges of the column (overhead) [floor plan only]
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_COLU_UNCUT_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_uncut_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the below view edges of the column (uncut) [floor plan only]
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_COLU_DISPLAY_OPTION_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_display_option</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    floor plan display option of the column:
                                    1 - Projected, 2 - Projected with Overhead, 3 - Symbolic, 4 - OutLines Only, 5 - Overhead All
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_COLU_SHOW_PROJECTION_TO_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_show_projection_to</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    vertical view depth limitation of the column:
                                    1 - To Floor Plan Range, 2 - To Absolute Display Limit, 3 - Entire Element
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

#### Geometric data

<a id="AC_COLU_PROFILE_NAME_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_profile_name</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                    profile name if the column is complex with profile attribute,
                                    "Custom_Profile_i" if complex with custom profile
                                    (<span><strong>i</strong></span> being the id of the placed column) or "n/a" if the column is rectangular or round
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_COLU_INCLINATION_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_inclination</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    inclination angle of the column relative to the horizontal line
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_COLU_TWIST_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>ac_colu_twist_angle</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    twist angle of the cross section
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Column Segment (27)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Column (6)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Column (6)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

## Parameters for BEAM attributes (available for Label, Listing)

The availability of each parameter (whether it contains meaningful data) is shown in a table with icons, with the value of the GLOB_ELEM_TYPE global variable in parentheses.

#### Floor plan display

<a id="AC_BEAM_OVERHEAD_PEN_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_overhead_pen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                    pen of the above view edges of the beam(overhead) [floor plan only]
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_BEAM_CUT_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_cut_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the cut edges of the beam [not valid for complex profile]
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_BEAM_UNCUT_PEN_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_uncut_pen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                    pen of the below view edges of the beam (uncut) [floor plan only]
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_BEAM_UNCUT_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_uncut_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the below view edges of the beam (uncut) [floor plan only]
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_BEAM_DISPLAY_OPTION_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_display_option</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    floor plan display option of the beam:
                                    1 - Projected, 2 - Projected with Overhead, 3 - Symbolic, 4 - OutLines Only, 5 - Overhead All
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_BEAM_SHOW_PROJECTION_TO_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_show_projection_to</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    vertical view depth limitation of the beam:
                                    1 - To Floor Plan Range, 2 - To Absolute Display Limit, 3 - Entire Element
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

#### Geometric data

<a id="AC_BEAM_PROFILE_NAME_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_profile_name</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                    profile name if complex with profile attribute,
                                    "Custom_Profile_i" if complex with custom profile
                                    (<span><strong>i</strong></span> being the id of the placed beam) or "n/a" if the beam is rectangular
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_BEAM_INCLINATION_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_inclination</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    inclination angle of the beam relative to the horizontal line
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

<a id="AC_BEAM_TWIST_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>ac_beam_twist_angle</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                    twist angle of the cross section (0.0 for non-complex beams)
                                </p>
<p>
</p><div><table><colgroup><col/><col/><col/></colgroup><tbody><tr><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Beam Segment (28)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Single-segment Beam (12)</td><td><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/> Multi-segment Beam (12)</td></tr></tbody></table></div><p>
</p>
</td></tr>
</table>

## Parameters for ROOF attributes (available for Label, Listing)

#### Floor plan display

<a id="AC_ROOF_OVERHEAD_PEN_gdlglobal"></a>

<table>
<tr><td><b>ac_roof_overhead_pen</b></td><td>pen</td></tr>
<tr><td colspan="2">
<p>
                                    pen of the above view edges of the roof (overhead) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_ROOF_OVERHEAD_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_roof_overhead_linetype</b></td><td>linetype</td></tr>
<tr><td colspan="2">
<p>
                                    line type of the above view edges of the roof (overhead) [floor plan only]
                                </p>
</td></tr>
</table>

<a id="AC_ROOF_DISPLAY_OPTION_gdlglobal"></a>

<table>
<tr><td><b>ac_roof_display_option</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    floor plan display option of the roof:
                                    1 - Projected, 2 - Projected with Overhead, 3 - Symbolic, 4 - OutLines Only, 5 - Overhead All
                                </p>
</td></tr>
</table>

<a id="AC_ROOF_SHOW_PROJECTION_TO_gdlglobal"></a>

<table>
<tr><td><b>ac_roof_show_projection_to</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    vertical view depth limitation of the roof:
                                    1 - To Floor Plan Range, 2 - To Absolute Display Limit, 3 - Entire Element
                                </p>
</td></tr>
</table>

## Door/Window Marker attributes

<a id="AC_WALL_POSITION_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_position</b></td><td>length, array</td></tr>
<tr><td colspan="2">
<p>
                                Coordinates of the wall's origin (not the reference line), relative to project origin.
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_ID_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_id</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                ID of the opening
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_A_SIZE_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_a_size</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                opening width
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_B_SIZE_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_b_size</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                opening height
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_Z_SIZE_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_z_size</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                opening depth/thickness
                            </p>
</td></tr>
</table>

<a id="AC_GLOB_ELEVATION_gdlglobal"></a>

<table>
<tr><td><b>ac_glob_elevation</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                elevation of the base line of the opening
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_SUBFL_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_subfl_thickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                height of the subfloor wall part
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_REVEAL_SIDE_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_reveal_side</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                legacy opening reveal side value, use ac_wido_reveal_side_2 instead
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_REVEAL_SIDE_2_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_reveal_side_2</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                reveal side,
                                the value of the <span><strong>WIDO_REVEAL_SIDE</strong></span> global variable set for the opening
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_MIRRORED_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_mirrored</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                mirrored state of the opening
                            </p>
</td></tr>
</table>

<a id="AC_WALL_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ac_wall_thickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                thickness of the wall at the origin of the opening
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_OVERSIZE_L_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_oversize_l</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                left opening oversize
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_OVERSIZE_R_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_oversize_r</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                right opening oversize
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_OVERSIZE_T_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_oversize_t</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                top opening oversize
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_OVERSIZE_B_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_oversize_b</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                bottom opening oversize
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_ORIENTATION_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_orientation</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                marker position: "L" - Left, "R" - right,
                                or any custom value set in the Details window of the library part editor according to the current mirrored state
                            </p>
</td></tr>
</table>

<a id="AC_WIDO_TYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_wido_type</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                1 - Door, 2 - Window
                            </p>
</td></tr>
</table>

<a id="AC_SYMB_ROTANGLE_gdlglobal"></a>

<table>
<tr><td><b>ac_symb_rotangle</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                opening rotation in the wall
                            </p>
</td></tr>
</table>

<a id="AC_SILL_TO_CURR_STORY_gdlglobal"></a>

<table>
<tr><td><b>ac_sill_to_curr_story</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                Sill height of the opening measured from the start of the story at the height of the sill, irregardless of linked stories of wall, sill anchor story, and currently viewed story.
                                Also available for Door, Window and Label.
                            </p>
</td></tr>
</table>

<a id="AC_SILL_TO_ANCHOR_LEVEL_gdlglobal"></a>

<table>
<tr><td><b>ac_sill_to_anchor_level</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                Sill height of the opening measured from the level of the anchor point;
                                the anchor point may be the bottom of the wall or the selected story, accordingly.
                                Not available for Door, Window or Label.
                            </p>
</td></tr>
</table>

## Detail/Worksheet Marker attributes

<a id="AC_SHOWBOUNDARY_gdlglobal"></a>

<table>
<tr><td><b>ac_showboundary</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Marker boundary polygon state. 0 - boundary off, 1 - boundary on.
                            </p>
</td></tr>
</table>

## Drawing Title attributes

<a id="AC_DRAWINGNAME_gdlglobal"></a>

<table>
<tr><td><b>ac_drawingName</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Name of the drawing.
                            </p>
</td></tr>
</table>

<a id="AC_DRAWINGNUMBER_gdlglobal"></a>

<table>
<tr><td><b>ac_drawingNumber</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                ID of the drawing.
                            </p>
</td></tr>
</table>

<a id="AC_SOURCEFILENAME_gdlglobal"></a>

<table>
<tr><td><b>ac_sourceFileName</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Name of the drawing source file (if the drawing comes from an external file).
                            </p>
</td></tr>
</table>

<a id="AC_SOURCEFILEPATH_gdlglobal"></a>

<table>
<tr><td><b>ac_sourceFilePath</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Path of the drawing source file (if the drawing comes from an external file).
                            </p>
</td></tr>
</table>

<a id="AC_DRAWINGSCALE_gdlglobal"></a>

<table>
<tr><td><b>ac_drawingScale</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Drawing scale set for the drawing.
                            </p>
</td></tr>
</table>

<a id="AC_MAGNIFICATION_gdlglobal"></a>

<table>
<tr><td><b>ac_magnification</b></td><td>real number</td></tr>
<tr><td colspan="2">
<p>
                                Magnification percentage set for the drawing.
                            </p>
</td></tr>
</table>

<a id="AC_ORIGINALDRAWINGSCALE_gdlglobal"></a>

<table>
<tr><td><b>ac_originalDrawingScale</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Drawing scale of the originating view.
                            </p>
</td></tr>
</table>

<a id="AC_ENABLEBACKREFERENCE_gdlglobal"></a>

<table>
<tr><td><b>ac_enableBackReference</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Back referencing is enabled for the drawing.
                            </p>
</td></tr>
</table>

<a id="AC_BACKREFERENCEGUIDLIST_gdlglobal"></a>

<table>
<tr><td><b>ac_backReferenceGUIDList</b></td><td>string array</td></tr>
<tr><td colspan="2">
<p>
                                List of referred layout GUIDs. They can be used in autotext outputs.
                            </p>
</td></tr>
</table>

<a id="AC_SHOWDRAWINGREFERENCES_gdlglobal"></a>

<table>
<tr><td><b>ac_showDrawingReferences</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Show back references.
                            </p>
</td></tr>
</table>

<a id="AC_PREVIEWTYPE_gdlglobal"></a>

<table>
<tr><td><b>ac_previewtype</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Settings dialog preview type: 0 - show title only, 1 - show title and frame of the Drawing/Layout/Cell too.
                            </p>
</td></tr>
</table>

## General running context

<a id="AC_PROGRAMVERSION_gdlglobal"></a>

<table>
<tr><td><b>ac_programVersion</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                This parameter contains the version of Archicad executing the library part's scripts.
                            </p>
</td></tr>
</table>

## Room parameters (available for Zone Stamps)

<table><colgroup><col/><col/><col/><col/></colgroup><thead><tr><th>Name</th><th>Type</th><th>Default</th><th>Description</th></tr></thead><tbody><tr><td>ROOM_NAME</td><td>String</td><td>""</td><td>Zone name</td></tr><tr><td>ROOM_NUMBER</td><td>String</td><td>""</td><td>Zone number</td></tr><tr><td>ROOM_AREA</td><td>Real</td><td>0.0</td><td>Area of gross/net polygon</td></tr><tr><td>ROOM_PERIM</td><td>Length</td><td>0.0</td><td>Perimeter of gross/net polygon</td></tr><tr><td>ROOM_HOLES_PRM</td><td>Length</td><td>0.0</td><td>Perimeter of net polygon holes</td></tr><tr><td>ROOM_WALLS_PRM</td><td>Length</td><td>0.0</td><td>Perimeter of net polygon (with holes) but only where bordered by wall</td></tr><tr><td>ROOM_CORNERS</td><td>Integer</td><td>0</td><td>Corners of net polygon (with holes)</td></tr><tr><td>ROOM_CONCAVES</td><td>Integer</td><td>0</td><td>Concave corners of net polygon (with holes)</td></tr><tr><td>ROOM_WALLS_SURF</td><td>Real</td><td>0.0</td><td>Bordering walls' surfaces (bordering parts)</td></tr><tr><td>ROOM_DOORS_WID</td><td>Real</td><td>0.0</td><td>Doors' lengths at border</td></tr><tr><td>ROOM_DOORS_SURF</td><td>Real</td><td>0.0</td><td>Doors' surfaces at border</td></tr><tr><td>ROOM_WINDS_WID</td><td>Length</td><td>0.0</td><td>Windows' lengths at border</td></tr><tr><td>ROOM_WINDS_SURF</td><td>Real</td><td>0.0</td><td>Windows' surfaces at border</td></tr><tr><td>ROOM_BASELEV</td><td>Length</td><td>0.0</td><td>Zone level</td></tr><tr><td>ROOM_FL_THICK</td><td>Length</td><td>0.0</td><td>Zone subfloor thickness</td></tr><tr><td>ROOM_HEIGHT</td><td>Length</td><td>0.0</td><td>Zone height</td></tr><tr><td>ROOM_NET_AREA</td><td>Real</td><td>0.0</td><td>Area of net polygon (with holes)</td></tr><tr><td>ROOM_NET_PERIMETER</td><td>Length</td><td>0.0</td><td>Perimeter of net polygon (with holes)</td></tr><tr><td>ROOM_WALL_EXTR_AREA</td><td>Real</td><td>0.0</td><td>Reducing area by walls inside zone (not zone boundary type!)</td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><thead><tr><th>Name</th><th>Type</th><th>Default</th><th>Description</th></tr></thead><tbody><tr><td>ROOM_COLUMN_EXTR_AREA</td><td>Real</td><td>0.0</td><td>Reducing area by columns inside zone (not zone boundary type!)</td></tr><tr><td>ROOM_FILL_EXTR_AREA</td><td>Real</td><td>0.0</td><td>Reducing area by hatches inside zone (considering percentage!)</td></tr><tr><td>ROOM_LOW_EXTR_AREA</td><td>Real</td><td>0.0</td><td>Reducing area by low parts (trimmed) (considering preferences!)</td></tr><tr><td>ROOM_TOTAL_EXTR_AREA</td><td>Real</td><td>0.0</td><td>Sum of previous values (total extraction)</td></tr><tr><td>ROOM_REDUCED_AREA</td><td>Real</td><td>0.0</td><td>ROOM_NET_AREA - ROOM_TOTAL_EXTR_AREA</td></tr><tr><td>ROOM_AREA_FACTOR</td><td>Real</td><td>0.0</td><td>1 - Reduced_by_in_dialog / 100</td></tr><tr><td>ROOM_CALC_AREA</td><td>Real</td><td>0.0</td><td>ROOM_REDUCED_AREA * ROOM_AREA_FACTOR</td></tr><tr><td>ROOM_VOLUME</td><td>Real</td><td>0.0</td><td>Calculated from trimmed room upon net polygon</td></tr><tr><td>ROOM_BOUNDARY_SURF</td><td>Real</td><td>0.0</td><td>Surface of boundary side pages</td></tr><tr><td>ROOM_TOP_SURFACE</td><td>Real</td><td>0.0</td><td>Surface of zone top</td></tr><tr><td>ROOM_BOT_SURFACE</td><td>Real</td><td>0.0</td><td>Surface of zone bottom</td></tr><tr><td>ROOM_ROOF_TOP_SURF</td><td>Real</td><td>0.0</td><td>Surface of zone top where trimmed by a Roof</td></tr><tr><td>ROOM_ROOF_BOT_SURF</td><td>Real</td><td>0.0</td><td>Surface of zone bottom where trimmed by a Roof</td></tr><tr><td>ROOM_SLAB_TOP_SURF</td><td>Real</td><td>0.0</td><td>Surface of zone top where trimmed by a Slab</td></tr><tr><td>ROOM_SLAB_BOT_SURF</td><td>Real</td><td>0.0</td><td>Surface of zone bottom where trimmed by a Slab</td></tr><tr><td>ROOM_BEAM_TOP_SURF</td><td>Real</td><td>0.0</td><td>Surface of zone top where trimmed by a Beam</td></tr><tr><td>ROOM_BEAM_BOT_SURF</td><td>Real</td><td>0.0</td><td>Surface of zone bottom where trimmed by a Beam</td></tr><tr><td>ROOM_WALL_IN_TOP_SURF</td><td>Real</td><td>0.0</td><td>Sum of top surfaces of wall insets (or recess or niche)</td></tr><tr><td>ROOM_WALL_IN_BACK_SURF</td><td>Real</td><td>0.0</td><td>Sum of back surfaces of wall insets (facing to window)</td></tr><tr><td>ROOM_WALL_IN_SIDE_SURF</td><td>Real</td><td>0.0</td><td>Sum of side surfaces of wall insets</td></tr><tr><td>ROOM_POLY_STATUS</td><td>Integer</td><td>0</td><td>0:manual, 1:Auto, 2:Auto-refline</td></tr></tbody></table>

## Stair related parameters

#### Flight / Landing Side Supported subtypes

<a id="AC_BEAMPLACEMENT_gdlglobal"></a>

<table>
<tr><td><b>ac_beamPlacement</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    This parameter reflects which side of the stair the stringer is placed. <span>Compatibility: introduced in Archicad 21.</span>
</p>
<div><ul><li><p>
                                            0 - Left (when viewed as going up the stair)
                                        </p></li><li><p>
                                            1 - Right
                                        </p></li></ul></div>
</td></tr>
</table>

#### Riser Component subtype

<a id="AC_RISERPOSITION_gdlglobal"></a>

<table>
<tr><td><b>ac_RiserPosition</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                    This parameter reflects the current settings of riser and tread connections:
                                </p>
<div><ul><li><p>
                                            0 - Riser on Tread OFF
                                        </p></li><li><p>
                                            1 - Riser on Tread ON
                                        </p></li></ul></div>
</td></tr>
</table>

#### Stair 2D Component subtypes

<a id="AC_TREADCLASSIFICATIONS_gdlglobal"></a>

<table>
<tr><td><b>ac_treadClassifications</b></td><td>integer - array</td></tr>
<tr><td colspan="2">
<p>
                                    Type of each tread (indexed from bottom upwards):
                                </p>
<div><ul><li><p>
                                            0 - Tread
                                        </p></li><li><p>
                                            1 - Landing
                                        </p></li></ul></div>
</td></tr>
</table>

<a id="AC_WALKINGLINEOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ac_walkinglineoffset</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                    Walking line offset from edge of stair, as used for winder geometry calculation. Not affected by position of walking line symbol.
                                </p>
</td></tr>
</table>
