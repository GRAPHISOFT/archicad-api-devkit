---
title: New GDL Features in Archicad 22
old_url: https://gdl.graphisoft.com/new-features-guide/new-gdl-features-in-archicad-22/
wp_id: 4158
---

# New GDL Features in Archicad 22

As usual, ARCHICAD 22 comes with a lot of changes and developments concerning the GDL language.  
We highly recommend taking a good look at the new information before creating a new GDL library part, or updating existing ones.

### Curtain Wall

#### Curtain Wall Model View Options in GDL

ARCHICAD provides a whole new set of global variables to support automatic representation of the Curtain Wall sub-elements based on MVO, see [Curtain Wall component Globals section.](../reference-guide/curtain-wall-parameters-available-for-listing-and-labels.md)

- [GLOB_MVO_CWFRAME_DETLEVEL](../reference-guide/curtain-wall-component-parameters.md#GLOB_MVO_CWFRAME_DETLEVEL_gdlglobal): detail level of frames
- [GLOB_MVO_CWPANEL_DETLEVEL](../reference-guide/curtain-wall-component-parameters.md#GLOB_MVO_CWPANEL_DETLEVEL_gdlglobal): detail level of panels
- [GLOB_MVO_CWJUNCT_DETLEVEL](../reference-guide/curtain-wall-component-parameters.md#GLOB_MVO_CWJUNCT_DETLEVEL_gdlglobal): detail level of junctions
- [GLOB_MVO_CWACC_DETLEVEL](../reference-guide/curtain-wall-component-parameters.md#GLOB_MVO_CWACC_DETLEVEL_gdlglobal): detail level of accessories

![](../../assets/img/CW_MVO_Detlevel_UI.png)  
To control whether the ARCHICAD creates the schematic model for curtain wall frames and panels, the new [AC_AutoSchematicModel](../reference-guide/fix-named-optional-parameters.md#AC_AutoSchematicModel_gdlglobal) fix named optional parameter has been introduced. In order to create a schematic curtain wall panel bounded by the frame axes in GDL, new [ac_frameAxisCoords[][2]](../reference-guide/fix-named-optional-parameters.md#ac_frameAxisCoords_gdlglobal) fix named optional parameter has been added.

#### Curtain Wall Frame Type handling

ARCHICAD provides different handling methods for curtain wall frames regarding the ARCHICAD Dialog User Interface and the symbolic representation of the frames. The [ac_iCWFrameType](../reference-guide/fix-named-optional-parameters.md#ac_iCWFrameType_gdlglobal) and [ac_bButtGlazedFrame](../reference-guide/fix-named-optional-parameters.md#ac_bButtGlazedFrame_gdlglobal) fix named optional parameters determine the type of the frame.  
In profiled curtain wall frames the frame and cap bounding sizes can be handled by ARCHICAD. The existence of [ac_beamProfileID](../reference-guide/stair-component-parameters.md#ac_beamProfileID_gdlglobal) and the new [ac_capProfileID](../reference-guide/fix-named-optional-parameters.md#ac_capProfileID_gdlglobal) fix named optional parameters determines the calculation of the frame sizes.

#### New Curtain Wall Frame size handling method

The curtain wall frame sizes can be defined in GDL and can be provided by ARCHICAD. A whole new set of fix named optional parameters has been introduced to support this method – [see Curtain Wall Parameters set and read by ARCHICAD section](../reference-guide/fix-named-optional-parameters.md#CWParamsSetAndRead_section).  
The new [ac_frameOffsetSide](../reference-guide/fix-named-optional-parameters.md#ac_frameOffsetSide_gdlglobal) fix named optional parameter affects the sizes of the curtain wall panels. It determines the position for ARCHICAD on the centerline of the curtain wall panels from where their clamp depth is calculated.

#### New Curtain Wall Frame attribute handling

The attributes of the symbolic representation of the curtain wall frames are defined by new fix named optional GDL parameters, [see Curtain Wall Frame parameters read by ARCHICAD section](../reference-guide/fix-named-optional-parameters.md#CWParamsFrameRead_section).

#### New Curtain Wall Frame cutting parameters

ARCHICAD provides cutting planes and polylines for the top and bottom cut of the curtain wall frames. The new [CWFRAME_TOP_CUTTYPE](../reference-guide/curtain-wall-frame-parameters.md#CWFRAME_TOP_CUTTYPE_gdlglobal) and [CWFRAME_BOTTOM_CUTTYPE](../reference-guide/curtain-wall-frame-parameters.md#CWFRAME_BOTTOM_CUTTYPE_gdlglobal) global variables define the recommended cutting method for the top and bottom cut of the frames, further global variables contain the necessary geometric data for the cutting polygon or plane – [see Curtain Wall Frame 3D variables section](../reference-guide/curtain-wall-frame-parameters.md#CWFrame3DGlobals_section).

### Text handling in Annotation elements

The unification of text handling options has been completed for ARCHICAD 22, so the following functions are now available for all annotation type GDL objects via fix named optional parameters:

- font type ([AC_TextFont_1](../reference-guide/fix-named-optional-parameters.md#AC_TextFont_1_gdlglobal))
- font size ([AC_TextSize_1](../reference-guide/fix-named-optional-parameters.md#AC_TextSize_1_gdlglobal))
- text style B/I/U/T ([AC_TextStyle_1](../reference-guide/fix-named-optional-parameters.md#AC_TextStyle_1_gdlglobal))
- text pen ([AC_TextPen_1](../reference-guide/fix-named-optional-parameters.md#AC_TextPen1_gdlglobal))
- alignment ([AC_TextAlignment_1](../reference-guide/fix-named-optional-parameters.md#AC_TextAlignment_1_gdlglobal))
- line spacing ([AC_TextLeading_1](../reference-guide/fix-named-optional-parameters.md#AC_TextLeading_1_gdlglobal))
- character width factor ([AC_TextCharWidthFactor_1](../reference-guide/fix-named-optional-parameters.md#AC_TextCharWidthFactor_1_gdlglobal))
- character space factor ([AC_TextCharSpaceFactor_1](../reference-guide/fix-named-optional-parameters.md#AC_TextCharSpaceFactor_1_gdlglobal))

These options are now collected on a separate default panel of the Settings Dialog in annotation tools (Section/Elevation/Interior Elevation/Story Level markers, Detail/Worksheet/Change markers, Zones, Labels, Grid element – limited set), with the possibility to lock or hide any of them via the GDL object’s parameter script, for unused functions.  
For details such as compatibility and parameter values, visit the section called [Parameters for Text Handling](../reference-guide/fix-named-optional-parameters.md#TextHandlingACParameters_section).  
From now on, [ROOM_LSIZE](../reference-guide/fix-named-optional-parameters.md#ROOM_LSIZE_gdlglobal) is considered deprecated in zones: use [AC_TextStyle_1](../reference-guide/fix-named-optional-parameters.md#AC_TextStyle_1_gdlglobal) instead. See [Deprecated Zone Stamp parameters section](../reference-guide/fix-named-optional-parameters.md#DeprecatedACParameters_section) for more.

### Label globals and fix named optional parameters

To support the unified Text handling throughout ARCHICAD, labels had to change as well.  
The previously available text handling label global variables are considered deprecated from now on (and only kept for compatibility reasons), and the uniform fix named optional parameters have been introduced instead.  
Moreso, except for a few items, most label format global variables are now turned into fix named parameters, supporting lock/hide functions.  
Just a teaser:

- Text handling parameters
- Pointer parameters
- new Label Orientation for symbol labels, just like in Text/Autotext Labels ([AC_LabelOrientation](../reference-guide/fix-named-optional-parameters.md#AC_LabelOrientation_gdlglobal)), supporting nominal rotation angles
- Fixed Angle and Optimize Position are also became available for symbol labels (not available for GDL, automatic ARCHICAD functions)

See [Parameters for Labels section](../reference-guide/fix-named-optional-parameters.md#LabelACParameters_section) for the whole feature set, and don’t forget to check out the [Deprecated Label Global Variables section](../reference-guide/deprecated-global-variables.md#DepricatedLabelGlobals_section).

### New User Interface commands

- Extend the reach of [LOCK/HIDEPARAMETER](../reference-guide/the-parameter-script.md#LOCK_gdlcommand) by setting up the new compatibility option called “Enable hide/lock of specific fix named optional parameters”.
- Create pushcheck buttons with icons, matching the style of ARCHICAD interface items in GDL with [UI_PICT_PUSHCHECKBUTTON](../reference-guide/the-user-interface-script.md#UI_PICT_PUSHCHECKBUTTON_gdlcommand). Simple syntax, unlike [UI_INFIELD](../reference-guide/the-user-interface-script.md#UI_INFIELD_gdlcommand) methods. ![](../../assets/img/ui_pict_pushcheckbutton_example.png)
- To add individually positioned radiobuttons with icon to a GDL interface, use [UI_PICT_RADIOBUTTON](../reference-guide/the-user-interface-script.md#UI_PICT_RADIOBUTTON_gdlcommand). ![](../../assets/img/ui_pict_radiobutton_example.png)
- An exact copy of the ARCHICAD Text Style buttons are added to GDL: see [UI_TEXTSTYLE_INFIELD](../reference-guide/the-user-interface-script.md#UI_TEXTSTYLE_INFIELD_gdlcommand). All B/I/U/T icons and tooltips are channeled from the program itself, making separate localization of the control unnecessary. ![](../../assets/img/ui_textstyle_infield_example.png)

### Stair and Railing parameter and global variable updates

Extensions for existing functions:

- [GLOB_MVO_STAIR_FLOOR_PLAN_COMP](../reference-guide/stair-component-parameters.md#GLOB_MVO_STAIR_FLOOR_PLAN_COMP_gdlglobal): new flag for monolithic structure visibility.
- [STAIR2D_BREAKMARK_GEOM](../reference-guide/stair-2d-variables-available-for-floor-plan-representation.md#STAIR2D_BREAKMARK_GEOM_gdlglobal): breakmark polyline node updated with start-end extensions.
- [STAIR_STRUCTURE_GEOMETRY](../reference-guide/stair-3d-variables-available-for-3d-representation-and.md#STAIR_STRUCTURE_GEOMETRY_gdlglobal): new base-points are added to support cantilevered structure, tread-riser data.

New global variables:

- Complete new set for Stair Monolithic Structure Data: see [Stair structure 2D variables – Monolithic Structure section](../reference-guide/stair-component-parameters.md#StairMonoStruct2DGlobals_section).
- New set for Stair fine-tuning: [STAIR_START_WITH_RISER](../reference-guide/stair-2d-variables-available-for-floor-plan-representation.md#STAIR_START_WITH_RISER_gdlglobal), [STAIR_TREAD_EXIST](../reference-guide/stair-2d-variables-available-for-floor-plan-representation.md#STAIR_TREAD_EXIST_gdlglobal), [STAIR_RISER_EXIST](../reference-guide/stair-2d-variables-available-for-floor-plan-representation.md#STAIR_RISER_EXIST_gdlglobal), [STAIR_NOSING_EXIST](../reference-guide/stair-component-parameters.md#STAIR_TREAD_NOSING_gdlglobal) – see [General 2D related variables section](../reference-guide/stair-component-parameters.md#Stair2DGlobals_section).
- [RAIL_DISCONNECTED_CUTS](../reference-guide/railing-component-parameters.md#RAIL_DISCONNECTED_CUTS_gdlglobal): orientation definition of end surface in case of disconnected railing connections.

New fix named optional parameters:

- [ac_RiserPosition](../reference-guide/stair-component-parameters.md#ac_RiserPosition_gdlglobal)
- [ac_treadClassifications](../reference-guide/stair-component-parameters.md#ac_treadClassifications_gdlglobal)
- [ac_stairStructureWidth](../reference-guide/stair-component-parameters.md#ac_stairStructureWidth_gdlglobal)
- [ac_stairStructureThickness](../reference-guide/stair-component-parameters.md#ac_stairStructureThickness_gdlglobal)

Check out [Stair Parameters set/read by ARCHICAD section](../reference-guide/stair-component-parameters.md#StairParamsSetAndReadbyAC_section), and [Stair Parameters set by ARCHICAD](../reference-guide/stair-component-parameters.md#StairParamsSetbyAC_section) section for exact details.

### Command updates and extended versions

- [STR{2}](../reference-guide/functions.md#STR2_gdlcommand): decimeter (dm) is now supported in formats (also available in Project Preferences/Calculation Units and Rules)
- [SWEEPGROUP{5}](../reference-guide/solid-geometry-commands.md#SWEEPGROUP5_keyword_2.7.11.28.16.1): new version allowing in-line defined surface parameters
- [NEWPARAMETER](../reference-guide/the-backward-migration-script.md#NEWPARAMETER_gdlcommand): extended to support BuildingMaterial and Profile type migration

### New global variables, changes

Starting form ARCHICAD 22, project dependent global variables are enabled in Property scripts. However, the exclusion from Parameter script stays in effect. Please, refer to each global for the exact environmental information.

Template-dependent Solid and Background fill indexes are now made “constant”:

- [GLOB_FILL_INDEX_SOLID](../reference-guide/general-environment-information.md#GLOB_FILL_INDEX_SOLID_gdlglobal): contains the index of Solid Fill according to the current template/attribute set
- [GLOB_FILL_INDEX_BACKGROUND](../reference-guide/general-environment-information.md#GLOB_FILL_INDEX_BACKGROUND_gdlglobal): contains the index of Background Fill according to the current template/attribute set

Detail/Worksheet/Change markers – head rotation data is extended:

- [MARKER_HEAD_ROT_MODE](../reference-guide/marker-parameters-detail-worksheet-and-change-markers.md#MARKER_HEAD_ROT_MODE_gdlglobal): channels information about the function “Marker Angle: Fixed Angle to Screen/Fixed Angle to Model” ![](../../assets/img/MARKER_HEAD_ROT_MODE.png)
- [MARKER_HEAD_ANGLE](../reference-guide/marker-parameters-detail-worksheet-and-change-markers.md#MARKER_HEAD_ANGLE_gdlglobal): marker head symbol rotation data for GDL symbol part of the marker ![](../../assets/img/MARKER_HEAD_ANGLE.png)

Wall flip on reference line state is now available for labels through [WALL_FLIPPED](../reference-guide/wall-parameters-available-for-doors-windows-listing-and.md#WALL_FLIPPED_gdlglobal) variable.

Beam elevation data is added to support all beam geometries, including profiled ones:

- [BEAM_ELEVATION_TOP](../reference-guide/beam-parameters-available-for-listing-and-labels-only.md#BEAM_ELEVATION_TOP_gdlglobal): calculated elevation of the topmost point of the beam geometry
- [BEAM_ELEVATION_BOTTOM](../reference-guide/beam-parameters-available-for-listing-and-labels-only.md#BEAM_ELEVATION_BOTTOM_gdlglobal): calculated elevation of the lowest point of the beam geometry

### Detail level in Model View Options

No new GDL options are connected to this feature, but we think it is important to let you GDL developers know:  
all library parts shipped with ARCHICAD are now act upon the detail level settings of the Model View Options dialog, in the following categories: Stair/Railing, Curtain Wall, Doors-Windows-Skylights, Objects and Lamps.  
The available detail levels may vary depending on the category.  
In case of custom made objects, please consider adding different 2D symbols and 3D models for the supported detail levels according to the object category.  
Please note the following:

- custom objects/stair-railing libparts/curtain wall doors-windows/lamps shipped through BIMcomponents should not rely on the built-in MVO library objects, but have a custom MVO library part included specially for them to set common detail levels.
- in case the above list is not shipped through BIMcomponents, and is to be used parallel to the official library, go ahead and use [LIBRARYGLOBAL](../reference-guide/functions.md#LIBRARYGLOBAL_gdlcommand) request to check on the built-in MVO settings.
