---
title: "The Properties Script"
docbook_id: ThePropertiesScript_section
---

# The Properties Script

Library parts have a GDL window reserved for the Properties script.
This script allows you to make library part properties dependent on parameters, and, through a directive, define their place in the final
component list. By using a few commands,
it is possible to define in the script local descriptors and components.
Descriptors and components from external databases can also be referenced.
Code lengths cannot exceed 32 characters.

In the Properties script, you can use any GDL command that does not generate a shape.

<a id="DATABASE_SET_gdlcommand"></a>

## DATABASE_SET

```
DATABASE_SET set_name [, descriptor_name, component_name, unit_name, key_name,
        criteria_name, list_set_name]
```

Database set definition or Database set selection.
If this command is placed in a MASTER_GDL script, it will define a Database set
containing Descriptor, Component, Unit, Key, Criteria and List Scheme files.

This Database set name can then be referenced from Properties Scripts
using the same command with only the set_name parameter as a directive,
by selecting the actual Database set that REF COMPONENTs and REF DESCRIPTORs refer to.
The default Database set name is "Default Set", and will be used if no other set has been selected.
The default Database set file names are: DESCDATA, COMPDATA, COMPUNIT, LISTKEY, LISTCRIT, LISTSET.
All these names get translated in localized Archicad versions.

Scripts can include any number of DATABASE_SET selections.

<code><b>set&#95;name: </b></code>database set name.

<code><b>descriptor&#95;name: </b></code>descriptor data file name.

<code><b>component&#95;name: </b></code>component data file name.

<code><b>unit&#95;name: </b></code>unit data file name.

<code><b>key&#95;name: </b></code>key data file name.

<code><b>criteria&#95;name: </b></code>criteria file name.

<code><b>list&#95;set&#95;name: </b></code>list Scheme file name.

<a id="DESCRIPTOR_gdlcommand"></a>

## DESCRIPTOR

```
DESCRIPTOR name [, code, keycode]
```

Local descriptor definition. Scripts can include any number of DESCRIPTORs.

<code><b>name: </b></code>
can extend to more than one line. New lines can be defined by the character '\n' and tabulators by '\t'.
Adding '\' to the end of a line allows you to continue the string in the next line without adding a new line.
Inside the string, if the '\' character is doubled (\\), it will lose its control function and simply mean '\'.
The length of the string (including the new line characters) cannot exceed 255 characters:
additional characters will be simply cut by the compiler. If you need a longer text, use several DESCRIPTORs.

<code><b>code: </b></code>string, defines a code for the descriptor.

<code><b>keycode: </b></code>string, reference to a key in an external database.

The key will be assigned to the descriptor.

<a id="REFDESCRIPTOR_gdlcommand"></a>

## REF DESCRIPTOR

```
REF DESCRIPTOR code [, keycode]
```

Reference by code and keycode string to a descriptor in an external database.

<a id="COMPONENT_gdlcommand"></a>

## COMPONENT

```
COMPONENT name, quantity, unit [, proportional_with, code, keycode, unitcode]
```

Local component definition. Scripts can include any number of COMPONENTs.

<code><b>name: </b></code>the name of the component (max. 128 characters).

<code><b>quantity: </b></code>a numeric expression.

<code><b>unit: </b></code>the string used for unit description.

<code><b>proportional&#95;with: </b></code>
a code between 1 and 6.
When listing, the component quantity defined above will be automatically multiplied by a value calculated for the current listed element:

`1:`item,

`2:`length,

`3:`surface A,

`4:`surface B,

`5:`surface,

`6:`volume.

<code><b>code: </b></code>string, defines a code for the component.

<code><b>keycode: </b></code>string, reference to a key in an external database. The key will be assigned to the component.

<code><b>unitcode: </b></code>
string, reference to a unit in an external database that controls the output format of the component quantity.
This will replace the locally defined unit string.

<a id="REFCOMPONENT_gdlcommand"></a>

## REF COMPONENT

```
REF COMPONENT code [, keycode [, numeric_expression]]
```

Reference by code and keycode string to a component in an external database.
The value to multiply by in the component database can be overwritten by the optional numeric expression specified here.

<a id="BINARYPROP_gdlcommand"></a>

## BINARYPROP

```
BINARYPROP
```

Binaryprop is a reference to the binary properties data (components and descriptors)
defined in the library part in the Components and Descriptors sections.

DATABASE_SET directives have no effect on the binary
data.

<a id="SURFACE3D_gdlcommand"></a>

## SURFACE3D

```
SURFACE3D ()
```

The Surface 3D () function gives you the surface of the 3D shape of the library part.

Warning: If you place two or more shapes in the same location with the same parameters,
this function will give you the total sum of all shapes’ surfaces.

<a id="VOLUME3D_gdlcommand"></a>

## VOLUME3D

```
VOLUME3D ()
```

The Volume 3D () function gives you the volume of the 3D shape of the library part.

Warning: If you place two or more shapes in the same location with the same parameters,
this function will give you the total sum of all shapes’ volumes.

<a id="POSITION_gdlcommand"></a>

## POSITION

```
POSITION position_keyword
```

Effective only in the Component List.

Changes only the type of the element the following descriptors and components are associated to.
If there are no such directives in the Properties script, descriptors and components will be listed with their default element types.

<code><b>position&#95;keyword: </b></code>keywords are the following:

`WALLS`

`COLUMNS`

`BEAMS`

`DOORS`

`WINDOWS`

`OBJECTS`

`CEILS`

`PITCHED_ROOFS`

`LIGHTS`

`HATCHES`

`ROOMS`

`MESHES`

A directive remains valid for all succeeding DESCRIPTORs and COMPONENTs until the next directive is ascribed.
A script can include any number of directives.

**Example:**

```
DESCRIPTOR "\tPainted box.\n\t Properties:\n\
\t\t - swinging doors\n\
\t\t - adjustable height\n\
\t\t - scratchproof"
REF DESCRIPTOR "0001"
s = SURFACE3D () !wardrobe surface
COMPONENT "glue", 1.5, "kg"
COMPONENT "handle", 2*c, "nb" !c number of doors
COMPONENT "paint", 0.5*s, "kg"
POSITION WALLS
REF COMPONENT "0002"
```

<a id="DRAWING_gdlcommand"></a>

## DRAWING

```
DRAWING
```

DRAWING: Refers to the drawing described in the 2D script of the same library part. Use it to place drawings in your bill of materials.
