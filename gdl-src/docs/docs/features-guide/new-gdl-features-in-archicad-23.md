---
title: New GDL Features in Archicad 23
old_url: https://gdl.graphisoft.com/new-features-guide/new-gdl-features-in-archicad-23/
wp_id: 18332
---

# New GDL Features in Archicad 23

This section contains a fly-through of the new GDL features in ARCHICAD 23.

### New data type: dictionary

It is now possible to organize variables and parameters in a structured way, similar to many other languages. Dictionary data type – declared with the keyword <code><a href="../reference-guide/expressions.md#DICT&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">DICT</a></code> – is a hierarchical collection of key-value pairs, where values can be other dictionaries or arrays too.

```
dict pointA, object
pointA.x = 1
pointA.y = 2
object.parts[3].edges[4].points[5] = pointA
```

This technique

- allows more readable and easier-to-maintain code
- can be used when more-than-two dimensional arrays would be needed
- reduces the number of variables needed for data exchange between AC and GDL objects (global variables and requests)
- reduces the number of parameters needed for data exchange between objects and macros

For more detailed info, see

- general syntax: [Structured types](../reference-guide/rules-of-gdl-syntax.md#StructuredTypes_section) section of the manual, <code><a href="../reference-guide/expressions.md#DICT&#95;gdlcommand">DICT</a></code> keyword
- new functions: <code><a href="../reference-guide/expressions.md#HASKEY&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">HASKEY</a></code>, <code><a href="../reference-guide/expressions.md#HASKEY&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">REMOVEKEY</a></code>, [PolyOperations](../reference-guide/polygon-operations-extension.md#Dictionary) functions
- new return type: <code><a href="../reference-guide/file-operations.md#VARTYPE&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">VARTYPE</a></code>
- globals using dict data type: <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;SYMBOL&#95;GEOMETRY&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;SYMBOL&#95;GEOMETRY</a></code>, <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;HEADERHEIGHT&#95;VALUES&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;HEADERHEIGHT&#95;VALUES</a></code>, <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;CENTERHEIGHT&#95;VALUES&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;CENTERHEIGHT&#95;VALUES</a></code>, <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;SILLHEIGHT&#95;VALUES&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;SILLHEIGHT&#95;VALUES</a></code>
- requests using dict data type: <code><a href="../reference-guide/request-options.md#COMPONENT&#95;IDS&#95;OF&#95;PARENT&#95;request" rel="noopener noreferrer" target="&#95;blank">"Component&#95;Ids&#95;Of&#95;Parent"</a></code>, <code><a href="../reference-guide/request-options.md#COMPONENT&#95;PROPERTY&#95;VALUES&#95;OF&#95;PARENT&#95;request" rel="noopener noreferrer" target="&#95;blank">"Component&#95;Property&#95;Values&#95;Of&#95;Parent"</a></code>, <code><a href="../reference-guide/request-options.md#PROPERTY&#95;VALUES&#95;OF&#95;PARENT&#95;request" rel="noopener noreferrer" target="&#95;blank">"Property&#95;Values&#95;Of&#95;Parent"</a></code>

### New functions in PolyOperations add-on

Polygons/polylines can be given as a dictionary when communicating with the [PolyOperations](../reference-guide/polygon-operations-extension.md#Dictionary) add-on. The general workflow is the same, storing/reading can be simplified with these functions:

- <code><a href="../reference-guide/polygon-operations-extension.md#StoreDictPolyline" rel="noopener noreferrer" target="&#95;blank">StoreDictPolyline</a></code>, <code><a href="../reference-guide/polygon-operations-extension.md#StoreDictPolygon" rel="noopener noreferrer" target="&#95;blank">StoreDictPolygon</a></code>
- <code><a href="../reference-guide/polygon-operations-extension.md#GetSourceDictPolygon" rel="noopener noreferrer" target="&#95;blank">GetSourceDictPolyline</a></code>, <code><a href="../reference-guide/polygon-operations-extension.md#GetSourceDictPolygon" rel="noopener noreferrer" target="&#95;blank">GetSourceDictPolygon</a></code>
- <code><a href="../reference-guide/polygon-operations-extension.md#GetDestinationDictPolygon" rel="noopener noreferrer" target="&#95;blank">GetDestinationDictPolyline</a></code>, <code><a href="../reference-guide/polygon-operations-extension.md#GetDestinationDictPolygon" rel="noopener noreferrer" target="&#95;blank">GetDestinationDictPolygon</a></code>

The dictionary structure is the same as <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;SYMBOL&#95;GEOMETRY&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;SYMBOL&#95;GEOMETRY.polygon2D</a></code>.

### New tool: Opening

The new opening tool’s 2D symbol is a GDL object. New symbols can be created using the subtype `General GDL Object / Documentation Element / Opening Symbol`.  
An opening has two independent symbols, one shown when the opening is cut (in a wall), the other when the opening is viewed (in a slab).

For more detailed info, see

- <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;SYMBOL&#95;DISPLAY&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;SYMBOL&#95;DISPLAY</a></code>
- <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;SYMBOL&#95;GEOMETRY&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;SYMBOL&#95;GEOMETRY</a></code>
- <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;HEIGHT&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;HEIGHT</a></code>
- <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;WIDTH&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;WIDTH</a></code>
- <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;HEADERHEIGHT&#95;VALUES&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;HEADERHEIGHT&#95;VALUES</a></code>
- <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;CENTERHEIGHT&#95;VALUES&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;CENTERHEIGHT&#95;VALUES</a></code>
- <code><a href="../reference-guide/opening-parameters.md#OPENING&#95;SILLHEIGHT&#95;VALUES&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">OPENING&#95;SILLHEIGHT&#95;VALUES</a></code>
- <code><a href="../reference-guide/general-object-parameters.md#GLOB&#95;ELEM&#95;TYPE&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">GLOB&#95;ELEM&#95;TYPE</a></code>

### Updated tools: Beam and Column

With the updated Beam and Column tools it is possible to model multi-segmented elements. New labels can be chosen to be placed on the elements or on segments, labels placed on segments receive a new <code><a href="../reference-guide/general-object-parameters.md#GLOB&#95;ELEM&#95;TYPE&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">GLOB&#95;ELEM&#95;TYPE</a></code>. Most of the Beam and Column global variables are available for them, for availability details see [Beam and Column global variables](../reference-guide/column-parameters-available-for-listing-and-labels-only.md).

For more detailed info, see:

- <code><a href="../reference-guide/general-object-parameters.md#GLOB&#95;ELEM&#95;TYPE&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">GLOB&#95;ELEM&#95;TYPE</a></code>
- <code><a href="../reference-guide/column-beam-and-slab-parameters.md#BEAM&#95;SEGMENT&#95;INDEX&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">BEAM&#95;SEGMENT&#95;INDEX</a></code>
- <code><a href="../reference-guide/column-beam-and-slab-parameters.md#COLU&#95;SEGMENT&#95;INDEX&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">COLU&#95;SEGMENT&#95;INDEX</a></code>
- <code><a href="../reference-guide/column-beam-and-slab-parameters.md#BEAM&#95;SEGMENT&#95;INFO&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">BEAM&#95;SEGMENT&#95;INFO</a></code>
- <code><a href="../reference-guide/column-beam-and-slab-parameters.md#COLU&#95;SEGMENT&#95;INFO&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">COLU&#95;SEGMENT&#95;INFO</a></code>
- deprecated <code><a href="../reference-guide/deprecated-global-variables.md#BEAM&#95;CROSSSECTION&#95;TYPE&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">BEAM&#95;CROSSSECTION&#95;TYPE</a></code>
- deprecated <code><a href="../reference-guide/deprecated-global-variables.md#COLU&#95;CROSSSECTION&#95;TYPE&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">COLU&#95;CROSSSECTION&#95;TYPE</a></code>
- deprecated <code><a href="../reference-guide/deprecated-parameters.md#ac&#95;beam&#95;crosssection&#95;type&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ac&#95;beam&#95;crosssection&#95;type</a></code>
- deprecated <code><a href="../reference-guide/deprecated-parameters.md#ac&#95;colu&#95;crosssection&#95;type&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ac&#95;colu&#95;crosssection&#95;type</a></code>

### New Property requests

From ARCHICAD 23 Building Materials can have Properties and Classifications. The properties of the building materials are referred to as component properties, as these properties belong to a component of the parent element. To display these properties new [requests](../reference-guide/request-options.md) have been introduced, which are available in Labels.

The input and output values of [“Component_Ids_Of_Parent”](../reference-guide/request-options.md#COMPONENT_IDS_OF_PARENT_request) and [“Component_Property_Values_Of_Parent”](../reference-guide/request-options.md#COMPONENT_PROPERTY_VALUES_OF_PARENT_request) requests are in the new dictionary format, “Component_Properties_Of_Parent” has the same input and output data structure as the existing “Properties_Of_Parent” request.

- [“Component_Ids_Of_Parent”](../reference-guide/request-options.md#COMPONENT_IDS_OF_PARENT_request) The available Building Material components in the parent element are identified by ARCHICAD, these IDs are available through the “Component_Ids_Of_Parent” request.
- [“Component_Property_Values_Of_Parent”](../reference-guide/request-options.md#COMPONENT_PROPERTY_VALUES_OF_PARENT_request) To get the component property values of a parent element, the new “Component_Property_Values_Of_Parent” request can be used. It returns the property values for a given component with any number of given property IDs.
- [“Component_Properties_Of_Parent”](../reference-guide/request-options.md#COMPONENT_PROPERTIES_OF_PARENT_request) For the Property selection on the User Interface the “Component_Properties_Of_Parent” has been introduced. This request is similar to [“Properties_Of_Parent”](../reference-guide/request-options.md#PROPERTIES_OF_PARENT_request), except that it returns the available component properties of the parent element.
- [“Property_Values_Of_Parent”](../reference-guide/request-options.md#PROPERTY_VALUES_OF_PARENT_request) A new version of the [“Property_Value_Of_Parent”](../reference-guide/request-options.md#PROPERTY_VALUE_OF_PARENT_request) request is available: “Property_Values_Of_Parent”. This request’s input and output values are defined in the new dictionary format. Unlike “Property_Value_Of_Parent”, multiple property IDs can be defined as dictionary keys, and multiple property values are returned.

### Diagnostics mode

There is a new menu command that allows easier debugging where the [GDL Debugger](../../tips-and-tricks/how-to-use-the-gdl-debugger.md) doesn’t work (complex tools like Curtain Wall, Stair, Railing, Opening or debugging the contents of dictionaries). In the Library Developer Menu (it can be added via Work Environment / Menus) the *Library Part Diagnostics Mode* menu item toggles the <code><a href="../reference-guide/general-object-parameters.md#GLOB&#95;DIAGNOSTICS&#95;MODE&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">GLOB&#95;DIAGNOSTICS&#95;MODE</a></code> global. It can be used to write conditional <code><a href="../reference-guide/output-in-an-alert-box-or-report-window.md#PRINT&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">PRINT</a></code> commands and/or show hidden parameters on the UI that control the debugging process. The model is not automatically rebuilt after toggling the menu, use Rebuild & Regenerate (Ctrl-Alt-Shift-R) to re-run the scripts.  
Some ARCHICAD library parts use this feature, make sure to publish plans with the menu item turned off.

### Command updates and extended versions

- <code><a href="../reference-guide/shapes-generated-from-polylines.md#TUBE&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">TUBE</a></code> and <code><a href="../reference-guide/shapes-generated-from-polylines.md#TUBE2&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">TUBE{2}</a></code> Edge elimination (automatically hidden lines where two faces meet in the same plane with the same surface) is possible with these commands too. Similarly to <code><a href="../reference-guide/basic-shapes.md#CPRISM&#95;3&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">CPRISM&#95;{3}</a></code>, masks can be given for the whole body to control base, end, longitudinal and sectional edges.
- new <code><a href="../reference-guide/shapes-generated-from-polylines.md#COONS2&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">COONS{2}</a></code> It is possible to hide the boundaries of a <code><a href="../reference-guide/shapes-generated-from-polylines.md#COONS&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">COONS</a></code> with a smooth surface.
- new <code><a href="../reference-guide/shapes-generated-from-polylines.md#RULEDSEGMENTED2&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">RULEDSEGMENTED{2}</a></code> It is possible to assign different materials to each segment..
- <code><a href="../reference-guide/request-options.md#ASSOCLP&#95;PARVALUE&#95;WITH&#95;request" rel="noopener noreferrer" target="&#95;blank">"ASSOCLP&#95;PARVALUE"</a></code> and <code><a href="../reference-guide/request-options.md#ASSOCLP&#95;PARVALUE&#95;WITH&#95;request" rel="noopener noreferrer" target="&#95;blank">"ASSOCLP&#95;PARVALUE&#95;WITH&#95;DESCRIPTION"</a></code> requests can handle parameters of profile type.
- **Documentation** We made some clarifications in the Reference Guide, look them up if you use these:
  - <code><a href="../reference-guide/parameters-for-labels.md#AC&#95;LabelPointerLineType&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">AC&#95;LabelPointerLineType</a></code> – type
  - <code><a href="../reference-guide/parameters-for-labels.md#AC&#95;LabelPointerPen&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">AC&#95;LabelPointerPen</a></code> – type
  - <code><a href="../reference-guide/parameters-for-labels.md#AC&#95;bLabelFrame&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">AC&#95;bLabelFrame</a></code> – type
  - <code><a href="../reference-guide/parameters-read-by-archicad.md#AC&#95;HOLESIDEMATERIAL&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ac&#95;holeSideMaterial</a></code> – previously existing, but undocumented
  - <code><a href="../reference-guide/parameters-read-by-archicad.md#AC&#95;HOLEMATERIALCURVED&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ac&#95;holeMaterialCurved</a></code> – previously existing, but undocumented
  - <code><a href="../reference-guide/file-operations.md#VARTYPE&#95;gdlcommand" rel="noopener noreferrer" target="&#95;blank">VARTYPE</a></code> – undocumented return value 3 for groups, new value 4 for dictionaries
  - <code><a href="../reference-guide/polygon-operations-extension.md#CentreOfGravity" rel="noopener noreferrer" target="&#95;blank">"CentreOfGravity"</a></code> – previously existing, but undocumented [PolyOperations](../reference-guide/polygon-operations-extension.md) function

### IFC4

The IFC Add-on uses IFC4 standard instead of IFC 2×3. There are some minor changes in these these fix-named parameters:

- <code><a href="../reference-guide/parameters-for-add-ons.md#IFC&#95;OPTYPE- DOORS&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ifc&#95;optype</a></code> – new opening type for Doors
- <code><a href="../reference-guide/parameters-for-add-ons.md#IFC&#95;OPTYPE-TRANSPORTELEMENTS&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ifc&#95;optype</a></code>, <code><a href="../reference-guide/parameters-for-add-ons.md#IFC&#95;CAPACITYBYWEIGHT&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ifc&#95;CapacityByWeight</a></code> and <code><a href="../reference-guide/parameters-for-add-ons.md#IFC&#95;CAPACITYBYNUMBER&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ifc&#95;CapacityByNumber</a></code> – deprecated for Transport Elements
- <code><a href="../reference-guide/parameters-for-add-ons.md#IFC&#95;SUBTYPE&#95;gdlglobal" rel="noopener noreferrer" target="&#95;blank">ifc&#95;subtype</a></code> – new types for MEP elements

### New source format with LP_XMLConverter

The [LP_XMLConverter tool](../../tips-and-tricks/how-to-use-the-lp_xmlconverter-tool.md) can convert to and from a new type of source format called HSF. Library parts are stored in the same folder as images, the xml source is split into smaller xml files and separate .gdl scripts.  
LCF and GSM made from XML is fully compatible in ARCHICAD with one made from HSF, conversion between HSF and XML can be done using LP_XMLConverter via the GSM format.
