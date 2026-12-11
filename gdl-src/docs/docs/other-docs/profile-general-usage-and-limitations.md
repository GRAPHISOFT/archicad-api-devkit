---
title: Profile general usage and limitations
old_url: https://gdl.graphisoft.com/gdl_other_docs/profile-general-usage-and-limitations/
wp_id: 4692
---

# Profile general usage and limitations

***Compatibility**: introduced in ARCHICAD 21.*

[![](../../assets/img/GDLCenter_ProfileGuideto-1024x543.png)](../../assets/img/GDLCenter_ProfileGuideto.png)

From version 21 profiles can be reached from GDL scripts – not just the geometry but the profile’s attributes too. There are no dedicated GDL commands to draw symbols or create models with profiles, but some new commands were introduced for proper profile usage.

### Determination of the building material’s index

#### **Using the profile parameter type**

```
<Profile Name="myProfileIdx">
	<Description&#62&#60![CDATA["Profile Type"]]&#62&#60/Description&#62
```
