---
title: "REQUEST Options"
docbook_id: REQUESTOptions_section
---

# REQUEST Options

```
n = REQUEST (question_name, name_or_index, variable1 [, variable2, ...])
```

```
n = REQUEST{2} (question_name, name_or_index, name, variable1 [, variable2, ...])
```

```
n = REQUEST{3} (question_name, name, name_or_index_array, variable1 [, variable2, ...])
```

```
n = REQUEST{4} (question_name, name_or_index, index, name, variable1 [, variable2, ...])
```

The first parameter represents the question string while the second (or more) represents the object of the question (if it exists). The other parameters are variable names in which the return values (the answers) are stored.
The function’s return value is the number of the answer (in the case of a badly formulated question or a nonexistent name, the value will be 0).

Archicad identifies the order and number of the input parameters by either the version of the [`REQUEST`](functions.md#REQUEST_gdlcommand) command, or the exact name (as string constant) of the request option. This means that using the first or both of the following options is the safest:

- name of the request is always a constant string
- version is added to the command

## Request Parameter Script Compatibility

The use of most requests in parameter scripts (or master scripts run as parameter script) can result in unstable returned values, therefore should be avoided.

Compatibility up to Archicad 19: The use of most requests in parameter scripts (or master scripts run as parameter script) could result in unreliable returned values.

Compatibility starting from Archicad 20: the following applies in parameter script cases:

- the request expression will always have 0 as success return value
- the requested values will contain a type-matching default only (empty string or 0)

Using restricted requests in the parameter script will also generate GDL warnings starting from Archicad 19.

**To check the parameter script compatibility, refer to the tables below.**:

Legend:

<table><colgroup><col/><col/></colgroup><tbody><tr><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td>works without restriction</td></tr><tr><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td>works (with additional warning)</td></tr><tr><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td><td>does not work: expression returns 0, while containing dummy type-matching defaults in returned variables (empty string or 0) - with additional warning</td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#ANCESTRY_INFO_gdlrequest"><code>ANCESTRY_INFO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#ANGULAR_DIMENSION_gdlrequest"><code>ANGULAR_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#ANGULAR_LENGTH_DIMENSION_gdlrequest"><code>ANGULAR_LENGTH_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#AREA_DIMENSION_gdlrequest"><code>AREA_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#ASSOCEL_PROPERTIES_gdlrequest"><code>ASSOCEL_PROPERTIES</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#ASSOCLP_NAME_gdlrequest"><code>ASSOCLP_NAME</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#ASSOCLP_PARVALUE_gdlrequest"><code>ASSOCLP_PARVALUE</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#ASSOCLP_PARVALUE_WITH_DESCRIPTION_gdlrequest"><code>ASSOCLP_PARVALUE_WITH_DESCRIPTION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#AUTOTEXT_LIST_gdlrequest"><code>AUTOTEXT_LIST</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#BUILDING_MATERIAL_INFO_gdlrequest"><code>BUILDING_MATERIAL_INFO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#CALC_ANGLE_UNIT_gdlrequest"><code>CALC_ANGLE_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#CALC_AREA_UNIT_gdlrequest"><code>CALC_AREA_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#CALC_LENGTH_UNIT_gdlrequest"><code>CALC_LENGTH_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#CALC_VOLUME_UNIT_gdlrequest"><code>CALC_VOLUME_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#CLASS_OF_FILL_gdlrequest"><code>CLASS_OF_FILL</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#CLEAN_INTERSECTIONS_gdlrequest"><code>CLEAN_INTERSECTIONS</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#COMPONENT_PROJECTED_AREA_gdlrequest"><code>COMPONENT_PROJECTED_AREA</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#COMPONENT_VOLUME_gdlrequest"><code>COMPONENT_VOLUME</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#CONFIGURATION_NUMBER_gdlrequest"><code>CONFIGURATION_NUMBER</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#CONSTR_FILLS_DISPLAY_gdlrequest"><code>CONSTR_FILLS_DISPLAY</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#CUSTOM_AUTO_LABEL_gdlrequest"><code>CUSTOM_AUTO_LABEL</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#DATETIME_gdlrequest"><code>DATETIME</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr><tr><td><a href="#DOOR_SHOW_DIM_gdlrequest"><code>DOOR_SHOW_DIM</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#ELEVATION_DIMENSION_gdlrequest"><code>ELEVATION_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#FLOOR_PLAN_OPTION_gdlrequest"><code>FLOOR_PLAN_OPTION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#FONTNAMES_LIST_gdlrequest"><code>FONTNAMES_LIST</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#FULL_ID_OF_PARENT_gdlrequest"><code>FULL_ID_OF_PARENT</code></a></td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#GSID_INFO_gdlrequest"><code>GSID_INFO</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#HEIGHT_OF_STYLE_gdlrequest"><code>HEIGHT_OF_STYLE</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#HOME_STORY_gdlrequest"><code>HOME_STORY</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#HOME_STORY_OF_OPENING_gdlrequest"><code>HOME_STORY_OF_OPENING</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#HOMEDB_INFO_gdlrequest"><code>HOMEDB_INFO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#ID_OF_MAIN_gdlrequest"><code>ID_OF_MAIN</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#INTERNAL_ID_gdlrequest"><code>INTERNAL_ID</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#LAYOUT_LENGTH_UNIT_gdlrequest"><code>LAYOUT_LENGTH_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr><tr><td><a href="#LAYOUT_TEXT_SIZE_UNIT_gdlrequest"><code>LAYOUT_TEXT_SIZE_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#LEVEL_DIMENSION_gdlrequest"><code>LEVEL_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#LINEAR_DIMENSION_gdlrequest"><code>LINEAR_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#KEYNOTE_FOLDER_TREE_gdlrequest"><code>KEYNOTE_FOLDER_TREE</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#KEYNOTE_INFO_gdlrequest"><code>KEYNOTE_INFO</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#MATCHING_PROPERTIES_gdlrequest"><code>MATCHING_PROPERTIES</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#MATERIAL_INFO_gdlrequest"><code>MATERIAL_INFO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#MEP_PIPE_FLEXIBLE_SEGMENT_GEOMETRY_gdlrequest"><code>MEP_PIPE_FLEXIBLE_SEGMENT_GEOMETRY</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr><tr><td><a href="#MEP_ROUTE_ATTRIBUTES_gdlrequest"><code>MEP_ROUTE_ATTRIBUTES</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#MEP_ROUTE_INFO_gdlrequest"><code>MEP_ROUTE_INFO</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#MEP_VIEW_INFO_gdlrequest"><code>MEP_VIEW_INFO</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#MODEL_LENGTH_UNIT_gdlrequest"><code>MODEL_LENGTH_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr><tr><td><a href="#MODEL_TEXT_SIZE_UNIT_gdlrequest"><code>MODEL_TEXT_SIZE_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#NAME_OF_FILL_gdlrequest"><code>NAME_OF_FILL</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#NAME_OF_LINE_TYPE_gdlrequest"><code>NAME_OF_LINE_TYPE</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#NAME_OF_LISTED_gdlrequest"><code>NAME_OF_LISTED</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#NAME_OF_MACRO_gdlrequest"><code>NAME_OF_MACRO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#NAME_OF_MAIN_gdlrequest"><code>NAME_OF_MAIN</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#NAME_OF_MATERIAL_gdlrequest"><code>NAME_OF_MATERIAL</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#NAME_OF_PLAN_gdlrequest"><code>NAME_OF_PLAN</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#NAME_OF_PROGRAM_gdlrequest"><code>NAME_OF_PROGRAM</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#NAME_OF_STYLE_gdlrequest"><code>NAME_OF_STYLE</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#PEN_OF_RGB_gdlrequest"><code>PEN_OF_RGB</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#PROGRAM_INFO_gdlrequest"><code>PROGRAM_INFO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#PROPERTIES_OF_PARENT_gdlrequest"><code>PROPERTIES_OF_PARENT</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#PROPERTY_NAME_gdlrequest"><code>PROPERTY_NAME</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#PROPERTY_VALUE_OF_PARENT_gdlrequest"><code>PROPERTY_VALUE_OF_PARENT</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#RADIAL_DIMENSION_gdlrequest"><code>RADIAL_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#REFERENCE_LEVEL_DATA_gdlrequest"><code>REFERENCE_LEVEL_DATA</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#RGB_OF_MATERIAL_gdlrequest"><code>RGB_OF_MATERIAL</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#RGB_OF_PEN_gdlrequest"><code>RGB_OF_PEN</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#SILL_HEIGHT_DIMENSION_gdlrequest"><code>SILL_HEIGHT_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#STORY_gdlrequest"><code>STORY</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#STORY_INFO_gdlrequest"><code>STORY_INFO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#STYLE_INFO_gdlrequest"><code>STYLE_INFO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr><tr><td><a href="#SUM_WITH_ROUNDING_gdlrequest"><code>SUM_WITH_ROUNDING</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#TEXTBLOCK_INFO_gdlrequest"><code>TEXTBLOCK_INFO</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#VIEW_ROTANGLE_gdlrequest"><code>VIEW_ROTANGLE</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#VIEW_SUBTYPE_gdlrequest"><code>VIEW_SUBTYPE</code></a></td><td> - </td><td> - </td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#WINDOW_DOOR_DIMENSION_gdlrequest"><code>WINDOW_DOOR_DIMENSION</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#WINDOW_DOOR_SHOW_DIM_gdlrequest"><code>WINDOW_DOOR_SHOW_DIM</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#WINDOW_DOOR_ZONE_RELEV_gdlrequest"><code>WINDOW_DOOR_ZONE_RELEV</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr><tr><td><a href="#WINDOW_DOOR_ZONE_RELEV_OF_OWNER_gdlrequest"><code>WINDOW_DOOR_ZONE_RELEV_OF_OWNER</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr><tr><td><a href="#WINDOW_SHOW_DIM_gdlrequest"><code>WINDOW_SHOW_DIM</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#WORKING_ANGLE_UNIT_gdlrequest"><code>WORKING_ANGLE_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr><tr><td><a href="#WORKING_LENGTH_UNIT_gdlrequest"><code>WORKING_LENGTH_UNIT</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr></tbody></table>

<table><colgroup><col/><col/><col/><col/></colgroup><tbody><tr><td><span><strong>Compatibility in Parameter Script</strong></span></td><td><span><strong>Archicad 18</strong></span></td><td><span><strong>Archicad 19</strong></span></td><td><span><strong>Archicad 20 or later</strong></span></td></tr><tr><td><a href="#ZONE_CATEGORY_gdlrequest"><code>ZONE_CATEGORY</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#ZONE_COLUS_AREA_gdlrequest"><code>ZONE_COLUS_AREA</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div></td></tr><tr><td><a href="#ZONE_RELATIONS_gdlrequest"><code>ZONE_RELATIONS</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td></tr><tr><td><a href="#ZONE_RELATIONS_OF_OWNER_gdlrequest"><code>ZONE_RELATIONS_OF_OWNER</code></a></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td><td><div><img alt="" src="../../../assets/gdl-img/GDL_WarningIcon.svg"/></div></td></tr></tbody></table>

## Execution context requests

<a id="NAME_OF_PROGRAM_gdlrequest"></a>

### NAME_OF_PROGRAM

```
n = REQUEST("NAME_OF_PROGRAM", "", program_name)
```

Returns in the given variable the name of the program, e.g., "Archicad".
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

**Example:
Printing the name of the program**

```
n = REQUEST ("NAME_OF_PROGRAM", "", program_name)
PRINT program_name
```

<a id="PROGRAM_INFO_gdlrequest"></a>

### PROGRAM_INFO

```
n = REQUEST("PROGRAM_INFO", "", name[, version[, keySerialNumber[, isCommercial]]])
```

Returns information on the currently running program. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

`name:`name of the program

`version:`version number of the program

`keySerialNumber:`serial number of the keyplug

`isCommercial:`returns true if there is running a full (commercial) version of the program

<a id="CONFIGURATION_NUMBER_gdlrequest"></a>

### CONFIGURATION_NUMBER

```
n = REQUEST("CONFIGURATION_NUMBER", "", stConfigurationNumber)
```

Returns the configuration number (as string expression) assigned to the current Archicad license in case of soft license or hardware key. Returns empty string in case of Edu, Trial or Demo licenses. Each configuration number is unique and does not change.

Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 20.

<a id="GSID_INFO_gdlrequest"></a>

### GSID_INFO

```
n = REQUEST("GSID_INFO", "", userId, organizationIds)
```

Returns, in the given variables, information (as string expressions) on the currently logged-in user.
The function return value is the number of successfully retrieved values, or 0 if an error occurred.

`userId:`unique user Id of the currently logged-in user. Always retrieved if there is a logged-in user.

`organizationIds:`organization Id strings array, can be empty.

Expression returns 0 and contains dummy return values (empty strings) if used in parameter script, creating an additional warning.

Compatibility: introduced in Archicad 26.

<a id="NAME_OF_MACRO_gdlrequest"></a>

### NAME_OF_MACRO

```
n = REQUEST("NAME_OF_MACRO", "", my_name)
```

`my_name:`
Returns the name of the macro (if it doesn’t exist, empty string).

<a id="NAME_OF_MAIN_gdlrequest"></a>

### NAME_OF_MAIN

```
n = REQUEST("NAME_OF_MAIN", "", main_name)
```

`main_name:`
Returns the name of the caller library part (if it doesn’t exist, empty string).

<a id="ID_OF_MAIN_gdlrequest"></a>

### ID_OF_MAIN

```
n = REQUEST("ID_OF_MAIN", "", id_string)
```

For library parts placed on the floor plan,
returns the identifier set in the tool’s settings dialog box in the id_string variable (otherwise empty string).
Not working on annotation elements (e.g. Label, D/W Marker, Zone Stamp).
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="FULL_ID_OF_PARENT_gdlrequest"></a>

### FULL_ID_OF_PARENT

```
n = REQUEST("FULL_ID_OF_PARENT", "", id_string)
```

For annotation elements linked or hotlinked on the floor plan,
returns all identifiers (Master ID) of the linked modules and the parent library parts’
identifier set in the tool’s settings dialog box in the id_string variable (otherwise empty string).
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="NAME_OF_PLAN_gdlrequest"></a>

### NAME_OF_PLAN

```
n = REQUEST("NAME_OF_PLAN", "", name)
```

Returns in the given variable the name of the current project. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="CUSTOM_AUTO_LABEL_gdlrequest"></a>

### CUSTOM_AUTO_LABEL

```
n = REQUEST("CUSTOM_AUTO_LABEL", "", name)
```

Returns in the name variable the name of the custom auto label of the library part or an empty string if it does not exist.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="ANCESTRY_INFO_gdlrequest"></a>

### ANCESTRY_INFO

```
n = REQUEST("ANCESTRY_INFO", expr, name [, guid,
            parent_name1, parent_guid1,
            ...
            parent_namen, parent_guidn)
```

Ancestry information on a library part.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

`expr:`Select queried library part

`0:`returns in the given variables the name and the globally unique identifier of the library part containing this request function.
Optionally the function returns the names and globally unique identifiers of the parents of the library part (parent_namei, parent_guidi).
If the parent templates are not loaded their names will be empty strings.

`1:`returns information on the library part replaced by the template containing this function.
In this case if the template is not actually replacing, no values are returned.

The return value of the request is the number of successfully retrieved values.

**Example:**

```
DIM strings[]
n = REQUEST ("ANCESTRY_INFO", 1, name, guid, strings)
IF n > 2 THEN
    ! data of replaced library part
    TEXT2 0, -1, "replacing: " + name + ' ' + guid
    ! parents
    l = -2
    FOR i = 1 TO n - 2 STEP 2
        TEXT2 0, l, strings [i]
        l = l - 1
    NEXT i
ENDIF
```

<a id="HOMEDB_INFO_gdlrequest"></a>

### HOMEDB_INFO

```
n = REQUEST("HOMEDB_INFO", "", homeDBIntId, homeDBUserId, homeDBName, homeContext)
```

Returns in the given variables the internal ID (integer),
the user ID and name (strings) of the home database (where the library part containing this request was placed).

`homeContext:`the contents of `homeDBIntId, homeDBUserId, homeDBName` depend on the home database

`1:`placed on the floor plan: the story internal ID, index as a string and name

`2:`placed on a section: the section internal ID, reference ID and name

`3:`placed on a detail: the detail internal ID, reference ID and name

`4:`placed on a master layout: the layout internal ID, empty string and name

`5:`placed on a layout: the layout internal ID, number and name

For labels the returned data refers to the labeled element.
The collected data can be used to uniquely identify elements in different Archicad databases of a plan file.
Causes warning if used in parameter script.

## Run environment requests

<a id="AUTOTEXT_LIST_gdlrequest"></a>

### AUTOTEXT_LIST

```
n = REQUEST("AUTOTEXT_LIST", "", autoTextListArray)
```

Returns one AUTOTEXT array of the autotexts used in the project with the following triplets ["ID", "Category", "Name"].
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning. Can be used only in UI script.
The ID is stored in the parameter via the `UI_CUSTOM_POPUP...` commands.

Contains all autotexts from Project Info and Autotext Dialog (Text tool - Insert Autotext).

Compatibility: introduced in Archicad 20.

**Example:**

```
DIM autoTextListArray[]
n = REQUEST ("AUTOTEXT_LIST", "", autoTextListArray)
! autoTextListArray =   [ID1, CategoryName1, TextName1,
!                        ID2, CategoryName2, TextName2,
!                        ...
!                        IDn, CategoryNamen, TextNamen]
```

<a id="FONTNAMES_LIST_gdlrequest"></a>

### FONTNAMES_LIST

```
n = REQUEST("FONTNAMES_LIST", "", fontnames)
```

Returns in the given variables the fontnames available on the current computer (with character codes included).
This list (or any part of this list) can be used in a VALUES command to set up a fontname popup.
The function return value is the number of successfully retrieved values, 0 if an error occurred.

**Example:**

```
dim fontnames[]
n = REQUEST ("FONTNAMES_LIST", "", fontnames)
VALUES "f" fontnames, CUSTOM
```

This form of [the VALUES command](the-parameter-script.md#VALUES_gdlcommand) assembles a fontnames pop-up
for the simple string-typed parameter "f". The "fontnames" variable contains the possible fontnames
(with character codes included) which can be set manually or using [the "FONTNAMES_LIST" REQUEST](#FONTNAMES_LIST_gdlrequest).
The CUSTOM keyword is necessary for the correct handling of missing fonts on other platforms/computers:
if it is specified, a fontname set on another platform/computer missing in the current environment will be preserved
in the parameter settings as a custom value
(otherwise, due to the implementation of [the VALUES command](the-parameter-script.md#VALUES_gdlcommand),
a missing string popup value in the parameter settings will be replaced with the first current string value).
It is recommended to include this function in the ARCHICAD_Library_Master file.

## Associated library part requests

<a id="ASSOCLP_PARVALUE_gdlrequest"></a>

### ASSOCLP_PARVALUE

```
n = REQUEST("ASSOCLP_PARVALUE", expr, name_or_index, type, flags, dim1, dim2, p_values)
```

Returns information in the given variables on the library part parameter with which the library part containing this request is associated.
Can be used in property objects, labels and marker objects.

The function return value is the number of successfully retrieved values, 0 if the specified parameter does not exist or an error occurred.

`expr:`the request’s object, associated library part parameter name or index expression.

`name_or_index:`
returns the index or the name of the parameter, depending on the previous expression type
(returns index if a parameter name, name if the index is specified).

`type:`parameter type, possible values:

`1:`boolean

`2:`integer

`3:`real number

`4:`string

`5:`length

`6:`angle

`7:`line

`8:`material

`9:`fill

`10:`pen color

`11:`light switch

`12:`rgb color

`13:`light intensity

`14:`separator

`15:`title

`16:`building material

`17:`profile Compatibility: introduced in Archicad 23

`flags:`

`flags = j<sub>1</sub> + 2*j<sub>2</sub> + 64*j<sub>7</sub> + 128*j<sub>8</sub>`, where each j can be 0 or 1.

`j<sub>1</sub>:`child/indented in parameter list

`j<sub>2</sub>:`with bold text in parameter list

`j<sub>7</sub>:`disabled (locked in all contexts)

`j<sub>8</sub>:`hidden in the parameter list

`dim1, dim2:`dim1 is the number of rows, dim2 the number of columns.

`dim1 = 0, dim2 = 0:`simple, scalar value

`dim1 > 0, dim2 = 0:`one dimensional array

`dim1 > 0, dim2 > 0:`two dimensional array

```
If dim2 > 0, then dim1 > 0.
```

`p_values:`
returns the parameter value or array of values. The array elements are returned successively,
row by row as a one dimensional array, independently of the dimensions of the variable specified to store it.
If the variable is not a dynamic array, there are as many elements stored as there is room for
(for a simple variable only one, the first element). If values is a two dimensional dynamic array, all elements are stored in the first row.

<a id="ASSOCLP_PARVALUE_WITH_DESCRIPTION_gdlrequest"></a>

### ASSOCLP_PARVALUE_WITH_DESCRIPTION

```
n = REQUEST("ASSOCLP_PARVALUE_WITH_DESCRIPTION", expr, name_or_index, type,
            flags, dim1, dim2, p_values_and_descriptions)
```

Works the same as [`ASSOCLP_PARVALUE`](#ASSOCLP_PARVALUE_gdlrequest), except instead p_values:

`p_values_and_descriptions:`
returns the parameter value followed by the parameter description string
(as specified at [the VALUES command](the-parameter-script.md#VALUES_gdlcommand) command) or an array of these pairs.
For string type parameters the description string is always empty.
The array element - array element description string pairs are returned successively,
row by row as a one dimensional array, independently of the dimensions of the variable specified to store it.
If the variable is not a dynamic array, there are as many elements stored as there is room for
(for a simple variable only one, the first element). If values is a two dimensional dynamic array, all elements are stored in the first row.

<a id="ASSOCLP_NAME_gdlrequest"></a>

### ASSOCLP_NAME

```
n = REQUEST("ASSOCLP_NAME", "", name)
```

Returns in the given variable the name of the library part associated with the label or marker object.
For elements (Walls, Slabs, etc.) the name is an empty string.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

## Story requests

<a id="REFERENCE_LEVEL_DATA_gdlrequest"></a>

### REFERENCE_LEVEL_DATA

```
n = REQUEST("REFERENCE_LEVEL_DATA", "", name1, elev1, name2, elev2,
            name3, elev3, name4, elev4)
```

Returns in the given variables the names and elevations of the reference levels as set in the Options/Project Preferences/Reference Levels dialog.
The function return value is the number of successfully retrieved values, 0 if an error occurred.

<a id="STORY_gdlrequest"></a>

### STORY

```
n = REQUEST("STORY", "", index, story_name)
```

Returns in the index and story_name variables the index and the name of the current story. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="HOME_STORY_gdlrequest"></a>

### HOME_STORY

```
n = REQUEST("HOME_STORY", "", index, story_name)
```

Returns in the index and story_name variables the index and the name of the home story.

<a id="HOME_STORY_OF_OPENING_gdlrequest"></a>

### HOME_STORY_OF_OPENING

```
n = REQUEST("HOME_STORY_OF_OPENING", "", index, story_name)
```

Returns the index and the name of the home story of the opening in the index and story_name variables.
The home story is the first story, where the opening is visible.
Can be used in scripts of doors, windows, wallends, corner windows and skylights, and in the script of their labels and markers.
Causes warning if used in parameter script.

<a id="STORY_INFO_gdlrequest"></a>

### STORY_INFO

```
n = REQUEST("STORY_INFO", expr, nStories,
            index1, name1, elev1, height1 [,
            index2, name2, ...])
```

Returns the story information in the given variables: number of stories and story index, name, elevation, height to next successively.

`expr:`Selects which stories to request

`a story index:`only the number of stories and the information on the specified story is returned.

`"":`information on all stories is requested.

The return value of the function is the number of successfully retrieved values.

**Example:**

```
DIM t[]
n = REQUEST ("STORY_INFO", "", nr, t)
FOR i = 1 TO nr
    nr = STR ("%.0m", t [4 * (i - 1) + 1])
    name = t [4 * (i - 1) + 2]
    elevation = STR ("%m", t [4 * (i - 1) + 3])
    height = STR ("%m", t [4 * (i - 1) + 4])
    TEXT2 0, -i, nr + "," + name + "," + elevation + "," + height
NEXT i
```

## Zone requests

<a id="ZONE_CATEGORY_gdlrequest"></a>

### ZONE_CATEGORY

```
n = REQUEST("ZONE_CATEGORY", "", name, code)
```

For zones, returns the name and the code string of the current zone category.

<a id="ZONE_RELATIONS_gdlrequest"></a>

### ZONE_RELATIONS

```
n = REQUEST("ZONE_RELATIONS", "",
            category_name, code, name, number
            [, category_name2, code2, name2, number2])
```

Returns in the given variables the zone category name and code and the name and number of the zone
where the library part containing this request is located. For doors and windows, there can be a maximum of two zones.
The return value of the request is the number of successfully retrieved values (0 if the library part is not inside any zone).

<a id="ZONE_RELATIONS_OF_OWNER_gdlrequest"></a>

### ZONE_RELATIONS_OF_OWNER

```
n = REQUEST("ZONE_RELATIONS_OF_OWNER", "",
            category_name, code, name, number
            [, category_name2, code2, name2, number2])
```

Returns in the given variables the category name & code and the zone name & number of the zone
where the owner of the object is located. So, it is meaningful, if the library part has owner (door-window labels and door-window markers, etc.).
In case of a door label, its owner is the door. For doors and windows, there can be a maximum of two related zones.
The return value of the request is the number of successfully retrieved values
(0 if the object has no owner, or its owner is not inside any zone).
Causes warning if used in parameter script.

<a id="WINDOW_DOOR_ZONE_RELEV_gdlrequest"></a>

### WINDOW_DOOR_ZONE_RELEV

```
n = REQUEST("WINDOW_DOOR_ZONE_RELEV", "", out_direction)
```

Effective only for Doors and Windows. Use it as complement to [the "ZONE_RELATIONS" REQUEST](#ZONE_RELATIONS_gdlrequest).

`out_direction:`Returned Door/Window opening direction

`1:`is in that of the first room identified by [the "ZONE_RELATIONS" REQUEST](#ZONE_RELATIONS_gdlrequest).

`2:`is towards the second room or there is only one room and the opening direction is to the outside.

<a id="WINDOW_DOOR_ZONE_RELEV_OF_OWNER_gdlrequest"></a>

### WINDOW_DOOR_ZONE_RELEV_OF_OWNER

```
n = REQUEST("WINDOW_DOOR_ZONE_RELEV_OF_OWNER", "", out_direction)
```

Effective only if the library part’s parent is a door or a window (markers, labels).
Use it as a complement to [the "ZONE_RELATIONS_OF_OWNER" REQUEST](#ZONE_RELATIONS_OF_OWNER_gdlrequest).

`out_direction:`Returned Door/Window opening direction

`1:`is in that of the first room identified by [the "ZONE_RELATIONS_OF_OWNER" REQUEST](#ZONE_RELATIONS_OF_OWNER_gdlrequest).

`2:`is towards the second room or there is only one room and the opening direction is to the outside.

Causes warning if used in parameter script.

## MEP requests

<a id="MEP_ROUTE_ATTRIBUTES_gdlrequest"></a>

### MEP_ROUTE_ATTRIBUTES

```
n = REQUEST("MEP_ROUTE_ATTRIBUTES", InputAttributes, MEPRouteAttributes)
```

Returns attributes specific to the MEP routing tool. Can be used only in MEP routing. Expression returns 0 and contains dummy return values (empty dictionary) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 27. The floorPlanAndSection and overheadLine parameters were introduced in Archicad 28. The floorPlanAndSection.symbolicLoD value was introduced in Archicad 29. In Archicad 30 the level of detail was split into six values.

`InputAttributes:`(dictionary) should be an empty, predefined dictionary.

`MEPRouteAttributes:`(dictionary) containing the following keys:

`.penContour:`(integer) pen index of contour

`.surface:`(integer) surface index of element

`.symbolFill.type:`(integer) fill type index of symbol fill

`.symbolFill.pen:`(integer) fill pen index of symbol fill

`.symbolFill.bgPen:`(integer) fill background pen index of symbol fill

`.centerLine.bShow:`(boolean) centerline visibility setting

`.centerLine.linetype:`(integer) line type index of centerline

`.centerLine.pen:`(integer) pen index of centerline

`.insulation.surface:`(integer) surface index of insulation

`.floorPlanAndSection.cutPlanePosition:`(integer) cut plane position value: 1 - At Upper Display Limit, 2 - By View Settings

`.floorPlanAndSection.floorPlanDisplay:`(integer) floor plan display value: 1 - Projected, 2 - Projected with Overhead, 3 - Symbolic

`.floorPlanAndSection.showProjection:`(integer) show projection value: 1 - To Floor Plan Range, 2 - To Absolute Display Limit, 3 - Entire Element

`.floorPlanAndSection.symbolicLoD:`(integer - deprecated from Archicad 30) symbolic floor plan display representation's level of detail: 1 - Center line only, 2 - Center line + Outlines, 3 - Center line + Outlines + Insulation

`.floorPlanAndSection.ductRouteLoD:`(integer) floor plan display representation's level of detail for Duct Routes: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.ductAcessoriesLoD:`(integer) floor plan display representation's level of detail for Duct Accessories: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.pipeRouteLoD:`(integer) floor plan display representation's level of detail for Pipe Routes: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.pipeAcessoriesLoD:`(integer) floor plan display representation's level of detail for Pipe Accessories: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.cableCarrierLoD:`(integer) floor plan display representation's level of detail for Cable Carrier Routes: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.equipmentLoD:`(integer) floor plan display representation's level of detail for Equipments: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.overheadLine.linetype:`(integer) line type index of overhead line

`.overheadLine.pen:`(integer) pen index of overhead line

**Example:**

```
DICT InputAttributes, MEPRouteAttributes
n = REQUEST ("MEP_ROUTE_ATTRIBUTES", InputAttributes, MEPRouteAttributes)
```

<a id="MEP_ROUTE_INFO_gdlrequest"></a>

### MEP_ROUTE_INFO

```
n = REQUEST("MEP_ROUTE_INFO", InputParameters, MEPRouteInfo)
```

Returns geometrical data specific to the MEP routing tool. Can be used only in MEP routing. Expression returns 0 and contains dummy return values (empty dictionary) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 29.

`InputParameters:`(dictionary)

`.elemType:`(integer) MEP element type. Segment = 1, Bend = 2, Transition = 3, Branch = 4

`MEPRouteInfo:`(dictionary) containing the following keys:

`.portData:`(array) descriptors of ports

`.portData[n].position:`(dictionary) position of the port

`.portData[n].position.x:`(float)

`.portData[n].position.y:`(float)

`.portData[n].position.z:`(float)

`.portData[n].directionVector:`(dictionary) unitvector pointing away from the port

`.portData[n].directionVector.ux:`(float)

`.portData[n].directionVector.uy:`(float)

`.portData[n].directionVector.uz:`(float)

`.portData[n].widthVector:`(dictionary) unitvector pointing sideways of the port

`.portData[n].widthVector.ux:`(float)

`.portData[n].widthVector.uy:`(float)

`.portData[n].widthVector.uz:`(float)

`.portData[n].width:`(float) width of the port

`.portData[n].height:`(float) height of the port

`.portData[n].wallThickness:`(float) wall thickness of the port

`.portData[n].flangeSize:`(float) size of the flange

`.portData[n].depth:`(float) depth of the connector

`.portData[n].length:`(float) length of the port

`.portData[n].isConnected:`(boolean) True if connected to any other port

`.portData[n].class:`(integer) Duct = 1, Pipe = 2, CableCarrier = 3

`.portData[n].gender:`(integer) Unisex = 0, Male = 1, Female = 2

`.portData[n].shape:`(integer) Rectangular = 1, Circular = 2, Oval = 3, UShape = 4

`.portData[n].visibility:`(boolean) True if port is visible

`.portData[n].style:`(integer) NoConnector = 1, Flanged = 2, Overlap = 3

`.position:`(dictionary) position of the element within the local coordinate system

`.position.x:`(float)

`.position.y:`(float)

`.position.z:`(float)

`.directionVector:`(dictionary) unitvector determining the direction of the element

`.directionVector.ux:`(float)

`.directionVector.uy:`(float)

`.directionVector.uz:`(float)

`.widthVector:`(dictionary) unitvector pointing to the side of the element

`.widthVector.ux:`(float)

`.widthVector.uy:`(float)

`.widthVector.uz:`(float)

`.numberConnections:`(integer) number of the element's ports

`.hasInsulation:`(boolean) element has insulation

`.insulationThickness:`(float) insulation thickness

`.straightLength:`(float) length of the element (Only filled for Segment and Transition elements)

`.transitionOffsetY:`(float) offset of the second port along the width axis (Only filled for Transition elements)

`.transitionOffsetZ:`(float) offset of the second port along the height axis (Only filled for Transition elements)

`.bendAngle:`(float) angle of bend (Only filled for Bend elements)

`.bendRadius:`(float) radius of bend (Only filled for Bend elements)

`.branchAngle:`(float) angle of branch (Only filled for tee elements)

`.branchOffset:`(float) offset of the branch, measured from its first port (Only filled for tee elements)

**Example:**

```
DICT InputParameters, MEPRouteInfo
n = REQUEST ("MEP_ROUTE_INFO", InputParameters, MEPRouteInfo)
```

<a id="MEP_PIPE_FLEXIBLE_SEGMENT_GEOMETRY_gdlrequest"></a>

### MEP_PIPE_FLEXIBLE_SEGMENT_GEOMETRY

```
n = REQUEST("MEP_PIPE_FLEXIBLE_SEGMENT_GEOMETRY", InputParameters, FlexibleSegmentGeometry)
```

Returns the points and vectors describing the Flexible Pipe's geometry. Can be used only in Flexible Pipe. Expression returns 0 and contains dummy return values (empty dictionary) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 28.

`InputParameters:`(dictionary)

`.resolution:`(integer) segmentation resolution for the spline

`FlexibleSegmentGeometry:`(dictionary)

`.controlPoints:`(array) coordinates of control points

`.controlPoints[n].x:`(float)

`.controlPoints[n].y:`(float)

`.controlPoints[n].z:`(float)

`.flexSegmentCoords:`(array) coordinates of segmented points

`.flexSegmentCoords[n].x:`(float)

`.flexSegmentCoords[n].y:`(float)

`.flexSegmentCoords[n].z:`(float)

`.normals:`(array) normal vectors for each segmented point (x axis of the local coordinate system)

`.normals[n].x:`(float)

`.normals[n].y:`(float)

`.normals[n].z:`(float)

`.tangents:`(array) direction vectors for each segmented point (y axis of the local coordinate system)

`.tangents[n].x:`(float)

`.tangents[n].y:`(float)

`.tangents[n].z:`(float)

**Example:**

```
DICT InputParameters, FlexibleSegmentGeometry
n = REQUEST ("MEP_PIPE_FLEXIBLE_SEGMENT_GEOMETRY", InputParameters, FlexibleSegmentGeometry)
```

<a id="MEP_VIEW_INFO_gdlrequest"></a>

### MEP_VIEW_INFO

```
n = REQUEST("MEP_VIEW_INFO", InputParameters, MEPViewInfo)
```

Returns the MEP information related to the current view. Expression returns 0 and contains dummy return values (empty dictionary) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 29. In Archicad 30 the level of detail was split into six values.

`InputParameters:`(dictionary)

`MEPViewInfo:`(dictionary)

`.floorPlanRepresentationMode:`(integer) floor plan representation mode for MEP elements according to the MVO: 1 - Projected, 2 - Symbolic

`.floorPlanAndSection.symbolicLoD:`(integer - deprecated from Archicad 30) symbolic floor plan display representation's level of detail: 1 - Center line only, 2 - Center line + Outlines, 3 - Center line + Outlines + Insulation

`.floorPlanAndSection.ductRouteLoD:`(integer) floor plan display representation's level of detail for Duct Routes: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.ductAcessoriesLoD:`(integer) floor plan display representation's level of detail for Duct Accessories: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.pipeRouteLoD:`(integer) floor plan display representation's level of detail for Pipe Routes: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.pipeAcessoriesLoD:`(integer) floor plan display representation's level of detail for Pipe Accessories: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.cableCarrierLoD:`(integer) floor plan display representation's level of detail for Cable Carrier Routes: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

`.floorPlanAndSection.equipmentLoD:`(integer) floor plan display representation's level of detail for Equipments: 1 - Schematic, 2 - Simplified, 3 - Detailed, 4 - Projected

**Example:**

```
DICT InputParameters, MEPViewInfo
n = REQUEST ("MEP_VIEW_INFO", InputParameters, MEPViewInfo)
```

## Dimension formatting requests

With the following requests, you can learn the dimension formats set in the Options > Project Preferences > Dimensions and Calculation Units & Rules dialog boxes.
These requests return a format string that can be used as the first parameter in the [`STR{2}`](functions.md#STR2_gdlcommand) function.

<a id="LINEAR_DIMENSION_gdlrequest"></a>

### LINEAR_DIMENSION

```
n = REQUEST("LINEAR_DIMENSION", "", format_string)
```

<a id="ANGULAR_DIMENSION_gdlrequest"></a>

### ANGULAR_DIMENSION

```
n = REQUEST("ANGULAR_DIMENSION", "", format_string)
```

Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="ANGULAR_LENGTH_DIMENSION_gdlrequest"></a>

### ANGULAR_LENGTH_DIMENSION

```
n = REQUEST("ANGULAR_LENGTH_DIMENSION", "", format_string)
```

Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="RADIAL_DIMENSION_gdlrequest"></a>

### RADIAL_DIMENSION

```
n = REQUEST("RADIAL_DIMENSION", "", format_string)
```

Causes warning if used in parameter script.

<a id="LEVEL_DIMENSION_gdlrequest"></a>

### LEVEL_DIMENSION

```
n = REQUEST("LEVEL_DIMENSION", "", format_string)
```

Causes warning if used in parameter script.

<a id="ELEVATION_DIMENSION_gdlrequest"></a>

### ELEVATION_DIMENSION

```
n = REQUEST("ELEVATION_DIMENSION", "", format_string)
```

Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="WINDOW_DOOR_DIMENSION_gdlrequest"></a>

### WINDOW_DOOR_DIMENSION

```
n = REQUEST("WINDOW_DOOR_DIMENSION", "", format_string)
```

<a id="SILL_HEIGHT_DIMENSION_gdlrequest"></a>

### SILL_HEIGHT_DIMENSION

```
n = REQUEST("SILL_HEIGHT_DIMENSION", "", format_string)
```

<a id="AREA_DIMENSION_gdlrequest"></a>

### AREA_DIMENSION

```
n = REQUEST("AREA_DIMENSION", "", format_string)
```

<a id="CALC_LENGTH_UNIT_gdlrequest"></a>

### CALC_LENGTH_UNIT

```
n = REQUEST("CALC_LENGTH_UNIT", "", format_string)
```

<a id="CALC_AREA_UNIT_gdlrequest"></a>

### CALC_AREA_UNIT

```
n = REQUEST("CALC_AREA_UNIT", "", format_string)
```

Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="CALC_VOLUME_UNIT_gdlrequest"></a>

### CALC_VOLUME_UNIT

```
n = REQUEST("CALC_VOLUME_UNIT", "", format_string)
```

<a id="CALC_ANGLE_UNIT_gdlrequest"></a>

### CALC_ANGLE_UNIT

```
n = REQUEST("CALC_ANGLE_UNIT", "", format_string)
```

Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

**Example:**

```
format = ""
num = 60.55
n = REQUEST ("ANGULAR_DIMENSION", "",format) !"%.2dd"
TEXT2 0, 0, STR (format, num) !60.55
```

<a id="SUM_WITH_ROUNDING_gdlrequest"></a>

### SUM_WITH_ROUNDING

```
n = REQUEST{3}("SUM_WITH_ROUNDING", req_name, addends_array, result)
```

Returns the sum of the numbers in `addends_array`, with rounding according to the "Calculate Totals by" project preference.
This preference can be found in Options > Project Preferences > Calculation Rules.

Possible project preference settings:

- "Displayed values": the request will first round the addends according to `req_name`, and then sum them.
- "Exact values": the request will simply sum the addends.

Causes warning if used in parameter script.

Compatibility: introduced in Archicad 20.

**Return values:**

- 0, if `req_name` is invalid.
- 1, if the call succeeded.

`req_name:`the name of the formatting request specifying how the addends have to be rounded if "Calculate Totals by" is set to "Displayed values".

For example if `req_name` = "[`AREA_DIMENSION`](#AREA_DIMENSION_gdlrequest)", and the Project Preferences > Dimensions > Area Calculations is set to "square centimeter" with 3 decimals, rounding to 0.025, then the addends will be rounded to the multiples of 0.025 cm², that is to 0.0000025 m².

**Valid request names:**

[`LINEAR_DIMENSION`](#LINEAR_DIMENSION_gdlrequest), [`ANGULAR_DIMENSION`](#ANGULAR_DIMENSION_gdlrequest), [`RADIAL_DIMENSION`](#RADIAL_DIMENSION_gdlrequest), [`LEVEL_DIMENSION`](#LEVEL_DIMENSION_gdlrequest), [`ELEVATION_DIMENSION`](#ELEVATION_DIMENSION_gdlrequest), [`WINDOW_DOOR_DIMENSION`](#WINDOW_DOOR_DIMENSION_gdlrequest), [`SILL_HEIGHT_DIMENSION`](#SILL_HEIGHT_DIMENSION_gdlrequest), [`AREA_DIMENSION`](#AREA_DIMENSION_gdlrequest), [`CALC_LENGTH_UNIT`](#CALC_LENGTH_UNIT_gdlrequest), [`CALC_AREA_UNIT`](#CALC_AREA_UNIT_gdlrequest), [`CALC_VOLUME_UNIT`](#CALC_VOLUME_UNIT_gdlrequest), [`CALC_ANGLE_UNIT`](#CALC_ANGLE_UNIT_gdlrequest).

`addends_array:`the array of numbers to be added. Whether they have to be treated as m, m², m³ or degrees is determined by `req_name`.

`result:`a number, on return it will be set to the sum of the addends according to the "Calculate Totals by" preference. Note that `result` is in the same unit as the addends. It is not converted to the target unit specified by `req_name`.

## Working unit formatting requests

With these requests, the user can get the working unit formats as set in the Options > Project Preferences > Working Units dialog box.
These requests return a format string that can be used as the first parameter in the [`STR{2}`](functions.md#STR2_gdlcommand) function.

<a id="WORKING_LENGTH_UNIT_gdlrequest"></a>

### WORKING_LENGTH_UNIT

```
n = REQUEST("WORKING_LENGTH_UNIT", "", format_string)
```

The request works when interpreting the user interface script.

<a id="WORKING_ANGLE_UNIT_gdlrequest"></a>

### WORKING_ANGLE_UNIT

```
n = REQUEST("WORKING_ANGLE_UNIT", "", format_string)
```

The request works when interpreting the user interface script, but causes warning if used in parameter script.

<a id="MODEL_LENGTH_UNIT_gdlrequest"></a>

### MODEL_LENGTH_UNIT

```
n = REQUEST("MODEL_LENGTH_UNIT", "", format_string)
```

Works in User Interface Script only.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="LAYOUT_LENGTH_UNIT_gdlrequest"></a>

### LAYOUT_LENGTH_UNIT

```
n = REQUEST("LAYOUT_LENGTH_UNIT", "", format_string)
```

Works in User Interface Script only.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="MODEL_TEXT_SIZE_UNIT_gdlrequest"></a>

### MODEL_TEXT_SIZE_UNIT

```
n = REQUEST("MODEL_TEXT_SIZE_UNIT", "", format_string)
```

Causes warning if used in parameter script.

<a id="LAYOUT_TEXT_SIZE_UNIT_gdlrequest"></a>

### LAYOUT_TEXT_SIZE_UNIT

```
n = REQUEST("LAYOUT_TEXT_SIZE_UNIT", "", format_string)
```

Causes warning if used in parameter script.

## View Option requests

<a id="CLEAN_INTERSECTIONS_gdlrequest"></a>

### CLEAN_INTERSECTIONS

```
n = REQUEST("CLEAN_INTERSECTIONS", "", state)
```

Returns the state of the Clean Wall & Beam Intersections feature (1 when turned on, 0 when off)
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="WINDOW_SHOW_DIM_gdlrequest"></a>

### WINDOW_SHOW_DIM

```
n = REQUEST("WINDOW_SHOW_DIM", "", show)
```

Returns 1 in the show variable if in the Model View Options > Window options the "with Markers" is checked, 0 otherwise.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="DOOR_SHOW_DIM_gdlrequest"></a>

### DOOR_SHOW_DIM

```
n = REQUEST("DOOR_SHOW_DIM", "", show)
```

Returns 1 in the show variable if in the Model View Options > Door options the "with Markers" is checked, 0 otherwise.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="FLOOR_PLAN_OPTION_gdlrequest"></a>

### FLOOR_PLAN_OPTION

```
n = REQUEST("FLOOR_PLAN_OPTION", "", storyViewpointType)
```

Returns the story viewpoint type which is set in the Model View Options.
0 stands for "Floor Plan", 1 stands for "Ceiling Plan".
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="VIEW_ROTANGLE_gdlrequest"></a>

### VIEW_ROTANGLE

```
n = REQUEST("VIEW_ROTANGLE", "", angleViewRotation)
```

Returns the rotation angle of the current view. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="VIEW_SUBTYPE_gdlrequest"></a>

### VIEW_SUBTYPE

```
n = REQUEST("VIEW_SUBTYPE", "", parentViewType)
```

Gives information about whether an object is viewed on a layout or a master layout. Returns 1 if placed object is viewed from a layout otherwise 0. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, or called on other types of views than layouts.

## Attribute requests

<a id="RGB_OF_MATERIAL_gdlrequest"></a>

### RGB_OF_MATERIAL

```
n = REQUEST("RGB_OF_MATERIAL", name, r, g, b)
```

Like the [`REQ`](functions.md#REQ_gdlcommand) function (but in just one call),
returns in the specified variables the value of the r, g, b components of the material. Expression returns 0 containing dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="RGB_OF_PEN_gdlrequest"></a>

### RGB_OF_PEN

```
n = REQUEST("RGB_OF_PEN", penindex, r, g, b)
```

Like the [`REQ`](functions.md#REQ_gdlcommand) function (but in just one call),
returns in the specified variables the value of the r, g, b components of the pen. Expression returns 0 containing dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="PEN_OF_RGB_gdlrequest"></a>

### PEN_OF_RGB

```
n = REQUEST("PEN_OF_RGB", "r g b", penindex)
```

Like the [`REQ`](functions.md#REQ_gdlcommand) function (but in just one call),
returns in the specified variable the index of the pen corresponding to the given RGB values. Expression returns 0 containing dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="NAME_OF_MATERIAL_gdlrequest"></a>

### NAME_OF_MATERIAL

```
n = REQUEST("NAME_OF_MATERIAL", index, name)
```

Returns in the variable the material name identified by index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

If index < 0, it refers to a material defined in the GDL script or the MASTER_GDL file.
A call of a request with index = 0 returns in the variable the name of the default material.

The return value of the request is the number of successfully retrieved values
(1 if no error occurred, 0 for error when the index is not valid).

<a id="NAME_OF_BUILDING_MATERIAL_gdlrequest"></a>

### NAME_OF_BUILDING_MATERIAL

```
n = REQUEST("NAME_OF_BUILDING_MATERIAL", index, name)
```

Returns in the variable the building material name identified by index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

The return value of the request is the number of successfully retrieved values
(1 if no error occurred, 0 for error when the index is not valid).

<a id="NAME_OF_FILL_gdlrequest"></a>

### NAME_OF_FILL

```
n = REQUEST("NAME_OF_FILL", index, name)
```

Returns in the name variable the fill name identified by index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

If index < 0, it refers to a fill defined in the GDL script or the MASTER_GDL file.
A call of a request with index = 0 returns an empty string.

The return value of the request is the number of successfully retrieved values
(1 if no error occurred, 0 for error when the index is not valid).

<a id="NAME_OF_LINE_TYPE_gdlrequest"></a>

### NAME_OF_LINE_TYPE

```
n = REQUEST("NAME_OF_LINE_TYPE", index, name)
```

Returns in the given variable the line name identified by index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

If index < 0, it refers to a line type defined in the GDL script or the MASTER_GDL file.
A call of a request with index = 0 returns in the variable the name of the default line type.

The return value of the request is the number of successfully retrieved values
(1 if no error occurred, 0 for error when the index is not valid).

<a id="NAME_OF_STYLE_gdlrequest"></a>

### NAME_OF_STYLE

```
n = REQUEST("NAME_OF_STYLE", index, name)
```

Returns in the given variable the name of the style identified by index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

If index < 0, it refers to a style defined in the GDL script or the MASTER_GDL file.
A call of a request with index = 0 returns an empty string.

The return value of the request is the number of successfully retrieved values
(1 if no error occurred, 0 for error when the index is not valid).

<a id="CLASS_OF_FILL_gdlrequest"></a>

### CLASS_OF_FILL

```
n = REQUEST("CLASS_OF_FILL", index, class)
```

Returns class of the fill identified by index in the class variable. Causes warning if used in parameter script.

`class:`Possible values:

`1:`vector fill

`2:`symbol fill

`3:`translucent fill

`4:`linear gradient fill

`5:`radial gradient fill

`6:`image fill

<a id="MATERIAL_INFO_gdlrequest"></a>

### MATERIAL_INFO

```
n = REQUEST{2}("MATERIAL_INFO", name_or_index, param_name, value_or_values)
```

Returns information in the given variable(s) on a parameter (or extra parameter, see [the section called “Additional Data”](inline-attribute-definition.md#AdditionalData_section)) of the specified material.
RGB information is returned in three separate variables, texture information is returned in the following variables:
file_name, width, height, mask, rotation_angle corresponding to the texture definition.
All other parameter information is returned in single variables.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.
Possible material parameter names corresponding to parameters of the material definition:

`param_name:`

`"gs_mat_surface_rgb":`surface R, G, B [0.0..1.0]

`"gs_mat_surface_r":`surface R [0.0..1.0]

`"gs_mat_surface_g":`surface G [0.0..1.0]

`"gs_mat_surface_b":`surface B [0.0..1.0]

`"gs_mat_ambient":`ambient coefficient [0.0..1.0]

`"gs_mat_diffuse":`diffuse coefficient [0.0..1.0]

`"gs_mat_specular":`specular coefficient [0.0..1.0]

`"gs_mat_transparent":`transparent coefficient [0.0..1.0]

`"gs_mat_shining":`shininess [0.0..100.0]

`"gs_mat_transp_att":`transparency attenuation [0.0..4.0]

`"gs_mat_specular_rgb":`specular color R, G, B [0.0..1.0]

`"gs_mat_specular_r":`specular color R [0.0..1.0]

`"gs_mat_specular_g":`specular color G [0.0..1.0]

`"gs_mat_specular_b":`specular color B [0.0..1.0]

`"gs_mat_emission_rgb":`emission color R, G, B [0.0..1.0]

`"gs_mat_emission_r":`emission color R [0.0..1.0]

`"gs_mat_emission_g":`emission color G [0.0..1.0]

`"gs_mat_emission_b":`emission color B [0.0..1.0]

`"gs_mat_emission_att":`emission attenuation [0.0..65.5]

`"gs_mat_fill_ind":`fill index

`"gs_mat_fillcolor_ind":`fill color index

`"gs_mat_texture":`texture index

**Example:**

```
n = REQUEST{2} ("MATERIAL_INFO", "Brick-Face", "gs_mat_ambient", a)
n = REQUEST{2} ("MATERIAL_INFO", 1, "gs_mat_surface_rgb", r, g, b)
n = REQUEST{2} ("MATERIAL_INFO", "Brick-Face", "gs_mat_texture",
                file_name, w, h, mask, alpha)
n = REQUEST{2} ("MATERIAL_INFO", "My-Material", "my_extra_parameter", e)
```

<a id="BUILDING_MATERIAL_INFO_gdlrequest"></a>

### BUILDING_MATERIAL_INFO

```
n = REQUEST{2}("BUILDING_MATERIAL_INFO", name_or_index, param_name, value_or_values)
```

Returns information in the given variable(s) on a parameter of the specified building material.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.
Possible building material parameter names corresponding to parameters of the building material definition:

`param_name:`

`"gs_bmat_id":`building material id

`"gs_bmat_surface":`building material surface index

`"gs_bmat_description":`building material description

`"gs_bmat_manufacturer":`building material manufacturer

`"gs_bmat_collisiondetection":`building material participates in collision detection (0 or 1)

`"gs_bmat_intersectionpriority":`building material intersection priority

`"gs_bmat_cutFill_properties":`building material cut fill properties (cut fill index number, cut fill foreground pen index number, cut fill background pen index number)

`"gs_bmat_physical_properties":`building material physical properties (thermal conductivity, density, heat capacity, embodied energy, embodied carbon)

**Example:**

```
n = REQUEST{2} ("BUILDING_MATERIAL_INFO", "Brick", "gs_bmat_id", id)
n = REQUEST{2} ("BUILDING_MATERIAL_INFO", "Brick", "gs_bmat_surface", index)
n = REQUEST{2} ("BUILDING_MATERIAL_INFO", "Brick", "gs_bmat_physical_properties",
                thermalConductivity, density, heatCapacity, embodiedEnergy, embodiedCarbon) 
```

<a id="HEIGHT_OF_STYLE_gdlrequest"></a>

### HEIGHT_OF_STYLE

```
n = REQUEST("HEIGHT_OF_STYLE", name, height [, descent, leading])
```

`name:`
Name of the style to query.

`height:`
Returns the total height of the style measured in millimeters (height in meters is height / 1000 * GLOB_SCALE).

`descent:`
Returns the descent (the distance in millimeters from the text base line to the descent line).

`leading:`
Returns he leading (the distance in millimeters from the descent line to the ascent line).

<a id="STYLE_INFO_gdlrequest"></a>

### STYLE_INFO

```
n = REQUEST("STYLE_INFO", name, fontname [, size, anchor, face_or_slant])
```

Returns information in the given variables on the previously defined style
(see style parameters at [the DEFINE STYLE command](inline-attribute-definition.md#DEFINESTYLE_gdlcommand)).
Can be useful in macros to collect information on the style defined in a main script.
Causes warning if used in parameter script.

<a id="TEXTBLOCK_INFO_gdlrequest"></a>

### TEXTBLOCK_INFO

```
n = REQUEST("TEXTBLOCK_INFO", textblock_name, width, height)
```

Returns in the given variables the sizes in x and y direction of a text block previously defined via [the TEXTBLOCK command](inline-attribute-definition.md#TEXTBLOCK_gdlcommand).
The sizes are in mm or in m in model space depending on the fixed_height parameter value of TEXTBLOCK
(millimeters if 1, meters in model space if 0 ). If width was 0, the request returns the calculated width and height,
if width was specified in the text block definition, returns the calculated height corresponding to that width.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

## Profile requests

<a id="NAME_OF_PROFILE_gdlrequest"></a>

### NAME_OF_PROFILE

```
n = REQUEST("NAME_OF_PROFILE", index, name)
```

Returns in the `name` variable the profile name identified by `index`. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 21.

<a id="PROFILE_COMPONENTS_gdlrequest"></a>

### PROFILE_COMPONENTS

```
n = REQUEST("PROFILE_COMPONENTS", name_or_index, nComponents,
            compType1, compType2, ..., compTypen)
```

Returns the number (`nComponents`) and component types (`compTypen`) of the profile identified by name or index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

`compTypei:`Possible values of profile component types:

`0:`core

`1:`finish

`2:`other

Compatibility: introduced in Archicad 21.

**Example:**

```
_nComponents = 0
dim _componentTypes[]
n = REQUEST ("PROFILE_COMPONENTS", myProfileIdx, _nComponents, _componentTypes
```

<a id="PROFILE_DEFAULT_BOUNDINGBOX_gdlrequest"></a>

### PROFILE_DEFAULT_BOUNDINGBOX

```
n = REQUEST("PROFILE_DEFAULT_BOUNDINGBOX", name_or_index, xmin, ymin, xmax, ymax)
```

Returns the 2 defining coordinate point of the original bounding rectangle relative to the origo of the profile identified by name or index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 21.

<a id="PROFILE_DEFAULT_GEOMETRY_gdlrequest"></a>

### PROFILE_DEFAULT_GEOMETRY

```
n = REQUEST("PROFILE_DEFAULT_GEOMETRY", name_or_index, n1, n2, ..., nm,
            x11,  y11,  edgeVisible11,  vertEdgeVisible11,  additionalStatus11,  ...,
            x1n1, y1n1, edgeVisible1n1, vertEdgeVisible1n1, additionalStatus1n1,
            x21,  y21,  edgeVisible21,  vertEdgeVisible21,  additionalStatus21,  ...,
            x2n2, y2n2, edgeVisible2n2, vertEdgeVisible2n2, additionalStatus2n2,
            ...,
            xm1,  ym1,  edgeVisiblem1,  vertEdgeVisiblem1,  additionalStatusm1,  ...,
            xmnm, ymnm, edgeVisiblemnm, vertEdgeVisiblemnm, additionalStatusmnm)
```

Returns the original geometric data of the profile identified by name or index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

`n1...ni:`
then number of contour nodes in each profile component. The total number of profile components (`m`) can be returned by [the "PROFILE_COMPONENTS" REQUEST](#PROFILE_COMPONENTS_gdlrequest).

`edgeVisiblei:`
contour starting from i node is visible.

`vertEdgeVisiblei:`
vertical edge starting from i node is visible, usable in 3D (0 in case of segmented polygon).

`additionalStatusi:`
used for segments and arcs of the polyline (set centerpoint = 900, arc using centerpoint and angle = 4000, etc.), or to mark the contour end control point (-1, this case the `vertEdgeVisiblei` and `edgeVisiblei` are set to 0 automatically).

The status parameters returned in this structure support different status type definitions of poly2, cprism, tube. Each format can be calculated with the following method:

Compatibility: introduced in Archicad 21.

**Example:**

```
poly2Status = edgeVisible + additionalStatus
prismStatus = additionalStatus
tubeStatus = additionalStatus
if additionalStatus >= 0 then         ! not contour end
    if edgeVisible then
        prismStatus = prismStatus + 15    ! j1, j2, j3, j4
    endif
    if verticalEdgeVisible = 0 then
        prismStatus = prismStatus + 64    ! j7
        ! in tube, lateral edges starting from the node are used for showing the contour
        tubeStatus = tubeStatus + 1
    endif
endif
```

<a id="PROFILE_COMPONENT_INFO_gdlrequest"></a>

### PROFILE_COMPONENT_INFO

```
n = REQUEST{4}("PROFILE_COMPONENT_INFO", name_or_index, component_ind, param_name, value)
```

Returns a requested attribute value of a dedicated component (by `component_ind`) of the profile identified by name or index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

The `component_ind` must be in the valid range of nComponents (defined by [the "PROFILE_COMPONENTS" REQUEST](#PROFILE_COMPONENTS_gdlrequest)).

`param_name:`addresses attribute settings of Profile Manager, returned in `value`

`"gs_profile_bmat":`building material index of the component

`"gs_profile_surface":`override surface index of the component (in case of active override settings; returns the surface of the building material otherwise)

`"gs_profile_showoutline":`"Show Outline" setting of the component

`"gs_profile_outlinetype":`"Outline Type" setting of the component

`"gs_profile_outlinepen":`"Outline Pen" setting of the component

Return attribute values can be used in any attribute related command, such as [`POLY2_B{6}`](drawing-elements.md#POLY2_B6_gdlcommand), where contour sections of the polygon can be customized individually.

Compatibility: introduced in Archicad 21.

```
n = REQUEST{4}("PROFILE_COMPONENT_INFO", name_or_index, component_ind, param_name,
            value1, value2, ..., valuen)
```

Returns requested attributes of all edges in the dedicated component (by `component_ind`) of the profile identified by name or index. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

The `component_ind` must be in the valid range of nComponents (defined by [the "PROFILE_COMPONENTS" REQUEST](#PROFILE_COMPONENTS_gdlrequest)).

`param_name:`addresses attribute settings of Profile Manager, returned in `value`

`"gs_profile_comp_surfaces":`individual surface indexes of edges of the component

`"gs_profile_comp_pens":`individual pen indexes of edges of the component

`"gs_profile_comp_linetypes":`individual linetype indexes of edges of the component

Return attribute values can be used in any attribute related command, such as [`POLY2_B{6}`](drawing-elements.md#POLY2_B6_gdlcommand), where contour sections of the polygon can be customized individually.

Compatibility: introduced in Archicad 21.

## Property object requests

<a id="NAME_OF_LISTED_gdlrequest"></a>

### NAME_OF_LISTED

```
n = REQUEST("NAME_OF_LISTED", "", name)
```

Returns in the name variable the name of the library part associated with the property type library part containing this request.
For elements (Walls, Slabs, etc.), the name is an empty string.
Causes warning if used in parameter script.

<a id="MATCHING_PROPERTIES_gdlrequest"></a>

### MATCHING_PROPERTIES

```
n = REQUEST("MATCHING_PROPERTIES", type, name1, name2, ...)
```

`type:`Selects which property library parts to request

`1:`individually associated.

`otherwise:`associated by criteria.

`namei:`Returned library part names.

If used in an associative label, the function returns the properties of the element the label is associated with.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

<a id="ASSOCEL_PROPERTIES_gdlrequest"></a>

### ASSOCEL_PROPERTIES

```
n = REQUEST("ASSOCEL_PROPERTIES", parameter_string, nr_data, data)
```

Returns, in the given variables, own property data or the element properties which the library part containing this request is associated to
(in labels and associative marker objects).
The function return value is the number of successfully retrieved values, 0 if no property data was found or an error occurred.
The function does not work in property objects during the listing process.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

`parameter_string:`
a combination of keywords separated by commas representing the requested fields of the property data records.
Records will be ordered accordingly. Possible values:

`"ISCOMP"`

`"DBSETNAME"`

`"KEYCODE"`

`"KEYNAME"`

`"CODE"`

`"NAME"`

`"FULLNAME"`

`"QUANTITY"`

`"TOTQUANTITY"`

`"UNITCODE"`

`"UNITNAME"`

`"UNITFORMATSTR"`

`"PROPOBJNAME"`

`nr_data:`returns the number of the data items.

`data:`
returns the property data, records containing and being ordered by the fields specified in the parameter string.
Values are returned as a one dimensional array which contains the requested record fields successively,
independently of the dimensions of the variable specified to store it. If the variable is not a dynamic array,
there are as many elements stored as there is room for (in case of a simple variable only one, the first element).
If values is a two dimensional dynamic array, all elements are stored in the first row.

**Example:**

```
DIM DATA []
n = REQUEST ("ASSOCEL_PROPERTIES", "iscomp, code, name", nr, data)
IF nr = 0 THEN
    TEXT2 0, 0, "No properties"
ELSE
    j = 0
    FOR i = 1 TO nr
        IF i MOD 3 = 0 THEN
            TEXT2 0, -j, DATA [i] ! name
            j = j + 1
        ENDIF
    NEXT i
ENDIF
```

<a id="COMPONENT_PROJECTED_AREA_gdlrequest"></a>

### COMPONENT_PROJECTED_AREA

```
n = REQUEST("COMPONENT_PROJECTED_AREA", idxSkin, projectedArea)
```

Returns the projected area of the indexed skin. Available in property script only (other scripts return 0).
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

`idxSkin:`Possible values:

`0:`for basic elements

`1- :`index of the skin in composites

`1- :`index of the component in profiles

**Example:**

```
n = request ("COMPONENT_PROJECTED_AREA", 0, a)
COMPONENT "Projected Area", a, "m2"
```

Used in property script, first request the area of the skin, then create a component using the returned value.

<a id="COMPONENT_VOLUME_gdlrequest"></a>

### COMPONENT_VOLUME

```
n = REQUEST("COMPONENT_VOLUME", idxSkin, skinVolume)
```

Returns the volume of the indexed skin/component. Available in property script only (other scripts return 0).
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

`idxSkin:`Possible values:

`0:`for basic elements

`1- :`index of the skin in composites

`1- :`index of the component in profiles

**Example:**

```
n = request ("COMPONENT_VOLUME", 0, v)
COMPONENT "Volume", v, "m3"
```

Used in property script, first request the volume of the skin, then create a component using the returned value.

## Property requests

<a id="PROPERTIES_OF_PARENT_gdlrequest"></a>

### PROPERTIES_OF_PARENT

```
n = REQUEST("PROPERTIES_OF_PARENT", propertyType, parentProperties)
```

Returns the properties of the parent object. All properties are returned in one array with the following form: ID, type, group, name.
Can be used only in labels. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

```
Core property:      [id,    "", "",                   PropertyName]
AC property:        [guid,  "", "GroupName",          PropertyName]
IFC property:       [id,    "IFC", "GroupName",       PropertyName]
Classification:     [guid,  "Classification", "",     ClassificationSystemName]
Profile parameter:  [guid,  "", "Profile Parameters", ParameterName]
```

`propertyType:`keyword defining the type of the requested properties. Empty string retruns all types of properties. Possible values:

`"COREPROPERTY"`

`"ACPROPERTY"`

`"IFCPROPERTY"`

`"CLASSIFICATION"`

`"PROFILEPARAMETER"`

Compatibility: the request is introduced in Archicad 20. The property type options and the Classification property type are introduced in Archicad 21, the Profile parameter property type is introduced in Archicad 22.

**Example:**

```
DIM parentProperties[]
n = REQUEST ("PROPERTIES_OF_PARENT", "", parentProperties)
! parentProperties =   [Id1, TypeName1, GroupName1, PropertyName1,
!                       Id2, TypeName2, GroupName2, PropertyName2,
!                       ...
!                       Idn, TypeNamen, GroupNamen, PropertyNamen]
```

<a id="PROPERTY_TREE_OF_PARENT_gdlrequest"></a>

### PROPERTY_TREE_OF_PARENT

```
n = REQUEST("PROPERTY_TREE_OF_PARENT", propTreeInput, propTreeOutput)
```

Returns the tree of available properties of the parent object with a grouping similar to the property selector trees in Archicad.
Can be used only in the UI Script of labels and markers. Expression returns 0 and contains dummy return values (empty dictionary) if used in other situations, causing additional warning.

`propTreeInput:`(dictionary) defines the parameters for collecting properties of the parent object.

`propTreeInput.propertyType:`
(string) keyword defining the type of the requested properties. This key is optional, if it does not exist, the request collects all property types. Possible values:

`"COREPROPERTY"`

`"ACPROPERTY"`

`"IFCPROPERTY"`

`"CLASSIFICATION"`

`"PROFILEPARAMETER"`

`"BUILTINPROPERTY"`

`propTreeOutput:`(dictionary) the tree of available properties of the parent object

`propTreeOutput.treeDepth:`(integer) the depth of the property tree

`propTreeOutput.propertyTree:`(array) for each returned property, contains `treeDepth + 1` strings: the ID of the property, then its position in the tree in the form of `treeDepth` strings

**Example 1:**

```
DICT propTreeInput, propTreeOutput
n = REQUEST ("PROPERTY_TREE_OF_PARENT", propTreeInput, propTreeOutput)
! propTreeOutput.treeDepth = m
! propTreeOutput.propertyTree =    [Id1, DisplayName11, ... DisplayName1m,
!                                   Id2, DisplayName21, ... DisplayName2m,
!                                   ...
!                                   Idn, DisplayNamen1, ... DisplayNamenm]
```

**Example 2:**

```
DICT propTreeInput, propTreeOutput
n = REQUEST ("PROPERTY_TREE_OF_PARENT", propTreeInput, propTreeOutput)
if n > 0 then 
    ui_custom_popup_infield "stParameterName", 10, 20, 300, 19,
        1, propTreeOutput.treeDepth, 1, "SelectedValueDescription",
        propTreeOutput.propertyTree
endif
```

<a id="PROPERTY_VALUE_OF_PARENT_gdlrequest"></a>

### PROPERTY_VALUE_OF_PARENT

```
n = REQUEST("PROPERTY_VALUE_OF_PARENT", "id", type, dim1, dim2, propertyValues)
```

Returns value array of the selected property.
Can be used only in labels. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 20.

Compatibility: length, area, volume and angle types are introduced in Archicad 22.

`id:`(string) the ID of the selected property.

For built-in property IDs see [the section called “Built-in Property Guide”](built-in-property-guide.md).

`type:`the type of the selected property value.

`1:`boolean

`2:`integer

`3:`real number

`4:`string

`5:`length

`6:`area

`7:`volume

`8:`angle

`dim1, dim2:`the dimensions of the `propertyValues` array.

`dim1 = 0, dim2 = 0:`simple, scalar value.

`dim1 > 0, dim2 > 0:`list of values.

**Example:**

```
DIM propertyValues[]
n = REQUEST ("PROPERTY_VALUE_OF_PARENT", "ExampleId", type, dim1, dim2, propertyValues)
```

<a id="PROPERTY_VALUES_OF_PARENT_gdlrequest"></a>

### PROPERTY_VALUES_OF_PARENT

```
n = REQUEST("PROPERTY_VALUES_OF_PARENT", propInputIds, propOutputVals)
```

Returns a value dictionary for the given property ID dictionary.
Can be used only in labels. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script or used with unknown input dictionary key, causing additional warning.

Compatibility: introduced in Archicad 23.

`propInputIds:`(dictionary) defining the selected property IDs.

`propInputIds.propertyIds[n]:`(array) contains a dictionary for each selected property ID.

`propInputIds.propertyIds[n].id:`(string) the ID of the selected property.

For built-in property IDs see [the section called “Built-in Property Guide”](built-in-property-guide.md).

`propOutputVals:`(dictionary) the property value data for the selected property IDs.

`propOutputVals.propertyValues[n]:`(array) contains dictionaries for each property value.

`propOutputVals.propertyValues[n].value_status:`the status of the selected property value

`1:`the selected property is available and has value

`2:`the selected property is available but no value has been defined for it

`3:`the property is unavailable, or the selected ID is not valid

`4:`the property value cannot be evaluated

`propOutputVals.propertyValues[n].type:`the type of the selected property value. This key only exists in case the propOutputVals.propertyValues[n].value_status is 1 or 2.

`1:`boolean

`2:`integer

`3:`real number

`4:`string

`5:`length

`6:`area

`7:`volume

`8:`angle

`propOutputVals.propertyValues[n].value[]:`(array) contains the list of the selected property values.

**Example:**

```
dict propInputIds
     propInputIds.propertyIds[1].id = "ExampleId1"
     propInputIds.propertyIds[2].id = "ExampleId2"
     ...
     propInputIds.propertyIds[n].id = "ExampleIdn"
dict propOutputVals
n = REQUEST ("PROPERTY_VALUES_OF_PARENT", propInputIds, propOutputVals)
! propOutputVals
!   .propertyValues[1].value_status
!   .propertyValues[1].type
!   .propertyValues[1].value[]
!   .propertyValues[2].value_status
!   .propertyValues[2].type
!   .propertyValues[2].value[]
!   ...
!   .propertyValues[n].value_status
!   .propertyValues[n].type
!   .propertyValues[n].value[]
```

<a id="COMPONENT_PROPERTIES_OF_PARENT_gdlrequest"></a>

### COMPONENT_PROPERTIES_OF_PARENT

```
n = REQUEST("COMPONENT_PROPERTIES_OF_PARENT", propertyType, parentComponentProperties)
```

Returns the component properties, which are available for at least one of the building material components of the parent object. All properties are returned in one array with the following form: ID, type, group, name.
Can be used only in labels. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

```
AC property:    [guid,  "",               "GroupName", PropertyName]
Classification: [guid,  "Classification", "",          ClassificationSystemName]
```

`propertyType:`keyword defining the type of the requested properties. Empty string returns all available types of properties. Possible values:

`"ACPROPERTY"`

`"CLASSIFICATION"`

Compatibility: the request is introduced in Archicad 23.

**Example:**

```
DIM parentComponentProperties[]
n = REQUEST ("COMPONENT_PROPERTIES_OF_PARENT", "", parentComponentProperties)
! parentComponentProperties = [Id1, TypeName1, GroupName1, PropertyName1,
!                              Id2, TypeName2, GroupName2, PropertyName2,
!                              ...
!                              Idn, TypeNamen, GroupNamen, PropertyNamen]
```

<a id="COMPONENT_PROPERTY_TREE_OF_PARENT_gdlrequest"></a>

### COMPONENT_PROPERTY_TREE_OF_PARENT

```
n = REQUEST("COMPONENT_PROPERTY_TREE_OF_PARENT", propTreeInput, propTreeOutput)
```

Returns the tree of component properties, which are available for at least one of the building material components of the parent object with a grouping similar to the property selector trees in Archicad.
Can be used only in the UI Script of labels and markers. Expression returns 0 and contains dummy return values (empty dictionary) if used in other situations, causing additional warning.

`propTreeInput:`(dictionary) defines the parameters for collecting properties of the parent object's components.

`propTreeInput.propertyType:`
(string) keyword defining the type of the requested properties. This key is optional, if it does not exist, the request collects all property types. Possible values:

`"ACPROPERTY"`

`"CLASSIFICATION"`

`"BUILTINPROPERTY"`

`propTreeOutput:`(dictionary) the tree of available properties of the parent object

`propTreeOutput.treeDepth:`(integer) the depth of the property tree

`propTreeOutput.propertyTree:`(array) for each returned property, contains `treeDepth + 1` strings: the ID of the property, then its position in the tree in the form of `treeDepth` strings

**Example 1:**

```
DICT propTreeInput, propTreeOutput
n = REQUEST ("COMPONENT_PROPERTY_TREE_OF_PARENT", propTreeInput, propTreeOutput)
! propTreeOutput.treeDepth = m
! propTreeOutput.propertyTree = [Id1, DisplayName11, ... DisplayName1m,
!                                Id2, DisplayName21, ... DisplayName2m,
!                                ...
!                                Idn, DisplayNamen1, ... DisplayNamenm]
```

**Example 2:**

```
DICT propTreeInput, propTreeOutput
n = REQUEST ("COMPONENT_PROPERTY_TREE_OF_PARENT", propTreeInput, propTreeOutput)
if n > 0 then 
    ui_custom_popup_infield "stParameterName", 10, 20, 300, 19,
        1, propTreeOutput.treeDepth, 1, "SelectedValueDescription",
        propTreeOutput.propertyTree
endif
```

<a id="COMPONENT_IDS_OF_PARENT_gdlrequest"></a>

### COMPONENT_IDS_OF_PARENT

```
n = REQUEST("COMPONENT_IDS_OF_PARENT", collectComponents, outputCompIds)
```

Returns the building material component IDs of the parent object in a dictionary form.
Can be used only in labels. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 23.

`collectComponents:`(dictionary) defining the method of collecting the building material components of the parent object.

`collectComponents.collectMode:`(integer) the method of collecting the building material components. This key is optional, if it does not exist, the request uses a default collectMode of 1.

`1:`(default) returns all the building material component IDs of the parent

`2:`returns the same building material component IDs in the same order as in WALL_SKINS_PARAMS, SHELLBASE_SKINS_PARAMS, SLAB_SKINS_PARAMS or ROOF_SKINS_PARAMS - depending on the element type of the parent.

`outputCompIds:`(dictionary) the building material component IDs of the parent object.

`outputCompIds.componentIds[n]:`(array) contains dictionaries for each building material component ID.

`outputCompIds.componentIds[n].id:`(integer) the building material component ID of the parent element.

**Example:**

```
dict collectComponents
     collectComponents.collectMode = 1
dict outputCompIds
n = REQUEST ("COMPONENT_IDS_OF_PARENT", collectComponents, outputCompIds)
! outputCompIds
!   .componentIds[1].id
!   .componentIds[2].id
!   ...
!   .componentIds[n].id
```

<a id="COMPONENT_PROPERTY_VALUES_OF_PARENT_gdlrequest"></a>

### COMPONENT_PROPERTY_VALUES_OF_PARENT

```
n = REQUEST("COMPONENT_PROPERTY_VALUES_OF_PARENT", compPropInput, compPropVals)
```

Returns a value dictionary for the given component ID and property IDs.
Can be used only in labels. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script or used with unknown input dictionary key, causing additional warning.

Compatibility: introduced in Archicad 23.

`compPropInput:`(dictionary) defining the selected building material component and property IDs.

`compPropInput.componentId:`(dictionary) contains a dictionary for the selected building material component ID.

`compPropInput.componentId.id:`(integer) the selected building material component ID, available via [the "COMPONENT_IDS_OF_PARENT" REQUEST](#COMPONENT_IDS_OF_PARENT_gdlrequest).

`compPropInput.propertyIds[n]:`(array) contains a dictionary for each selected property ID.

`compPropInput.propertyIds[n].id:`(string) the ID of the selected property.

For built-in property IDs see [the section called “Built-in Property Guide”](built-in-property-guide.md).

`compPropVals:`(dictionary) the building material component property value data for the selected property IDs.

`compPropVals.propertyValues[n]:`(array) contains a dictionary for each property value.

`compPropVals.propertyValues[n].value_status:`the status of the selected property value

`1:`the selected property is available and has value

`2:`the selected property is available but no value has been defined for it

`3:`the property is unavailable, or the selected ID is not valid

`4:`the property value cannot be evaluated

`compPropVals.propertyValues[n].type:`the type of the selected property value. This key only exists in case the compPropVals.propertyValues[n].value_status is 1 or 2.

`1:`boolean

`2:`integer

`3:`real number

`4:`string

`5:`length

`6:`area

`7:`volume

`8:`angle

`compPropVals.propertyValues[n].value[]:`(array) contains the list of the selected property values.

**Example:**

```
dict compPropInput
     compPropInput.componentId.id = iActualID       ! From "COMPONENT_IDS_OF_PARENT" request
     compPropInput.propertyIds[1].id = "ExampleId1"
     compPropInput.propertyIds[2].id = "ExampleId2"
     ...
     compPropInput.propertyIds[n].id = "ExampleIdn"
dict compPropVals
n = REQUEST ("COMPONENT_PROPERTY_VALUES_OF_PARENT", compPropInput, compPropVals)
! compPropVals =  propertyValues[1].value_status
!                 propertyValues[1].value_status
!                 propertyValues[1].type
!                 propertyValues[1].value[]
!                 propertyValues[2].value_status
!                 propertyValues[2].type
!                 propertyValues[2].value[]
!                 ...
!                 propertyValues[n].value_status
!                 propertyValues[n].type
!                 propertyValues[n].value[]
```

<a id="PROPERTY_NAME_gdlrequest"></a>

### PROPERTY_NAME

```
n = REQUEST("PROPERTY_NAME", "id", typeName, groupName, propertyName)
```

Returns the `type, group and name` of the selected property.
Can be used only in labels. Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

Compatibility: introduced in Archicad 20.

`id:`the ID of the selected property (string). See available built-in propery IDs at [the section called “Built-in Property Guide”](built-in-property-guide.md)

`typeName:`the Type of the selected property (string).

`"IFC":`for IFC properties

`"":`other properties

`groupName:`the Group of the selected property (string).

empty string ("") for Core properties.

`propertyName:`the Name of the selected property (string).

## Keynote requests

<a id="KEYNOTE_FOLDER_TREE_gdlrequest"></a>

### KEYNOTE_FOLDER_TREE

```
n = REQUEST("KEYNOTE_FOLDER_TREE", keynoteFolderTreeInput, keynoteFolderTreeOutput)
```

Returns the Keynote folders tree of the project. Can be used only in UI Scripts of Keynote Legends.
Expression returns 0 and contains dummy return values (empty dictionary) if used in other situations, triggering a warning.

Compatibility: introduced in Archicad 28.

`keynoteFolderTreeInput:`(dictionary) should be an empty, predefined dictionary.

`keynoteFolderTreeOutput:`(dictionary) the tree of Keynote folders

`keynoteFolderTreeOutput.treeDepth:`(integer) the depth of the property tree

`keynoteFolderTreeOutput.keynoteFolderTree:`(array) for each returned folder, contains `treeDepth + 1` strings: the ID of the folder, then the path to it in the tree in the form of `treeDepth` strings

**Example:**

```
DICT keynoteFolderTreeInput, keynoteFolderTreeOutput
n = REQUEST ("KEYNOTE_FOLDER_TREE", keynoteFolderTreeInput, keynoteFolderTreeOutput)
if n > 0 then 
    ui_custom_popup_infield "stParameterName", 10, 20, 300, 19,
        1, keynoteFolderTreeOutput.treeDepth, 1, "SelectedValueDescription",
        keynoteFolderTreeOutput.keynoteFolderTree
```

<a id="KEYNOTE_INFO_gdlrequest"></a>

### KEYNOTE_INFO

```
n = REQUEST("KEYNOTE_INFO", keynoteInfoInput, keynoteInfoOutput)
```

Returns requested information about Keynotes as defined by the input parameter.
Can be used only in 2D Scripts of Keynote Legends placed on layouts. Expression returns 0 and contains dummy return values (empty dictionary) if used in other situations, triggering a warning.

Compatibility: introduced in Archicad 28.

`keynoteInfoInput:`(dictionary) defines the parameters for collecting Keynote information.

`keynoteInfoInput.source:`(string) keyword defining the source of the requested Keynotes. This key is optional. If it does not exist, the request collects the visible Keynotes. Possible values:

`"ALLKEYNOTES"`

`"VISIBLEKEYNOTES"`

`keynoteInfoInput.filterToFolders:`(array) contains a dictionary for each folder. It may contain at most one element. This key is optional. If it does not exist, the request collects Keynote folders and items in all folders of the source.

`keynoteInfoInput.filterToFolders[n].folderId:`(string) id of the folder to filter to, as returned by [`KEYNOTE_FOLDER_TREE`](#KEYNOTE_FOLDER_TREE_gdlrequest)

`keynoteInfoInput.dataTypeToGet:`(dictionary) defines the data type of the keynote items and folders which the request should return.

`keynoteInfoInput.dataTypeToGet.folderKey:`(boolean) defines if Keynote folder keys are required.

`keynoteInfoInput.dataTypeToGet.folderTitle:`(boolean) defines if Keynote folder titles are required.

`keynoteInfoInput.dataTypeToGet.folderReference:`(boolean) defines if Keynote folder references are required.

`keynoteInfoInput.dataTypeToGet.itemKey:`(boolean) defines if Keynote item keys are required.

`keynoteInfoInput.dataTypeToGet.itemTitle:`(boolean) defines if Keynote item titles are required.

`keynoteInfoInput.dataTypeToGet.itemDescription:`(boolean) defines if Keynote item descriptions are required.

`keynoteInfoInput.dataTypeToGet.itemReference:`(boolean) defines if Keynote item references are required.

`keynoteInfoInput.includeAncestry:`(string) keyword defining the part of ancestry to be returned. This key is optional. If it does not exist, ParentOnly option is the default value. Possible values:

`"PARENTONLY"`

`"FILTEREDANCESTRY":`Filters ancestry based on the value of filterToFolders.

`"FULLANCESTRY"`

`keynoteInfoInput.omitConflict:`(boolean) defines if conflicting Keynote item or folder fields should be omitted, or a placeholder text returned instead. This key is optional. If it does not exist, placeholder text is returned.

`keynoteInfoInput.sortingType:`(string) defines the sorting type used on Keynote items and folders in the Keynote Legend. This key is optional. If it does not exist, the Keynote items and folders will be sorted alphabetically.

`"ALPHABETICAL":`Alphabetical sorting is based on the selected column order.

`"HIERARCHICAL":`Hierarchical sorting gives back the Keynotes palette order, except that Keynote items without folders always appear at the top of the list.

`keynoteInfoInput.activeKeynoteColumns:`(array) contains dictionaries corresponding to each selected Keynote item column. It may contain at least one and at most four elements. This key is optional. If it does not exist, the request sorts items based on the default [KEYNOTE_KEY, KEYNOTE_TITLE] active column order.

`keynoteInfoInput.activeKeynoteColumns[n].keynoteField:`(string) selected field of the nth active Keynote item column.

`"NONE"`

`"KEYNOTE_KEY"`

`"KEYNOTE_TITLE"`

`"KEYNOTE_DESCRIPTION"`

`"KEYNOTE_REFERENCE"`

`keynoteInfoInput.activeKeynoteColumns[n].keynoteMerge:`(bool) defines if nth active Keynote item column is merged with the next column.

`keynoteInfoInput.activeFolderColumns:`(array) contains an array of dictionaries corresponding to each selected Keynote folder column. It may contain at least one and at most four element. This key is optional. If it does not exist, the request sorts items based on the default [FOLDER_KEY (merged with), FOLDER_TITLE] active column order.

`keynoteInfoInput.activeFolderColumns[n].folderField:`(string) selected field of the nth active Keynote folder column.

`"NONE"`

`"FOLDER_KEY"`

`"FOLDER_TITLE"`

`"FOLDER_REFERENCE"`

`keynoteInfoInput.activeFolderColumns[n].folderMerge:`(bool) defines if nth active Keynote folder column is merged with the next column.

`keynoteInfoOutput:`(dictionary) requested Keynote information

`keynoteInfoOutput.subFolders[n]:`(dictionary) information about Keynote folder

`keynoteInfoOutput.subFolders[n].key:`(string) the key field of the Keynote folder. This key is optional.

`keynoteInfoOutput.subFolders[n].title:`(string) the title field of the Keynote folder. This key is optional.

`keynoteInfoOutput.subFolders[n].reference:`(string) the reference field of the Keynote folder. This key is optional.

`keynoteInfoOutput.subFolders[n].items:`(array) list of the Keynote items in the folder. This key is optional.

`keynoteInfoOutput.subFolders[n].subfolders:`(array) list of the subfolders in the folder. This key is optional.

`keynoteInfoOutput.subFolders[n].subfolders[m]:`(dictionary) information about Keynote subfolder. Its fields are similar to those of subFolders[n].

`keynoteInfoOutput.items:`(array) list of items

`keynoteInfoOutput.items[n]:`(dictionary) information about Keynote item

`keynoteInfoOutput.items[n].key:`(string) the key field of the Keynote item. This key is optional.

`keynoteInfoOutput.items[n].title:`(string) the title field of the Keynote item. This key is optional.

`keynoteInfoOutput.items[n].description:`(string) the description field of the Keynote item. This key is optional.

`keynoteInfoOutput.items[n].reference:`(string) the reference field of the Keynote item. This key is optional.

## Extension requests

### <EXTENSION_NAME>

```
n = REQUEST ("<EXTENSION_NAME>", parameter_string, variable1, variable2, ...)
```

If the question isn’t one of those listed above, the REQUEST() function will attempt to use it as an extension-specific name.
If this extension is loaded, it will be used to get as many variable names as are specified.
The `parameter_string` is interpreted by the extension.

<a id="DATETIME_gdlrequest"></a>

### DATETIME

```
n = REQUEST("DATETIME", format_string, datetimestring)
```

Returns the current date and time as a formatted string in `datetimestring`. Uses the DateTime Add-On, opening and closing the required channel.

`format_string:`Format string, described at paramString parameter of [the section called “Opening Channel”](gdl-datetime-add-on.md#GDLDatetimeAdd-OnOpen_section) .

`datetimestring:`the formatted string is returned in this variable

The requests cause warning if used in parameter script.

## Deprecated requests

<a id="CONSTR_FILLS_DISPLAY_gdlrequest"></a>

### CONSTR_FILLS_DISPLAY

```
n = REQUEST("CONSTR_FILLS_DISPLAY", "", optionVal)
```

Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

Compatibility up till Archicad 19: returns in the given variable the value of the Cut Fills Display option as set in the Document > Set Model View > Model View Options.
(previous Construction Fills).

Compatibility starting from Archicad 20: the returned value is always 6 by default (Cut fill patterns: as in Settings).

`optionVal:`cut fill display code.

`1:`Show cut fill contours only (previous Empty)

`2:`Show cut fill contours only with separator lines (previous No Fills)

`4:`Cut fill patterns: Solid (previous Solid)

`6:`Cut fill patterns: as in Settings (previous Vectorial Hatching)

<a id="INTERNAL_ID_gdlrequest"></a>

### INTERNAL_ID

```
n = REQUEST("INTERNAL_ID", "", id)
```

Always returns 1. Use GLOB_INTGUID global variable instead.

<a id="WINDOW_DOOR_SHOW_DIM_gdlrequest"></a>

### WINDOW_DOOR_SHOW_DIM

```
n = REQUEST("WINDOW_DOOR_SHOW_DIM", "", show)
```

Before 9.0 returns 1 in the show variable if Options > Display Options > Doors & Windows is set to "Show with Dimensions", 0 otherwise.
Since 9.0 display options were split to separate Door and Window display options,
so for compatibility reasons Archicad checks if the request is used in a Window (or marker of a Window) or a Door (or marker of a Door)
and automatically returns the corresponding display option. In other cases (symbol, lamp, label) the Window option is returned.
Can be used to hide/show custom dimensions according to the current Display Options.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.

Since 9.0 the "[`WINDOW_SHOW_DIM`](#WINDOW_SHOW_DIM_gdlrequest)", and the "[`DOOR_SHOW_DIM`](#DOOR_SHOW_DIM_gdlrequest)" separate requests are available.

<a id="ZONE_COLUS_AREA_gdlrequest"></a>

### ZONE_COLUS_AREA

```
n = REQUEST("ZONE_COLUS_AREA", "", area)
```

Returns in the area variable the total area of the columns placed in the current zone. Effective only for Zone Stamps.
Available only for compatibility reasons. It is recommended to use quantities set in Zone Stamp fix parameters.
Expression returns 0 and contains dummy return values (empty string or 0) if used in parameter script, causing additional warning.
