---
title: New GDL Features in Archicad 29
old_url: https://gdl.graphisoft.com/new-features-guide/new-gdl-features-in-archicad-29/
wp_id: 19243
---

# New GDL Features in Archicad 29

This section contains a fly-through of the new GDL features in ARCHICAD 29.

### Archicad version-less library support

- Libraries (.gsm / .lcf / .libpack, saved from Archicad or created with [LP_XMLConverter](../../tips-and-tricks/how-to-use-the-lp_xmlconverter-tool.md)) can be opened in earlier Archicad versions (back to Archicad 28). If their GDL code and parameters conform to the earlier version, they will work as expected. If they use features not available in the earlier version, warnings, errors, missing symbols can be expected, but the code can be viewed/edited.
- In future Archicad versions it will be possible to roll back to previous versions of libraries without a plan file version change. This can be enabled with setting -1 as the version number in the [migration table](../style-guide/script-type-dependent-recommendations.md#MigrationTable_section). Libraries already specifying this value don’t need to be released again to allow rollback in the next Archicad version: the same library can migrate back to a library released for Archicad 28 from Archicad 29 or Archicad 30.

### Dark mode UI support

Libraries can provide UI images to support [dark appearance](../style-guide/windows-macintosh-compatibility.md#GDLImageDarkMode) on OS X.

### MEP development

- Connection palette parameters

  Allow to quickly edit MEP connection parameters from pet palette using fixed named parameters: see the section called [“Connection parameters”](../reference-guide/fix-named-optional-parameters.md#MEPConnectionFixNamedParams_section)
- Route geometry

  New REQUESTs are available to query MEP route geometry, allowing to bypass parameter script run after changes, thus faster rebuild. Allowed by parameter <code><a href="../reference-guide/mep-related-parameters.md#MEP&#95;RequestBased&#95;gdlglobal" target="&#95;blank">MEP&#95;RequestBased</a></code>, returned by <code><a href="../reference-guide/request-options.md#MEP&#95;ROUTE&#95;INFO&#95;request" rel="noopener" target="&#95;blank">MEP&#95;ROUTE&#95;INFO</a></code>.
- Route attributes

  Additional attributes in <code><a href="../reference-guide/request-options.md#MEP&#95;ROUTE&#95;ATTRIBUTES&#95;request" rel="noopener" target="&#95;blank">MEP&#95;ROUTE&#95;ATTRIBUTES</a></code> that define the apperance of a MEP route: `penContour` and `surface`.
- Floor plan representation settings

  There are new settings and MVO options that determine how MEP elements should appear. Available in <code><a href="../reference-guide/request-options.md#MEP&#95;VIEW&#95;INFO&#95;request" rel="noopener" target="&#95;blank">MEP&#95;VIEW&#95;INFO</a></code> for non-route elements, and new key `floorPlanAndSection.symbolicLoD` in result of <code><a href="../reference-guide/request-options.md#MEP&#95;ROUTE&#95;ATTRIBUTES&#95;request" rel="noopener" target="&#95;blank">MEP&#95;ROUTE&#95;ATTRIBUTES</a></code> for route elements.

### Layout / Master layout viewpoint

<code><a href="../reference-guide/request-options.md#VIEW&#95;SUBTYPE&#95;request" rel="noopener" target="&#95;blank">VIEW&#95;SUBTYPE</a></code> gives information about whether an object is viewed on a layout or a master layout.
