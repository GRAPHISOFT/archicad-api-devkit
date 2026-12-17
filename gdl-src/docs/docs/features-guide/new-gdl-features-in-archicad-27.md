---
title: New GDL Features in Archicad 27
old_url: https://gdl.graphisoft.com/new-features-guide/new-gdl-features-in-archicad-27/
wp_id: 19142
---

# New GDL Features in Archicad 27

This section contains a fly-through of the new GDL features in ARCHICAD 27.

### New MEP tools

Some of the MEP tools got united under MEP Routing tools. Duct Routing, Pipe Routing, Cable Carrier Routing each have a straight, elbow and transition subelement, with some common attribute settings. These are returned by the <code><a href="../reference-guide/request-options.md#MEP&#95;ROUTE&#95;ATTRIBUTES&#95;request" rel="noopener" target="&#95;blank">"MEP&#95;ROUTE&#95;ATTRIBUTES"</a></code> request. Corresponding <code><a href="../reference-guide/application-query-options.md#APPQUERY&#95;MEPSYSTEM&#95;section" rel="noopener" target="&#95;blank">"MEPSYSTEM"</a></code>application_querys can be used only with non-routing MEP tools’ elements.

### New built-in properties

Design option-related [built-in properties](../reference-guide/built-in-property-guide.md) are available with a fixed name for GDL:

- `Builtin.Design_Option_Name`
- `Builtin.Design_Option_ID`
- `Builtin.Design_Option_Set_Name`
