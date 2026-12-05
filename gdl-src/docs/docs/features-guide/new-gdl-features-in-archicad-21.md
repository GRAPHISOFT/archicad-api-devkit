---
title: New GDL Features in Archicad 21
old_url: https://gdl.graphisoft.com/new-features-guide/new-gdl-features-in-archicad-21/
wp_id: 3336
---

# New GDL Features in Archicad 21

This section contains a fly-through of the new GDL features in ARCHICAD 21.  
You can find more detailed definition of the new options by following the links.

## Introducing Building Material in GDL

New parameter type available in GDL starting from ARCHICAD 21. In addition, general GDL function sets have been enhanced to support this new attribute type.

### Building material – command consequences

Existing commands are extended and new ones are introduced to support this feature.

<code><b><a href="../reference-guide/directives.md#SETBUILDING&#95;MATERIAL&#95;gdlcommand">[SET] BUILDING&#95;MATERIAL</a></b></code>: new command for 3D use to set the building material parameter for bodies. Check out the command link for more explanation.

<code><b><a href="../reference-guide/directives.md#SECT&#95;ATTRS2&#95;gdlcommand">SECT&#95;ATTRS{2}</a></b></code>: new command to enhance control over all section attributes. Can be used in combination with BUILDING_MATERIAL.

<code><b><a href="../reference-guide/functions.md#IND&#95;gdlcommand">IND</a></b></code>: command extended with BUILDING_MATERIAL keyword to support then new building material attribute’s index accessibility.

### Building material – global variables

Global variables have been added or enhanced to support building material data.

<code><b>WALL&#95;BMAT</b></code>: building material index of the wall, see [Wall Globals section](../reference-guide/window-door-and-wall-end-parameters.md)

<code><b>WALL&#95;SKINS&#95;PARAMS</b></code>: building material index added to the array, see [Wall Globals section](../reference-guide/window-door-and-wall-end-parameters.md)

<code><b>COLU&#95;CORE&#95;BMAT</b></code>: building material index of the column core, see [Column Globals section](../reference-guide/column-parameters-available-for-listing-and-labels-only.md)

<code><b>COLU&#95;VENEER&#95;BMAT</b></code>: building material index of the column veneer, see [Column Globals section](../reference-guide/column-parameters-available-for-listing-and-labels-only.md)

<code><b>BEAM&#95;BMAT</b></code>: building material index of the beam, see [Beam Globals section](../reference-guide/column-parameters-available-for-listing-and-labels-only.md)

<code><b>SLAB&#95;BMAT</b></code>: building material index of the slab, see [Slab Globals section](../reference-guide/column-parameters-available-for-listing-and-labels-only.md)

<code><b>SLAB&#95;SKINS&#95;PARAMS</b></code>: building material index added to the array, see [Slab Globals section](../reference-guide/column-parameters-available-for-listing-and-labels-only.md)

<code><b>ROOF&#95;BMAT</b></code>: building material index of the roof, see [Roof Globals section](../reference-guide/roof-parameters-available-for-listing-and-labels-only.md)

<code><b>ROOF&#95;SKINS&#95;PARAMS</b></code>: building material index added to the array, see [Roof Globals section](../reference-guide/roof-parameters-available-for-listing-and-labels-only.md)

<code><b>MESH&#95;BMAT</b></code>: building material index of the mesh, see [Mesh Globals section](../reference-guide/mesh-parameters-available-for-listing-and-labels-only.md)

<code><b>SHELLBASE&#95;BMAT</b></code>: building material index of the shell, see [Shell Globals section](../reference-guide/roof-parameters-available-for-listing-and-labels-only.md)

<code><b>SHELLBASE&#95;SKINS&#95;PARAMS</b></code>: building material index added to the array, see [Shell Globals section](../reference-guide/roof-parameters-available-for-listing-and-labels-only.md)

<code><b>MORPH&#95;BMAT</b></code>: building material index of the morph, see [Morph Globals section](../reference-guide/parameters-for-morphs-available-for-listing-and-labels-only.md)

### Building material – request options

Request options have been added or enhanced to support building material data.

<code><b>Request("Name&#95;of&#95;building&#95;material")</b></code>: returns the building material name identified by index.

<code><b>Request("ASSOCLP&#95;PARVALUE&#95;WITH&#95;DESCRIPTION")</b></code>: building material is now a valid parameter type.

## Introducing Profiles in GDL

New parameter type available in GDL starting from ARCHICAD 21. In addition, general GDL function sets have been enhanced to support this new attribute type.

### Profile – command consequences

Existing commands are extended and new ones are introduced to support this feature.

<code><b><a href="../reference-guide/shapes-generated-from-polylines.md#RULEDSEGMENTED&#95;gdlcommand">RULEDSEGMENTED</a></b></code>: creates a surface based on two arbitrary-shaped polyline in 3D space. It generates a sequence of doubly ruled surfaces, like RULED, but with less restriction on input polylines and with a subdivision of better quality.

<code><b><a href="../reference-guide/shapes-generated-from-polylines.md#TUBE2&#95;gdlcommand">TUBE{2}</a></b></code>: TUBE just got better. The base polygon can contain holes, individual surface settings for all parts to support profiles

<code><b><a href="../reference-guide/drawing-elements.md#POLY2&#95;B6&#95;gdlcommand">POLY2&#95;B{6}</a></b></code>: contour attributes (pen and linetype) can be controlled individually for each contour segment. Works well together with profile requests.

<code><b><a href="../reference-guide/the-parameter-script.md#VALUES&#95;gdlcommand">VALUES</a></b></code>: PROFILETYPES_MASK added to support profile type categories.

<code><b><a href="../reference-guide/functions.md#IND&#95;gdlcommand">IND</a></b></code>: command extended with PROFILE_ATTR keyword to support then new profile attribute’s index accessibility.

In CPRISM_, SPRISM_, CROOF, TUBE and REVOLVE commands (versions {3} and above), curved surface can be smooth, the curved segment edges no longer copy the masking settings of the first node of the curved section:

<code><b><a href="../reference-guide/basic-shapes.md#CPRISM&#95;3&#95;gdlcommand">CPRISM&#95;{3}</a></b></code>: mask value +8

<code><b><a href="../reference-guide/basic-shapes.md#SPRISM&#95;3&#95;gdlcommand">SPRISM&#95;{3}</a></b></code>: mask value +8

<code><b><a href="../reference-guide/basic-shapes.md#CROOF&#95;3&#95;gdlcommand">CROOF&#95;{3}</a></b></code>: mask value +8

<code><b><a href="../reference-guide/shapes-generated-from-polylines.md">TUBE{2}</a></b></code>: mask value +256

<code><b><a href="../reference-guide/shapes-generated-from-polylines.md#REVOLVE4&#95;gdlcommand">REVOLVE{4}</a></b></code>: mask value +1024

### Profile – request options

Request options have been added or enhanced to support profile data. See the [Profile Requests](../reference-guide/request-options.md#ProfileRequestOptions) for more.

<code><b>Request("Name&#95;of&#95;Profile")</b></code>: returns the profile name identified by index.

<code><b>Request("Profile&#95;components")</b></code>: returns number and component type of the profile identified by index.

<code><b>Request("Profile&#95;default&#95;boundingbox")</b></code>: returns the 2 defining coordinate point of the original bounding rectangle.

<code><b>Request("Profile&#95;default&#95;geometry")</b></code>: returns the original geometric data of the profile.

<code><b>Request{4}("Profile&#95;component&#95;info")</b></code>: returns a requested attribute value of a dedicated component.

## Classification system updates

Request options have been enhanced to support the new classification system.

<code><b>Request("Properties&#95;Of&#95;Parent")</b></code>: “propertyType” parameter have been added to this request with possible values for: core property, AC property, IFC property or classification

## Introducing the new Stair Tool

### Stair – global variables

ARCHICAD provides a whole new set of global variables to assist the creation of objects working together with the new Stair Tool.

Just a few examples:

<code><b>GLOB&#95;ELEM&#95;TYPE</b></code>: new values are added to support the new stair and railing object types. See [General element parameters](../reference-guide/global-variables.md#Generalelementparameters_section) for details.

<code><b>STAIR&#95;AREA</b></code>: projected 2D area of the stair. See [General stair variables](../reference-guide/stair-component-parameters.md#StairGlobalsGeneral_section) for details.

<code><b>TREAD&#95;ELEVATION</b></code>: elevation to Project Zero of the selected (current) tread. See [General tread variables](../reference-guide/stair-component-parameters.md#TreadGlobalsGeneral_section) for details.

<code><b>RISER&#95;FRONT&#95;AREA</b></code>: front surface area of the selected (current) riser. See [General riser variables](../reference-guide/stair-component-parameters.md#RiserGlobalsGeneral_section) for details.

<code><b>STRUCTURE&#95;WIDTH</b></code>: width of the selected (current) structure component. See [Stair structure variables](../reference-guide/stair-component-parameters.md#StairStructureGlobalsGeneral_section) for details.

<code><b>GLOB&#95;MVO&#95;STAIR&#95;FLOOR&#95;PLAN&#95;COMP</b></code>: stair MVO component bitset. See [Stair Model View Options variables](../reference-guide/stair-component-parameters.md#StairGlobalsMVO_section) for details.

<code><b>STAIR2D&#95;FULL&#95;TPOLYGON&#95;GEOM[n][3]</b></code>: data triplets of tread 2D polygon nodes. See [General 2D related variables](../reference-guide/stair-component-parameters.md#Stair2DGlobals_section) for details.

<code><b>STAIR&#95;TREAD&#95;GEOMETRY[n][3]</b></code>: data triplets of tread 3D polygon nodes. See [Stair 3D variables](../reference-guide/stair-component-parameters.md#Stair3DGlobals_section) for details.

See [Stair component parameters](../reference-guide/stair-component-parameters.md) in general for the new global variables related to stair components.

### Stair – fix named optional parameters

ARCHICAD provides a whole new set of parameters to assist the creation of elements objects together with the new Stair Tool.

See [Stair related parameters](../reference-guide/parameters-read-by-archicad.md#StairFixNamedParams_section) for the new fix named optional parameters related to stairs components.

## Introducing the new Railing Tool

### Railing – global variables

ARCHICAD provides a whole new set of global variables to assist the creation of objects working together with the new Railing Tool.

Just a few examples:

<code><b>GLOB&#95;ELEM&#95;TYPE</b></code>: new values are added to support the new stair and railing object types. See [General element parameters](../reference-guide/global-variables.md#Generalelementparameters_section) for details.

<code><b>RAILING&#95;HEIGHT</b></code>: height of the railing segment (as set in Railing Settings Dialog / Segment Settings). See [Railing component parameters](../reference-guide/railing-component-parameters.md#RailingGlobalsGeneral_section) for details.

<code><b>RAILING&#95;REFLINE&#95;DISTANCE</b></code>: horizontal offsets of rail element from railing reference line. See [Railing 3D variables](../reference-guide/railing-component-parameters.md#Railing3DGlobalsGeneral_section) for details.

<code><b>RAIL2D&#95;FULL&#95;POLYLINE&#95;GEOM</b></code>: contains geometric data of the railing panel. See [Railing 2D variables](../reference-guide/railing-component-parameters.md#Railing2DGlobalsGeneral_section) for details.

See [Railing component parameters](../reference-guide/stair-component-parameters.md#RailingGlobals_section)in general for the new global variables related to railing components.

### Railing – fix named optional parameters

ARCHICAD provides a whole new set of parameters to assist the creation of elements objects together with the new Railing Tool.

See [Railing related parameters](../reference-guide/parameters-read-by-archicad.md#RailingFixNamedParams_section) for the new fix named optional parameters related to railing components.

## Recommended updates of existing library parts

### Subtype changes related to Stairs

To support the new Stair and Railing tool, the subtype hierarchy has changed regarding GDL objects. Stair objects belonging to the deprecated subtypes will be available in Object Tool starting from ARCHICAD 21. The new Stair and Railing tool will only work with the new, dedicated subtypes.

### Number of returned parameters in macro calls

The number of possible returned elements is limited at 32767 items. This is not a new feature, only a documentation update related to [CALL](../reference-guide/macro-objects.md#CALL_gdlcommand) and [END/EXIT](../reference-guide/flow-control-statements.md#ENDEXIT_gdlcommand)

### Identifiers’ encoding

Identifiers can be GDL keywords, global or local variables or strings (names). The [Identifiers](../reference-guide/rules-of-gdl-syntax.md#Identifiers_section) has been updated with ASCII restrictions.

### Request handling variations

Requests have become more various over the last few years, but ARCHICAD currently handles 4 basic types, according to input parameter number and types:

- n = REQUEST – default request, with 1 input parameter of string or numeric type
- n = REQUEST{2} – 2 parameters: string or numeric, string type
- n = REQUEST{3} – 2 parameters: string, string or numeric array type
- n = REQUEST{4} – 3 parameters: string or numeric, numeric, string type. *Compatibility: introduced in ARCHICAD 21.*

ARCHICAD identifies the order and number of the input parameters by either the version of the command, or the exact name (as string constant) of the request option. This means that using the first or both of the following options is the safest:

- name of the request is always a constant string
- version is added to the command

In case you put aside your background compatibility concerns (see [Multithread Options Issues](../style-guide/background-conversion.md)), and can not avoid using requests with variable names, make sure to state the request version in the code to get the desired results.  
In case of variable names only, and no command version, only the default type of requests will work, the rest will cause fault in function or compiler errors. The library part background compatibility check will still report warnings in this case: “Variable request, req or application query name used”. Not recommended, alltogether.

Starting with ARCHICAD 21, the range of usable image types is extended with scalable vector graphics (.svg) in GDL, to support High Dots Per Inch resolution (HDPI) on OS X devices. The resulting library parts are better represented on Windows platforms as well (HDPI support for Windows is not yet available).  
This technology requires the use of the LP_XMLConverter tool:

- the object .xml contains either a GDLPict, Picture, InfoPict section referring to the .svg image, or the image is referred by its name in the scripts (make sure to use the right .tiff extension in the image name reference string).
- the .svg images should be part of the library source.
- the .xml to .gsm conversion creates multilayer .tiff images of the original .svg images. These resulting .tiff images contain separate layers with different resolution versions of the same image for 100%, 150% and 200% resolution options.
- the .gsm items use the .tiff images runtime, selecting the most convenient resolution layer to display on OS X devices (Note: on Windows platform, 100% is the default resolution currently).

For more and detailed information, please check out the [Images and HDPI support in GDL](../style-guide/windows-macintosh-compatibility.md#GDLImageHDPIOptions) guides on the subject.

### Polyoperations add-on changes

In the previous versions of the add-on, edge offsetting operations ending with a self-intersecting result polygon returned only the data of one result piece (instead of all pieces). This data-loss of the lesser result polygon pieces have been corrected for ACHICAD 21. See [Upcoming changes in the Polyoperations addon](https://gdl.graphisoft.com/upcoming-changes-in-the-polyoperations-addon) for details.
