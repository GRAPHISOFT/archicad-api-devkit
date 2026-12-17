---
title: "General environment information"
docbook_id: Generalenvironmentinformation_section
---

# General environment information

<a id="GLOB_SCRIPT_TYPE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_SCRIPT_TYPE</b></td><td>type of current script</td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                    1 - properties script
                                </p></li><li><p>
                                    2 - 2D script
                                </p></li><li><p>
                                    3 - 3D script
                                </p></li><li><p>
                                    4 - user interface script
                                </p></li><li><p>
                                    5 - parameter script
                                </p></li><li><p>
                                    6 - master script
                                </p></li><li><p>
                                    7 - forward migration script
                                </p></li><li><p>
                                    8 - backward migration script
                                </p></li></ul></div>
</td></tr>
</table>

<a id="GLOB_VIEW_TYPE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_VIEW_TYPE</b></td><td>type of current view (view dependent, do not use in parameter/property scripts).</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>-</div></div></div></td></tr>
<tr><td colspan="2">
<p>
</p><div><ul><li><p>
                                        2 - 2D (Floor Plan)
                                    </p></li><li><p>
                                        3 - 3D
                                    </p></li><li><p>
                                        4 - Section
                                    </p></li><li><p>
                                        5 - Elevation
                                    </p></li><li><p>
                                        6 - 3D Document
                                    </p></li><li><p>
                                        7 - Detail
                                    </p></li><li><p>
                                        8 - Layout
                                    </p></li><li><p>
                                        9 - Calculation
                                    </p></li></ul></div><p>
</p>
<p>
                            Use the exact needed values. Using ranges are not recommended due to possible future value extensions.
                        </p>
</td></tr>
</table>

<a id="GLOB_PREVIEW_MODE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_PREVIEW_MODE</b></td><td>type of current preview (view dependent, do not use in parameter/property scripts)</td></tr>
<tr><td colspan="2">
<p>
</p><div><ul><li><p>
                                        0 - None
                                    </p></li><li><p>
                                        1 - Dialog
                                    </p></li><li><p>
                                        2 - Listing
                                    </p></li><li><p>
                                        3 - Favorite saving
                                    </p></li></ul></div><p>
</p>
<p>
                            Use the exact needed values. Using ranges are not recommended due to possible future value extensions.
                        </p>
</td></tr>
</table>

<a id="GLOB_FEEDBACK_MODE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_FEEDBACK_MODE</b></td><td>indicates editing in progress (view dependent, do not use in parameter/property scripts)</td></tr>
<tr><td colspan="2">
<p>
                            0 - off, 1 - editing feedback mode
                        </p>
</td></tr>
</table>

<a id="GLOB_SEO_TOOL_MODE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_SEO_TOOL_MODE</b></td><td>indicates solid element operations in progress (view dependent, do not use in parameter/property scripts)</td></tr>
<tr><td colspan="2">
<p>
                            0 - off, 1 - solid element operations mode
                        </p>
</td></tr>
</table>

<a id="GLOB_DIAGNOSTICS_MODE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_DIAGNOSTICS_MODE</b></td><td>Library Developer (59) menu command for GDL diagnostics</td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
<p>
                            0 - off, 1 - on
                        </p>
<p>
                            Use in scripts as a conditional statement to visualize debug content of library parts. 
                        </p>
</td></tr>
</table>

<a id="GLOB_SCALE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_SCALE</b></td><td>drawing scale (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>100</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            according to the current window
                        </p>
</td></tr>
</table>

<a id="GLOB_DRAWING_BGD_PEN_gdlglobal"></a>

<table>
<tr><td><b>GLOB_DRAWING_BGD_PEN</b></td><td>pen of the drawing background color (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>19</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            the best matching (printable) pen from the current palette to the background color of the current window
                        </p>
</td></tr>
</table>

<a id="GLOB_FILL_INDEX_SOLID_gdlglobal"></a>

<table>
<tr><td><b>GLOB_FILL_INDEX_SOLID</b></td><td>index of fill type "Solid" according to the template (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>16</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            contains the applied index of the fill type "Solid"
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="GLOB_FILL_INDEX_BACKGROUND_gdlglobal"></a>

<table>
<tr><td><b>GLOB_FILL_INDEX_BACKGROUND</b></td><td>index of fill type "Background" according to the template (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>16</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            contains the applied index of the fill type "Background"
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="GLOB_NORTH_DIR_gdlglobal"></a>

<table>
<tr><td><b>GLOB_NORTH_DIR</b></td><td>project North direction (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>90</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            relative to the default project coordinate system according to the settings made in the Project Location dialog
                        </p>
</td></tr>
</table>

<a id="GLOB_PROJECT_LONGITUDE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_PROJECT_LONGITUDE</b></td><td>project longitude (project dependent, do not use in parameter script)</td></tr>
<tr><td><b>GLOB_PROJECT_LATITUDE</b></td><td>project latitude (project dependent, do not use in parameter script)</td></tr>
<tr><td><b>GLOB_PROJECT_ALTITUDE</b></td><td>project altitude (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            the geographical coordinates of the project origin according to the settings specified in the Project Location dialog
                        </p>
</td></tr>
</table>

<a id="GLOB_PROJECT_DATE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_PROJECT_DATE</b></td><td>project date (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>[0, 0, 0, 0, 0, 0]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            array of the following six values: 1 - year, 2 - month, 3 - day, 4 - hour, 5 - minute, 6 - second.
                            This variable contains the project's current date and is only set in the <span>EcoDesigner STAR</span><sup>®</sup> add-on (in other
                            cases all values are set to 0).
                            The value of this variable is modified by the add-on when running the solar analysis routines
                            to allow certain GDL objects (for example deciduous trees) to be represented differently
                            at different times of the year.
                        </p>
</td></tr>
</table>

<a id="GLOB_WORLD_ORIGO_OFFSET_X_gdlglobal"></a>

<table>
<tr><td><b>GLOB_WORLD_ORIGO_OFFSET_X</b></td><td> (project dependent, do not use in parameter script)</td></tr>
<tr><td><b>GLOB_WORLD_ORIGO_OFFSET_Y</b></td><td> (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            Position of the project origin relative to the world origin. See <a href="../example-usage-of-global-variables/#GLOB_WORLD_ORIGO_example">Illustrating the usage of the GLOB_WORLD_ORIGO_... globals</a>.
                        </p>
</td></tr>
</table>

<a id="GLOB_MODPAR_NAME_gdlglobal"></a>

<table>
<tr><td><b>GLOB_MODPAR_NAME</b></td><td>name of the last modified parameter</td></tr>
<tr><td colspan="2">
<p>
                            in the settings dialog or library part editor, including parameters modified through editable hotspots.
                        </p>
</td></tr>
</table>

<a id="GLOB_UI_BUTTON_ID_gdlglobal"></a>

<table>
<tr><td><b>GLOB_UI_BUTTON_ID</b></td><td>id of the button pushed on the UI page</td></tr>
<tr><td colspan="2">
<p>
                            or 0, if the last action was not the push of a button with id.
                        </p>
</td></tr>
</table>

<a id="GLOB_CUTPLANES_INFO_gdlglobal"></a>

<table>
<tr><td><b>GLOB_CUTPLANES_INFO</b></td><td> (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>[1.,, 3.0, -0.1, -0.1]</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            array of 4 length values: 1 - cutplane height, 2 - cutplane top level, 3 - cutplane bottom level, 4 - absolute display limit,
                            in the library part’s local coordinate system. See details in Archicad Set Floor Plan Cutplane dialog.
                        </p>
</td></tr>
</table>

<a id="GLOB_STRUCTURE_DISPLAY_gdlglobal"></a>

<table>
<tr><td><b>GLOB_STRUCTURE_DISPLAY</b></td><td>structure display detail (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            informs about the partial structure display option settings (integer):
                            0 - entire structure, 1 - core only, 2 - without finishes
                        </p>
</td></tr>
</table>

<a id="GLOB_ISSUE_SCHEME_gdlglobal"></a>

<table>
<tr><td><b>GLOB_ISSUE_SCHEME</b></td><td> list of custom data defined in the Issue Scheme</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>-</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            Available in all context. 2-row string array, containing the names of fields defined in the Issue Scheme (first row), with the corresponding GUIDs (second row).
                            The first five columns are fixed: Revision ID, Issue ID, Issue Name, Issue Date, Issued by.
                        </p>
<p>
                            For example:
                        </p>
<div><table><colgroup><col/><col/><col/><col/><col/><col/><col/><col/></colgroup><thead><tr><th>Revision ID</th><th>Issue ID</th><th>Issue Name</th><th>Issue Date</th><th>Issued By</th><th>Recipient</th><th>Status</th><th>...</th></tr></thead><tbody><tr><td>{RevIdGUID}</td><td>{IssueIdGUID}</td><td>{IssueNameGUID}</td><td>{IssueDateGUID}</td><td>{IssuedByGUID}</td><td>{Custom1GUID}</td><td>{Custom2GUID}</td><td> </td></tr></tbody></table></div>
</td></tr>
</table>

<a id="LAYOUT_REVISION_HISTORY_gdlglobal"></a>

<table>
<tr><td><b>LAYOUT_REVISION_HISTORY</b></td><td> list of the current Layout's Revision History</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>-</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            Available in Layout context only. String array, containing 1 row per Revision, in the same structure as GLOB_ISSUE_SCHEME.
                            The first five columns are fixed: Revision ID, Issue ID, Issue Name, Issue Date, Issued by.
                        </p>
<p>
                            For example:
                        </p>
<div><table><colgroup><col/><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>01</td><td>1</td><td>First Issue</td><td>2013-06-30</td><td>user1</td><td>Everyone</td><td>SD</td><td>...</td></tr><tr><td>02</td><td>3</td><td>General Update</td><td>2013-07-31</td><td>user2</td><td>Mechanical</td><td>DD</td><td> </td></tr><tr><td>03</td><td>5</td><td>Structural Update</td><td>2013-08-31</td><td>user1</td><td>Structural</td><td>DD</td><td> </td></tr><tr><td>...</td><td> </td><td> </td><td> </td><td> </td><td> </td><td> </td><td> </td></tr></tbody></table></div>
</td></tr>
</table>

<a id="GLOB_CHANGE_SCHEME_gdlglobal"></a>

<table>
<tr><td><b>GLOB_CHANGE_SCHEME</b></td><td> list of custom data defined in the Change Scheme</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>-</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            Available in all context. 2-row string array, containing the names of fields defined in the Change Scheme (first row), with the corresponding GUIDs (second row).
                            The first five columns are fixed: Revision ID, Change ID, Change Name, Last Modified Date, Last Modified by.
                        </p>
<p>
                            For example:
                        </p>
<div><table><colgroup><col/><col/><col/><col/><col/><col/><col/><col/></colgroup><thead><tr><th>Revision ID</th><th>Change ID</th><th>Change Description</th><th>Last Modified</th><th>Last Modified By</th><th>Created by</th><th>Approved by</th><th>...</th></tr></thead><tbody><tr><td>{RevIdGUID}</td><td>{ChIdGUID}</td><td>{ChDescGUID}</td><td>{ModiTimeGUID}</td><td>{ModiByGUID}</td><td>{Custom1GUID}</td><td>{Custom2GUID}</td><td> </td></tr></tbody></table></div>
</td></tr>
</table>

<a id="LAYOUT_CHANGE_HISTORY_gdlglobal"></a>

<table>
<tr><td><b>LAYOUT_CHANGE_HISTORY</b></td><td> list of all the Changes appearing in the current Layout's Revision History</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>-</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            Available in Layout context only. String array, containing 1 row per Change, in the same structure as GLOB_CHANGE_SCHEME.
                            The first five columns are fixed: Revision ID, Change ID, Change Name, Last Modified Date, Last Modified by.
                        </p>
<p>
                            For example:
                        </p>
<div><table><colgroup><col/><col/><col/><col/><col/><col/><col/><col/></colgroup><tbody><tr><td>2</td><td>Ch-13</td><td>Kitchen</td><td>2013-07-13</td><td>user1</td><td>Architect 1</td><td>Lead Architect 1</td><td>...</td></tr><tr><td>2</td><td>Ch-15</td><td>Ventillation</td><td>2013-07-16</td><td>user2</td><td>Architect 2</td><td>Lead Architect 1</td><td> </td></tr><tr><td>3</td><td>Ch-18</td><td>Structural Col.</td><td>2013-08-03</td><td>user2</td><td>Architect 1</td><td>Lead Architect 2</td><td> </td></tr><tr><td>3</td><td>Ch-19</td><td>Truss Sections</td><td>2013-08-12</td><td>user1</td><td>Architect 3</td><td>Lead Architect 2</td><td> </td></tr><tr><td>B</td><td>Ch-23</td><td>Door Numbering</td><td>2013-10-01</td><td>user3</td><td>Architect 2</td><td>Lead Architect 1</td><td> </td></tr><tr><td>...</td><td> </td><td> </td><td> </td><td> </td><td> </td><td> </td><td> </td></tr></tbody></table></div>
</td></tr>
</table>

<a id="LAYOUT_CURRENTREVISION_OPEN_gdlglobal"></a>

<table>
<tr><td><b>LAYOUT_CURRENTREVISION_OPEN</b></td><td>Work in Progress state of the current Layout (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            Available in Layout context only.
                            0 - current Layout has no open Revision, 1 - current Layout has an open Revision (it is a Work in Progress Layout)
                        </p>
</td></tr>
</table>
