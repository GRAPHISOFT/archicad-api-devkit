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

- <code>REQUEST("<a href="../reference-guide/request-options.md#PROPERTY&#95;TREE&#95;OF&#95;PARENT&#95;request" rel="noopener" target="&#95;blank">Property&#95;Tree&#95;Of&#95;Parent</a>")</code> for property of parent element.
- <code>REQUEST("<a href="../reference-guide/request-options.md#COMPONENT&#95;PROPERTY&#95;TREE&#95;OF&#95;PARENT&#95;request" rel="noopener" target="&#95;blank">Component&#95;Property&#95;Tree&#95;Of&#95;Parent</a>")</code> for property of component of parent element.

### New Global Variables

New global variables have been added to support the newly introduced Survey Point of the project and to enhance label capabilities by geometry information of parent elements. Please, refer to each global for the exact environmental information.

- <code><a href="../reference-guide/general-object-parameters.md#SYMB&#95;POS&#95;FROM&#95;SURVEY&#95;POINT&#95;gdlglobal" rel="noopener" target="&#95;blank">SYMB&#95;POS&#95;FROM&#95;SURVEY&#95;POINT</a></code> defines calculated coordinates of the object’s position relative to the Survey Point of the project. Applied for objects.
- <code><a href="../reference-guide/label-parameters.md#LABEL&#95;ASSOC&#95;ELEM&#95;GEOMETRY&#95;gdlglobal" rel="noopener" target="&#95;blank">LABEL&#95;ASSOC&#95;ELEM&#95;GEOMETRY</a></code> defines reference line of the associated walls. Applied for labels.
- <code><a href="../reference-guide/stair-parameters.md#STAIR&#95;BREAKMARK&#95;GEOMETRY&#95;gdlglobal" rel="noopener" target="&#95;blank">STAIR&#95;BREAKMARK&#95;GEOMETRY</a></code> defines geometry of the breakmarks. Applied for labels placed on stairs.

### New localizable container called Library Package

Using the `LP_XMLConverter` tool, an LCF can be packaged into Library Package format (.libpack), which is capable of storing localization information (mapping tables and dictionaries for translation).

Parameter descriptions and string parameters of the packaged library parts are translated while loading the active library. Localizable strings are translated while compiling the script.

The syntax for localized strings is listed in the section called “Strings”.
