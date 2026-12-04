---
title: MEP related parameters
old_url: https://gdl.graphisoft.com/reference-guide/mep-related-parameters/
wp_id: 19247
---

# MEP related parameters

### Connection parameters

From AC29, these parameters can be set from the Edit Connection Settings dialog which can be opened for a specific port from the pet palette. This feature is not available for routes, branch elements and flexible segments.

<table>
<tbody>
<tr>
<td id="ConStatus_n_gdlglobal"><b>ConStatus_n</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Status of the connection identified by the index after the underscore <em>(marked by letter n in the parameter name)</em>.<br/>
If this boolean is set to false, the connection becomes disabled, and other related parameters of this connection become disabled.<br/>
When this parameter is set from Archicad, the GDL should set the new value into <code>MEP_NumConnectionData</code>.<br/>
<em>Maximum value of n is 18.</em></td>
</tr>
<tr>
<td id="ConSystem_n_gdlglobal"><b>ConSystem_n</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">MEP System of the connection identified by the index after the underscore <em>(marked by letter n in the parameter name)</em>.<br/>
MEP Systems can be created, edited or deleted in the MEP Systems Dialog in Archicad. These systems are identified by their name, and are available for certain domains (ductwork, pipework, cable tray). Several MEP operations require the coincidence of the MEP Systems of the elements.<br/>
When this parameter is set from Archicad, the GDL should set the new value into <code>MEP_StrConnectionData</code>.<br/>
<em>Maximum value of n is 18.</em></td>
</tr>
<tr>
<td id="ConType_n_gdlglobal"><b>ConType_n</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">Shape type of the connection identified by the index after the underscore <em>(marked by letter n in the parameter name)</em>.<br/>
The shape of the connection can be rectangular, circular or oval. Some objects allow only a specific shape for their ports, while some connection can be of all three types.<br/>
When this parameter is set from Archicad, the GDL should set the new value into <code>MEP_StrConnectionData</code>.<br/>
<em>Maximum value of n is 18.</em></td>
</tr>
<tr>
<td id="ConConnectorType_n_gdlglobal"><b>ConConnectorType_n</b></td>
<td>string</td>
</tr>
<tr>
<td colspan="2">Connector type of the connection identified by the index after the underscore <em>(marked by letter n in the parameter name)</em>.<br/>
The connector type shows whether the connection has a flange or it is simple (welded).<br/>
When this parameter is set from Archicad, the GDL should set the new value into <code>MEP_StrConnectionData</code>.<br/>
<em>Maximum value of n is 18.</em></td>
</tr>
<tr>
<td id="ConWidth_n_gdlglobal"><b>ConWidth_n</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Width of the connection identified by the index after the underscore <em>(marked by letter n in the parameter name)</em>.<br/>
When this parameter is set from Archicad, the GDL should set the new value into <code>MEP_NumConnectionData</code>.<br/>
<em>Maximum value of n is 18.</em></td>
</tr>
<tr>
<td id="ConDepth_n_gdlglobal"><b>ConDepth_n</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Depth of the connection identified by the index after the underscore <em>(marked by letter n in the parameter name)</em>.<br/>
When this parameter is set from Archicad, the GDL should set the new value into <code>MEP_NumConnectionData</code>.<br/>
<em>Maximum value of n is 18.</em></td>
</tr>
</tbody>
</table>

### MEP request related parameters

<table>
<tbody>
<tr>
<td id="MEP_RequestBased_gdlglobal"><b>MEP_RequestBased</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">Since AC29 some MEP elements use requests instead of parameters to get the necessary information from Arhcicad.<br/>
If this parameter exists and is set to true, then the MEP element works this way.</td>
</tr>
</tbody>
</table>
