---
title: New GDL Features in Archicad 20
old_url: https://gdl.graphisoft.com/new-features-guide/new-gdl-features-guide-in-20/
wp_id: 1374
---

# New GDL Features in Archicad 20

## New GDL Features in Archicad 20

The exact definiton and syntax of the commands will be available soon in the updated Reference Guide.

### Introducing NURBS

The biggest hit this year in GDL is the possibility to create and store exact NURBS geometries. A whole bunch of related commands will be available, see [here](../reference-guide/nurbs-primitive-elements.md). The main purpose of these commands is to enable the import of exact NURBS descriptions via the Rhino in add-on of ARCHICAD, without losing any of the geometric data in the process. The visualization still relies on tesselation, but the data will stay intact during the process. Of course, using these commands, it is possible to create NURBS geometries by direct coding as well.

### New versions of existing commands in relations with NURBS

- **<code><a href="../reference-guide/primitive-elements.md#COOR3&#95;gdlcommand" rel="noopener" style="color: #529be5;" target="&#95;blank">COOR{3}</a></code>**: The coordinate system of the projection body is included in the COOR{3} command itself, no need to define additional vertexes in the current BODY. Compatible with NURBS bodies (no non-NURBS primitives are needed to set up the texture coordinate system).
- **<code><a href="../reference-guide/3d-projections-in-2d.md#PROJECT24&#95;gdlcommand" rel="noopener" style="color: #529be5;" target="&#95;blank">PROJECT2{4}</a></code>**: adds the possibility to define multiple cutting planes parallel to the X-Y plane, and to control the attributes of the cut and projected parts of the slices, including the line type, pens and fills, within one command.

***Note**: the previous versions of `COOR` commands got deprecated.*

### New Global Variables

- **<code><a href="../reference-guide/wall-door-window-and-wall-end-parameters.md#WALL&#95;TEXTURE&#95;WRAP&#95;gdlglobal" rel="noopener" style="color: #529be5;" target="&#95;blank">WALL&#95;TEXTURE&#95;WRAP</a></code>**: this array contains all data for correct texture alignment of wall-connected objects (wall ends, doors, windows)

### Property related new features

Instead of the existing Application Queries, a series of new **Request Options** are introduced in ARCHICAD 20:

- **<code><a href="../reference-guide/request-options.md#PROPERTIES&#95;OF&#95;PARENT&#95;request" style="color: #529be5;">REQUEST "Properties&#95;Of&#95;Parent"</a></code>**: Returns the properties of the parent object. All properties are returned in one array with the following form: ID, type, group, name. Can be used only in labels. Causes warning if used in parameter script.
- **<code><a href="../reference-guide/request-options.md#PROPERTY&#95;VALUE&#95;OF&#95;PARENT&#95;request" style="color: #529be5;">REQUEST "Property&#95;Value&#95;Of&#95;Parent"</a></code>**: Returns value array of the selected property. Can be used only in labels. Causes warning if used in parameter script.
- **<code><a href="../reference-guide/request-options.md#PROPERTY&#95;NAME&#95;request" style="color: #529be5;">REQUEST "Property&#95;Name"</a></code>**: Returns the type, group and name of the selected property. Can be used only in labels. Causes warning if used in parameter script.

In addition, new **User Interface commands** were created to support the visualization of the above requests:

- <code><strong><a href="../reference-guide/the-user-interface-script.md#UI&#95;CUSTOM&#95;POPUP&#95;INFIELD&#95;gdlcommand" style="color: #529be5;">UI&#95;CUSTOM&#95;POPUP&#95;INFIELD</a></strong></code> (and version {2} supporting string variable input): Generates a popup for a value list of a parameter defined in the User Interface script to avoid using the Parameter script. Suitable value lists which can not be requested in Parameter script.
- <code><strong><a href="../reference-guide/the-user-interface-script.md#UI&#95;CUSTOM&#95;POPUP&#95;LISTITEM&#95;gdlcommand" style="color: #529be5;">UI&#95;CUSTOM&#95;POPUP&#95;LISTITEM</a></strong></code> (and version {2} supporting string variable input): Generates a listitem with popup for a value list of a parameter defined in the User Interface script to avoid using the Parameter script. Suitable for value lists which can not be requested in Parameter script.

### Additional new REQUEST Options

In addition to the above, here is a list of some more new requests:

- **<code><a href="../reference-guide/request-options.md#SUM&#95;WITH&#95;ROUNDING&#95;request" style="color: #529be5;">REQUEST{3} "Sum&#95;with&#95;rounding"</a></code>**: Returns the sum of the numbers in `addends_array`, with rounding according to the “Calculate Totals by” project preference. This preference can be found in Project Preferences / Calculation Units and Rules.
- **<code><a href="../reference-guide/request-options.md#AUTOTEXT&#95;LIST&#95;request" style="color: #529be5;">REQUEST "AUTOTEXT&#95;LIST"</a></code>**: Returns one AUTOTEXT array of the autotexts used in the project with the following triplets [“ID”, “Category”, Name”]. Causes warning if used in parameter script. Can be used only in UI script.
- **<code><a href="../reference-guide/request-options.md#CONFIGURATION&#95;NUMBER&#95;request" rel="noopener" style="color: #529be5;" target="&#95;blank">REQUEST "Configuration&#95;number"</a></code>**: Returns the configuration number of the current ARCHICAD license. Causes warning if used in parameter script.

### Additional new Fix Named Optional Parameters

The following parameters can be used to customize label frame and pointer connection:

- **<code><a href="../reference-guide/fix-named-optional-parameters.md#AC&#95;BDISABLELABELFRAMEDISPLAY&#95;gdlglobal" style="color: #529be5;">ac&#95;bDisableLabelFrameDisplay</a></code>**: enable/disable built-in rectangular frame display in connection with Pointer
- **<code><a href="../reference-guide/fix-named-optional-parameters.md#AC&#95;BCUSTOMPOINTERCONNECTION&#95;gdlglobal" style="color: #529be5;">ac&#95;bCustomPointerConnection</a></code>**: set up custom connection points on a label head using special hotspots

### Enhanced GDL commands

- **<code><a href="../reference-guide/the-user-interface-script.md#UI&#95;RADIOBUTTON2&#95;gdlcommand" style="color: #529be5;">UI&#95;RADIOBUTTON{2}</a></code>**: option to use the command with string expressions as well.
- **<code><a href="../reference-guide/the-user-interface-script.md#UI&#95;INFIELD4&#95;gdlcommand" style="color: #529be5;">UI&#95;INFIELD</a></code>**: new method `9` introduced to position popup arrow outside the drawing area (opposed to method 3).
- **<code><a href="../reference-guide/functions.md#STR2&#95;gdlcommand" style="color: #529be5;">STR{2}</a></code>**: new flag `*7` to return fractional part in extra accuracy string for inch-type formats (fi, ffi)

### Deprecated commands and functions

Due to some of the new features of ARCHICAD 20, some of the existing commands got deprecated:

- **`COOR`**: the old versions will work, but COOR{3} is the new standard
- **`REQUEST "Constr_Fills_display"`**: the returned value will always be 6 by default (Cut fill patterns: as in Settings).

### Recommended updates of existing library parts

As a follow up to the [parameter script clean-up in ARCHICAD 19](new-gdl-features-in-19.md#ParamScriptRestrictGlobals), **the restrictions of Global Variable, Request and Application Query use in Parameter Script will be in full-effect starting from ARCHICAD 20**, to ensure the parameter value consistency of a library part, and the validity of returned values in all views, contexts, and TeamWork environment.  
The occurrence of these items in parameter script will cause additional GDL warnings, and **the functionality changes as well:**

- the request expression will always return 0
- the requested values will get a type-matching default value (empty string or zero)

For more detailed information, please consult:

- the section called [Global Variables](../reference-guide/global-variables.md) for a list of not supported globals
- the section called [REQUEST Options](../reference-guide/request-options.md) for a list of not supported requests
- the section called [Application Query Options](../reference-guide/application-query-options.md) for a list of not supported application queries
