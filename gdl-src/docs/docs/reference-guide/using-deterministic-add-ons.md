---
title: "Using Deterministic Add-Ons"
docbook_id: UsingDeterministicAdd-Ons_section
---

# Using Deterministic Add-Ons

The following keywords allow you to call GDL add-ons which provide a deterministic function,
i.e. the result of a given operation depends on the specified parameters only. This process necessarily involves using special Add-On extensions.
For example polygon operations can be executed via the PolyOperations add-on. Add-Ons for other operations can be developed by third parties.

See also [the section called “Polygon Operations Extension”](polygon-operations-extension.md).

<a id="INITADDONSCOPE_gdlcommand"></a>

## INITADDONSCOPE

```
INITADDONSCOPE (extension, parameter_string1, parameter_string2)
```

Opens a channel as directed. Its return value is a positive integer that will identify the specific connection.
This value, the channel number, will be the connection’s reference number in succeeding instances.

<code><b>extension: </b></code>string, the name of an existing extension.

<code><b>parameter&#95;string1: </b></code>string, its contents are interpreted by the extension.

<code><b>parameter&#95;string2: </b></code>string, its contents are interpreted by the extension.

<a id="PREPAREFUNCTION_gdlcommand"></a>

## PREPAREFUNCTION

```
PREPAREFUNCTION channel, function_name, expression1 [, expression2, ...]
```

Sets some values in the add-on as a preparation step for calling a later function.

<code><b>function&#95;name: </b></code>the string or numeric identifier of the function to be called; its contents are interpreted by the extension.

<code><b>expression: </b></code>parameters to be passed for the preparation step.

<a id="CALLFUNCTION_gdlcommand"></a>

## CALLFUNCTION

```
CALLFUNCTION (channel, function_name, parameter, variable1 [, variable2, ...])
```

The function named function_name in the add-on specified by channel is called.
The parameter list must contain at least one value. This function puts the returned values into the parameters as ordered.
The return value is the number of the successfully set values.

<code><b>channel: </b></code>channel value, used to identify the connection.

<code><b>function&#95;name: </b></code>the string or numeric identifier of the function to be called; its contents are interpreted by the extension.

<code><b>parameter: </b></code>input parameter; its contents are interpreted by the extension.

<code><b>variablei: </b></code>output parameter.

<a id="CLOSEADDONSCOPE_gdlcommand"></a>

## CLOSEADDONSCOPE

```
CLOSEADDONSCOPE channel
```

Closes the connection identified by the channel value.
