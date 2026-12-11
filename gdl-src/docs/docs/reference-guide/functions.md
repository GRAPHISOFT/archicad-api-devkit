---
title: "Functions"
docbook_id: Functions_section
---

# Functions

## Arithmetical Functions

<a id="ABS_gdlcommand"></a>

### ABS

```
ABS (x)
```

Returns the absolute value of x (integer if x integer, real otherwise).

<a id="CEIL_gdlcommand"></a>

### CEIL

```
CEIL (x)
```

Returns the smallest integral value that is not smaller than x (always integer). (e.g., CEIL(1.23) = 2; CEIL (-1.9) = -1).

<a id="INT_gdlcommand"></a>

### INT

```
INT (x)
```

Returns the integral part of x (always integer). (e.g., INT(1.23) = 1, INT(-1.23) = -2).

<a id="FRA_gdlcommand"></a>

### FRA

```
FRA (x)
```

Returns the fractional part of x (integer 0 if x integer, real otherwise). (e.g., FRA(1.23) = 0.23, FRA(-1.23) = 0.77).

<a id="ROUND_INT_gdlcommand"></a>

### ROUND_INT

```
ROUND_INT (x)
```

Returns x rounded to the nearest integer, rounding half away from zero. The 'i = ROUND_INT (x)' expression is equivalent with the following:

i = SGN(x) * INT(ABS(x) + 0.5)

<a id="SGN_gdlcommand"></a>

### SGN

```
SGN (x)
```

Returns +1 integer if x positive, -1 integer if x negative, otherwise 0 integer.

<a id="SQR_gdlcommand"></a>

### SQR

```
SQR (x)
```

Returns the square root of x (always real).

## Circular Functions

These functions use degrees for arguments (COS, SIN, TAN) and for return values (ACS, ASN, ATN).

<a id="ACS_gdlcommand"></a>

### ACS

```
ACS (x)
```

Returns the arc cosine of x. (-1.0 <= x <= 1.0; 0°
<= ACS(x) <= 180°).

<a id="ASN_gdlcommand"></a>

### ASN

```
ASN (x)
```

Returns the arc sine of x. (-1.0 <= x <= 1.0; -90°
<= ASN(x) <= 90°).

<a id="ATN_gdlcommand"></a>

### ATN

```
ATN (x)
```

Returns the arc tangent of x. (-90° <= ATN(x) <= 90°).

<a id="COS_gdlcommand"></a>

### COS

```
COS (x)
```

Returns the cosine of x.

<a id="SIN_gdlcommand"></a>

### SIN

```
SIN (x)
```

Returns the sine of x.

<a id="TAN_gdlcommand"></a>

### TAN

```
TAN (x)
```

Returns the tangent of x.

<a id="PI_gdlcommand"></a>

### PI

```
PI
```

Returns Ludolph’s constant. (p = 3.1415926...).

> **Note**
>
> All return values are real.

## Transcendental Functions

<a id="EXP_gdlcommand"></a>

### EXP

```
EXP (x)
```

Returns the x th power of e (e = 2.7182818).

<a id="LGT_gdlcommand"></a>

### LGT

```
LGT (x)
```

Returns the base 10 logarithm of x.

<a id="LOG_gdlcommand"></a>

### LOG

```
LOG (x)
```

Returns the natural logarithm of x.

> **Note**
>
> All returned values are real.

## Boolean Functions

<a id="NOT_gdlcommand"></a>

### NOT

```
NOT (x)
```

Returns false (=0 integer) if x is true (<>0), and true (=1 integer) if x is false (=0)(logical negation).

> **Note**
>
> Parameter value should be integer.

## Statistical Functions

<a id="MIN_gdlcommand"></a>

### MIN

```
MIN (x1, x2, ..., xn)
```

Returns the smallest of an unlimited number of arguments.

<a id="MAX_gdlcommand"></a>

### MAX

```
MAX (x1, x2, ..., xn)
```

Returns the largest of an unlimited number of arguments.

<a id="RND_gdlcommand"></a>

### RND

```
RND (x)
```

Returns a random value between 0.0 and x (x > 0.0) always real.

## Bit Functions

<a id="BITTEST_gdlcommand"></a>

### BITTEST

```
BITTEST (x, b)
```

Returns 1 if the b bit of x is set, 0 otherwise.

<a id="BITSET_gdlcommand"></a>

### BITSET

```
BITSET (x, b [, expr])
```

expr can be 0 or different, the default value is 1.
Sets the b bit of x to 1 or 0 depending on the value of the specified expression, and returns the result.
Parameter value should be integer, returned value is integer.

## Special Functions

Special functions (besides global variables) can be used in the script to communicate with the executing program.
They either ask the current state and different preferences settings of the program, or refer to the current environment of the library part.
Request calls can also be used to communicate with GDL extensions.

<a id="REQ_gdlcommand"></a>

### REQ

```
REQ (parameter_string)
```

Asks the current state of the program. Its parameter - the question - is a string. The GDL interpreter answers with a numeric value.
If it does not understand the question, the answer is negative.

<code><b>parameter&#95;string: </b></code>question string, one of the following:

`"GDL_version":`version number of the GDL compiler/interpreter. Warning: it is not the same as the Archicad version.

`"Program":`code of the program (e.g., 1: Archicad),

`"Serial_number":`the serial number of the keyplug,

`"Model_size":`size of the current 3D data structure in bytes,

`"Red_of_material name"`

`"Green_of_material name"`

`"Blue_of_material name":`Defines the given material’s color components in RGB values between 0 and 1,

`"Red_of_pen index"`

`"Green_of_pen index"`

`"Blue_of_pen index":`Defines the given pen’s color components in RGB values between 0 and 1,

`"Pen_of_RGB r g b":`
Defines the index of the pen closest to the given color.
The r, g and b constants’ values are between 0 and 1.

<a id="REQUEST_gdlcommand"></a>

### REQUEST

```
REQUEST (question_name, name | index, variable1 [, variable2, ...])
```

The first parameter represents the question string while the second represents the object of the question (if it exists)
and can be of either string or numeric type (for example, the question can be "[`RGB_OF_MATERIAL`](request-options.md#RGB_OF_MATERIAL_gdlrequest)" and its object the material’s name,
or "[`RGB_OF_PEN`](request-options.md#RGB_OF_PEN_gdlrequest)" and its object the index of the pen). The other parameters are variable names in which the return values (the answers) are stored.

The return value of the requests is always the number of successfully retrieved values (integer),
while the type of the retrieved values is defined by each request in part.
In the case of a badly formulated question or a nonexistent name, the return value will be 0.

Archicad identifies the order and number of the input parameters by either the version of the command, or the exact name (as string constant) of the request option.
Current accepted variations:

- n = REQUEST - default request, with 1 input parameter of string or numeric type
- n = REQUEST{2} - 2 input parameters: string or numeric, string type
- n = REQUEST{3} - 2 input parameters: string, string or numeric array type
- n = REQUEST{4} - 3 input parameters: string or numeric, numeric, string type. Compatibility: introduced in Archicad 21.

*For the list of available options see [the section called “Listing of REQUESTs”](list-of-all-gdl-commands-and-keywords.md#RequestListing_section).*

<a id="IND_gdlcommand"></a>

### IND

```
IND (MATERIAL, name_string)
```

```
IND (BUILDING_MATERIAL, name_string)
```

```
IND (FILL, name_string)
```

```
IND (LINE_TYPE, name_string)
```

```
IND (STYLE, name_string)
```

```
IND (TEXTURE, name_string)
```

```
IND (PROFILE_ATTR, name_string, index)
```

This function returns the current index of the material, building material, fill, line type or style, texture or profile attribute.
The main use of the resulting number is to transfer it to a macro that requires the same attribute as the calling macro.

The functions return an attribute index (integer) value.
The result is negative for inline definitions (inside the script or from Master_GDL file)
and positive for global definitions (from the project attributes).

See also [the section called “Inline Attribute Definition”](inline-attribute-definition.md).

<a id="APPLICATION_QUERY_gdlcommand"></a>

### APPLICATION_QUERY

```
APPLICATION_QUERY (extension_name, parameter_string, variable1, variable2, ...)
```

GDL allows a way for the individual applications to provide specific request functions in their context.
These query options aren’t defined in the GDL syntax; consult the GDL developer documentation of the given application for specific options.
See also [the section called “Application Query Options”](application-query-options.md).

<a id="LIBRARYGLOBAL_gdlcommand"></a>

### LIBRARYGLOBAL

```
LIBRARYGLOBAL (object_name, parameter, value)
```

Fills value with the current model view option parameter value of the library global object defined by object_name if available.
A library global setting is available if the global object is currently loaded in the library,
or was loaded earlier and its setting was saved in the current model view option combination.

Visible placed objects whose 2d or 3d scripts contain LIBRARYGLOBAL commands are refreshed when the library global object's parameters change at Model View Options.
Parameter and migration scripts should not use LIBRARYGLOBAL values, the current view should not have any effect on other views.

Returns 1 if successful, 0 otherwise.

<code><b>object&#95;name: </b></code>name of library global object. Must be a string constant.
Warning: If string variables or parameters are used as object names, then the 2d and 3d view of objects querying
this library global object will not refresh automatically.

<code><b>parameter: </b></code>name of requested parameter.

<code><b>value: </b></code>filled with the requested parameter value.

**Example:**

```
success = LIBRARYGLOBAL ("MyGlobalOptions", "detLevel2D", det)
if success > 0 then
    text2 0, 0, det
else
    text2 0, 0, "Not available"
endif
```

## String Functions

<a id="STR_gdlcommand"></a>

### STR

```
STR (numeric_expression, length, fractions)
```

This form of the function creates a string from the current value of the numeric expression.
The minimum number for numerical characters in the string is length, while fractions represents the numbers following the floating point.
If the converted value has more than length characters, it is expanded as required.
If it has fewer characters, it is padded on the left (length > 0) or on the right (length < 0).

```
length >= -100, length <= 100
fractions <= 20, fractions < length
```

**Example:**

```
a=4.5
b=2.345
TEXT2 0, 2, STR(a, 8, 2)   ! 4.50
TEXT2 0, 1, STR(b, 8, 2)   ! 2.34
TEXT2 0, 0, STR(a*b, 8, 2) ! 10.55
```

```
STR (format_string, numeric_expression)
```

This form is deprecated, use [the STR{2} command](#STR2_gdlcommand).

In this form the format_string can either be a variable or a constant.
If the format is empty, it is interpreted as meters, with an accuracy of three decimals (displaying 0s).
Using extra accuracy flags can give incorrect results.

<a id="STR2_gdlcommand"></a>

### STR{2}

```
STR{2} (format_string, numeric_expression [, extra_accuracy_string])
```

This function creates a formatted string representation of the current value of the numeric expression.
Formatting is specified by format_string which can either be a variable or a string literal.
If the format is empty, the output is formatted as meters, with an accuracy of three decimals (displaying 0s).
If the extra accuracy flags are set in the format_string, the STR{2} function will return the corresponding extra accuracy string in the 3rd parameter.

<code><b>format&#95;string: </b></code>"%[0 or more flags][field_width][.precision] conv_spec"

<code><b>flags: </b></code>(for m, mm, cm, dm, e, df, di, sqm, sqcm, sqf, sqi, dd, gr, rad, cum, l, cucm, cumm, cuf, cui, cuy, gal):

`(none):`right justify (default),

`-:`left justify,

`+:`explicit plus sign,

`(space):`in place of a + sign,

`'*0':`extra accuracy Off (default),

`'*1':`extra accuracy .5,

`'*2':`extra accuracy .25,

`'*3':`extra accuracy .1,

`'*4':`extra accuracy .01,

`'*5':`rounding to .5 within displayed decimal range, no returned extra accuracy string, (used for area calculations),

`'*6':`rounding to .25 within displayed decimal range, no returned extra accuracy string, (used for area calculations),

`'*7':`fills the fractional part of numeric_expression into the extra_accuracy_string in case of fi or ffi, while the returned expression of the function does not contain the fractional parts,

`'#':`don’t display 0s (for m, mm, cm, dm, ffi, fdi, fi, df, di, sqm, sqcm, sqf, sqi, dd, fr, rad, cum, l, cucm, cumm, cuf, cui, cuy, gal),

`'0':`display 0 inches (for ffi, fdi, fi),

`'~':`hide 0 decimals (effective only if the '#' flag is not specified) (for m, mm, cm, dm, fdi, df, di, sqm, sqcm, sqf, sqi, dd, fr, rad, cum, l, cucm, cumm, cuf, cui, cuy, gal),

`'^':`
do not change decimal separator and digit grouping characters
(if not specified, these characters will be replaced as set in the current system).

`'[1*j1+2*j2+4*j3]':`
display 0 inches before fractions, effective if the '0' flag is not specified (for ffi, fdi, fi)

`j1:`display 0 inches before fractions (0 3/4"), effective when value is smaller than 1 foot and not displaying 0 foot (the '#' flag is specified)

`j2:`display 0 whole inches after feet (1'-0"), effective when value is at least 1 foot

`j3:`display 0 inches before fractions (1'-0 3/4"), effective when value is at least 1 foot

<code><b>field&#95;width: </b></code>unsigned decimal integer, the minimum number of characters to generate.

<code><b>precision: </b></code>unsigned decimal integer, the number of fraction digits to generate.

<code><b>conv&#95;spec: </b></code>(conversion specifier):

`e:`exponential format (meter),

`m:`meters,

`mm:`millimeters,

`cm:`centimeters,

`dm:`decimeters,

Compatibility: decimeters introduced in Archicad 22.

`ffi:`feet & fractional inches,

`fdi:`feet & decimal inches,

`df:`decimal feet,

`fi:`fractional inches,

`di:`decimal inches,

`pt:`points,

for areas:

`sqm:`square meters,

`sqcm:`square centimeters,

`sqmm:`square millimeters,

`sqf:`square feet,

`sqi:`square inches,

for angles:

`dd:`decimal degrees,

`dms:`degrees, minutes, seconds,

`gr:`grads,

`rad:`radians,

`surv:`surveyors unit,

for volumes:

`cum:`cubic meters,

`l:`liters,

`cucm:`cubic centimeters,

`cumm:`cubic millimeters,

`cuf:`cubic feet,

`cui:`cubic inches,

`cuy:`cubic yards,

`gal:`gallons.

**Example:**

```
nr = 0.345678
TEXT2 0, 23, STR{2} ("%m", nr)            !0.346
TEXT2 0, 22, STR{2} ("%#10.2m", nr)       !35
TEXT2 0, 21, STR{2} ("%.4cm", nr)         !34.5678
TEXT2 0, 20, STR{2} ("%12.4cm", nr)       !  34.5678
TEXT2 0, 19, STR{2} ("%.6mm", nr)         !345.678000
TEXT2 0, 18, STR{2} ("%+15e", nr)         !+3.456780e-01
TEXT2 0, 17, STR{2} ("%ffi", nr)          !1'-2"
TEXT2 0, 16, STR{2} ("%0.16ffi", nr)      !1'-1 5/8"
TEXT2 0, 15, STR{2} ("% .3fdi", nr)       ! 1'-1.609"
TEXT2 0, 14, STR{2} ("% -10.4df", nr)     ! 1.1341'
TEXT2 0, 13, STR{2} ("%0.64fi", nr)       !13 39/64"
TEXT2 0, 12, STR{2} ("%+12.4di", nr)      !+13.6094"
TEXT2 0, 11, STR{2} ("%#.3sqm", nr)       !346
TEXT2 0, 10, STR{2} ("%+sqcm", nr)        !+3,456.78
TEXT2 0,  9, STR{2} ("% .2sqmm", nr)      ! 345,678.00
TEXT2 0,  8, STR{2} ("%-12sqf", nr)       !3.72
TEXT2 0,  7, STR{2} ("%10sqi", nr)        ! 535.80
TEXT2 0,  6, STR{2} ("%.2pt", nr)         !0.35

alpha = 88.657
TEXT2 0,  5, STR{2} ("%+10.3dd", alpha)   !+88.657°
TEXT2 0,  4, STR{2} ("%.1dms", alpha)     !88°39'
TEXT2 0,  3, STR{2} ("%.2dms", alpha)     !88°39'25"
TEXT2 0,  2, STR{2} ("%10.4gr", alpha)    ! 98.5078G
TEXT2 0,  1, STR{2} ("%rad", alpha)       !1.55R
TEXT2 0,  0, STR{2} ("%.2surv", alpha)    !N 1°20'35" E
```

```
nr = 0'-0 3/4"
TEXT2 0, -1, STR{2} ("%#[1].16ffi", nr)   !0 3/4"
nr = 1'-0"
TEXT2 0, -2, STR{2} ("%[2].16ffi", nr)    !1'-0"
nr = 1'-0 3/4"
TEXT2 0, -3, STR{2} ("%[4].16ffi", nr)    !1'-0 3/4"

! use system digit separators, default
nr = 1234.5678
TEXT2 0, -4, STR{2} ("%8.6m", nr)         !1 234,5678
! ignore system digit separators
TEXT2 0, -5, STR{2} ("%^8.6m", nr)        !1234.5678
```

```
nr = 0.34278
TEXT2 0, -6, STR{2} ("%*5 .4m", nr)       ! 0.3430

! split to integral and fractional parts
extra_accuracy_string = ""
nr  = 1'-0 3/4"
TEXT2 0, -7, STR{2}("%*7.16ffi", nr, extra_accuracy_string) !1'-
TEXT2 0, -8, extra_accuracy_string                          !3/4"
nr  = -0.07
TEXT2 0, -9, STR{2} ("%*1.1", nr, extra_accuracy_string)    !-0,0
TEXT2 0, -10, extra_accuracy_string                         !5
```

<a id="SPLIT_gdlcommand"></a>

### SPLIT

```
SPLIT (string, format, variable1 [, variable2, ..., variablen])
```

Splits the string parameter according to the format in one or more numeric or string parts.
The split process stops when the first non-matching part is encountered. Returns the number of successfully read values (integer).

<code><b>string: </b></code>the string to be split.

<code><b>format: </b></code>
any combination of constant strings, %s, %n and %^n -s.
Parts in the string must fit the constant strings, %s denotes any string value delimited by spaces or tabs,
while %n or %^n denotes any numeric value. If the '^' flag is present, current system settings for decimal separator and
digit grouping characters are taken into consideration when matching the actual numerical value.

<code><b>variablei: </b></code>names of the variables to store the split string parts.

**Example:**

```
ss = "3 pieces 2x5 beam"
n = SPLIT (ss, "%n pieces %nx%n %s", num, ss1, size1, ss2, size2, name)
IF n = 6 THEN
    PRINT num, ss1, size1, ss2, size2, name ! 3 pieces 2 x 5 beam
ELSE
    PRINT "ERROR"
ENDIF
```

<a id="STW_gdlcommand"></a>

### STW

```
STW (string_expression)
```

Returns the (real) width of the string in millimeters displayed in the current style.
The width in meters, at current scale, is STW (string_expression) / 1000 * GLOB_SCALE.

**Example:**

![](../../assets/gdl-img/ExpFunct_stw.svg)

```
DEFINE STYLE "own" "Gabriola", 180000 / GLOB_SCALE, 1, 0
SET STYLE "own"
string = "abcd"
width = STW (string) / 1000 * GLOB_SCALE
n = REQUEST ("HEIGHT_OF_STYLE", "own", height)
height = height / 1000 * GLOB_SCALE
TEXT2 0,0, string
RECT2 0,0, width, -height
```

<a id="STRLEN_gdlcommand"></a>

### STRLEN

```
STRLEN (string_expression)
```

Returns the (integer) length of the string (the number of characters)

<a id="STRSTR_gdlcommand"></a>

### STRSTR

```
STRSTR (string_expression1, string_expression2[, case_insensitivity])
```

Returns the (integer) position of the first appearance of the second string in the first string.
If the first string doesn’t contain the second one, the function returns 0.

Note: In case `string_expression2` is an empty string, the function returns 1.

<code><b>case&#95;insensitivity: </b></code>

`0 or not set:`Case sensitive

`1:`Case insensitive

**Example 1:**

```
szFormat = ""
n = REQUEST ("LINEAR_DIMENSION", "", szFormat)
unit = ""
IF STRSTR (szFormat, "m")  > 0 THEN unit = "m"
IF STRSTR (szFormat, "mm") > 0 THEN unit = "mm"
IF STRSTR (szFormat, "cm") > 0 THEN unit = "cm"
IF STRSTR (szFormat, "dm") > 0 THEN unit = "dm"
TEXT2 0, 0, STR (szFormat, a) + " " + unit !1.00 m
```

**Example 2:**

```
STRSTR ("abcdefg", "BCdEf") = 0
STRSTR ("abcdefg", "BCdEf", 0) = 0
STRSTR ("abcdefg", "BCdEf", 1) = 2
```

<a id="STRSUB_gdlcommand"></a>

### STRSUB

```
STRSUB (string_expression, start_position, characters_number)
```

Returns a substring of the string parameter that begins at the position given by the start_position parameter
and its length is characters_number characters.

**Example:**

```
string = "Flowers.jpeg"
len = STRLEN (string)
iDotPos = STRSTR (string, ".")
TEXT2 0, -1, STRSUB (string, 1, iDotPos - 1) !Flowers
TEXT2 0, -2, STRSUB (string, len - 4, 5)     !.jpeg
```

<a id="STRTOUPPER_gdlcommand"></a>

### STRTOUPPER

```
STRTOUPPER (string_expression)
```

Returns a string converted to uppercase.

**Example:**

```
_oldString = "flower"
_newString = STRTOUPPER (_oldString)    ! _newString will be "FLOWER"
```

<a id="STRTOLOWER_gdlcommand"></a>

### STRTOLOWER

```
STRTOLOWER (string_expression)
```

Returns a string converted to lowercase.

**Example:**

```
_oldString = "FLOWER"
_newString = STRTOLOWER (_oldString)    ! _newString will be "flower"
```
