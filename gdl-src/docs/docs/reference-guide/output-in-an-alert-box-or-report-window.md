---
title: Output in an Alert Box or Report Window
old_url: https://gdl.graphisoft.com/reference-guide/output-in-an-alert-box-or-report-window/
wp_id: 884
---

# Output in an Alert Box or Report Window

### <a id="OutputinanAlertBox_section"></a>PRINT

```
PRINT expression [, expression, ...]
```

Writes all of its arguments in a dialog box or the Report Window, depending on Work Environment (see [the section called “GDL warnings”](../style-guide/basic-technical-standards.md#GDLWarningSection "GDL warnings")).  
Arguments can be strings or numeric expressions of any number in any sequence, separated by commas.

<a id="idm7976152960"></a>

**Example:**

```
PRINT "loop-variable:", i
PRINT j, k-3*l
PRINT "Beginning of interpretation"
PRINT a * SIN (alpha) + b * COS (alpha)
PRINT "Parameter values: ", "a = ", a, ", b = ", b
PRINT name + STR ("%m", i) + "." + ext
```
