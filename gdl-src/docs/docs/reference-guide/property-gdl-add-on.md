---
title: Property GDL Add-On
old_url: https://gdl.graphisoft.com/reference-guide/property-gdl-add-on/
wp_id: 902
---

# Property GDL Add-On

<a id="PropertyGDLAdd-On_section"></a>  
The purpose of this add-on is to make an property database accessible from GDL scripts.  
You can open database tables and query their contents, just like you would do it with SQL.  
You can query single records and multiple records (lists). Note that you cannot modify the database, and you cannot append records to it.

*For the detailed description of the property database please refer to the “ Calculation Guide” in the Help menu.*

### <a id="idm7973375840"></a>Open property database

```
<a id="idm7973375840"></a>OPEN ("PROP", "database set name", "[database files]")
```

<a id="idm7973375840"></a>Return value: channel number

<a id="idm7973375840"></a>  
Opens a communication channel to the given database files. The content of the database files are read into memory for faster access.  
As long as it is open modifications to the property database will not be accessible from this add-on. This is usually not a problem though.

<a id="idm7973375840"></a>

`database set name:`an arbitrary name that will identify a set of database files in subsequent OPEN calls.

<a id="idm7973375840"></a>

`database files:`a list of text files that are part of the property database.  
This parameter is optional, if you have previously assigned `database set name` to the files you would like to read.  
The order of the files is fixed: `key file`, `component file`, `descriptor file`,  
`unit file`.  
You don’t need to give full paths, because will look up these files for you in the active libraries.  
If you use long filenames or names with spaces, put them between quotes (‘ or “).

<a id="idm7973368480"></a>

**Example 1:**

```
channel = OPEN ("PROP", "sample",
        "'ArchiCAD_Library_KEY.txt', 'ArchiCAD_Library_COMP.txt', 
        'ArchiCAD_Library_DESC.txt', 'ArchiCAD_Library_UNIT.txt'")
```

Opens a database that consists of the files above (those are the files of the Property database),  
and names it “sample”. Note that inside the third parameter you must use a different quotation character  
(you can use ” and ‘).

<a id="idm7973367248"></a>

**Example 2:**

```
channel = OPEN ("PROP", "sample", "")
```

This command can be issued after explicitly opening the database files (like in example 1), but before closing it.  
This lets you use the explicit command at one place in the Master_GDL script, and use the shorter version later.

### <a id="idm7973366064"></a>Close property database

```
<a id="idm7973366064"></a>CLOSE (channel_number)
```

<a id="idm7973366064"></a>Return value: none

<a id="idm7973366064"></a>Closes the previously opened communication channel.

### <a id="idm7973364512"></a>Input to property database

```
<a id="idm7973364512"></a>INPUT (channel_number, "query type", "field list", variable1 [, ...])
```

<a id="idm7973364512"></a>

`channel_number:`a valid communication channel number given by a previous OPEN command.

<a id="idm7973364512"></a>

`query type:`specifies the query you would like to execute. The add-on understands the following keywords:

- Single-record queries:

  - KEY, <keycode> – query the record from the key database where <keycode> is the value of the keycode attribute.  
    Valid fields: KEYCODE, KEYNAME
  - UNIT, <unitcode> – query the record from the unit database where <unitcode> is the value of the unit code attribute.  
    Valid fields: UNITCODE, UNITNAME, UNITFORMATSTR
  - COMP, <keycode>, <code> – query the record from the unit database where <keycode> is the key code  
    attribute value, and <code> is the component code attribute value.  
    Valid fields: KEYCODE, KEYNAME, CODE, NAME, QUANTITY, QUANTITYSTR, UNITCODE, UNITNAME, UNITFORMATSTR
  - DESC, <keycode>, <code> – query the record from the unit database where <keycode> is the key code  
    attribute value, and <code> is the descriptor code  
    attribute value. Valid fields: KEYCODE, KEYNAME, CODE, NAME, NUMOFLINES, FULLNAME
- Listing queries:

  - KEYLIST – list all records in the key database. Valid fields: KEYCODE, KEYNAME
  - UNITLIST – list all records in the unit database. Valid fields: UNITCODE, UNITNAME, UNITFORMATSTR
  - COMPLIST[, <keycode>] – list all records in the component database, or if <keycode> is given,  
    then only those records are listed whose keycode equals <keycode>.  
    Valid fields: KEYCODE, KEYNAME, CODE, NAME, QUANTITY, QUANTITYSTR, UNITCODE, UNITNAME, UNITFORMATSTR
  - DESCLIST[, keycode] – list all records in the descriptor database, or if <keycode> is given,  
    then only those records are listed whose keycode equals <keycode>.  
    Valid fields: KEYCODE, KEYNAME, CODE, NAME, NUMOFLINES, FULLNAME
  - COMPDESCLIST[, <keycode>] – list all records in the component and the descriptor database, or if <keycode> is given,  
    then only those records are listed whose keycode equals <keycode>.  
    Valid fields: ISCOMP, KEYCODE, KEYNAME, CODE, NAME, QUANTITY, QUANTITYSTR, UNITCODE, UNITNAME, UNITFORMATSTR, NUMOFLINES, FULLNAME

    Use this query with care! If either field is not valid in a database (e.g. FULLNAME in the component database)  
    it will be simply left out from the resulting list (you should be aware of that)

<a id="idm7973364512"></a>

`field list:`lists the database attributes whose values you would like to see in the output.  
If the output is a list, it will be sorted in the order of the fields listed here.

The following fields can be used:

- KEYCODE – key code attribute. Type: string. Usable in queries: KEY, COMP, DESC, KEYLIST, COMPLIST, DESCLIST, COMPDESCLIST
- KEYNAME – key name attribute. Type: string. Usable in queries: KEY, COMP, DESC, KEYLIST, COMPLIST, DESCLIST, COMPDESCLIST.
- UNITCODE – unit code attribute. Type: string. Usable in queries: UNIT, COMP, UNITLIST, COMPLIST, COMPDESCLIST
- UNITNAME – unit name attribute. Type: string. Usable in queries: UNIT, COMP, UNITLIST, COMPLIST, COMPDESCLIST
- UNITFORMATSTR – GDL format string of the unit. Type: string. Usable in queries: UNIT, COMP, UNITLIST, COMPLIST, COMPDESCLIST.
- CODE – component or descriptor code attribute (depends on the query). Type: string.  
  Usable in queries: COMP, DESC, COMPLIST, DESCLIST, COMPDESCLIST.
- NAME – name of component or the first line of a descriptor record. Type: string.  
  Usable in queries: COMP, DESC, COMPLIST, DESCLIST, COMPDESCLIST.
- QUANTITY – quantity of a component as a number (for calculations). Type: number. Usable in queries: COMP, COMPLIST, COMPDESCLIST.
- QUANTITYSTR – quantity of a component in string format. Type: string. Usable in queries: COMP, COMPLIST, COMPDESCLIST.
- NUMOFLINES – number of lines in a descriptor record. Type: number. Usable in queries: DESC, DESCLIST.
- FULLNAME – the whole descriptor record. Type: string(s). Usable in queries: DESC, DESCLIST.
- ISCOMP – tells you whether the next record is a component or a descriptor. Type: number (1 if component, 0 if descriptor).  
  Usable in queries: COMPDESCLIST

<a id="idm7973364512"></a>

`variables:`will hold the result of the query upon completion.  
You can list several variables if you know exactly how many you need (e.g. with single queries) or you can specify a dynamic array.  
The records are listed sequentially.

<a id="idm7973342224"></a>

**Example 1:**

```
INPUT (channel, "KEY, 001", "KEYNAME", keyname)
```

This is a simple query: the name of the key with “001” code is put into the keyname variable.

<a id="idm7973341200"></a>

**Example 2:**

```
INPUT (channel, "DESC, 004, 10", "NUMOFLINES, FULLNAME", desc_txt)
```

The descriptor record with keycode “004” and code “10” is processed,  
the number of lines of the description text and the text itself is put into the desc_txt array. The result is:

desc_txt[1] = <numoflines> (number)

desc_txt[2] = <first row of description> (string)

…

desc_txt[<numoflines+1>] = <last row of description>

<a id="idm7973338672"></a>

**Example 3:**

```
INPUT (channel, "COMPLIST", "NAME, KEYNAME, QUANTITY", comp_list)
```

Create a component list, sort it by the name field, then by the keyname and finally by the quantity field and put it into the comp_list array.  
The result is:

complist[1] = <name1> (string)

complist[2] = <keyname1> (string)

complist[3] = <quantity1> (number)

complist[4] = <name2> (string)

… etc.

<a id="idm7973336048"></a>

**Example 4:**

```
INPUT (channel, "COMPDESCLIST, 005", "ISCOMP, KEYNAME, NAME, QUANTITY", x_list)
```

Creates a common component and descriptor list, which means that records from both tables are listed where <keycode> is “005”.  
The output is:

x_list[1] = 0 (number, 0 –> it is a descriptor)

x_list[2] = <name1> (string –> descriptors do not have <keyname> field, so it is left out)

x_list[3] = 0 (number, descriptors do not have quantity field)

…

x_list[(n*2)-1] = 1 (number –> there were n-1 descriptors listed, now the components come)

x_list[n*2] = <keyname_n> (string) … etc.

### <a id="idm7973332448"></a>Output to property database

<a id="idm7973332448"></a>This command is not implemented in this add-on, since property databases are read-only.
