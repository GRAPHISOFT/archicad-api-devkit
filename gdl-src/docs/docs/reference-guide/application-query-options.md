---
title: "Application Query Options"
docbook_id: APPQUERYOptions_section
---

# Application Query Options

```
n = APPLICATION_QUERY (extension_name, parameter_string, variable1, variable2, ...)
```

Below is a list of request functions Archicad can provide with the help of the APPLICATION_QUERY command.
These request options are given in the `extension_name` and the `parameter_string` parameter of the command.
Note, that the query options and return values of an APPLICATION_QUERY may vary according to the execution context.

The use of the following application query types in parameter script is not supported.
These queries cause GDL warnings starting from Archicad 19, and will return either 0 or empty string starting from the next versions.
The restriction applies to:

- "document_feature"

## Document feature

This command can return features of the active document/view.
Currently there is only one feature it can return - the view direction of the document.
These type of queries are restricted from the parameter script and cause GDL warnings.

#### View direction

```
n = APPLICATION_QUERY ("document_feature", "view_direction", type)
```

This command returns the viewing direction of the current document type in which the object is being visualized.
This command has no additional parameters.

<code><b>type: </b></code>Returned type values:

`"vertical_only":`for floor plan

`"horizontal_only":`for section and elevation generated from 3D (not when the object is placed into a S/E)

`"free":`for 3D and 3D document

`"none"`

`"unset"`

## MEP System

This command returns MEP system types and information about MEP systems.
It has more functions which can be addressed via the `parameter_string` parameter:

#### Get MEP Systems

```
DIM d[2][]
```

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetMEPSystems(domain)", d)
```

<code><b>domain: </b></code>MEP classification index (DuctWork – 1, PipeWork – 2) (GDL defines the MEP classifications based on connector class)

<code><b>d: </b></code>Array of values:

`[2*k-1]:`MEP system index

`[2*k]:`MEP system name

<code><b>n: </b></code>Number of MEP systems multiplied by 2.

#### Get Domain

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetDomain(idx)", d)
```

<code><b>idx: </b></code>MEP system index

<code><b>d: </b></code>domains (integer)

`1:`DuctWork

`2:`PipeWork

`3:`Duct- and PipeWork

`4:`Cabling

`5:`DuctWork and Cabling

`6:`PipeWork and Cabling

`7:`DuctWork, PipeWork and Cabling

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Get Contour Pen

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetContourPen(idx)", pen)
```

<code><b>idx: </b></code>MEP system index

<code><b>pen: </b></code>contour pen index (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Get Fill Pen

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetFillPen(idx)", pen)
```

<code><b>idx: </b></code>MEP system index

<code><b>pen: </b></code>fill pen index (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Get Background Pen

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetBgPen(idx)", pen)
```

<code><b>idx: </b></code>MEP system index

<code><b>pen: </b></code>background pen index (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Get Fill Type

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetFillType(idx)", filltype)
```

<code><b>idx: </b></code>MEP system index

<code><b>filltype: </b></code>fill type index (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Get Center Line Type

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetCenterLineType(idx)", line)
```

<code><b>idx: </b></code>MEP system index

<code><b>line: </b></code>center line type index (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Get Center Line Pen

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetCenterLinePen(idx)", pen)
```

<code><b>idx: </b></code>MEP system index

<code><b>pen: </b></code>center line pen index (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Get System Material

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetSystemMaterial(idx)", material)
```

<code><b>idx: </b></code>MEP system index

<code><b>material: </b></code>system material index (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Get Insulation Material

```
n = APPLICATION_QUERY ("MEPSYSTEM", "GetInsulationMaterial(idx)", material)
```

<code><b>idx: </b></code>MEP system index

<code><b>material: </b></code>insulation material index (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

## MEP Modeler

This command returns whether MEP modeler is active.
It has one function which can be addressed via the `parameter_string` parameter:

#### Is Available

```
n = APPLICATION_QUERY ("MEPMODELER", "IsAvailable()", isavailable)
```

<code><b>isavailable: </b></code>MEP Modeler is present (integer)

<code><b>n: </b></code>1 if successful, 0 otherwise

## MEP Connection Type

This command returns the connection types and the styles of connection types.
It has two functions which can be addressed via the `parameter_string` parameter:

#### Get Connection Types

```
DIM d[2][]
```

```
n = APPLICATION_QUERY ("MEPCONNECTIONTYPE", "GetConnectionTypes(connectorClass)", d)
```

<code><b>connectorClass: </b></code>connector class (Duct – 1, Pipe – 2, Cable carrier – 3)

<code><b>d: </b></code>Array of values:

`[2*k-1]:`connection type GUID

`[2*k]:`connection type name

<code><b>n: </b></code>Number of connection types multiplied by 2.

#### Get Connection Type Style

```
DIM d[]
```

```
n = APPLICATION_QUERY ("MEPCONNECTIONTYPE", "GetConnectionTypeStyle(connectorClass)", d)
```

<code><b>connectorClass: </b></code>connector class (Duct – 1, Pipe – 2, Cable carrier – 3)

<code><b>d: </b></code>Array of values:

`[]:`connection type styles

<code><b>n: </b></code>Number of connection types.

## MEP Flexible Segment

This command returns the geometry of flexible segments.
It has four functions which can be addressed via the `parameter_string` parameter:

#### Start Sectioning

```
n = APPLICATION_QUERY ("MEPFLEXIBLESEGMENT", "StartSectioning()", r)
```

Indicates that sectioning has begun.

<code><b>r: </b></code>not used

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Add Control Point

```
n = APPLICATION_QUERY ("MEPFLEXIBLESEGMENT", "AddControlPoint(x; y; z)", r)
```

Provides a control point to the add-on.

<code><b>AddControlPoint: </b></code>

`x:`X coordinate of the control point

`y:`Y coordinate of the control point

`z:`Z coordinate of the control point

<code><b>r: </b></code>not used

<code><b>n: </b></code>1 if successful, 0 otherwise

#### Add Direction and Width Vector

```
n = APPLICATION_QUERY ("MEPFLEXIBLESEGMENT",
                 "AddDirectionAndWidthVector(i; dx; dy; dz; wx; wy; wz)", r)
```

Provides the direction and side vectors of the ends of spline to add-on. It is called twice.

<code><b>AddDirectionAndWidthVector: </b></code>

`i:`id of port (1: 0. port, 2: 1. port etc.)

`dx:`X component of direction vector of the port

`dy:`Y component of direction vector of the port

`dz:`Z component of direction vector of the port

`wx:`X component of side vector of the port

`wy:`Y component of side vector of the port

`wz:`Z component of side vector of the port

<code><b>r: </b></code>not used

<code><b>n: </b></code>1 if successful, 0 otherwise

#### End Sectioning

```
DIM d[]
```

```
n = APPLICATION_QUERY ("MEPFLEXIBLESEGMENT", "EndSectioning(res)", d)
```

Getting of the result of sectioning.

<code><b>res: </b></code>resolution of sectioning

<code><b>d: </b></code>Array of values:

`[9*k-8]:`X position of k segment

`[9*k-7]:`Y position of k segment

`[9*k-6]:`Z position of k segment

`[9*k-5]:`X component of tangent vector of k segment

`[9*k-4]:`Y component of tangent vector of k segment

`[9*k-3]:`Z component of tangent vector of k segment

`[9*k-2]:`X component of normal vector k segment

`[9*k-1]:`Y component of normal vector k segment

`[9*k]:`Z component of normal vector k segment

<code><b>n: </b></code>Number of segments

## MEP Bend

This command returns the geometry of flexible segment.
It has four functions which can be addressed via the `parameter_string` parameter:

#### Start Sectioning

```
n = APPLICATION_QUERY ("MEPBEND", "GetBendTypeNames()", d)
```

<code><b>d: </b></code>Bend Type Names (examples of INT version)

`"Radius"`

`"Square Throat"`

`"Mitered"`

`"45° Throat with 45° Heel"`

`"45° Throat with 90° Heel"`

`"45° Throat with Radius Heel"`

`"Radius Throat with 90° Heel"`

`"Pleated"`

`"Stamped"`

`"Segmented"`

`"Segmented Standing Seam"`

<code><b>n: </b></code>1 if successful, 0 otherwise

## Parameter Script

This command can return various conditions of the parameter script.
Currently there is only one feature it can return - the distinction of the first run.

#### First Occasion in Progress

```
n = APPLICATION_QUERY ("parameter_script", "firstoccasion_in_progress", isFirstRun)
```

This command returns whether the current run is the first run
or a consequence of a previous execution of the parameter script which changed some parameters.
This command has no additional parameters.

The distinction may be important when a part of the parameter script executes a triggered event
- e.g. it handles the pushing of a function button.

<code><b>isFirstRun: </b></code>The returned value shows whether the current run is the first run

## Core & IFC Properties

These commands return the folder names, parameter names and parameter values of core & IFC properties on the "Classification and Properties" tabpage (ID and Categories, Renovation, IFC Properties). No data is returned from 3d script and the expression result is 0.

Compatibility: up to Archicad 19 the tabpage was called "Tags and Categories". It was renamed "Categories and Properties" in Archicad 20 with adding user-defined properties. These queries do not return user-defined properties.

The order of parameters is the same as on the tabpage.
There are two possible `extension_names` in these commands:

- **"OwnCustomParameters"** returns parameters of the object
- **"ParentCustomParameters"** returns parameters of the object's parent

  Compatibility: in Archicad 20 the data of the parent element (for labels) has been made available with [the "PROPERTIES_OF_PARENT" REQUEST](request-options.md#PROPERTIES_OF_PARENT_gdlrequest) too. These queries return the properties corresponding to "COREPROPERTY" and "IFCPROPERTY" property types.

#### Get Parameter Folder Names

```
DIM folderNamesArray[] ! idString1, shortNameString1, longNameString1,
                       ! ...
                       ! idStringi, shortNameStringi, longNameStringi

n = APPLICATION_QUERY (extension_name, "GetParameterFolderNames()", folderNamesArray)
```

Returns the folder names of core & IFC properties.

<code><b>folderNamesArray: </b></code>String array which contains the foldernames of the properties

<code><b>n / 3: </b></code>Number of folders

#### Get Parameter Names

```
DIM parNamesArray[] ! idString1, shortNameString1, longNameString1,
                    ! ...
                    ! idStringj, shortNameStringj, longNameStringj
                    
n = APPLICATION_QUERY (extension_name, "GetParameterNames(folderID)", parNamesArray)
```

Returns the names of core & IFC properties.

<code><b>GetParameterNames: </b></code>

`folderID:`The ID string of the folder returned from "GetParameterFolderNames".

<code><b>parNamesArray: </b></code>String array which contains the names of the properties

<code><b>n / 3: </b></code>Number of parameters

#### Get Parameter

```
n = APPLICATION_QUERY (extension_name, "GetParameter(parID)", parValue)
```

Returns the value of a core or IFC property.

<code><b>GetParameter: </b></code>

`parID:`The ID string of the parameter returned from "GetParameterNames".

<code><b>parValue: </b></code>String which contains the value of the property

<code><b>n: </b></code>1 if successful, 0 otherwise

**Example:
Querying all core & IFC property values**

```
DIM folderNamesArray[]
n = APPLICATION_QUERY ("OwnCustomParameters", "GetParameterFolderNames()", folderNamesArray)

for i = 1 to vardim1(folderNamesArray) step 3

    DIM parNamesArray[]
    querystring = "GetParameterNames(" + folderNamesArray[i] + ")"
    n = APPLICATION_QUERY ("OwnCustomParameters", querystring, parNamesArray)

    for j = 1 to vardim1(parNamesArray) step 3

        parValue = ""
        querystring = "GetParameter(" + parNamesArray[j] + ")"
        n = APPLICATION_QUERY ("OwnCustomParameters", querystring, parValue)

    next j
next i
```

## Library manager

This command can return various features of the library manager.

#### Ies files

```
n = APPLICATION_QUERY ("LIBRARY_MANAGER", "IES_FILES", ies_files_list)
```

This command returns the list of file names with .ies extensions loaded with the active libraries.

#### User image files

```
n = APPLICATION_QUERY ("LIBRARY_MANAGER", "USER_IMAGE_FILES", image_files_list)
```

This command returns the list of user-provided image file names loaded with the active libraries (image files which are not in the dedicated folders with
names containing [TImg]*, [BImg]*, [UImg]*, or [HImg]*)
