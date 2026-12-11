---
title: Library File Format Changes for Library Packages
old_url: https://gdl.graphisoft.com/tips-and-tricks/library-file-format-changes-for-library-packages/
wp_id: 19220
---

# Library File Format Changes for Library Packages

![The sctructure of the .libpack format.](../assets/img/libpack-content.png)

Library parts made for Archicad can be in many different formats. Some are used for development, while others are optimized for delivering these libraries to users. From Archicad 28, a new format is introduced: the **library packages** (or libpacks for short). While all other formats were in use before, the library package format also changed them.

## New in hsf

If hsf is new to you in general, you can read more about it here: [HSF source format](hsf-source-format.md)

In the library package format, a new file is used optionally in each hsf folder: parammapping.xml. This file relates to the ability to change the library part parameters’ defaults in Archicad. It lists all those parameters from its parent library part that can be changed via the Mapping Value Tables by the user. See more on this topic at *Setting Library Part Defaults*  section of the [User Documentation](https://graphisoft.com/resources-and-support/downloads/?section=bim-content) and [Creating parammapping.xml and MappingDefinitions.json](creating-parammapping-xml-and-mappingdefinitions-json.md)

The decoding of all hsf files should be UTF-8 with BOM (the LP_XMLConverter creates these files with the proper encoding; however, when created manually, the encoding should be set accordingly).

## New in .lcf

The contents of a .lcf file do not change with the introduction of library packages, but its use does.

A library package consists of a .lcf file supplemented by additional files. These new files hold all the information that makes the library packages a more powerful and flexible version of the previously used .lcf files.

## .libpack

The new format in which libraries are released to users from Archicad 28 onwards is .libpack. Each .libpack contains a single .lcf file and additional data files, making library usage more flexible than before.

<table>
<colgroup>
<col/>
<col/>
<col/>
<col/></colgroup>
<tbody>
<tr>
<th><strong>Folder/File</strong></th>
<th><strong>Optional/Mandatory</strong></th>
<th><strong>Details</strong></th>
<th><strong>Format</strong></th>
</tr>
<tr>
<td><span data-id="0b61d150-e1f7-4768-b044-2970bf69e95e" data-mark-annotation-type="inlineComment" data-mark-type="annotation">package.info</span></td>
<td>mandatory</td>
<td>As libpartdata.xml is the summary of a library part, the package.info is the summary of a library package. See more on this in <a href="../libpack-info-files-2/"><span><span>Libpack info files</span></span></a></td>
<td rowspan="2">UTF-8 encoding without BOM</td>
</tr>
<tr>
<td>localizationData.info</td>
<td>optional unless referred to in package.info</td>
<td>Describes the .libpack’s behavior in different localization settings. Refers to mappingDefinitions.json, pathnametables, and dictionaries, if applicable. See more on this in <em><span><span>Changing libpack language </span></span></em><span><span>section of the <a href="https://graphisoft.com/resources-and-support/downloads/?section=bim-content">User Documentation</a></span></span>. For technical details, visit <a href="../libpack-info-files-2/"><span><span>Libpack info files</span></span></a>.</td>
</tr>
<tr>
<td>Localization folder</td>
<td rowspan="6">optional unless referred to in localizationData.info</td>
<td>Contains two main parts: pathnametables and <span data-id="d96788d6-d3e6-4bd8-9030-91e803766a1d" data-mark-annotation-type="inlineComment" data-mark-type="annotation">dictionaries</span>, both of which are used for <em>Changing libpack language </em>section of the <a href="https://graphisoft.com/resources-and-support/downloads/?section=bim-content">User Documentation</a></td>
<td>–</td>
</tr>
<tr>
<td>symbolStrings.po</td>
<td>Contains translations for library parts’ strings</td>
<td rowspan="3">.po format, UTF-8 encoding with BOM
<p>(<span><span><a data-card-data="" data-inline-card="" href="https://www.gnu.org/software/gettext/manual/gettext.html#PO-Files">GNU gettext utilities</a></span></span>)</p></td>
</tr>
<tr>
<td>fileNames.po</td>
<td>Contains translations for library part names</td>
</tr>
<tr>
<td>folderNames.po</td>
<td>Contains translations for the virtual folder structure defined in pathNameTable.json</td>
</tr>
<tr>
<td>localizedPackageNames.json</td>
<td>
<p data-pm-slice="1 1 []" data-prosemirror-content-type="node" data-prosemirror-node-block="true" data-prosemirror-node-name="paragraph">Contains translations for the library package name, introduced in Archicad 28.1.0</p>
</td>
<td rowspan="3">.json format, UTF-8 encoding without BOM</td>
</tr>
<tr>
<td>pathNameTable.json</td>
<td>Defines alternate virtual folder structures</td>
</tr>
<tr>
<td><span data-id="0c5d85b7-f7a7-47a5-a03e-18e163f501d8" data-mark-annotation-type="inlineComment" data-mark-type="annotation">mappingDefinitions.json</span></td>
<td>Needed to change library part parameter defaults (<em><span><span>Setting library part defaults </span></span></em><span><span>section of the <a href="https://graphisoft.com/resources-and-support/downloads/?section=bim-content">User Documentation</a></span></span>). Archicad uses it to communicate between the library parts’ parameters and the MappingValueTable.json loaded into the project. It can be created by hand or automatically during the build process if any library parts have parammapping.xml (<a href="../creating-parammapping-xml-and-mappingdefinitions-json/"><span><span>Creating parammapping.xml and MappingDefinitions.json</span></span></a>).</td>
</tr>
</tbody>
</table>

## MappingValueTable.json

Not strictly a library format, but this file is introduced with library packages in Archicad 28. It describes the value to which each parameter of each library part is set by default. MappingValueTables are shipped with the template files, but the user can change its content, adjusting library defaults to their company templates and needs.

Read more on this in *Setting Library Part Defaults* section of the [User Documentation](https://graphisoft.com/resources-and-support/downloads/?section=bim-content).
