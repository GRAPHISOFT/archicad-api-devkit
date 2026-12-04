---
title: GDL XML Extension
old_url: https://gdl.graphisoft.com/reference-guide/gdl-xml-extension/
wp_id: 903
---

# GDL XML Extension

<a id="GDLXMLExtension_section"></a>  
This extension allows reading, writing and editing XML files.  
Opening a file from the loaded library for reading is possible from all scripts, but writing is only enabled in the parameter, user interface and property scripts.  
Available options for files **outside** of the loaded libraries:

- Writing from 2D and 3D scripts are enabled
- Reading data from external files is regarded as non-determinictic actions, see [Background Conversion](../style-guide/background-conversion.md).

It implements a subset of the Document Object Model (DOM) interface.  
XML is a text file that uses tags to structure data into a hierarchical system, similar to HTML.  
An XML document can be modeled by a hierarchical tree structure whose nodes contain the data of the document.  
The following node types are known by the extension:

- Element: what is between a start-tag and an end-tag in the document,  
  or for an empty-element it can be an empty-element tag. Elements have a name, may have attributes, and usually but not necessarily have content.  
  It means that element type nodes can have child nodes. Attributes are held in an attribute list where each attribute has a different name and a text value.
- Text: a character sequence. It cannot have child nodes.
- Comment: text between the comment delimiters: <!– the comment itself –> .  
  In the text of the comment each ‘-‘ character must be followed by a character different from ‘-‘.  
  It also means that the following is illegal: <!– comment —> . Comment type nodes cannot have child nodes.
- CDATASection: text between the CDATA section delimiters: <![CDATA[ the text itself ]]> .  
  In a CDATA section characters that have special meaning in an XML document need not (and must not) be escaped.  
  The only markup recognized is the closing “]]>”. CData section nodes cannot have child nodes.
- Entity-reference: reference to a predefined entity.  
  Such a node can have a read-only subtree and this subtree gives the value of the referenced entity.  
  During the parsing of the document it can be chosen that entity references are translated into text nodes.

On the top level it is obligatory to have exactly one element type node (the root), and there can be several comment type nodes, as well.  
The document type node of the DOM interface is not available through the extension’s interface.

<table>
<colgroup>
<col/>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td></td>
<td>name</td>
<td>value</td>
</tr>
<tr>
<td>Element</td>
<td>name of the tag</td>
<td>“” (empty string)</td>
</tr>
<tr>
<td>Text</td>
<td>“#text”</td>
<td>the text content of the node</td>
</tr>
<tr>
<td>Comment</td>
<td>“#comment”</td>
<td>the text content of the node</td>
</tr>
<tr>
<td>CDATASection</td>
<td>“#cdata-section”</td>
<td>the text content of the node</td>
</tr>
<tr>
<td>Entity-reference</td>
<td>name of the referenced entity</td>
<td>“” (empty string)</td>
</tr>
</tbody>
</table>

For each node in the tree there is a name and a value string associated whose meanings depend on the type of the node:

<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>Element:</td>
<td>ELEM</td>
</tr>
<tr>
<td>Text:</td>
<td>TXT</td>
</tr>
<tr>
<td>Comment:</td>
<td>CMT</td>
</tr>
<tr>
<td>CDATA section:</td>
<td>CDATA</td>
</tr>
<tr>
<td>Entity reference:</td>
<td>EREF</td>
</tr>
</tbody>
</table>

The success or error code of an OPEN, INPUT or OUTPUT command can be retrieved  
by the GetLastError instruction of [the INPUT command](file-operations.md#INPUT_gdlcommand).

### <a id="OpeninganXMLDocument_section"></a>Opening an XML Document

```
<a id="OpeninganXMLDocument_section"></a>channel = OPEN (filter, filename, parameter_string)
```

<a id="OpeninganXMLDocument_section"></a>

`filter:`file extension. This should be ‘XML’.

<a id="OpeninganXMLDocument_section"></a>

`filename:`name and path of the file to open (or create), or an identifier name if the file is opened through a dialog box and the  
file’s location is given by the user.

<a id="OpeninganXMLDocument_section"></a>

`parameter_string:`a sequence of character flags that determine the open-mode:

<a id="OpeninganXMLDocument_section"></a>`'r':`open in read-only mode. In general only [the INPUT command](file-operations.md#INPUT_gdlcommand) can be used.

`'e':`entity references are not translated into text nodes in the tree.  
Without this flag there are no entity-references in the document structure.

`'v':`validity check is performed during reading in and writing out.  
If a DTD exists in the document, the document’s structure must agree with it.  
Without this flag a well-structured but invalid document can be read in and written out without error message.

`'n':`create a new file. If the file exists, the open will fail.  
(After the OPEN the CreateDocument instruction must be the first to execute.)

`'w':`overwrite file with empty document if it exists. If it doesn’t exist, a new file will be created.  
(After the OPEN the CreateDocument instruction must be the first to execute.)

`'d':`the file is obtained from the user in a dialog box.  
In later runs it will be associated with the identifier given in the filename parameter of [the OPEN command](file-operations.md#OPEN_gdlcommand).  
(If the identifier is already associated to a file, the dialog box will not be opened to the user.)

`'f':`the filename parameter contains a full path.

`'l':`the file is in the loaded library parts. Opening data file from the loaded library for reading is possible from all scripts, but writing is only enabled in the parameter, user interface and property scripts.

`channel:`used to identify the connection in subsequent I/O commands.

If you want to open an existing XML file for modification,  
then none of the ‘r’, ‘n’ and ‘w’ flags must be set in the parameter string.  
Only one of the ‘d’, ‘f’ and ‘l’ flags should be set.  
If none of these flags is set then filename is considered to be a path relative to the user’s documents folder.

### <a id="idm7973293632"></a>Reading an XML Document

<a id="idm7973293632"></a>  
DOM is an object-oriented model that cannot be adapted to a BASIC-like language like GDL directly.  
To represent the nodes in the hierarchy tree we define position descriptors.  
When we want to walk through the nodes of the tree, first we have to request a new position descriptor from the extension.  
Originally a new descriptor points to the root element.  
The descriptor is in fact a 32 bit identification number whose value has no interest for the GDL script.  
The position it refers to can be changed as we move from one node in the tree to another.

```
<a id="idm7973293632"></a>r = INPUT (ch, recordID, fieldID, var1, var2, ...)
```

<a id="idm7973293632"></a>

<a id="idm7973293632"></a>`ch:`channel returned by [the OPEN command](file-operations.md#OPEN_gdlcommand).

`recordID:`instruction name plus parameters.

`fieldID:`usually a position descriptor.

`var1, var2, ...:`optional list of variables receiving returned data.

INPUT instructions:

- **GetLastError:** retrieve the result of the last operation

  recordID: “GetLastError”

  fieldID: ignored

  return values:

  var1: error code / ok

  var2: the explanation text of error / ok
- **NewPositionDesc:** request for a new position descriptor

  recordID: “NewPositionDesc”

  fieldID: ignored

  return value: var1: the new position descriptor (initially refers to the root)
- **CopyPositionDesc:** request for a new position descriptor whose starting node is taken from another descriptor.

  recordID: “CopyPositionDesc”

  fieldID: an existing position descriptor

  return value: var1: the new position descriptor (initially refers to where the descriptor given in fieldID refers to)
- **ReturnPositionDesc:** when a position descriptor is no longer needed.

  recordID: “ReturnPositionDesc”

  fieldID: the position descriptor

  var1: ignored

  Call this instruction when a position descriptor received from the NewPositionDesc or CopyPositionDesc instructions is no longer used.
- **MoveToNode:** change the position of a descriptor. (and retrieve the data of the new node)

  This instruction can be used for navigating in the tree hierarchy.

  recordID: “MoveToNode searchmode nodename nodetype nodenumber”

  fieldID: position descriptor

  searchmode (or movemode): the nodename parameter must contain a path that determines an element or entity reference node in the xml document.

  To specify an exact path, the Path movemode should be used. After this movemode only the required path should be present.

  The path is relative to the node given in fieldID. The delimiter is the ‘:’ character (which is otherwise an accepted character in an element’s name so this doesn’t work for all cases). The ‘..’ string in the path means a step to the parent node. The starting node can be different from an element or entity reference node, in which case the path must begin with ‘..’ to step back. If there are several element nodes on the same level with the same name then the first one is chosen.

  Move-modes:
  - ToParent: moves to the parent of the node given in fieldID.
  - ToNextSibling: moves to the next node on the same level.
  - ToPrevSibling: moves to the previous node on the same level.
  - ToFirstChild: moves to the first descendant of the fieldID node.
  - ToLastChild: moves to the last descendant of the fieldID node.

  Search-modes:
  - FromNextSibling: searching starts from the next node on the same level and it moves forward.
  - FromPrevSibling: searching starts from the node before fieldID and it moves backward on the same level.
  - FromFirstChild: searching starts from the first descendant of the fieldID node and moves forward.
  - FromLastChild: searching starts from the last descendant of the fieldID node and moves backward.

  nodename: the searching considers those nodes only whose name or value matches nodename. The * and ? characters in nodename are considered as wildcard characters. For element and entity reference type nodes the name is compared, while for text, comment and CDATA section nodes the value is compared. Default value: *

  nodetype: the searching considers those nodes only whose type is allowed by nodetype. The * means all types are allowed. Otherwise the type keywords can be combined with the + character to form the nodetype (it must be one word without spaces, like TXT+CDATA.) The default value is *

  nodenumber: if there are several matching nodes, this gives the number of the searched node in the sequence of matching nodes. (Starts from 1) Default value: 1

  return values:

  var1: name of the node

  var2: value of the node

  var3: type keyword of the node

  <a id="idm7973267728"></a>

  **Example:**

  We want to move backwards on the same level to the 2nd node that is an element or an entity reference and whose name starts with K:

  ```
  r = INPUT (ch, "MoveToNode FromPrevSibling K* ELEM+EREF 2", posDesc, name, val, type)
  ```
- **GetNodeData:** retrieve the data of a given node.

  <a id="idm7973267728"></a>recordID: “GetNodeData”

  <a id="idm7973267728"></a>fieldID: the position descriptor

  <a id="idm7973267728"></a>return values:

  <a id="idm7973267728"></a>var1: name of the node

  <a id="idm7973267728"></a>var2: value of the node

  <a id="idm7973267728"></a>var3: type keyword of the node
- **NumberofChildNodes:** gives the number of child nodes of a given node

  <a id="idm7973267728"></a>recordID: “NumberofChildNodes nodetype nodename”

  <a id="idm7973267728"></a>The following optional parameters can narrow the set of child nodes considered:

  <a id="idm7973267728"></a>nodetype: allowed node types as defined in the MoveToNode instruction

  <a id="idm7973267728"></a>nodename: allowed node names or values as defined in the MoveToNode instruction

  <a id="idm7973267728"></a>fieldID: position descriptor

  <a id="idm7973267728"></a>return values:

  <a id="idm7973267728"></a>var1: number of child nodes
- **NumberofAttributes:** returns the number of attributes of an element node.

  <a id="idm7973267728"></a>recordID: “NumberofAttributes attrname”

  <a id="idm7973267728"></a>attrname: if present, it can narrow the set of attributes considered as only those attributes will be counted whose names (and not the values)  
  match attrname. In attrname the * and ? characters are considered wildcard characters.

  <a id="idm7973267728"></a>fieldID: position descriptor (must refer to an element node)

  <a id="idm7973267728"></a>return values:

  <a id="idm7973267728"></a>var1: number of attributes
- **GetAttribute:** return the data of an attribute of an element node

  <a id="idm7973267728"></a>recordID: “GetAttribute attrname attrnumber”

  <a id="idm7973267728"></a>fieldID: position descriptor (must refer to an element node)

  <a id="idm7973267728"></a>optional parameters:

  <a id="idm7973267728"></a>attrname: give the name of the attribute. The * and ? are considered wildcard characters. Default value: *

  <a id="idm7973267728"></a>attrnumber: If several attribute matches attrname, attrnumber chooses the attribute in the sequence of matching attributes.  
  (Counting starts from 1.) Default value: 1

  <a id="idm7973267728"></a>return values:

  <a id="idm7973267728"></a>var1: value of the attribute

  <a id="idm7973267728"></a>var2: name of the attribute
- **Validate:** check the validity of the document.

  <a id="idm7973267728"></a>The validity is not checked during a document modification instruction.  
  It is checked during writing back the file to disk if the ‘v’ flag was set in the open-mode string.  
  A validity check can be forced any time by the Validate instruction,  
  however it can consume considerable amount of time and memory so it is not advisable to do so after every modification.

  <a id="idm7973267728"></a>recordID: “Validate”

  <a id="idm7973267728"></a>fieldID: ignored

  <a id="idm7973267728"></a>var1: ignored

### <a id="idm7973251536"></a>Modifying an XML Document

```
<a id="idm7973251536"></a>OUTPUT ch, recordID, fieldID, var1, var2, ...
```

<a id="idm7973251536"></a>

<a id="idm7973251536"></a>`ch:`channel returned by [the OPEN command](file-operations.md#OPEN_gdlcommand).

`recordID:`instruction name plus parameters.

`fieldID:`usually a position descriptor.

`var1, var2, ...:`additional input data.

OUTPUT instructions:

Most of the OUTPUT instructions are invalid for files opened in read-only mode.

This instruction can be called even if the file was opened in read-only mode.  
In this case after the execution the document loses the read-only attribute, so it can be modified and saved to the new file location.

- **CreateDocument:**

  recordID: “CreateDocument”

  fieldID: ignored

  var1: name of the document. This will be the tagname of the root element, as well.

  CreateDocument is allowed only if the file was opened in new-file or overwrite mode.  
  In these modes this instruction must be the first to be executed in order to create the XML document.
- **NewElement:** insert a new element type node in the document

  <a id="NewElement_instruction"></a>recordID: “NewElement insertpos”

  <a id="NewElement_instruction"></a>fieldID: a position descriptor relative to which the new node is inserted

  <a id="NewElement_instruction"></a>var1: name of the new element (element tag-name)

  <a id="NewElement_instruction"></a>insertpos can be:

  <a id="NewElement_instruction"></a>AsNextSibling: new element is inserted after the position given in fieldID

  <a id="NewElement_instruction"></a>AsPrevSibling: new element is inserted before the position given in fieldID

  <a id="NewElement_instruction"></a>AsFirstChild: new element is inserted as the first child of the node given in fieldID (which must be an element node)

  <a id="NewElement_instruction"></a>AsLastChild: new element is inserted as the last child of the node given in fieldID (which must be an element node)
- **NewText:** insert a new text node in the document

  <a id="NewElement_instruction"></a>recordID: “NewText insertpos”

  <a id="NewElement_instruction"></a>fieldID: position descriptor

  <a id="NewElement_instruction"></a>var1: text to be inserted

  <a id="NewElement_instruction"></a>See also the [NewElement](gdl-xml-extension.md#NewElement_instruction).
- **NewComment:** insert a new comment node in the document

  recordID: “NewComment insertpos”

  fieldID: position descriptor

  var1: text of the comment to be inserted

  See also the [NewElement](gdl-xml-extension.md#NewElement_instruction).
- **NewCDATASection:** insert a new CDATA section node in the document

  recordID: “NewCDATASection insertpos”

  fieldID: position descriptor

  var1: text of the CDATA section to be inserted

  See also the [NewElement](gdl-xml-extension.md#NewElement_instruction).
- **Copy:** make a copy of a subtree of the document under some node

  recordID: “Copy insertpos”

  fieldID: position descriptor relative to which the subtree is inserted

  var1: position descriptor giving the node of the subtree to be copied

  insertpos: same as in the [NewElement](gdl-xml-extension.md#NewElement_instruction)

  The copied subtree remains unchanged. Position descriptors pointing to a certain node in the copied subtree will point to the same node after the copy.
- **Move:** replace some subtree in the document to some other location

  recordID: “Move insertpos”

  fieldID: position descriptor relative to which the subtree is inserted

  var1: position descriptor giving the node of the subtree to be moved

  insertpos: same as in the [NewElement](gdl-xml-extension.md#NewElement_instruction)

  The original subtree is deleted. Position descriptors pointing to some node in the moved subtree will point to the same node  
  in the new position of the subtree.
- **Delete:** delete a node and its subtree from the document

  recordID: “Delete”

  fieldID: position descriptor giving the node to delete

  var1: ignored

  All position descriptors pointing to some node in the deleted subtree become invalid.
- **SetNodeValue:** change the value of a node

  recordID: “SetNodeValue”

  fieldID: position descriptor, it must refer to either a text, a comment or a CDATA section type node

  var1: new text value of the node
- **SetAttribute:** change an attribute of an element node or create a new one

  recordID: “SetAttribute”

  fieldID: position descriptor, it must refer to an element type node

  var1: name of the attribute

  var2: text value of the attribute

  If the element already has an attribute with this name then its value is changed, otherwise a new attribute is added to the element’s list of attributes.
- **RemoveAttribute:** removes an attribute of an element node

  recordID: “RemoveAttribute”

  fieldID: position descriptor, it must refer to an element type node

  var1: name of the attribute to remove
- **Flush:** write the current document back to file

  recordID: “Flush”

  fieldID: ignored

  var1: ignored

  If the file was opened in validate mode, then only a valid document is saved.
- **ChangeFileName:** associate another file with the current document

  recordID: “ChangeFileName”

  fieldID: new file path

  var1: gives how fieldID should be interpreted.  
  If var1 is an empty string, fieldID contains a path relative to the user’s documents folder.  
  ‘d’ means the file’s location is obtained from the user from a file dialog box (see open-mode flags in [the section called “Opening an XML Document”](gdl-xml-extension.md#OpeninganXMLDocument_section "Opening an XML Document")).  
  ‘l’ means the file is taken from the loaded libraries.  
  ‘f’ means fieldID contains a full path.

<a id="idm7973208064"></a>

**Table 12.9. Error codes and messages**

<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>0</td>
<td>“Ok”</td>
</tr>
<tr>
<td>-1</td>
<td>“Add-on Initialization Failed”</td>
</tr>
<tr>
<td>-2</td>
<td>“Not Enough Memory”</td>
</tr>
<tr>
<td>-3</td>
<td>“Wrong Parameter String”</td>
</tr>
<tr>
<td>-4</td>
<td>“File Dialog Error”</td>
</tr>
<tr>
<td>-5</td>
<td>“File Does Not Exist”</td>
</tr>
<tr>
<td>-6</td>
<td>“XML Parse Error”</td>
</tr>
<tr>
<td>-7</td>
<td>“File Operation Error”</td>
</tr>
<tr>
<td>-8</td>
<td>“File Already Exists”</td>
</tr>
<tr>
<td>-9</td>
<td>“This channel is not open”</td>
</tr>
<tr>
<td>-10</td>
<td>“Syntax Error”</td>
</tr>
<tr>
<td>-11</td>
<td>“Open Error”</td>
</tr>
<tr>
<td>-12</td>
<td>“Invalid Position Descriptor”</td>
</tr>
<tr>
<td>-13</td>
<td>“Invalid Node Type for this Operation”</td>
</tr>
<tr>
<td>-14</td>
<td>“No Such Node Found”</td>
</tr>
<tr>
<td>-15</td>
<td>“Internal Error”</td>
</tr>
<tr>
<td>-16</td>
<td>“Parameter Error”</td>
</tr>
<tr>
<td>-17</td>
<td>“No Such Attribute Found”</td>
</tr>
<tr>
<td>-18</td>
<td>“Invalid XML Document”</td>
</tr>
<tr>
<td>-19</td>
<td>“Unhandled Exception”</td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col/>
<col/></colgroup>
<tbody>
<tr>
<td>-20</td>
<td>“Read-Only Document”</td>
</tr>
<tr>
<td>-21</td>
<td>“CreateDocument Not Allowed”</td>
</tr>
<tr>
<td>-22</td>
<td>“Document Creation Failed”</td>
</tr>
<tr>
<td>-23</td>
<td>“Setting NodeValue Failed”</td>
</tr>
<tr>
<td>-24</td>
<td>“Move Not Allowed”</td>
</tr>
<tr>
<td>-25</td>
<td>“Delete Not Allowed”</td>
</tr>
<tr>
<td>-26</td>
<td>“SetAttribute Not Allowed”</td>
</tr>
<tr>
<td>-27</td>
<td>“Format File Error”</td>
</tr>
<tr>
<td>-28</td>
<td>“Insertion (or Copy) Not Allowed”</td>
</tr>
<tr>
<td>-29</td>
<td>“Node Creation Failed”</td>
</tr>
<tr>
<td>-30</td>
<td>“Bad String”</td>
</tr>
<tr>
<td>-31</td>
<td>“Invalid Name”</td>
</tr>
</tbody>
</table>
