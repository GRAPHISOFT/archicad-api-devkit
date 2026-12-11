---
title: "The User Interface Script"
docbook_id: TheUserInterfaceScript_section
---

# The User Interface Script

Using the following GDL commands, you can define a custom interface for a Library Part’s Custom Settings panel in the settings dialog box.
If you click the Set as default button in the Library Part editor,
the custom interface will be used by default in the Object’s (Door’s, Window’s, etc.) settings dialog box.
Parameters with custom control are not hidden automatically on the original parameter list,
but they can be hidden manually in the library part editor.

<table><colgroup><col/><col/></colgroup><tbody><tr><td>
<div><img alt="" src="../../../assets/gdl-img/NonGeom_CustomDialog_inactive.png"/></div>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/NonGeom_CustomDialog_active.png"/></div>
</td></tr></tbody></table>

The origin of the coordinate system is in the top-left corner. Sizes and coordinate values are measured in pixels.

<a id="UI_DIALOG_gdlcommand"></a>

## UI_DIALOG

```
UI_DIALOG title [, size_x, size_y]
```

Defines the title of the dialog box. The default title is 'Custom Settings'.
Currently, the size of the available area is fixed at 444 x 296 pixels, and the size_x and size_y parameters are not used.

Restriction: The Interface Script should contain only one UI_DIALOG command.

<a id="UI_PAGE_gdlcommand"></a>

## UI_PAGE

```
UI_PAGE page_number [, parent_id, page_title [, image]]
```

Page directive, defines the page that the interface elements are placed on. Default page numbering starts at 1, but any starting number is usable.
If there is no UI_PAGE command in the Interface Script, each element will be displayed on the first page by default.
Moving between pages can be defined in different ways:

- The easiest way is to let Archicad do it:
  in the object editor, press the "Hierarchical Pages" button in the User Interface Script window, and fill in the optional parameters of the UI_PAGE command.
  In this case the page_number of the page selected from the tree is passed to the library part through the "gs_ui_current_page" parameter. No need to set a value list for the paging parameter:
  Archicad collects and sorts all valid page ID-s from the UI_PAGE command's parameters by pre-reading the object's ui script.
- Another method is to use two buttons created with the UI_NEXT and UI_PREV commands, placing them on every page to manipulate the value of the "gs_ui_current_page" parameter.
  See [the UI_BUTTON command](#UI_BUTTON_gdlcommand) for more information.
- In case the new hierarchical page setup is not required, to create dynamic page handling, use the [the UI_INFIELD{3} command](#UI_INFIELD3_gdlcommand).
  Set a value list for "gs_ui_current_page" parameter, and place a popup using its values on every page.

<code><b>page&#95;number: </b></code>the page number, a positive integer. Following interface elements are placed on this page.

<code><b>parent&#95;id: </b></code>positive integer, the parent id of the page. The special value -1 value means root parent. Only evaluated if "Hierarchical Pages" is set.

<code><b>page&#95;title: </b></code>title string of the page, appears on the top of the page and the tree view popup of the pages. Only evaluated if "Hierarchical Pages" is set.

<code><b>image: </b></code>file name or index number of a picture stored in the library part. If specified and not empty or 0, this icon associated
to the page is displayed on the top of the page and in tree view popup of the pages, next to the title. Only evaluated if "Hierarchical Pages" is set.

Warning: In the simple way of paging, any break of continuity in the page numbering forces the insertion of a new page without buttons,
and therefore there will be no possibility to go to any other page from there.
This restriction can be circumvented using [the UI_CURRENT_PAGE command](#UI_CURRENT_PAGE_gdlcommand).

<a id="UI_CURRENT_PAGE_gdlcommand"></a>

## UI_CURRENT_PAGE

```
UI_CURRENT_PAGE index
```

Definition of the current tabpage to display.

Warning: Jumping to a non-existent page forces the insertion of a new page without buttons and controls,
and therefore there is no possibility to go to any other page from there.

<code><b>index: </b></code>valid index of the UI_PAGE to display.

<a id="UI_BUTTON_gdlcommand"></a>

## UI_BUTTON

```
UI_BUTTON type, text, x, y [, width, height, id [, url]]
```

Button definition on current page. Buttons can be used for various purposes:
moving from page to page, opening a web page or performing some parameter-script defined action.
Buttons can contain text.

<code><b>type: </b></code>type of the button as follows:

`UI_PREV:`if pressed, the previous page is displayed,

`UI_NEXT:`if pressed, the next page is displayed,

`UI_FUNCTION:`if pressed, the GLOB_UI_BUTTON_ID global variable is set to the button id specified in expression,

`UI_LINK:`if pressed, the URL in expression is opened in the default web browser,

<code><b>text: </b></code>the text that should appear on the button.

<code><b>x, y: </b></code>the position of the button.

<code><b>width, height: </b></code>width and height of the button in pixels.
If not specified (for compatibility reasons) the default values are 60 pixels for width and 20 pixels for height.

<code><b>id: </b></code>an integer unique identifier.

<code><b>url: </b></code>a string containing a URL.

UI_PREV and UI_NEXT buttons are disabled if the previous/next page is not present.
If these buttons are pushed, the gs_ui_current_page parameter of the library part is set
to the index of the page to show - if there’s a parameter with this name.

**Example:**

```
! UI script
UI_CURRENT_PAGE gs_ui_current_page
UI_BUTTON UI_FUNCTION, "Go to page 9", 200,150, 70,20, 3
UI_BUTTON UI_LINK, "Visit Website", 200,180, 100,20, 0,
        "https://www.graphisoft.com"
! parameter script
if GLOB_UI_BUTTON_ID = 3 then
        parameters gs_ui_current_page = 9, ...
endif
```

<a id="UI_PICT_BUTTON_gdlcommand"></a>

## UI_PICT_BUTTON

```
UI_PICT_BUTTON type, text, picture_reference,
        x, y, width, height [, id [, url]]
```

Similar to [the UI_BUTTON command](#UI_BUTTON_gdlcommand). But this type of buttons can contain pictures.

<code><b>picture&#95;reference: </b></code>
file name or index number of the picture stored in the library part.
The index 0 refers to the preview picture of the library part.
Pixel transparency is allowed in the picture.

<code><b>text: </b></code>
has no effect for picture buttons.

<a id="UI_SEPARATOR_gdlcommand"></a>

## UI_SEPARATOR

```
UI_SEPARATOR x1, y1, x2, y2
```

Generates a separator rectangle. The rectangle becomes a single (vertical or horizontal) separator line if x1 = x2 or y1 = y2

<code><b>x1, y1: </b></code>upper left node coordinates (starting point coordinates of the line).

<code><b>x2, y2: </b></code>lower right node coordinates (endpoint coordinates of the line).

<a id="UI_GROUPBOX_gdlcommand"></a>

## UI_GROUPBOX

```
UI_GROUPBOX text, x, y, width, height
```

A groupbox is a rectangular separator with caption text. It can be used to visually group logically related parameters.

<code><b>text: </b></code>the title of the groupbox.

<code><b>x, y: </b></code>the position of upper left corner.

<code><b>width, height: </b></code>width and height in pixels.

<a id="UI_PICT_gdlcommand"></a>

## UI_PICT

```
UI_PICT picture_reference, x, y [, width, height [, mask]]
```

Picture element in the dialog box. The picture file must be located in one of the loaded libraries.

<code><b>picture&#95;reference: </b></code>
file name or index number of the picture stored in the library part.
The index 0 refers to the preview picture of the library part.

<code><b>x, y: </b></code>position of the top left corner of the picture.

<code><b>width, height: </b></code>optional width and height in pixels; by default, the picture’s original width and height values will be used.

<code><b>mask: </b></code>alpha + distortion.

See [the PICTURE command](elements-for-visualization.md#PICTURE_gdlcommand) for full explanation.

<a id="UI_STYLE_gdlcommand"></a>

## UI_STYLE

```
UI_STYLE fontsize, face_code
```

All the UI_OUTFIELDs and UI_INFIELDs generated after this keyword will represent this style until the next UI_STYLE statement.

<code><b>fontsize: </b></code>one of the following font size values:

`0:`small,

`1:`extra small,

`2:`large.

<code><b>face&#95;code: </b></code>similar to [the DEFINE STYLE command](inline-attribute-definition.md#DEFINESTYLE_gdlcommand), but the values cannot be used in combination.

`0:`normal,

`1:`bold,

`2:`italic,

`4:`underline.

<a id="UI_OUTFIELD_gdlcommand"></a>

## UI_OUTFIELD

```
UI_OUTFIELD expression, x, y [, width, height [, flags]]
```

Generates a static text.

<code><b>expression: </b></code>numerical or string expression.

<code><b>x, y: </b></code>position of the text block’s top left corner.

<code><b>width, height: </b></code>width and height of the text box.
If omitted, the text box will wrap around the text as tight as possible for the given font.

<code><b>flags: </b></code>

<code>flags = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>horizontal alignment (with j2),

<code>j<sub>2</sub>: </code>horizontal alignment (with j1):

`j1 = 0, j2 = 0:` Aligns to the left edge (default),

`j1 = 1, j2 = 0:` Aligns to the right edge,

`j1 = 0, j2 = 1:` Aligns to the center,

`j1 = 1, j2 = 1:` Not used,

<code>j<sub>3</sub>: </code>grayed text.

<a id="UI_INFIELD_gdlcommand"></a>

## UI_INFIELD

```
UI_INFIELD "name", x, y, width, height [,
        method, picture_name,
        images_number,
        rows_number, cell_x, cell_y,
        image_x, image_y,
        expression_image1, text1,
        ...
        expression_imagen, textn]
```

<a id="UI_INFIELD2_gdlcommand"></a>

## UI_INFIELD{2}

```
UI_INFIELD{2} name, x, y, width, height [,
        method, picture_name,
        images_number,
        rows_number, cell_x, cell_y,
        image_x, image_y,
        expression_image1, text1,
        ...
        expression_imagen, textn]
```

<a id="UI_INFIELD3_gdlcommand"></a>

## UI_INFIELD{3}

```
UI_INFIELD{3} name, x, y, width, height [,
        method, picture_name,
        images_number,
        rows_number, cell_x, cell_y,
        image_x, image_y,
        expression_image1, text1, value_definition1,
        ...
        [picIdxArray, textArray, valuesArray,
        ...]
        expression_imagen, textn, value_definitionn]
```

<a id="UI_INFIELD4_gdlcommand"></a>

## UI_INFIELD{4}

```
UI_INFIELD{4} "name", x, y, width, height [,
        method, picture_name,
        images_number,
        rows_number, cell_x, cell_y,
        image_x, image_y,
        expression_image1, text1, value_definition1,
        ...
        [picIdxArray, textArray, valuesArray,
        ...]
        expression_imagen, textn, value_definitionn]
```

Generates an edit text or a pop-up menu for the parameter input.
A pop-up is generated if the parameter type is value list, material, fill, line type or pencolor.

If the optional parameters of the command are present, value lists can be alternatively displayed as thumbnail view fields.
Different thumbnail control types are available.
They display the specified images and associated texts and allow the selection of one single item at a time, just like in a pop-up menu.

In the version 1 and 2 infield, the thumbnail items and the value list items are associated by indices.

The version 3 and version 4 infield defines value association which binds the thumbnail items to value list items of the associated parameter.
If a value defined in a thumbnail item isn’t present in the parameter’s value list, it won’t be displayed in the control.
Identical sized arrays can be used for lines of definition as well.

The Interface Script is rebuilt with the new value after any parameter is modified.

<code><b>name: </b></code>
parameter name as string expression (all 4 command versions),
with parameter name option for UI_INFIELD{2} and UI_INFIELD{3},
and parameter name as text array value option for UI_INFIELD{4}.

<code><b>x, y: </b></code>the position of the edit text, pop-up or control.

<code><b>width, height: </b></code>width and height in pixels.

<code><b>method: </b></code>the type of the control.

`1:`List view control.

![](../../assets/gdl-img/NonGeom_infield3_method1_List_view_control.png)

`2:`Popup menu control.

![](../../assets/gdl-img/NonGeom_infield3_method2_Popup_menu_control.png)

`3:`Popup icon radio control (arrow on picture).

![](../../assets/gdl-img/NonGeom_infield3_method3_popupIconRadioControl_ArrowOnPic.png)

`4:`Push icon radio control.

![](../../assets/gdl-img/NonGeom_infield3_method4_pushIconRadioControl.png)

`5:`Pushbutton with text.

![](../../assets/gdl-img/NonGeom_infield3_method5_pushbuttonWithText.png)

`6:`Pushbutton with picture.

![](../../assets/gdl-img/NonGeom_infield3_method6_pushButtonWithPicture.png)

`7:`Checkbox with text.

![](../../assets/gdl-img/NonGeom_infield3_method7_checkboxWithText.png)

`8:`Popup list with text.

![](../../assets/gdl-img/NonGeom_infield3_method8_popupListWithText.png)

`9:`Popup icon radio control (arrow next to picture).

![](../../assets/gdl-img/NonGeom_infield3_method9_popupIconRadioControl_ArrowNextToPic.png)

<code><b>picture&#95;name: </b></code>name of the common image file containing a matrix of concatenated images, or empty string.

<code><b>images&#95;number: </b></code>number of images in the matrix, for boolean parameters it can be 0 or 2.

<code><b>rows&#95;number: </b></code>number of rows of the matrix.

<code><b>cell&#95;x, cell&#95;y: </b></code>width and height of a cell within the thumbnail view field, including image and text.

<code><b>image&#95;x, image&#95;y: </b></code>width and height of the image in the cell.

<code><b>expression&#95;imagei: </b></code>
index of image number i in the matrix, or individual file name.
If a common image file name was specified, indices must be used here.
Combination of indices and individual file names does not work.

<code><b>texti: </b></code>text in cell number i.

<code><b>value&#95;definitioni: </b></code>value definition which matches the cell with a value list item by value:

`expression:`numerical or string expression, or

`CUSTOM:`keyword, meaning that any custom value can be entered.

<code><b>picIdxArray: </b></code>Dynamic array of picture names (strings) or indexes (integers) in cells. Do not use mixed types in array

<code><b>textArray: </b></code>Dynamic array of texts in cells

<code><b>valueArray: </b></code>Dynamic array of parameter values in cells

**Example 1:**

```
IF c THEN
    UI_DIALOG "Hole definition parameters"
    UI_OUTFIELD "Type of hole:",15,40,180,20
    UI_INFIELD "D",190,40,105,20
    IF d="Rectangular" THEN
        UI_PICT "rect.pict",110,33,60,30
        UI_OUTFIELD "Width of hole",15,70,180,20
        UI_INFIELD "E", 190,70,105,20
        UI_OUTFIELD "Height of hole",15,100,180,20
        UI_INFIELD "F", 190,100,105,20
        UI_OUTFIELD "Distance between holes",15,130,180,20
        UI_INFIELD "G", 190,130,105,20
    ELSE
        UI_PICT "circle.pict",110,33,60,30
        UI_OUTFIELD "Diameter of hole circle",15,70,180,20
        UI_INFIELD "J", 190,70,105,20
        UI_OUTFIELD "Distance of hole centers", 15,100,180,20
        UI_INFIELD "K", 190,100,105,20
        UI_OUTFIELD "Resolution of hole circle", 15,130,180,20
        UI_INFIELD "M", 190,130,105,20
    ENDIF
    UI_OUTFIELD "Number of holes",15,160,180,20
    UI_INFIELD "I", 190,160,105,20
ENDIF
UI_SEPARATOR 50,195,250,195
UI_OUTFIELD "Material of beam", 15,210,180,20
UI_INFIELD "MAT", 190,210,105,20
UI_OUTFIELD "Pen of beam", 15,240,180,20
UI_INFIELD "P", 190,240,105,20
```

<table><colgroup><col/><col/></colgroup><tbody><tr><td>
<div><img alt="" src="../../../assets/gdl-img/NonGeom_ui_ex1_rect.png"/></div>
</td><td>
<div><img alt="" src="../../../assets/gdl-img/NonGeom_ui_ex1_circ.png"/></div>
</td></tr></tbody></table>

**Example 2:**

```
! Parameter Script:
VALUES "myParameter" "Two", "Three", "Five", CUSTOM

! Interface Script:
px = 80
py = 60
cx = px + 3
cy = py + 25

UI_INFIELD{3} "myParameter", 10, 10, 4 * cx + 21, cy + 5,
        1, "myPicture", 6,
        1, cx, cy, px, py,
        1, "1 - one", "One",
        2, "2 - two", "Two",
        3, "3 - three", "Three",
        4, "4 - four", "Four",
        5, "5 - five", "Five",
        6, "custom value", CUSTOM
```

**Example 3:**

```
! Parameter Script:
VALUES "myParameter" "Two", "Three", "Five", CUSTOM

! Interface Script:
px = 80
py = 60
cx = px + 3
cy = py + 25

paramNameVar = "myParameter"
UI_INFIELD{4} paramNameVar, 10, 10, 4 * cx + 21, cy + 5,
        1, "myPicture", 6,
        1, cx, cy, px, py,
        1, "1 - one", "One",
        2, "2 - two", "Two",
        3, "3 - three", "Three",
        4, "4 - four", "Four",
        5, "5 - five", "Five",
        6, "custom value", CUSTOM
```

**Example 4:**

```
! Master Script
dim picIdxValuesUI[]
dim textValuesUI[]
dim parameterValues[]

if myTypeParameter = 1 then
    picIdxValuesUI[1] = 6
    picIdxValuesUI[2] = 7
    picIdxValuesUI[3] = 8

    textValuesUI[1] = "6 - six"
    textValuesUI[2] = "7 - seven"
    textValuesUI[3] = "8 - eight"

    parameterValues[1] = "Six"
    parameterValues[2] = "Seven"
    parameterValues[3] = "Eight"
else
    picIdxValuesUI[1] = 6
    picIdxValuesUI[2] = 7

    textValuesUI[1] = "6 - six"
    textValuesUI[2] = "7 - seven"

    parameterValues[1] = "Six"
    parameterValues[2] = "Seven"
endif
                    
```

```
! Parameter Script:
VALUES "myTypeParameter" 1, 2
VALUES "myStringParameter" "Two", "Three", "Five", parameterValues, CUSTOM

! Interface Script:
px = 80
py = 60
cx = px + 3
cy = py + 25

paramNameVar = "myStringParameter"
UI_INFIELD{4} paramNameVar, 10, 10, 4 * cx + 21, cy + 5,
        1, "myPicture", 6,
        1, cx, cy, px, py,
        1, "1 - one", "One",
        2, "2 - two", "Two",
        3, "3 - three", "Three",
        4, "4 - four", "Four",
        5, "5 - five", "Five",
        picIdxValuesUI, textValuesUI, parameterValues,
        9, "custom value", CUSTOM
```

<a id="UI_CUSTOM_POPUP_INFIELD_gdlcommand"></a>

## UI_CUSTOM_POPUP_INFIELD

```
UI_CUSTOM_POPUP_INFIELD "name", x, y, width, height,
        storeHiddenId, treeDepth,
        groupingMethod, selectedValDescription,
        value1, value2, valuesArray1, .... valuen, valuesArrayn
            
```

<a id="UI_CUSTOM_POPUP_INFIELD2_gdlcommand"></a>

## UI_CUSTOM_POPUP_INFIELD{2}

```
UI_CUSTOM_POPUP_INFIELD{2} name, x, y, width, height,
        storeHiddenId, treeDepth,
        groupingMethod, selectedValDescription,
        value1, value2, valuesArray1, .... valuen, valuesArrayn
                
```

Compatibility: introduced in Archicad 20.

Generates a popup for a value list of a parameter defined in the User Interface script to avoid using the Parameter script.

Suitable for lists which can not be requested in Parameter script.
*For the parameter script restrictions see [the section called “REQUEST Options”](request-options.md).*

<code><b>name: </b></code>
parameter name as string expression for UI_CUSTOM_POPUP_INFIELD or
parameter name with optional actual index values if array for UI_CUSTOM_POPUP_INFIELD{2}.

<code><b>x, y: </b></code>the position of the edit text, pop-up.

<code><b>width, height: </b></code>width and height in pixels.

<code><b>storeHiddenId, treeDepth: </b></code>to set up automatic or manual trees.

`storeHiddenId = 0, treeDepth = 0:`works only with array parameters.

The "treeDepth" parameter is set automatically by the second dimension (number of columns) of the array.

`storeHiddenId = 1, treeDepth > 0:`works only with single parameters.

There must be **n * (1 + treeDepth)** values defined
(first one for the stored ID and the rest for defining the custom tree).

<code><b>groupingMethod: </b></code>grouping method for sorting the tree.

`1:`does not sort the groups and values under the same parent.

![](../../assets/gdl-img/NonGeom_uiCustomPopupMethod1.png)

`2:`sorts the groups and values under the same parent.

![](../../assets/gdl-img/NonGeom_uiCustomPopupMethod2.png)

<code><b>selectedValDescription: </b></code>the text written in the field, if empty string the text will be the stored ID of the selected item.

<code><b>valuei, valuesArrayi: </b></code>define tree values one-by-one and/or with a one dimension array.

**Example:**

```
UI_CUSTOM_POPUP_INFIELD "stParameterName", x, y, width, height,
    1, 3, 2, "",    ! storeHiddenId, treeDepth, groupingMethod, selectedValDescription
    "hiddenID1",    "type1",    "group1",   "value1",
    "hiddenID2",    "type1",    "group1",   "value2",
    "hiddenID3",    "type2",    "group2",   "value1",
    "hiddenID4",    "type2",    "group2",   "value2",
    "hiddenID5",    "type2",    "",         "value3",
    "hiddenID6",    "",         "",         "value4",
    "hiddenID7",    "",         "",         "value5"
                            
```

![](../../assets/gdl-img/NonGeom_uiCustomPopupTree.png)

<a id="UI_RADIOBUTTON_gdlcommand"></a>

## UI_RADIOBUTTON

```
UI_RADIOBUTTON name, value, text, x, y, width, height
```

<a id="UI_RADIOBUTTON2_gdlcommand"></a>

## UI_RADIOBUTTON{2}

```
UI_RADIOBUTTON{2} "name", value, text, x, y, width, height
```

Version {2} compatibility: introduced in Archicad 20.

Generates a radio button of a radio button group. Radio button groups are defined by the parameter name.
Items in the same group are mutually exclusive.

<code><b>name: </b></code>parameter name or name as string expression for UI_RADIOBUTTON and parameter name as string expression (or text array indexed value) for UI_RADIOBUTTON{2}.

<code><b>value: </b></code>parameter is set to this value if this radio button is set.

<code><b>text: </b></code>this text is displayed beside the radio button.

<code><b>x, y: </b></code>the position of the radio control.

<code><b>width, height: </b></code>width and height in pixels.

**Example:**

```
UI_RADIOBUTTON "ceilingPlan", 0, _(`Floor Plan`), 10, 140, 100, 20
UI_RADIOBUTTON "ceilingPlan", 1, _(`Ceiling Plan`), 10, 160, 100, 20
```

![](../../assets/gdl-img/NonGeom_uiRadiobutton.png)

<a id="UI_PICT_RADIOBUTTON_gdlcommand"></a>

## UI_PICT_RADIOBUTTON

```
UI_PICT_RADIOBUTTON name, value, text, 
                                    picture_reference, x, y, width, height [UI_TOOLTIP tooltip]
```

<a id="UI_PICT_RADIOBUTTON2_gdlcommand"></a>

## UI_PICT_RADIOBUTTON{2}

```
UI_PICT_RADIOBUTTON{2} "name", value, text,
                                    picture_reference, x, y, width, height [UI_TOOLTIP tooltip]
```

Compatibility: introduced in Archicad 22.

Generates one radio button with icon of a radio button group. Radio button groups are defined by the parameter name.
Items in the same group are mutually exclusive.

<code><b>name: </b></code>parameter name or name as string expression for UI_PICT_RADIOBUTTON and parameter name as string expression (or text array indexed value) for UI_PICT_RADIOBUTTON{2}.

<code><b>value: </b></code>parameter is set to this value if this radio button is set.

<code><b>text: </b></code>this text is displayed on the button if no image is declared.

<code><b>picture&#95;reference: </b></code>file name or index number of the picture stored in the library part.
The index 0 refers to the preview picture of the library part.
Pixel transparency is allowed in the picture.

<code><b>x, y: </b></code>the position of the radio control (top left anchor).

<code><b>width, height: </b></code>width and height of the button in pixels. Image size is not declared individually: it should fit the button, as image is not stretched automatically to fit, and is centered on the button.

<a id="UI_PICT_PUSHCHECKBUTTON_gdlcommand"></a>

## UI_PICT_PUSHCHECKBUTTON

```
UI_PICT_PUSHCHECKBUTTON name, text, picture_reference,
                                    frameFlag, x, y, width, height [UI_TOOLTIP tooltip]
```

<a id="UI_PICT_PUSHCHECKBUTTON2_gdlcommand"></a>

## UI_PICT_PUSHCHECKBUTTON{2}

```
UI_PICT_PUSHCHECKBUTTON{2} "name", text, picture_reference,
                                    frameFlag, x, y, width, height [UI_TOOLTIP tooltip]
```

Compatibility: introduced in Archicad 22.

Generates one pushcheck button with icon for a boolean parameter.
Similar to [the UI_INFIELD{3} command](#UI_INFIELD3_gdlcommand) with method 6, with additional option to control the visibility of the button frame.

<code><b>name: </b></code>parameter name or name as string expression for UI_PICT_PUSHCHECKBUTTON and parameter name as string expression (or text array indexed value) for UI_PICT_PUSHCHECKBUTTON{2}.

<code><b>text: </b></code>this text is displayed on the button if no image is declared.

<code><b>picture&#95;reference: </b></code>file name or index number of the picture stored in the library part.
The index 0 refers to the preview picture of the library part.
Pixel transparency is allowed in the picture.

<code><b>frameFlag: </b></code>1 - frame is displayed, 0 - frame is not visible. Use this option to match the control to other User Interface items in style.

<code><b>x, y: </b></code>the position of the button (top left anchor).

<code><b>width, height: </b></code>width and height of the button in pixels. Image size is not declared individually: it should fit the button, as image is not stretched automatically to fit, and is centered on the button.

<a id="UI_TEXTSTYLE_INFIELD_gdlcommand"></a>

## UI_TEXTSTYLE_INFIELD

```
UI_TEXTSTYLE_INFIELD name, faceCodeMask, x, y,
                                    buttonWidth, buttonHeight[, buttonOffsetX]
```

<a id="UI_TEXTSTYLE_INFIELD2_gdlcommand"></a>

## UI_TEXTSTYLE_INFIELD{2}

```
UI_TEXTSTYLE_INFIELD{2} "name", faceCodeMask, x, y,
                                    buttonWidth, buttonHeight [, buttonOffsetX]
```

Compatibility: introduced in Archicad 22.

Generates a row of puschcheckbuttons specifically used to set font style via an integer parameter, with similar appearance as seen in the general program interface.
The format of the set value matches the input parameter of [the DEFINE STYLE{2} command](inline-attribute-definition.md#DEFINESTYLE2_gdlcommand).
Both icons and tooltips are referenced from Archicad itself, according to the localized version.
The enabled buttons are displayed in a single-row arrangement.

<code><b>name: </b></code>parameter name or name as string expression for UI_TEXTSTYLE_INFIELD and parameter name as string expression (or text array indexed value) for UI_TEXTSTYLE_INFIELD{2}.

<code><b>faceCodeMask: </b></code>used bits add the matching font style option to the control:

<code>faceCodeMask = j<sub>1</sub> + 2&#42;j<sub>2</sub> + 4&#42;j<sub>3</sub> + 32&#42;j<sub>6</sub> + 64&#42;j<sub>7</sub> + 128&#42;j<sub>8</sub></code>, where each j can be 0 or 1.

<code>j<sub>1</sub>: </code>bold,

<code>j<sub>2</sub>: </code>italic,

<code>j<sub>3</sub>: </code>underline,

<code>j<sub>6</sub>: </code>superscript,

<code>j<sub>7</sub>: </code>subscript,

<code>j<sub>8</sub>: </code>strikethrough.

If faceCodeMask = 0, then all possible font style buttons are displayed. In case of an invalid `faceCodeMask`, "Check Script" returns with warning ("Invalid mask value used").

<code><b>x, y: </b></code>the position of the first button (top left anchor).

<code><b>buttonWidth, buttonHeight: </b></code>width and height of one button in pixels. Full width can be calculated by using the `faceCodeMask`, the `buttonWidth` and the `buttonOffsetX` values, if necessary.

<code><b>buttonOffsetX: </b></code>distance between neighboring buttons in the row, in pixels. Automatic, if not set.

<a id="UI_LISTFIELD_gdlcommand"></a>

## UI_LISTFIELD

```
UI_LISTFIELD fieldID, x, y, width, height [, iconFlag [, description_header [, value_header]]]
```

Generates a control for the parameter input as a scrollable list containing an arbitrary number of rows, with the following columns:
icon, description and input field for the parameter value.
Lines of the list can be defined with the UI_LISTITEM command. UI_LISTFIELD and UI_LISTITEM definitions can be scripted in an arbitrary order.
Empty listfields (with no list items) are not displayed.

<code><b>fieldID: </b></code>
the unique identifier of the listfield. This ID also used in the UI_LISTITEM commands specifies the listfield the listitems belong to.
Duplicates within a user interface script are not allowed.

<code><b>x, y: </b></code>
position of the listfield's top left corner.

<code><b>width, height: </b></code>
width and height in pixels.

<code><b>iconFlag: </b></code>

`iconFlag = 0:` icon column is not generated for this listfield.

`iconFlag = 1:` icon column is generated for this listfield (default value if not specified).

If the Custom Settings panel has only one control and this control is a listfield, the x, y, width, height parameters have no effect.
In this case the width of the listfield equals to the width of the Custom Settings panel.

<code><b>description&#95;header: </b></code>
the title of the Description column.

<code><b>value&#95;header: </b></code>
the title of the Value column.

If both description_header and value_header are empty strings or not specified, the listfield is generated without a header.
If the strings contain at least one space, the listfield is generated with an empty header.

<a id="UI_LISTITEM_gdlcommand"></a>

## UI_LISTITEM

```
UI_LISTITEM itemID, fieldID, "name" [, childFlag [, image [, paramDesc]]]
```

<a id="UI_LISTITEM2_gdlcommand"></a>

## UI_LISTITEM{2}

```
UI_LISTITEM{2} itemID, fieldID, name [, childFlag [, image [, paramDesc]]]
```

Appends a listitem to the listfield defined by the fieldID parameter.

<code><b>itemID: </b></code>
the unique identifier of the listitem. Listitems can be scripted in an arbitrary order and are sorted by itemID.
Duplicate listitem IDs within a listfield are not allowed.

<code><b>fieldID: </b></code>
the unique identifier of the listfield containing this listitem.

<code><b>name: </b></code>
parameter name as string expression for UI_LISTITEM or parameter name with optional actual index values if array for UI_LISTITEM{2}.

<code><b>childFlag: </b></code>

`childFlag = 0:` the listitem is a groupitem (default value if not specified).

`childFlag = 1:` the listitem is a childitem. The parent item is the first groupitem above.

<code><b>image: </b></code>
file name or index number of the picture stored in the library part.
If valid, it is displayed as an icon in the first column of the listfield in the associated listitem's row.

<code><b>paramDesc: </b></code>
the visible name of the listitem in the Description column.
If left empty, the description is automatically filled up from the parameter list description of the Library Part.
If there is no description there, the name of the parameter is displayed instead.

If "name" string is empty, the listitem is a group with bold fonttype.
If both "name" string and paramDesc are empty, the listitem is a separator.
The HIDEPARAMETER command is ineffective for list items, the script should not add the item instead of using it.
The LOCK command can be used and it is effective for list items.

For a listfield it is recommended to define different itemIDs for different parameters, groups and separators.

**Example:**

```
! List with header without icon column

ui_listfield 1, 10, 35, 432, 220, 0, "Description Header Text", "Value Header Text"

ui_listitem 1, 1, "", 0, "", "Group Title 1" ! Group Line
ui_listitem 2, 1, "A", 1
ui_listitem 3, 1, "B", 1
ui_listitem 4, 1, "ZZYZX", 1

ui_listitem 5, 1, "" !separator
ui_listitem 6, 1, "AC_show2DHotspotsIn3D", 0, "", "Group Title 2" ! Group Parameter Line
ui_listitem 7, 1, "A", 1, "", "Custom Description A"
ui_listitem 8, 1, "B", 1, "", "Custom Description B"
ui_listitem 9, 1, "ZZYZX", 1, "", "Custom Description ZZYZX"
```

![](../../assets/gdl-img/NonGeom_uiListField.png)

<a id="UI_CUSTOM_POPUP_LISTITEM_gdlcommand"></a>

## UI_CUSTOM_POPUP_LISTITEM

```
                    UI_CUSTOM_POPUP_LISTITEM itemID, fieldID, "name", childFlag, image, paramDesc,
                    storeHiddenId, treeDepth,
                    groupingMethod, selectedValDescription,
                    value1, value2, valuesArray1, .... valuen, valuesArrayn
                
```

<a id="UI_CUSTOM_POPUP_LISTITEM2_gdlcommand"></a>

## UI_CUSTOM_POPUP_LISTITEM{2}

```
                    UI_CUSTOM_POPUP_LISTITEM{2} itemID, fieldID, name, childFlag, image, paramDesc,
                    storeHiddenId, treeDepth,
                    groupingMethod, selectedValDescription,
                    value1, value2, valuesArray1, .... valuen, valuesArrayn
                
```

Compatibility: introduced in Archicad 20.

Similar to the "UI_CUSTOM_POPUP_INFIELD" and the "UI_CUSTOM_POPUP_INFIELD{2}"

Generates a listitem with popup for a value list of a parameter defined in the User Interface script to avoid using the Parameter script.

Suitable for lists which can not be requested in Parameter script.
*For the parameter script restrictions see [the section called “REQUEST Options”](request-options.md).*

<code><b>itemID: </b></code>
the unique identifier of the listitem. Listitems can be scripted in an arbitrary order and are sorted by itemID.
Duplicate listitem IDs within a listfield are not allowed.

<code><b>fieldID: </b></code>
the unique identifier of the listfield containing this listitem.

<code><b>name: </b></code>
parameter name as string expression for UI_CUSTOM_POPUP_LISTITEM or
parameter name with optional actual index values if array for UI_CUSTOM_POPUP_LISTITEM{2}.

<code><b>childFlag: </b></code>

`childFlag = 0:` the listitem is a groupitem (default value if not specified).

`childFlag = 1:` the listitem is a childitem. The parent item is the first groupitem above.

<code><b>image: </b></code>
file name or index number of the picture stored in the library part.
If valid, it is displayed as an icon in the first column of the listfield in the associated listitem's row.

<code><b>paramDesc: </b></code>
the visible name of the listitem in the Description column.
If left empty, the description is automatically filled up from the parameter list description of the Library Part.
If there is no description there, the name of the parameter is displayed instead.

<code><b>storeHiddenId, treeDepth: </b></code>to set up automatic or manual trees.

`storeHiddenId = 0, treeDepth = 0:`works only with array parameters.

The "treeDepth" parameter is set automatically by the second dimension (number of columns) of the array.

`storeHiddenId = 1, treeDepth > 0:`works only with single parameters.

There must be **n * (1 + treeDepth)** values defined
(first one for the stored ID and the rest for defining the custom tree).

<code><b>groupingMethod: </b></code>grouping method for sorting the tree.

`1:`does not sort the groups and values under the same parent.

![](../../assets/gdl-img/NonGeom_uiCustomPopupMethod1.png)

`2:`sorts the groups and values under the same parent.

![](../../assets/gdl-img/NonGeom_uiCustomPopupMethod2.png)

<code><b>selectedValDescription: </b></code>the text written in the field, if empty string the text will be the stored ID of the selected item.

<code><b>valuei, valuesArrayi: </b></code>define tree values one-by-one and/or with a one dimension array.

**Example:**

```
UI_CUSTOM_POPUP_LISTITEM itemID, fieldID, "stParameterName", 0, "", "",
    1, 3, 2, "",    ! storeHiddenId, treeDepth, groupingMethod, selectedValDescription
    "hiddenID1",    "type1",    "group1",   "value1",
    "hiddenID2",    "type1",    "group1",   "value2",
    "hiddenID3",    "type2",    "group2",   "value1",
    "hiddenID4",    "type2",    "group2",   "value2",
    "hiddenID5",    "type2",    "",         "value3",
    "hiddenID6",    "",         "",         "value4",
    "hiddenID7",    "",         "",         "value5"
                            
```

![](../../assets/gdl-img/NonGeom_uiCustomPopupTree.png)

<a id="UI_TOOLTIP_gdlcommand"></a>

## UI_TOOLTIP

```
UI_BUTTON type, text, x, y, width, height [, id [, url]] [ UI_TOOLTIP tooltiptext ]
```

```
UI_PICT_BUTTON type, text, picture_reference,
        x, y, width, height [, id [, url]] [ UI_TOOLTIP tooltiptext ]
```

```
UI_INFIELD "name", x, y, width, height [, extra parameters ... ]
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_INFIELD{2} name, x, y, width, height [, extra parameters ... ]
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_INFIELD{3} name, x, y, width, height [, extra parameters ... ]
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_INFIELD{4} "name", x, y, width, height [, extra parameters ... ]
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_CUSTOM_POPUP_INFIELD "name", x, y, width, height , extra parameters ...
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_CUSTOM_POPUP_INFIELD{2} name, x, y, width, height , extra parameters ...
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_RADIOBUTTON name, value, text, x, y, width, height [ UI_TOOLTIP tooltiptext ]
```

```
UI_OUTFIELD expression, x, y, width, height [, flags] [ UI_TOOLTIP tooltiptext ]
```

```
UI_PICT expression, x, y [, width, height [, mask]] [ UI_TOOLTIP tooltiptext ]
```

```
UI_LISTFIELD fieldID, x, y, width, height [, iconFlag [, description_header [, value_header]]]
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_LISTITEM itemID, fieldID, "name" [, childFlag [, image [, paramDesc]]]
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_LISTITEM{2} itemID, fieldID, name [, childFlag [, image [, paramDesc]]]
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_CUSTOM_POPUP_LISTITEM itemID, fieldID, "name", childFlag , image , paramDesc,
        extra parameters ...
        [ UI_TOOLTIP tooltiptext ]
```

```
UI_CUSTOM_POPUP_LISTITEM{2} itemID, fieldID, name, childFlag , image , paramDesc,
        extra parameters ...
        [ UI_TOOLTIP tooltiptext ]
```

Defines the tooltip for the control on the user interface page.
Tooltips are available for buttons, infields, outfields, listfields, listitems and pictures
if they are not disabled by the user in the running context (e.g., in the Help menu of Archicad).

The listfield's tooltip appears in all included listitems if an item has none declared.
The own tooltip of the listitem will take effect over the tooltip of the listfield (if existing) inline.

<code><b>tooltiptext: </b></code>the text to display as tooltip for the control.

<a id="UI_COLORPICKER_gdlcommand"></a>

## UI_COLORPICKER

```
UI_COLORPICKER "redParamName", "greenParamName", "blueParamName", x0, y0 [, width [, height]]
```

<a id="UI_COLORPICKER2_gdlcommand"></a>

## UI_COLORPICKER{2}

```
UI_COLORPICKER{2} redParamName, greenParamName, blueParamName, x0, y0 [, width [, height]]
```

Color picker dialog to set the r, g, b components of a color and store them into the given parameters. These values can later be used in the LIGHT command.

<code><b>redParamName, greenParamName, blueParamName: </b></code>
parameter names as string expression for UI_COLORPICKER or parameter names with optional actual index values if array for UI_COLORPICKER{2}

<code><b>x0, y0: </b></code>
position of the color picker's top left corner.

<code><b>width, height: </b></code>
width and height in pixels.

<a id="UI_SLIDER_gdlcommand"></a>

## UI_SLIDER

```
UI_SLIDER "name", x0, y0, width, height [, nSegments [, sliderStyle]]
```

<a id="UI_SLIDER2_gdlcommand"></a>

## UI_SLIDER{2}

```
UI_SLIDER{2} name, x0, y0, width, height [, nSegments [, sliderStyle]]
```

Generates a slider control for an integer parameter defined with a range.
For integer parameters with undefined range lower and upper limit values are -32768 (minimum signed short) and 32767 (maximum signed short).

<code><b>name: </b></code>parameter name as string expression parameter or name with optional actual index values for UI_SLIDER{2}.

<code><b>x0, y0: </b></code>position of the slider.

<code><b>width, height: </b></code>slider width and height in pixels. If the width > height the slider is horizontal, in the opposite case
it is vertical.

<code><b>nSegments: </b></code>optional number of segments on the slider. If 0, no segments are displayed, if omitted or negative, the number
of segments are calculated from the range upper and lower limit values and the step defined for the parameter.

<code><b>sliderStyle: </b></code>optional slider style (default is 0)

`0:`slider points to the bottom (horizontal sliders) or to the right (vertical sliders).

`1:`slider points to the top (horizontal sliders) or to the left (vertical sliders).
