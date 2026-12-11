---
title: "GDL Datetime Add-On"
docbook_id: GDLDatetimeAdd-On_section
---

# GDL Datetime Add-On

The DateTime extension allows you to set various formats for the current date and time set on your computer.

The Add-On works the same way the GDL file operations. You have to open a channel, read the information and close the channel.

This Add-On is also available by using the REQUEST GDL command, in which case the sequence of commands OPEN, INPUT and CLOSE is called internally.
This is the simplest way to obtain the date/time information, with just a single GDL command line:

```
REQUEST ("DATETIME", format_string, datetimestring)
```

The second parameter of the Request function is the same as that described in the OPEN function paramstring parameter.

<a id="GDLDatetimeAdd-OnOpen_section"></a>

## Opening Channel

```
channel = OPEN (filter, filename, paramstring)
```

Its return value is a positive integer that will identify the opened channel. This value will become the channel’s future reference number.
The paramstring can contain specifiers and other characters.

<code><b>filter: </b></code>the internal name of the Add-On, in this case "DateTime"

<code><b>filename: </b></code>unused (there is no need to open any file to get the system date and time)

<code><b>paramstring: </b></code>add-on specific parameter, contains the desired output format of the date and time

The specifiers are replaced with date and time values as follows:

<table><colgroup><col/><col/></colgroup><tbody><tr><td>%y</td><td>
                                    year without century, as a decimal number (00-99)
                                </td></tr><tr><td>%Y</td><td>
                                    year with century, as a decimal number
                                </td></tr><tr><td>%b</td><td>
                                    abbreviated month name
                                </td></tr><tr><td>%B</td><td>
                                    full month name
                                </td></tr><tr><td>%m</td><td>
                                    month, as a decimal number (01-12)
                                </td></tr><tr><td>%d</td><td>
                                    day of the month as a decimal number (01-31)
                                </td></tr><tr><td>%H</td><td>
                                    hour (24-hour clock), as a decimal number (00-23)
                                </td></tr><tr><td>%I</td><td>
                                    hour (12-hour clock), as a decimal number (01-12)
                                </td></tr><tr><td>%M</td><td>
                                    minute, as a decimal number (00-59)
                                </td></tr><tr><td>%S</td><td>
                                    second, as a decimal number (00-59)
                                </td></tr><tr><td>%P</td><td>
                                    AM/PM designation for a 12-hour clock
                                </td></tr></tbody></table>

<table><colgroup><col/><col/></colgroup><tbody><tr><td>%c</td><td>
                                    date and time in the form: 01:35:56 PM Wednesday, March 27, 1996
                                </td></tr><tr><td>%x</td><td>
                                    date in the form Wednesday, March 27, 1996
                                </td></tr><tr><td>%X</td><td>
                                    time in the form 01:35:56 PM
                                </td></tr><tr><td>%a</td><td>
                                    abbreviated weekday name
                                </td></tr><tr><td>%A</td><td>
                                    full weekday name
                                </td></tr><tr><td>%w</td><td>
                                    weekday, as a decimal number (0 (Sunday)-6 (Saturday))
                                </td></tr><tr><td>%j</td><td>
                                    day of the year, as a decimal number (001-366)
                                </td></tr><tr><td>%U</td><td>
                                    week number of the year (with Sunday as the first day of the first week), as a decimal number
                                </td></tr><tr><td>%W</td><td>
                                    week number of the year (with Monday as the first day of the first week), as a decimal number (00-53)
                                </td></tr><tr><td>%Z</td><td>
                                    prints the time zone if it can be determined
                                </td></tr><tr><td>%%</td><td>
                                    the % character
                                </td></tr></tbody></table>

**Example:**

```
dstr = ""
ch = OPEN ("DateTime", "", "%w/%m/%d/%Y, %H:%M%P")
n = INPUT (ch, "", "", dstr)
CLOSE (ch)
PRINT dstr !it prints 3/03/27/1996, 14:36 PM
```

## Reading Information

```
n = INPUT (channel, "", "", datetimestr)
```

It reads a string type value which represents the date and/or time in the format given at the OPEN sequence.
The second and third parameters are unused (they can be empty strings or 0-s as well)

The return value is the number of successfully read values, in this case 1.

<code><b>channel: </b></code>channel value, used to identify the connection.

<code><b>datetimestr: </b></code>string type value

## Closing Channel

```
CLOSE channel
```

Closes the channel identified by the channel value.
