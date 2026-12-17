---
title: "Global Variables"
docbook_id: GlobalVariables_section
---

# Global Variables

The global variables make it possible to store special values of the model.
This allows you to access geometric information about the environment of the GDL macro.
For example, you can access the wall parameters when defining a window which has to fit into the wall.
Global variables are not stacked during macro calls.

For doors, windows, labels and property library parts there is one more possibility to communicate with Archicad through fix named,
optional parameters. These parameters, if present on the library part’s parameter list, are set by Archicad.
See the list of fix named parameters and more details in [the section called “Fix named optional parameters”](fix-named-optional-parameters.md).

## Script compatibility

**View or project dependent global variables should not be used in parameter scripts** (or master scripts run as parameter script)
to avoid the parameter script run occasions and the resulting parameter values becoming context dependent, inconsistent within the planfile.

Compatibility up to Archicad 19: Such globals accidentally used in parameter script generate GDL warnings.

Compatibility starting from Archicad 20: Such globals used in parameter script generate GDL warnings, and will contain a static default value only (type-matching).

Compatibility starting from Archicad 22: View dependent global variables should not be used in property scripts (or master scripts run as property script). Such instances will cause warnings in scripts. However, project dependant variables are enabled in property script most cases.

For compatibility details, check out the global variable descriptions. Script type restrictions apply where indicated.

**Legend**

<table><colgroup><col/><col/></colgroup><tbody><tr><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td>works without restriction</td></tr><tr><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td>works (with additional warning)</td></tr><tr><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td><td>contains dummy default value (with additional warning)</td></tr></tbody></table>

## Story information

<a id="GLOB_HSTORY_ELEV_gdlglobal"></a>

<table>
<tr><td><b>GLOB_HSTORY_ELEV</b></td><td>elevation of the home story (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            home story is the one the object is placed on
                        </p>
</td></tr>
</table>

<a id="GLOB_HSTORY_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>GLOB_HSTORY_HEIGHT</b></td><td>height of the home story (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>3.1</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            home story is the one the object is placed on
                        </p>
</td></tr>
</table>

<a id="GLOB_CSTORY_ELEV_gdlglobal"></a>

<table>
<tr><td><b>GLOB_CSTORY_ELEV</b></td><td>elevation of the current story (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>0.0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            current story is the one currently shown in the Floor Plan window
                        </p>
</td></tr>
</table>

<a id="GLOB_CSTORY_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>GLOB_CSTORY_HEIGHT</b></td><td>height of the current story (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>3.1</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            current story is the one currently shown in the Floor Plan window
                        </p>
</td></tr>
</table>

<a id="GLOB_CH_STORY_DIST_gdlglobal"></a>

<table>
<tr><td><b>GLOB_CH_STORY_DIST</b></td><td>relative position of the current story to the home story (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>0.0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            current story is the one currently shown in the Floor Plan window
                        </p>
</td></tr>
</table>

## Fly-through information

<a id="GLOB_FRAME_NR_gdlglobal"></a>

<table>
<tr><td><b>GLOB_FRAME_NR</b></td><td>current frame number in animation (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>-1</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only for animation, -1 for still images
                        </p>
</td></tr>
</table>

<a id="GLOB_FIRST_FRAME_gdlglobal"></a>

<table>
<tr><td><b>GLOB_FIRST_FRAME</b></td><td>first frame index in fly-through (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only for animation, 0 for still images
                        </p>
</td></tr>
</table>

<a id="GLOB_LAST_FRAME_gdlglobal"></a>

<table>
<tr><td><b>GLOB_LAST_FRAME</b></td><td>last frame index in fly-through (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only for animation, 0 for still images
                        </p>
</td></tr>
</table>

<a id="GLOB_EYEPOS_X_gdlglobal"></a>

<table>
<tr><td><b>GLOB_EYEPOS_X</b></td><td>current camera position (x) (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>-5.0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only in perspective projection for both animation and still images
                        </p>
</td></tr>
</table>

<a id="GLOB_EYEPOS_Y_gdlglobal"></a>

<table>
<tr><td><b>GLOB_EYEPOS_Y</b></td><td>current camera position (y) (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>-5.0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only in perspective projection for both animation and still images
                        </p>
</td></tr>
</table>

<a id="GLOB_EYEPOS_Z_gdlglobal"></a>

<table>
<tr><td><b>GLOB_EYEPOS_Z</b></td><td>current camera position (z) (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>1.7</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only in perspective projection for both animation and still images
                        </p>
</td></tr>
</table>

<a id="GLOB_TARGPOS_X_gdlglobal"></a>

<table>
<tr><td><b>GLOB_TARGPOS_X</b></td><td>current target position (x) (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0.0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only in perspective projection for both animation and still images
                        </p>
</td></tr>
</table>

<a id="GLOB_TARGPOS_Y_gdlglobal"></a>

<table>
<tr><td><b>GLOB_TARGPOS_Y</b></td><td>current target position (y) (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0.0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only in perspective projection for both animation and still images
                        </p>
</td></tr>
</table>

<a id="GLOB_TARGPOS_Z_gdlglobal"></a>

<table>
<tr><td><b>GLOB_TARGPOS_Z</b></td><td>current target position (z) (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>1.7</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            valid only in perspective projection for both animation and still images
                        </p>
</td></tr>
</table>

<a id="GLOB_SUN_AZIMUTH_gdlglobal"></a>

<table>
<tr><td><b>GLOB_SUN_AZIMUTH</b></td><td>sun azimuth (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>240</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            according to the settings in the Sun... dialog box
                        </p>
</td></tr>
</table>

<a id="GLOB_SUN_ALTITUDE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_SUN_ALTITUDE</b></td><td>sun altitude (project dependent, do not use in parameter script)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>35</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            according to the settings in the Sun... dialog box
                        </p>
</td></tr>
</table>

## General element parameters

<a id="GLOB_LAYER_gdlglobal"></a>

<table>
<tr><td><b>GLOB_LAYER</b></td><td>layer of the element</td></tr>
<tr><td colspan="2">
<p>
                            name of the layer the element is assigned to
                        </p>
</td></tr>
</table>

<a id="GLOB_ID_gdlglobal"></a>

<table>
<tr><td><b>GLOB_ID</b></td><td>user ID of the element</td></tr>
<tr><td colspan="2">
<p>
                            ID as set in the settings dialog box
                        </p>
</td></tr>
</table>

<a id="GLOB_INTGUID_gdlglobal"></a>

<table>
<tr><td><b>GLOB_INTGUID</b></td><td>internal GUID of the element</td></tr>
<tr><td colspan="2">
<p>
                            the internal GUID generated by the program (cannot be controlled by the user)
                        </p>
</td></tr>
</table>

<a id="GLOB_ELEVATION_gdlglobal"></a>

<table>
<tr><td><b>GLOB_ELEVATION</b></td><td>base elevation of the element</td></tr>
<tr><td colspan="2">
<div><ul><li><p>
                                    door/window objects: sill height, according to current settings
                                </p></li><li><p>
                                    slab: the elevation of the chosen reference plane of the slab, according to settings
                                </p></li><li><p>
                                    wall/wall end: the elevation of the bottom of the wall (a profiled wall's reference line elevation can be different, depending on the profile origin)
                                </p></li><li><p>
                                    other elements/objects: the base elevation, according to settings
                                </p></li></ul></div>
</td></tr>
</table>

<a id="GLOB_ELEM_TYPE_gdlglobal"></a>

<table>
<tr><td><b>GLOB_ELEM_TYPE</b></td><td>element type, for labels and property objects contains the type of the parent element</td></tr>
<tr><td colspan="2">
<p>
                            0 - none (individual label), 1 - object, 2 - lamp, 3 - window, 4 - door, 5 - wall,
                            6 - column, 7 - slab, 8 - roof, 9 - fill, 10 - mesh, 11 - zone,
                            12 - beam, 13 - curtain wall, 14 - curtain wall frame, 15 - curtain wall panel, 16 - curtain wall junction,
                            17 - curtain wall accessory, 18 - shell, 19 - skylight, 20 - morph,
                            21 - stair, 22 - stair tread, 23 - stair riser, 24 - stair structure, 25 - railing, 26 - opening,
                            27 - column segment, 28 - beam segment.
                        </p>
</td></tr>
</table>

## Object, Lamp, Door, Window, Wall End, Skylight parameters

<a id="SYMB_LINETYPE_gdlglobal"></a>

<table>
<tr><td><b>SYMB_LINETYPE</b></td><td>line type of the library part</td></tr>
<tr><td colspan="2">
<p>
                            applied as the default line type of the 2D symbol
                        </p>
</td></tr>
</table>

<a id="SYMB_FILL_gdlglobal"></a>

<table>
<tr><td><b>SYMB_FILL</b></td><td>fill type of the library part</td></tr>
<tr><td colspan="2">
<p>
                            applied on cut surfaces of library parts in section/elevation windows
                        </p>
</td></tr>
</table>

<a id="SYMB_FILL_PEN_gdlglobal"></a>

<table>
<tr><td><b>SYMB_FILL_PEN</b></td><td>pen of the fill of the library part</td></tr>
<tr><td colspan="2">
<p>
                            applied on cut surfaces of library parts in section/elevation windows
                        </p>
</td></tr>
</table>

<a id="SYMB_FBGD_PEN_gdlglobal"></a>

<table>
<tr><td><b>SYMB_FBGD_PEN</b></td><td>pen of the background of the fill of the library part</td></tr>
<tr><td colspan="2">
<p>
                            applied on cut surfaces of library parts in section/elevation windows
                        </p>
</td></tr>
</table>

<a id="SYMB_SECT_PEN_gdlglobal"></a>

<table>
<tr><td><b>SYMB_SECT_PEN</b></td><td>pen of the library part in section</td></tr>
<tr><td colspan="2">
<p>
                            applied on contours of cut surfaces of library parts in section/elevation windows
                        </p>
</td></tr>
</table>

<a id="SYMB_ROTANGLE_gdlglobal"></a>

<table>
<tr><td><b>SYMB_ROTANGLE</b></td><td>rotation angle of the library part</td></tr>
<tr><td colspan="2">
<p>
                            numeric rotation from within the settings dialog is performed around the current anchor point
                        </p>
</td></tr>
</table>

<a id="SYMB_MIRRORED_gdlglobal"></a>

<table>
<tr><td><b>SYMB_MIRRORED</b></td><td>library part mirrored</td></tr>
<tr><td colspan="2">
<p>
                            0-no, 1-yes (mirroring is performed around the current anchor point.)
                            Always 0 for wall ends,
                            except when the origin of the local coordinate system is in a non-rectangular vertex of a trapezoidal wall’s polygon.
                        </p>
<p>
                            The mirrored state of a hotlink is not included, library parts in a module receive their mirrored state relative to the module (as in the original plan the module was saved from).
                        </p>
</td></tr>
</table>

## Object, Lamp, Door, Window, Wall End, Skylight, MEP routing parameters

<a id="SYMB_VIEW_PEN_gdlglobal"></a>

<table>
<tr><td><b>SYMB_VIEW_PEN</b></td><td>default pen of the library part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Project dependent for MEP routing elements (containing MEP system settings), do not use in parameter script.</span>
</p>
<p>
                            Applied on all edges in 3D window and on edges on view in section/elevation windows, and applied as the default pen of the 2D symbol
                        </p>
</td></tr>
</table>

<a id="SYMB_MAT_gdlglobal"></a>

<table>
<tr><td><b>SYMB_MAT</b></td><td>default surface attribute index of the library part</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Project dependent for MEP routing elements (containing MEP system settings), do not use in parameter script.</span>
</p>
</td></tr>
</table>

<a id="SYMB_POS_X_gdlglobal"></a>

<table>
<tr><td><b>SYMB_POS_X</b></td><td>position of the library part (x)</td></tr>
<tr><td colspan="2">
<p>
                            relative to the project origin (excluding door, window and wall end: relative to the startpoint of the including wall)
                        </p>
</td></tr>
</table>

<a id="SYMB_POS_Y_gdlglobal"></a>

<table>
<tr><td><b>SYMB_POS_Y</b></td><td>position of the library part (y)</td></tr>
<tr><td colspan="2">
<p>
                            relative to the project origin (excluding door, window and wall end: relative to the startpoint of the including wall)
                            Note: see <a href="../doors-and-windows/">the section called “Doors and Windows”</a> for orientation of Y and Z axes
                        </p>
</td></tr>
</table>

<a id="SYMB_POS_Z_gdlglobal"></a>

<table>
<tr><td><b>SYMB_POS_Z</b></td><td>position of the library part (z)</td></tr>
<tr><td colspan="2">
<p>
                            relative to the project origin (excluding door, window and wall end: relative to the startpoint of the including wall)
                            Note: see <a href="../doors-and-windows/">the section called “Doors and Windows”</a> for orientation of Y and Z axes
                        </p>
</td></tr>
</table>

## Object, Lamp, Door, Window, Wall End, Skylight, Curtain Wall Accessory parameters - available for listing and labels only

<a id="SYMB_A_SIZE_gdlglobal"></a>

<table>
<tr><td><b>SYMB_A_SIZE</b></td><td>nominal length/width of library part</td></tr>
<tr><td colspan="2">
<p>
                            length of object/lamp, width of window/door (fixed parameter), width of accessory
                        </p>
</td></tr>
</table>

<a id="SYMB_B_SIZE_gdlglobal"></a>

<table>
<tr><td><b>SYMB_B_SIZE</b></td><td>nominal width/height of library parts</td></tr>
<tr><td colspan="2">
<p>
                            width of object/lamp, height of window/door (fixed parameter), height of accessory
                        </p>
</td></tr>
</table>

## Object, Lamp, Curtain Wall Accessory parameters - available for listing and labels only

<a id="SYMB_Z_SIZE_gdlglobal"></a>

<table>
<tr><td><b>SYMB_Z_SIZE</b></td><td>nominal height/length of the library part</td></tr>
<tr><td colspan="2">
<p>
                            length of accessory or if a user parameter is named in zzyzx format then it will be used for nominal height, otherwise 0
                        </p>
</td></tr>
</table>

## Object parameters

<a id="SYMB_POS_FROM_SURVEY_POINT_gdlglobal"></a>

<table>
<tr><td><b>SYMB_POS_FROM_SURVEY_POINT</b></td><td>dictionary, position of the library part transformed into the Survey Point's coordinate system</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>{ 0, 0, 0 }</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            Calculated coordinates of the object's position relative to the Survey Point of the project.
                            Applied for objects placed on the floor plan or 3D model window, otherwise it is initialized to zero vector.
                        </p>
<p>
<span>Compatibility: introduced in Archicad 25.</span>
</p>
<pre>{
    "x": 0.0,
    "y": 0.0,
    "z": 0.0
}</pre>
</td></tr>
</table>

## Window, Door parameters - available for listing and labels only

<a id="WIDO_RSIDE_WIDTH_gdlglobal"></a>

<table>
<tr><td><b>WIDO_RSIDE_WIDTH</b></td><td>window/door opening width on the reveal side</td></tr>
</table>

<a id="WIDO_OPRSIDE_WIDTH_gdlglobal"></a>

<table>
<tr><td><b>WIDO_OPRSIDE_WIDTH</b></td><td>window/door opening width on the side opposite to the reveal side</td></tr>
</table>

<a id="WIDO_RSIDE_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>WIDO_RSIDE_HEIGHT</b></td><td>window/door opening height on the reveal side</td></tr>
</table>

<a id="WIDO_OPRSIDE_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>WIDO_OPRSIDE_HEIGHT</b></td><td>window/door opening height on the side opposite to the reveal side</td></tr>
</table>

<a id="WIDO_RSIDE_SURF_gdlglobal"></a>

<table>
<tr><td><b>WIDO_RSIDE_SURF</b></td><td>window/door opening surface area on the reveal side</td></tr>
</table>

<a id="WIDO_OPRSIDE_SURF_gdlglobal"></a>

<table>
<tr><td><b>WIDO_OPRSIDE_SURF</b></td><td>window/door opening surface area on the side opposite to the reveal side</td></tr>
</table>

<a id="WIDO_N_RSIDE_WIDTH_gdlglobal"></a>

<table>
<tr><td><b>WIDO_N_RSIDE_WIDTH</b></td><td>nominal window/door opening width on the reveal side</td></tr>
</table>

<a id="WIDO_N_OPRSIDE_WIDTH_gdlglobal"></a>

<table>
<tr><td><b>WIDO_N_OPRSIDE_WIDTH</b></td><td>nominal window/door opening width on the side opposite to the reveal side</td></tr>
</table>

<a id="WIDO_N_RSIDE_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>WIDO_N_RSIDE_HEIGHT</b></td><td>nominal window/door opening height on the reveal side</td></tr>
</table>

<a id="WIDO_N_OPRSIDE_HEIGHT_gdlglobal"></a>

<table>
<tr><td><b>WIDO_N_OPRSIDE_HEIGHT</b></td><td>nominal window/door opening height on the side opposite to the reveal side</td></tr>
</table>

<a id="WIDO_N_RSIDE_SURF_gdlglobal"></a>

<table>
<tr><td><b>WIDO_N_RSIDE_SURF</b></td><td>nominal window/door opening surface on the reveal side</td></tr>
</table>

<a id="WIDO_N_OPRSIDE_SURF_gdlglobal"></a>

<table>
<tr><td><b>WIDO_N_OPRSIDE_SURF</b></td><td>nominal window/door opening surface on the side opposite to the reveal side</td></tr>
</table>

<a id="WIDO_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>WIDO_VOLUME</b></td><td>window/door opening volume</td></tr>
</table>

<a id="WIDO_GROSS_SURFACE_gdlglobal"></a>

<table>
<tr><td><b>WIDO_GROSS_SURFACE</b></td><td>window/door opening nominal surface area</td></tr>
</table>

<a id="WIDO_GROSS_VOLUME_gdlglobal"></a>

<table>
<tr><td><b>WIDO_GROSS_VOLUME</b></td><td>window/door opening nominal volume</td></tr>
</table>

## Lamp parameters - available for listing and labels only

<a id="LIGHT_ON_gdlglobal"></a>

<table>
<tr><td><b>LIGHT_ON</b></td><td>light is on</td></tr>
<tr><td colspan="2">
<p>
                            0-light is off, 1-light is on
                        </p>
</td></tr>
</table>

<a id="LIGHT_RED_gdlglobal"></a>

<table>
<tr><td><b>LIGHT_RED</b></td><td>red component of the light color</td></tr>
</table>

<a id="LIGHT_GREEN_gdlglobal"></a>

<table>
<tr><td><b>LIGHT_GREEN</b></td><td>green component of the light color</td></tr>
</table>

<a id="LIGHT_BLUE_gdlglobal"></a>

<table>
<tr><td><b>LIGHT_BLUE</b></td><td>blue component of the light color</td></tr>
</table>

<a id="LIGHT_INTENSITY_gdlglobal"></a>

<table>
<tr><td><b>LIGHT_INTENSITY</b></td><td>light intensity</td></tr>
</table>

## Curtain Wall Junction parameters - available for listing and labels only

<a id="CWJUNC_TYPE_gdlglobal"></a>

<table>
<tr><td><b>CWJUNC_TYPE</b></td><td>type of the junction</td></tr>
<tr><td colspan="2">
<p>
                            name of the GDL object
                        </p>
</td></tr>
</table>

## Curtain Wall Accessory parameters - available for listing and labels only

<a id="CWACC_TYPE_gdlglobal"></a>

<table>
<tr><td><b>CWACC_TYPE</b></td><td>type of the accessory</td></tr>
<tr><td colspan="2">
<p>
                            name of the GDL object
                        </p>
</td></tr>
</table>

## In this section

- [General environment information](general-environment-information.md)
- [Opening parameters - available for listing and labels only](opening-parameters-available-for-listing-and-labels-only.md)
- [Opening symbol parameters](opening-symbol-parameters.md)
- [Window, Door and Wall End parameters](window-door-and-wall-end-parameters.md)
- [Marker parameters (Detail, Worksheet and Change Markers)](marker-parameters-detail-worksheet-and-change-markers.md)
- [Label parameters](label-parameters.md)
- [Wall parameters - available for Doors/Windows, listing and labels](wall-parameters-available-for-doors-windows-listing-and.md)
- [Wall parameters - available for listing and labels only](wall-parameters-available-for-listing-and-labels-only.md)
- [Column parameters - available for listing and labels only](column-parameters-available-for-listing-and-labels-only.md)
- [Beam parameters - available for listing and labels only](beam-parameters-available-for-listing-and-labels-only.md)
- [Slab parameters - available for listing and labels only](slab-parameters-available-for-listing-and-labels-only.md)
- [Stair component parameters](stair-component-parameters.md)
- [Railing component parameters](railing-component-parameters.md)
- [Roof parameters - available for skylights, listing and labels](roof-parameters-available-for-skylights-listing-and-labels.md)
- [Roof parameters - available for listing and labels only](roof-parameters-available-for-listing-and-labels-only.md)
- [Fill parameters - available for listing and labels only](fill-parameters-available-for-listing-and-labels-only.md)
- [Mesh parameters - available for listing and labels only](mesh-parameters-available-for-listing-and-labels-only.md)
- [Curtain Wall component parameters](curtain-wall-component-parameters.md)
- [Curtain Wall parameters - available for listing and labels only](curtain-wall-parameters-available-for-listing-and-labels.md)
- [Curtain Wall Frame parameters](curtain-wall-frame-parameters.md)
- [Curtain Wall Panel variables](curtain-wall-panel-variables.md)
- [Curtain Wall Panel parameters - available for listing and labels only](curtain-wall-panel-parameters-available-for-listing-and.md)
- [Migration parameters - available for migration scripts only](migration-parameters-available-for-migration-scripts-only.md)
- [Skylight parameters - available for listing and labels only](skylight-parameters-available-for-listing-and-labels-only.md)
- [Common Parameters for Shells and Roofs - available for listing and labels only](common-parameters-for-shells-and-roofs-available-for.md)
- [Parameters for Morphs - available for listing and labels only](parameters-for-morphs-available-for-listing-and-labels-only.md)
- [Free users’ globals](free-users-globals.md)
- [Example usage of global variables](example-usage-of-global-variables.md)
- [Deprecated Global Variables](deprecated-global-variables.md)
