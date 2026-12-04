---
title: New GDL Features in Archicad 25
old_url: https://gdl.graphisoft.com/new-features-guide/new-gdl-features-in-archicad-25/
wp_id: 19097
---

# New GDL Features in Archicad 25

This section contains a fly-through of the new GDL features in ARCHICAD 25.

### New property type: BUILTINPROPERTY

Built-in properties and built-in component properties can be requested using a fixed string property ID. See the section called [“Built-in Property Guide”](../reference-guide/built-in-property-guide.md).

### New Property Requests

A series of new property REQUESTs are introduced in ARCHICAD 25. In contrast with `Properties_Of_Parent`, `Component_Properties_Of_Parent` requests, these variations can return the newly introduced built-in properties too, and provide better organized property tree.

- `REQUEST("Property_Tree_Of_Parent")` for property of parent element.
- `REQUEST("Component_Property_Tree_Of_Parent")` for property of component of parent element.

### New Global Variables

New global variables have been added to support the newly introduced Survey Point of the project and to enhance label capabilities by geometry information of parent elements. Please, refer to each global for the exact environmental information.

- `SYMB_POS_FROM_SURVEY_POINT` defines calculated coordinates of the object’s position relative to the Survey Point of the project. Applied for objects.
- `LABEL_ASSOC_ELEM_GEOMETRY` defines reference line of the associated walls. Applied for labels.
- `STAIR_BREAKMARK_GEOMETRY` defines geometry of the breakmarks. Applied for labels placed on stairs.

### New localizable container called Library Package

Using the `LP_XMLConverter` tool, an LCF can be packaged into Library Package format (.libpack), which is capable of storing localization information (mapping tables and dictionaries for translation).

Parameter descriptions and string parameters of the packaged library parts are translated while loading the active library. Localizable strings are translated while compiling the script.

The syntax for localized strings is listed in the section called “Strings”.
