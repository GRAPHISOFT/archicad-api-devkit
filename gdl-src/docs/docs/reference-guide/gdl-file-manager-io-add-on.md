---
title: GDL File Manager I/O Add-On
old_url: https://gdl.graphisoft.com/reference-guide/gdl-file-manager-io-add-on/
wp_id: 900
---

# GDL File Manager I/O Add-On

<a id="GDLFileManagerIOAdd-On-section"></a>GDL File Manager I/O

The GDL File Manager In-Out Add-On allows you to scan a folder for the contained files/subfolders from a GDL script.

Specify the folder you would like to scan by using [the OPEN command](file-operations.md#OPEN_gdlcommand).

Get the first/next file/folder name in the specified folder by using [the INPUT command](file-operations.md#INPUT_gdlcommand).

Finish folder scanning by using [the CLOSE command](file-operations.md#CLOSE_gdlcommand).

### <a id="idm7973434176"></a>Specifying Folder

<a id="idm7973434176"></a>

```
channel = OPEN (filter, filename, paramstring)
```

<a id="idm7973434176"></a>

`channel:`folder id

<a id="idm7973434176"></a>

`filter:`the internal name of the Add-On, in this case “FileMan”

<a id="idm7973434176"></a>

`filename:`the name of folder to be scanned (OS dependent path) – folder id string (in DIALOG mode – see later)

<a id="idm7973434176"></a>

`paramstring:`Add-on specific parameter. The parameters in paramString must be separated by commas (,).

`1. parameter: FILES/FOLDERS:`This parameter can be file or folder depending on what you’re searching for.

`2. parameter (optional): DIALOG:`Indicates that the folder is given by a file id string instead of a file path.  
When this is the case, at the first time (and each time when the corresponding file path seems to be invalid) the user will be faced a dialog box to set the id string – file path correspondence, which will be stored.

<a id="idm7973427760"></a>

**Example:  
Opening the root directory of the C drive (on a PC) for file-scanning**

```
folder = OPEN ("FileMan", "c:", "FOLDERS")
```

### <a id="idm7973426752"></a>Getting File/Folder Name

<a id="idm7973426752"></a>

```
n = INPUT (channel, recordID, fieldID, var1 [, var2, ...])
```

<a id="idm7973426752"></a>

<a id="idm7973426752"></a>`channel:`folder id (returned by [the OPEN command](file-operations.md#OPEN_gdlcommand))

`recordID:`0 (reserved for further development)

`fieldID:`0 (reserved for future development)

`var1, ...:`variable(s) to receive the file/folder name(s)

`n:`the number of successfully filled variables

<a id="idm7973420672"></a>

**Example:  
Fetching the next file name from the specified folder**

```
n = INPUT (folder, 0, 0, fileName)
```

If it succeeds, `n` will be 1. If there are no more files/subfolders the variable n will be set to zero.

### <a id="idm7973418672"></a>Finishing Folder Scanning

<a id="idm7973418672"></a>

```
CLOSE (channel)
```

<a id="idm7973418672"></a>Closes the folder identified by the channel value.

<a id="idm7973417424"></a>

**Example:  
Listing a single folder**

```
topFolder = open ("FileMan", "MyFavouriteFolder", "files, dialog")
y = 0
n = input (topFolder, 0, 0, fileName)
while n = 1 do
    text2 0, y, fileName
    y = y - 0.6
    n = input (topFolder, 0, 0, fileName)
endwhile
close (topFolder)
```

This code segment (as the 2D script section of an object, for example) lists the files in the folder specified by the MyFavouriteFolder identifier.  
At first usage, the user will have to assign an existing folder to this identifier.  
Later, MyFavouriteFolder id will represent that folder.
