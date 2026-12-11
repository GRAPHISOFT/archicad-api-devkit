---
title: "Autotext Guide"
docbook_id: id22496
---

# Autotext Guide

It’s not part of GDL itself. Archicad will substitute all references to autotext fields in whatever GDL output it finds them.
For example, if you write `<PROJECTSTATUS>` in the parameter string of a text2 command, Archicad will nicely replace it with the actual value.
All this is invisible to GDL – consequently the size and other attributes of the text are not measurable.

## Project info keywords

`PROJECTNAME`  
                    `PROJECTNUMBER`  
                    `PROJECTSTATUS`  
                    `DATEOFISSUE`  
                    `SITEFULLADDRESS`

`SITEADDRESS1`  
                    `SITEADDRESS2`  
                    `SITEADDRESS3`  
                    `SITECITY`  
                    `SITESTATE`

`SITEPOSTCODE`  
                    `SITECOUNTRY`  
                    `KEYWORDS`  
                    `NOTES`  
                    `ARCHITECTNAME`

`ARCHITECTPOSITION`  
                    `CADTECHNICIAN`  
                    `ARCHITECTCOMPANY`  
                    `ARCHITECTFULLADDRESS`  
                    `ARCHITECTADDRESS1`

`ARCHITECTADDRESS2`  
                    `ARCHITECTADDRESS3`  
                    `ARCHITECTCITY`  
                    `ARCHITECTSTATE`  
                    `ARCHITECTPOSTCODE`

`ARCHITECTCOUNTRY`  
                    `ARCHITECTEMAIL`  
                    `ARCHITECTPHONE`  
                    `ARCHITECTFAX`  
                    `ARCHITECTWEB`

`CLIENTNAME`  
                    `CLIENTCOMPANY`  
                    `CLIENTFULLADDRESS`  
                    `CLIENTADDRESS1`  
                    `CLIENTADDRESS2`

`CLIENTADDRESS3`  
                    `CLIENTCITY`  
                    `CLIENTSTATE`  
                    `CLIENTPOSTCODE`  
                    `CLIENTCOUNTRY`

`CLIENTEMAIL`  
                    `CLIENTPHONE`  
                    `CLIENTFAX`

## General

`SHORTDATE`  
                    `LONGDATE`  
                    `TIME`  
                    `FILENAME`  
                    `FILEPATH`  
                    `LASTSAVEDAT`  
                    `LASTSAVEDBY`

## Layout autotexts

`LAYOUTNAME`  
                    `LAYOUTID`  
                    `SUBSETNAME`  
                    `SUBSETID`  
                    `LAYOUTNUMBER`  
                    `NUMOFLAYOUTS`

## Drawing autotexts

`DRAWINGNAME`  
                    `DRAWINGID`  
                    `DRAWINGSCALE`  
                    `ORIGINALSCALE`  
                    `MAGNIFICATION`  
                    `RENOVATIONFILTER`

## Reference type autotexts

`LAYOUTNAME_R`  
                    `LAYOUTID_R`  
                    `SUBSETNAME_R`  
                    `SUBSETID_R`  
                    `DRAWINGNAME_R`  
                    `DRAWINGID_R`  
                    `DRAWINGSCALE_R`  
                    `ORIGINALSCALE_R`  
                    `MAGNIFICATION_R`  
                    `FILENAME_R`  
                    `FILEPATH_R`  
                    `LAYOUTNUMBER_R`  
                    `RENOVATIONFILTER_R`

## Marker type autotexts

`MARKERSHEETNUMBER_R`  
                    `MARKERDRAWINGNUMBER_R`  
                    `MARKERSHEETNUMBER90_R`  
                    `MARKERDRAWINGNUMBER90_R`  
                    `MARKERSHEETNUMBER110_R`  
                    `MARKERDRAWINGNUMBER110_R`  
                    `BACKREFSHEETNUMBER_R`

## Change related autotexts

`CHANGEID`  
                    `CHANGEDESCRIPTION`  
                    `REVISIONID`  
                    `ISSUEID`  
                    `ISSUEDESCRIPTION`  
                    `ISSUEDATE`  
                    `ISSUEDBY`

## Layout revision related autotexts

`CURRENTREVISIONID`  
                    `CURRENTISSUEID`  
                    `CURRENTISSUEDESCRIPTION`  
                    `CURRENTISSUEDATE`  
                    `CURRENTISSUEDBY`
