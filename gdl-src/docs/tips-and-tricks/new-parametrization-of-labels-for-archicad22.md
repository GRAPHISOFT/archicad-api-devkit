---
title: New parametrization of labels for ARCHICAD22
old_url: https://gdl.graphisoft.com/tips-and-tricks/new-parametrization-of-labels-for-archicad22/
wp_id: 4484
---

# New parametrization of labels for ARCHICAD22

***Compatibility**: introduced in ARCHICAD 22.*

From ARCHICAD 22 new parameter control method has been introduced to Label tool.  
Creating labels has got more convenient then before: all the necessary parameters are part of the “Label” subtype, and will be added as fixed named optional parameters by default when creating a label object.

From now on, a symbol label can reach out to the “Text Style”, “Pointer” and “Symbol Label” panels (and infobox) as well, locking and hiding selected controls there: the ones having a corresponding fix named optional parameter in the object.

The existing global variables for labels have not changed, they are still working, but been labelled `deprecated`. This means we strongly suggest to use the new parameters instead.

### What can you do with a fixed named optional parameter in your custom Symbol Label ?

- The fix named optional parameters are similar identifiers as other GDL parameters, listed in the parameter list of a library part.
- Their special abilities: they are set/read by Archicad and they can be masked on the built-in interface. The extended lock/hide feature can be activated with “Enable hide/lock of specific fix named optional parameters” setting (see “Details/Compatibility Options” dialog of the object in the Library Part Editor).

[![](../assets/img/CompatibilityOptionsPagev2.png)](https://gdl.graphisoft.com/beta-docs/new-fixed-named-optional-parameters-for-labels/compatibilityoptionspagev2)

- With the `LOCK` command you can lock the fix named parameter(s) in the settings dialog box panels, infobox and on the GDL custom user interface.
- With the `HIDEPARAMETER` command you can hide the named parameter(s) in the settings dialog box panels, infobox, but NOT on the user interface for now (this is a known issue).
- With the `HIDEPARAMETER all` command you can hide all of the parameters in the settings dialog box panels, infobox, while hiding the old GDL parameter list as well completely. (List exception parameters after the `HIDEPARAMETER all` command to only make them visible). In case all parameters are hidden on a “Text Style” panel, ARCHICAD locks access to the panel completely.

### Parameters on Text Style Panel

[![](../assets/img/TextStyleUIPage.png)](https://gdl.graphisoft.com/beta-docs/new-fixed-named-optional-parameters-for-labels/textstyleuipage)

<table>
<colgroup>
<col/>
<col span="2"/>
</colgroup>
<caption><b>Parameters for defining style</b></caption>
<tr>
<th>Description</th>
<th>Fixed named AC parameter (NEW)</th>
<th>Deprecated global variable</th>
</tr>
<tr>
<td>Pen of Text</td>
<td>AC_TextPen_1 [PenColor]</td>
<td>LABEL_TEXT_PEN</td>
</tr>
<tr>
<td>Font Type</td>
<td>AC_TextFont_1 [String]</td>
<td>LABEL_FONT_NAME</td>
</tr>
<tr>
<td>Font Size</td>
<td>AC_TextSize_1 [Realnum]</td>
<td>LABEL_TEXT_SIZE</td>
</tr>
<tr>
<td>Font Style</td>
<td>AC_TextStyle_1 [Integer]</td>
<td>LABEL_FONT_STYLE2, LABEL_FONT_STYLE</td>
</tr>
</table>

<table>
<caption><b>Parameters for paragraphs and textblocks</b></caption>
<tr>
<th>Description</th>
<th>Fixed named AC parameter (NEW)</th>
<th>Deprecated global variable</th>
</tr>
<tr>
<td>Types of text alignment </td>
<td>AC_TextAlignment_1 [Integer]</td>
<td>LABEL_TEXT_ALIGN</td>
</tr>
<tr>
<td>Line spacing factor</td>
<td>AC_TextLeading_1 [Realnum]</td>
<td>LABEL_TEXT_LEADING</td>
</tr>
<tr>
<td>Character width factor</td>
<td>AC_TextCharWidthFactor_1 [Realnum]</td>
<td>LABEL_TEXT_WIDTH_FACT</td>
</tr>
<tr>
<td>Character space factor</td>
<td>AC_TextCharSpaceFactor_1 [Realnum]</td>
<td>LABEL_TEXT_CHARSPACE_FACT</td>
</tr>
<tr>
<td>Readibility checkbox</td>
<td>AC_bLabelAlwaysReadable [Boolean]</td>
<td>LABEL_ALWAYS_READABLE</td>
</tr>
<tr>
<td>Text wrapping checkbox</td>
<td>AC_bLabelTextWrap [Boolean]</td>
<td>LABEL_TEXT_WRAP</td>
</tr>
</table>

<table>
<caption><b>Parameters for frame and fill</b></caption>
<tr>
<th>Description</th>
<th>Fixed named AC parameter (NEW)</th>
<th>Deprecated global variable</th>
</tr>
<tr>
<td>Frame checkbox</td>
<td>AC_bLabelFrame [Boolean]</td>
<td>LABEL_FRAME_ON</td>
</tr>
<tr>
<td>Frame offset</td>
<td>AC_LabelFrameOffset [Length]</td>
<td>LABEL_FRAME_OFFSET</td>
</tr>
<tr>
<td>Opaque fill checkbox</td>
<td>AC_bLabelOpaqueFill [Boolean]</td>
<td>LABEL_TEXT_BG_PEN (0 or 0&lt;)</td>
</tr>
<tr>
<td>Opaque fill background pen</td>
<td>AC_LabelTextBgrPen [PenColor]</td>
<td>LABEL_TEXT_BG_PEN</td>
</tr>
</table>

The double functionality of `LABEL_TEXT_BG_PEN` has been separated to a boolean parameter for enabling/disabling the background fill, and to a separate pen parameter to control the color of the background fill.  
The background fill type doesn’t have to be a GDL parameter from now on: the new generic globals, `GLOB_FILL_INDEX_BACKGROUND` and `GLOB_FILL_INDEX_SOLID` always contain the index of the “Background” and “Solid” fill types (according to the current attribute set of the template), so feel free to use them instead of a GDL parameter with a template dependent value.

### Pointer Interface panel

[![](../assets/img/PointerUIPage_v2.png)](https://gdl.graphisoft.com/beta-docs/new-fixed-named-optional-parameters-for-labels/pointeruipage_v2)

<table>
<caption><b>Parameters for pointer</b></caption>
<tr>
<th>Description</th>
<th>Fixed named AC parameter (NEW)</th>
<th>Deprecated global variable</th>
</tr>
<tr>
<td>Pointer line pen</td>
<td>AC_LabelPointerPen [PenColor]</td>
<td>LABEL_ARROW_PEN</td>
</tr>
<tr>
<td>Pointer line type</td>
<td>AC_LabelPointerLineType [LineType]</td>
<td>LABEL_ARROW_LINETYPE</td>
</tr>
<tr>
<td>Pointer line connection type</td>
<td>AC_LabelPointerConnection [Integer]</td>
<td>LABEL_ANCHOR_POS</td>
</tr>
</table>

#### **Some changes since previous version**

`LABEL_HAS_POINTER` – a new global, if the “Add/Remove Pointer” button is checked, ARCHICAD handles the pointer line and arrow automatically, and sets the value of this global to 1. The deprecated pair of this new global is `LABEL_CUSTOM_ARROW`, which worked the opposite way (being set to 0 when the automatic pointer was ON).

### Symbol Label Interface panel

[![](../assets/img/SymbolLabelUIPage.png)](https://gdl.graphisoft.com/beta-docs/new-fixed-named-optional-parameters-for-labels/symbollabeluipage)

<table>
<caption><b>Parameters for orientation</b></caption>
<tr>
<th>Description</th>
<th>Fixed named AC parameter (NEW)</th>
<th>Deprecated global variable</th>
</tr>
<tr>
<td>Label orientation type</td>
<td>AC_LabelOrientation [Integer]</td>
<td>–</td>
</tr>
<tr>
<td>Label orientation value mask</td>
<td>AC_DisableLabelOrientationVal [Integer]</td>
<td>–</td>
</tr>
</table>

The goal was to make symbol labels as similar to the Text/Autotext Label as possible. One of the first steps included the built-in option for nominated orientation types: Parallel/Perpendicular/Horizontal/Vertical and Custom. The `LABEL_ROTANGLE` global variable is kept up-to-date by ARCHICAD according to the chosen orientation type.
