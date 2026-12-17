---
title: "Parameters for Markers"
docbook_id: MarkerACParameters_section
---

# Parameters for Markers

## Parameters set by Archicad

<a id="AC_COMPONENT_gdlglobal"></a>

<table>
<tr><td><b>AC_Component</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Used by Change Marker.
                            </p>
<p>
                                Components to draw: 0 - head only, 1 - cloud only, 2 - head and cloud.
                            </p>
</td></tr>
</table>

<a id="AC_DRAWINGRECT_gdlglobal"></a>

<table>
<tr><td><b>ac_drawingrect</b></td><td>length, array[5]</td></tr>
<tr><td colspan="2">
<p>
                                Used by Drawing Title.
                            </p>
<p>
                                The drawing's bounding rectangle in the Drawing Title object's coordinate system.
                            </p>
<p>[1] left</p>
<p>[2] bottom</p>
<p>[3] right</p>
<p>[4] top</p>
<p>[5] 0° &lt;= rotation angle &lt; 360°</p>
</td></tr>
</table>

<a id="AC_GRIDRECT_gdlglobal"></a>

<table>
<tr><td><b>ac_gridrect</b></td><td>length, array[5]</td></tr>
<tr><td colspan="2">
<p>
                                The layout grid cell's bounding rectangle in the Drawing Title object's coordinate system.
                            </p>
<p>
                                Same structure as <a href="#AC_DRAWINGRECT_gdlglobal">AC_DrawingRect</a>.
                            </p>
</td></tr>
</table>

<a id="AC_LAYOUTRECT_gdlglobal"></a>

<table>
<tr><td><b>ac_layoutrect</b></td><td>length, array[5]</td></tr>
<tr><td colspan="2">
<p>
                                The layout's bounding rectangle in the Drawing Title object's coordinate system.
                            </p>
<p>
                                Same structure as <a href="#AC_DRAWINGRECT_gdlglobal">AC_DrawingRect</a>.
                            </p>
</td></tr>
</table>

<a id="AC_POLYGONCOORDS_gdlglobal"></a>

<table>
<tr><td><b>AC_PolygonCoords</b></td><td>length, array[][2]</td></tr>
<tr><td colspan="2">
<p>
                                Used by Change Marker.
                            </p>
<p>
                                Two-dimensional array of boundary polygon vertices, the last being the same as the first.
                            </p>
</td></tr>
</table>

<a id="AC_POLYGONNODES_gdlglobal"></a>

<table>
<tr><td><b>AC_PolygonNodes</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Used by Change Marker.
                            </p>
<p>
                                Number of vertices in <a href="#AC_POLYGONCOORDS_gdlglobal">AC_PolygonCoords</a>.
                            </p>
</td></tr>
</table>

<a id="AC_REFCOORD_gdlglobal"></a>

<table>
<tr><td><b>AC_RefCoord</b></td><td>length, array[1][2] or [2]</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Change / Worksheet Marker.
                            </p>
<p>
                                Coordinates of the reference point: center of the initial clipping polygon's bounding box. Two-dimensional [1][2] for Detail / Worksheet marker, one-dimensional [2] for Change marker.
                            </p>
</td></tr>
</table>

<a id="AC_CLIPP_gdlglobal"></a>

<table>
<tr><td><b>AC_Clipp</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet Marker.
                            </p>
<p>
                                1 - Marker type is source marker.
                            </p>
</td></tr>
</table>

<a id="AC_CLIPPCOORD_gdlglobal"></a>

<table>
<tr><td><b>AC_ClippCoord</b></td><td>length, array[][2]</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet Marker.
                            </p>
<p>
                                Points of the clip polygon relative to <a href="#AC_REFCOORD_gdlglobal">AC_RefCoord</a>.
                            </p>
</td></tr>
</table>

<a id="AC_CLIPPNODES_gdlglobal"></a>

<table>
<tr><td><b>AC_ClippNodes</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet Marker.
                            </p>
<p>
                                Number of vertices in <a href="#AC_POLYGONCOORDS_gdlglobal">AC_PolygonCoords</a>.
                            </p>
</td></tr>
</table>

<a id="AC_DRAWINGGUID_gdlglobal"></a>

<table>
<tr><td><b>AC_DrawingGUID</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet / SE / Individual IE Marker, Drawing Title.
                            </p>
<p>
                                Drawing's reference ID. Can be used to construct autotext with reference type autotexts (eg. <code>"&lt;MARKERSHEETNUMBER_R&gt;" + AC_DrawingGUID</code>)
                            </p>
</td></tr>
</table>

<a id="AC_DRAWINGGUID_..._gdlglobal"></a>

<table>
<tr><td><b>AC_DrawingGUID_...</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Used by Common IE Marker.
                            </p>
<p>
                                Drawing's reference ID. Can be used to construct autotext with reference type autotexts (eg. <code>"&lt;MARKERSHEETNUMBER_R&gt;" + AC_DrawingGUID_1</code>)
                                </p><div><ul><li><p>AC_DrawingGUID_1: upper or center</p></li><li><p>AC_DrawingGUID_2: right</p></li><li><p>AC_DrawingGUID_3: bottom</p></li><li><p>AC_DrawingGUID_4: left</p></li></ul></div><p>
</p>
</td></tr>
</table>

<a id="AC_MARKERUPPERARROW_gdlglobal"></a>

<table>
<tr><td><b>AC_MarkerUpperArrow</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Common IE Marker.
                            </p>
<p>
                                Interior Elevation group has upper side.
                            </p>
</td></tr>
</table>

<a id="AC_MARKERRIGHTARROW_gdlglobal"></a>

<table>
<tr><td><b>AC_MarkerRightArrow</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Common IE Marker.
                            </p>
<p>
                                Interior Elevation group has right side.
                            </p>
</td></tr>
</table>

<a id="AC_MARKERBOTTOMARROW_gdlglobal"></a>

<table>
<tr><td><b>AC_MarkerBottomArrow</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Common IE Marker.
                            </p>
<p>
                                Interior Elevation group has bottom side.
                            </p>
</td></tr>
</table>

<a id="AC_MARKERLEFTARROW_gdlglobal"></a>

<table>
<tr><td><b>AC_MarkerLeftArrow</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Common IE Marker.
                            </p>
<p>
                                Interior Elevation group has left side.
                            </p>
</td></tr>
</table>

<a id="AC_REFERTODRAWING_gdlglobal"></a>

<table>
<tr><td><b>AC_ReferToDrawing</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet / SE Marker.
                            </p>
<p>
                                0 - viewpoint is selected as reference, 1 - drawing is selected as reference
                            </p>
</td></tr>
</table>

<a id="AC_MARKERSIZE_gdlglobal"></a>

<table>
<tr><td><b>AC_MarkerSize</b></td><td>real</td></tr>
<tr><td colspan="2">
<p>
                                Used by Change / Detail / Worksheet / IE / SE Marker.
                            </p>
<p>
                                Marker size in mm.
                            </p>
</td></tr>
</table>

<a id="AC_MARKERTEXT_..._gdlglobal"></a>

<table>
<tr><td><b>AC_MarkerText_...</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Detail / Worksheet / SE / Individual IE Marker:
                                </p><div><ul><li><p>AC_MarkerText_1: id of reference</p></li><li><p>AC_MarkerText_2: name of reference</p></li><li><p>AC_MarkerText_3: layout id as autotext (see <a href="#AC_PM_AUTOSHEET_gdlglobal">AC_PM_AutoSheet</a>)</p></li><li><p>AC_MarkerText_4: drawing id as autotext (see <a href="#AC_PM_DRAWINGNO_gdlglobal">AC_PM_DrawingNo</a>)</p></li></ul></div><p>
</p>
<p>
                                Common IE Marker:
                                </p><div><ul><li><p>AC_MarkerText_1: id center</p></li><li><p>AC_MarkerText_2: name center</p></li><li><p>AC_MarkerText_3: id upper</p></li><li><p>AC_MarkerText_4: name upper</p></li><li><p>AC_MarkerText_5: id right</p></li><li><p>AC_MarkerText_6: name right</p></li><li><p>AC_MarkerText_7: id bottom</p></li><li><p>AC_MarkerText_8: name bottom</p></li><li><p>AC_MarkerText_9: id left</p></li><li><p>AC_MarkerText_10: name left</p></li></ul></div><p>
</p>
<p>
</p>
</td></tr>
</table>

<a id="AC_SHELL_BASE_THICKNESS_gdlglobal"></a>

<table>
<tr><td><b>ac_shell_base_thickness</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                Used by Skylight Marker.
                            </p>
<p>
                                Owner shell thickness.
                            </p>
</td></tr>
</table>

<a id="AC_SKYL_ROTANGLE_gdlglobal"></a>

<table>
<tr><td><b>ac_skyl_rotangle</b></td><td>angle</td></tr>
<tr><td colspan="2">
<p>
                                Used by Skylight Marker.
                            </p>
<p>
                                Position in shell: π - reference line side, 0 - flipped
                            </p>
</td></tr>
</table>

<a id="AC_ENABLENOLINK_gdlglobal"></a>

<table>
<tr><td><b>AC_EnableNoLink</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet / SE Marker.
                            </p>
<p>
                                Enable/disable "Place unlinked marker" option for Marker Type setting.
                            </p>
</td></tr>
</table>

<a id="AC_NOLINKMARKER_gdlglobal"></a>

<table>
<tr><td><b>ac_nolinkmarker</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet / SE Marker.
                            </p>
<p>
                                "Place unlinked marker" option selected for Marker Type setting.
                            </p>
</td></tr>
</table>

<a id="AC_STORYELEVATION_gdlglobal"></a>

<table>
<tr><td><b>AC_StoryElevation</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                Used by Story Marker.
                            </p>
<p>
                                Height of the story from the project origin.
                            </p>
</td></tr>
</table>

<a id="AC_STORYNAME_gdlglobal"></a>

<table>
<tr><td><b>AC_StoryName</b></td><td>string</td></tr>
<tr><td colspan="2">
<p>
                                Used by Story Marker.
                            </p>
<p>
                                Name of the story.
                            </p>
</td></tr>
</table>

<a id="AC_STORYNUMBER_gdlglobal"></a>

<table>
<tr><td><b>AC_StoryNumber</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Used by Story Marker.
                            </p>
<p>
                                Number of the story.
                            </p>
</td></tr>
</table>

<a id="AC_MARKERMIRROR_gdlglobal"></a>

<table>
<tr><td><b>ac_markermirror</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Story Marker.
                            </p>
<p>
                                If the marker is mirrored (right side of the marked view).
                            </p>
</td></tr>
</table>

## Parameters set or read by Archicad

<a id="AC_MANUALPOSITION_gdlglobal"></a>

<table>
<tr><td><b>AC_ManualPosition</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Drawing Title.
                            </p>
<p>
                                1 - the drawing title has been moved manually from the automatically fit position, 0 - Archicad fits the position as set by <a href="#AC_TITLEFITMODE_gdlglobal">AC_titleFitMode</a>.
                            </p>
</td></tr>
</table>

## Parameters read by Archicad

<a id="AC_ARCDIVPARAM_gdlglobal"></a>

<table>
<tr><td><b>AC_ArcDivParam</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Used by Change Marker.
                            </p>
<p>
                                Segmentation of curved edges: maximum deviation from curve in mm. Used to calculate vertices of <a href="#AC_POLYGONCOORDS_gdlglobal">AC_PolygonCoords</a>.
                            </p>
</td></tr>
</table>

<a id="AC_CONVERTEDTITLE_gdlglobal"></a>

<table>
<tr><td><b>ac_convertedtitle</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Drawing Title.
                            </p>
<p>
                                1 - Automatically created Drawing Title objects after importing Plot Maker layout book (contols are grayed out on the Settings Dialog), 0 - custom Drawing Title object.
                            </p>
</td></tr>
</table>

<a id="AC_PM_AUTOSHEET_gdlglobal"></a>

<table>
<tr><td><b>AC_PM_AutoSheet</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet / SE / Individual IE Marker.
                            </p>
<p>
                                1 - write layout id autotext into <a href="#AC_MARKERTEXT_..._gdlglobal">AC_MarkerText_3</a> parameter (value will not be available to scripts, only can be shown on plan)
                            </p>
</td></tr>
</table>

<a id="AC_PM_DRAWINGNO_gdlglobal"></a>

<table>
<tr><td><b>AC_PM_DrawingNo</b></td><td>boolean</td></tr>
<tr><td colspan="2">
<p>
                                Used by Detail / Worksheet / SE / Individual IE Marker.
                            </p>
<p>
                                1 - write drawing id autotext into <a href="#AC_MARKERTEXT_..._gdlglobal">AC_MarkerText_4</a> parameter (value will not be available to scripts, only can be shown on plan)
                            </p>
</td></tr>
</table>

<a id="AC_SECTIONLINESTARTOFFSET_gdlglobal"></a>

<table>
<tr><td><b>ac_sectionlinestartoffset</b></td><td>length</td></tr>
<tr><td colspan="2">
<p>
                                Used by SE Marker.
                            </p>
<p>
                                Gap between the marker object insertion point and the end of the section/elevation line, in mm.
                            </p>
</td></tr>
</table>

<a id="AC_TITLEFITMODE_gdlglobal"></a>

<table>
<tr><td><b>ac_titlefitmode</b></td><td>integer</td></tr>
<tr><td colspan="2">
<p>
                                Used by Drawing Title.
                            </p>
<p>
                                When <a href="#AC_MANUALPOSITION_gdlglobal">AC_ManualPosition = 0</a>, Archicad sets title position and size (<a href="#AC_LAYOUTRECT_gdlglobal">AC_LayoutRect</a>, <a href="#AC_GRIDRECT_gdlglobal">AC_GridRect</a>, <a href="#AC_DRAWINGRECT_gdlglobal">AC_DrawingRect</a>) by method set in this parameter.
                                Manual movement of the drawing from the fit position is signalled by Archicad setting <a href="#AC_MANUALPOSITION_gdlglobal">AC_ManualPosition = 1</a>.
                                </p><div><ul><li><p>
                                            1 - fit to drawing, the Drawing Title will be placed at the Drawing bounding box´s lower left corner with the desired rotation.
                                        </p><p>
                                            Moving or rotating drawing: the Drawing Title object will be transformed too.
                                        </p></li><li><p>
                                            2 - fit to layout, the Drawing Title will be placed on the Layout´s lower left corner. Rotation angle = 0°.
                                        </p><p>
                                            Moving or rotating drawing: the Drawing Title will remain in the same position.
                                        </p></li><li><p>
                                            3 - fit to grid cell, the Drawing Title will be placed on the Cell´s lower left corner. Rotation angle = 0°.
                                        </p><p>
                                            Moving or rotating drawing: the left bottom corner of the new bounding box has to be computed, and the Title has to be shifted with the difference vector of the old and the new corners.
                                        </p></li><li><p>
                                            4 - custom, no fitting.
                                        </p></li></ul></div><p>
</p>
</td></tr>
</table>
