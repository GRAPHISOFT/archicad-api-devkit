---
title: Application Query Options
old_url: https://gdl.graphisoft.com/reference-guide/application-query-options/
wp_id: 891
---

# Application Query Options

```
<a id="APPQUERYOptions_section"></a>n = APPLICATION_QUERY (extension_name, parameter_string, variable1, variable2, ...)
```

Below is a list of request functions can provide with the help of the APPLICATION_QUERY command.  
These request options are given in the `extension_name` and the `parameter_string` parameter of the command.  
Note, that the query options and return values of an APPLICATION_QUERY may vary according to the execution context.

***Compatibility up to ARCHICAD 19**: the use of the listed application queries in parameter scripts (or master scripts run as parameter script) could result in unreliable returned values, and causes GDL warnings.*  
***Compatibility starting from ARCHICAD 20**: the listed queries cause warnings in parameter scripts, and the return value is either 0 or empty string, according to variable type.*

The above restriction applies to:

- “document_feature”

### <a id="idm7974321296"></a>Document feature

<a id="idm7974321296"></a>  
This command can return features of the active document/view.  
Currently there is only one feature it can return – the view direction of the document.  
These type of queries are restricted from the parameter script and cause GDL warnings.

#### <a id="idm7974320352"></a>View direction

```
<a id="idm7974320352"></a>n = APPLICATION_QUERY ("document_feature", "view_direction", type)
```

<a id="idm7974320352"></a>  
This command returns the viewing direction of the current document type in which the object is being visualized.  
This command has no additional parameters.

<a id="idm7974320352"></a>

`type:` Returned type values:

`"vertical_only":` for floor plan

`"horizontal_only":` for section and elevation generated from 3D (not when the object is placed into a S/E)

`"free":` for 3D and 3D document

`"none"`

`"unset"`

### <a id="idm7974314096"></a>MEP System

<a id="idm7974314096"></a>  
This command returns MEP system types and information about MEP systems.  
It has more functions which can be addressed via the `parameter_string` parameter:

#### <a id="idm7974312848"></a>Get MEP Systems

```
<a id="idm7974312848"></a>DIM d[2][]
```

```
<a id="idm7974312848"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetMEPSystems(domain)", d)
```

<a id="idm7974312848"></a>

`domain:` MEP classification index (DuctWork – 1, PipeWork – 2) (GDL defines the MEP classifications based on connector class)

<a id="idm7974312848"></a>

`d:` Array of values:

`[2*k-1]:` MEP system index

`[2*k]:` MEP system name

<a id="idm7974312848"></a>

`n:` Number of MEP systems multiplied by 2.

#### <a id="idm7974306448"></a>Get Domain

```
<a id="idm7974306448"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetDomain(idx)", d)
```

<a id="idm7974306448"></a>

`idx:` MEP system index

<a id="idm7974306448"></a>

`d:` domains (integer)

`1:` DuctWork

`2:` PipeWork

`3:` Duct- and PipeWork

`4:` Cabling

`5:` DuctWork and Cabling

`6:` PipeWork and Cabling

`7:` DuctWork, PipeWork and Cabling

<a id="idm7974306448"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974297568"></a>Get Contour Pen

```
<a id="idm7974297568"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetContourPen(idx)", pen)
```

<a id="idm7974297568"></a>

`idx:` MEP system index

<a id="idm7974297568"></a>

`pen:` contour pen index (integer)

<a id="idm7974297568"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974293120"></a>Get Fill Pen

```
<a id="idm7974293120"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetFillPen(idx)", pen)
```

<a id="idm7974293120"></a>

`idx:` MEP system index

<a id="idm7974293120"></a>

`pen:` fill pen index (integer)

<a id="idm7974293120"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974288672"></a>Get Background Pen

```
<a id="idm7974288672"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetBackgroundPen(idx)", pen)
```

<a id="idm7974288672"></a>

`idx:` MEP system index

<a id="idm7974288672"></a>

`pen:` background pen index (integer)

<a id="idm7974288672"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974284208"></a>Get Fill Type

```
<a id="idm7974284208"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetFillType(idx)", filltype)
```

<a id="idm7974284208"></a>

`idx:` MEP system index

<a id="idm7974284208"></a>

`filltype:` fill type index (integer)

<a id="idm7974284208"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974279744"></a>Get Center Line Type

```
<a id="idm7974279744"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetCenterLineType(idx)", line)
```

<a id="idm7974279744"></a>

`idx:` MEP system index

<a id="idm7974279744"></a>

`line:` center line type index (integer)

<a id="idm7974279744"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974275232"></a>Get Center Line Pen

```
<a id="idm7974275232"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetCenterLinePen(idx)", pen)
```

<a id="idm7974275232"></a>

`idx:` MEP system index

<a id="idm7974275232"></a>

`pen:` center line pen index (integer)

<a id="idm7974275232"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974270768"></a>Get System Material

```
<a id="idm7974270768"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetSystemMaterial(idx)", material)
```

<a id="idm7974270768"></a>

`idx:` MEP system index

<a id="idm7974270768"></a>

`material:` system material index (integer)

<a id="idm7974270768"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974266272"></a>Get Insulation Material

```
<a id="idm7974266272"></a>n = APPLICATION_QUERY ("MEPSYSTEM", "GetInsulationMaterial(idx)", material)
```

<a id="idm7974266272"></a>

`idx:` MEP system index

<a id="idm7974266272"></a>

`material:` insulation material index (integer)

<a id="idm7974266272"></a>

`n:` 1 if successful, 0 otherwise

### <a id="idm7974261760"></a>MEP Modeler

<a id="idm7974261760"></a>  
This command returns whether MEP modeler is active.  
It has one function which can be addressed via the `parameter_string` parameter:

#### <a id="idm7974260528"></a>Is Available

```
<a id="idm7974260528"></a>n = APPLICATION_QUERY ("MEPMODELER", "IsAvailable()", isavailable)
```

<a id="idm7974260528"></a>

`isavailable:` MEP Modeler is present (integer)

<a id="idm7974260528"></a>

`n:` 1 if successful, 0 otherwise

### <a id="idm7974256944"></a>MEP Connection Type

<a id="idm7974256944"></a>  
This command returns the connection types and the styles of connection types.  
It has two functions which can be addressed via the `parameter_string` parameter:

#### <a id="idm7974255680"></a>Get Connection Types

```
<a id="idm7974255680"></a>DIM d[2][]
```

```
<a id="idm7974255680"></a>n = APPLICATION_QUERY ("MEPCONNECTIONTYPE", "GetConnectionTypes(connectorClass)", d)
```

<a id="idm7974255680"></a>

`connectorClass:` connector class (Duct – 1, Pipe – 2, Cable carrier – 3)

<a id="idm7974255680"></a>

`d:` Array of values:

`[2*k-1]:` connection type GUID

`[2*k]:` connection type name

<a id="idm7974255680"></a>

`n:` Number of connection types multiplied by 2.

#### <a id="idm7974249232"></a>Get Connection Type Style

```
<a id="idm7974249232"></a>DIM d[]
```

```
<a id="idm7974249232"></a>n = APPLICATION_QUERY ("MEPCONNECTIONTYPE", "GetConnectionTypeStyle(connectorClass)", d)
```

<a id="idm7974249232"></a>

`connectorClass:` connector class (Duct – 1, Pipe – 2, Cable carrier – 3)

<a id="idm7974249232"></a>

`d:` Array of values:

`[]:` connection type styles

<a id="idm7974249232"></a>

`n:` Number of connection types.

### <a id="idm7974243440"></a>MEP Flexible Segment

<a id="idm7974243440"></a>  
This command returns the geometry of flexible segments.  
It has four functions which can be addressed via the `parameter_string` parameter:

#### <a id="idm7974242192"></a>Start Sectioning

```
<a id="idm7974242192"></a>n = APPLICATION_QUERY ("MEPFLEXIBLESEGMENT", "StartSectioning()", r)
```

<a id="idm7974242192"></a>  
Indicates that sectioning has begun.

<a id="idm7974242192"></a>

`r:` not used

<a id="idm7974242192"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974238272"></a>Add Control Point

```
<a id="idm7974238272"></a>n = APPLICATION_QUERY ("MEPFLEXIBLESEGMENT", "AddControlPoint(x; y; z)", r)
```

<a id="idm7974238272"></a>  
Provides a control point to the add-on.

<a id="idm7974238272"></a>

`AddControlPoint:`

`x:` X coordinate of the control point

`y:` Y coordinate of the control point

`z:` Z coordinate of the control point

<a id="idm7974238272"></a>

`r:` not used

<a id="idm7974238272"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974231648"></a>Add Direction and Width Vector

```
<a id="idm7974231648"></a>n = APPLICATION_QUERY ("MEPFLEXIBLESEGMENT", "AddDirectionAndWidthVector(i; dx; dy; dz; wx; wy; wz)", r)
```

<a id="idm7974231648"></a>  
Provides the direction and side vectors of the ends of spline to add-on. It is called twice.

<a id="idm7974231648"></a>

`AddDirectionAndWidthVector:`

`i:` id of port (1: 0. port, 2: 1. port etc.)

`dx:` X component of direction vector of the port

`dy:` Y component of direction vector of the port

`dz:` Z component of direction vector of the port

`wx:` X component of side vector of the port

`wy:` Y component of side vector of the port

`wz:` Z component of side vector of the port

<a id="idm7974231648"></a>

`r:` not used

<a id="idm7974231648"></a>

`n:` 1 if successful, 0 otherwise

#### <a id="idm7974222240"></a>End Sectioning

```
<a id="idm7974222240"></a>DIM d[]
```

```
<a id="idm7974222240"></a>n = APPLICATION_QUERY ("MEPFLEXIBLESEGMENT", "EndSectioning(res)", d)
```

<a id="idm7974222240"></a>  
Getting of the result of sectioning.

<a id="idm7974222240"></a>

`res:` resolution of sectioning

<a id="idm7974222240"></a>

`d:` Array of values:

`[9*k-8]:` X position of k segment

`[9*k-7]:` Y position of k segment

`[9*k-6]:` Z position of k segment

`[9*k-5]:` X component of tangent vector of k segment

`[9*k-4]:` Y component of tangent vector of k segment

`[9*k-3]:` Z component of tangent vector of k segment

`[9*k-2]:` X component of normal vector k segment

`[9*k-1]:` Y component of normal vector k segment

`[9*k]:` Z component of normal vector k segment

<a id="idm7974222240"></a>

`n:` Number of segments

### <a id="idm7974210912"></a>MEP Bend

<a id="idm7974210912"></a>  
This command returns the geometry of flexible segment.  
It has four functions which can be addressed via the `parameter_string` parameter:

#### <a id="idm7974209680"></a>Start Sectioning

```
<a id="idm7974209680"></a>n = APPLICATION_QUERY ("MEPBEND", "GetBendTypeNames()", d)
```

<a id="idm7974209680"></a>

`d:` Bend Type Names (examples of INT version)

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

<a id="idm7974209680"></a>

`n:` 1 if successful, 0 otherwise

### <a id="idm7974200448"></a>Parameter Script

<a id="idm7974200448"></a>  
This command can return various conditions of the parameter script.  
Currently there is only one feature it can return – the distinction of the first run.

#### <a id="idm7974199600"></a>First Occasion in Progress

```
<a id="idm7974199600"></a>n = APPLICATION_QUERY ("parameter_script", "firstoccasion_in_progress", isFirstRun)
```

<a id="idm7974199600"></a>  
This command returns whether the current run is the first run  
or a consequence of a previous execution of the parameter script which changed some parameters.  
This command has no additional parameters.

<a id="idm7974199600"></a>  
The distinction may be important when a part of the parameter script executes a triggered event  
– e.g. it handles the pushing of a function button.

<a id="idm7974199600"></a>

`isFirstRun:` The returned value shows whether the current run is the first run

### Core & IFC Properties

<a id="idm7974195904"></a>  
These commands return the folder names, parameter names and parameter values of Core & IFC properties on the “Classification and Properties” tabpage (ID and Categories, Renovation, IFC Properties). No data is returned from 3d script and the expression result is 0.

*Compatibility: up to ARCHICAD 19 the tabpage was called “Tags and Categories”. It was renamed “Categories and Properties” in ARCHICAD 20 with adding user-defined properties. These queries don’t return user-defined properties.*

The order of parameters is the same as on the tabpage.  
There are two possible `extension_names` in these commands:

- <a id="idm7974195904"></a>**“OwnCustomParameters”** returns parameters of the object
- <a id="idm7974195904"></a>**“ParentCustomParameters”** returns parameters of the object’s parent  
  *Compatibility: in ARCHICAD 20 the data of the parent element (for labels) has been made available with REQUEST [“Properties_Of_Parent”](request-options.md#PROPERTIES_OF_PARENT_request) too. These queries return the properties corresponding to “COREPROPERTY” and “IFCPROPERTY” property types.*

#### <a id="GetParameterFolderNames_section"></a>Get Parameter Folder Names

```
<a id="GetParameterFolderNames_section"></a>DIM folderNamesArray[] ! idString1, shortNameString1, longNameString1,
                       ! ...
                       ! idStringi, shortNameStringi, longNameStringi
n = APPLICATION_QUERY (extension_name, "GetParameterFolderNames()", folderNamesArray)
```

Returns the folder names of core & IFC properties.

`folderNamesArray:` String array which contains the foldernames of the properties

`n / 3:` Number of folders

#### <a id="GetParameterNames_section"></a>Get Parameter Names

```
<a id="GetParameterNames_section"></a>DIM parNamesArray[] ! idString1, shortNameString1, longNameString1,
                    ! ...
                    ! idStringj, shortNameStringj, longNameStringj
n = APPLICATION_QUERY (extension_name, "GetParameterNames(folderID)", parNamesArray)
```

Returns the names of core & IFC properties.

`GetParameterNames:`

`folderID:`The ID string of the folder returned from [“GetParameterFolderNames”](#GetParameterFolderNames_section "Get Parameter Folder Names").

`parNamesArray:` String array which contains the names of the properties

`n / 3:` Number of parameters

#### <a id="idm7974181136"></a>Get Parameter

```
n = APPLICATION_QUERY (extension_name, "GetParameter(parID)", parValue)
```

Returns the value of a core or IFC property.

`GetParameter:`

`parID:`The ID string of the parameter returned from [“GetParameterNames”](#GetParameterFolderNames_section "Get Parameter Folder Names").

`parValue:` String which contains the value of the property

`n:` 1 if successful, 0 otherwise

*Example: Querying all core & IFC property values*

```
DIM folderNamesArray[]
n = APPLICATION_QUERY ("OwnCustomParameters", "GetParameterFolderNames()", folderNamesArray)

for i = 1 to vardim1(folderNamesArray) step 3

    DIM parNamesArray[]
    querystring = "GetParameterNames(" + folderNamesArray[i] + ")"
    n = APPLICATION_QUERY ("OwnCustomParameters", querystring, parNamesArray)
    text2 0, 0, querystring
    add2 1, -1

    _nLines = 1
    for j = 1 to vardim1(parNamesArray) step 3

        parValue = ""
        querystring = "GetParameter(" + parNamesArray[j] + ")"
        n = APPLICATION_QUERY ("OwnCustomParameters", querystring, parValue)
        text2 0, 0, querystring + ": " + parValue
        add2 0, -1
        _nLines = _nLines + 1

    next j

    del _nLines
    add2 0, -_nLines

next i
```

### <a id="idm7974175712"></a>Library manager

<a id="idm7974175712"></a>  
This command can return various features of the library manager.

#### <a id="idm7974174976"></a>Ies files

```
<a id="idm7974174976"></a>n = APPLICATION_QUERY ("LIBRARY_MANAGER", "IES_FILES", ies_files_list)
```

<a id="idm7974174976"></a>  
This command returns the list of file names with .ies extensions loaded with the active libraries.

#### <a id="idm7974172944"></a>User image files

```
<a id="idm7974172944"></a>n = APPLICATION_QUERY ("LIBRARY_MANAGER", "USER_IMAGE_FILES", image_files_list)
```

<a id="idm7974172944"></a>  
This command returns the list of user-provided image file names loaded with the active libraries (image files which are not in the dedicated folders with  
names containing [TImg]*, [BImg]*, [UImg]*, or [HImg]*)
