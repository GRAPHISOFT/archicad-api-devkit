---
title: Revision Parameters
old_url: https://gdl.graphisoft.com/reference-guide/revisioning-parameters/
wp_id: 1701
---

# Revision Parameters

<table>
<tr>
<td id="GLOB_ISSUE_SCHEME_gdlglobal" valign="bottom"><b>GLOB_ISSUE_SCHEME</b></td>
<td valign="bottom">list of custom data defined in the Issue Scheme</td>
</tr>

</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Default</td>
<td align="center">–</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">Available in all context. 2-row string array, containing the names of fields defined in the Issue Scheme (first row), with the corresponding GUIDs (second row). The first five columns are fixed: Revision ID, Issue ID, Issue Name, Issue Date, Issued by.<br/>
For example:</td>
</tr>
</tbody></table>

<table>
<tbody>
<tr>
<td align="center"><strong>Revision ID</strong></td>
<td align="center"><strong>Issue ID</strong></td>
<td align="center"><strong>Issue Name</strong></td>
<td align="center"><strong>Issue Date</strong></td>
<td align="center"><strong>Issued By</strong></td>
<td align="center"><strong>Recipient</strong></td>
<td align="center"><strong>Status</strong></td>
<td align="center"> … </td>
</tr>
<tr>
<td align="center">{RevIdGUID}</td>
<td align="center">{IssueIdGUID}</td>
<td align="center">{IssueNameGUID}</td>
<td align="center">{IssueDateGUID}</td>
<td align="center">{IssuedByGUID}</td>
<td align="center">{Custom1GUID}</td>
<td align="center">{Custom2GUID}</td>
<td align="center"> … </td>
</tr>
</tbody>
</table>

<table>
<tr>
<td id="LAYOUT_REVISION_HISTORY_gdlglobal" valign="bottom"><b>LAYOUT_REVISION_HISTORY</b></td>
<td valign="bottom">list of the current Layout’s Revision History</td>
</tr>

</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Default</td>
<td align="center">–</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">Available in Layout context only. String array, containing 1 row per Revision, in the same structure as GLOB_ISSUE_SCHEME. The first five columns are fixed: Revision ID, Issue ID, Issue Name, Issue Date, Issued by.<br/>
For example:</td>
</tr>
</tbody></table>

<table>
<tbody>
<tr>
<td align="center">01</td>
<td align="center">1</td>
<td align="center">First Issue</td>
<td align="center">2013-06-30</td>
<td align="center">user1</td>
<td align="center">Everyone</td>
<td align="center">SD</td>
<td align="center">…</td>
</tr>
<tr>
<td align="center">02</td>
<td align="center">3</td>
<td align="center">General Update</td>
<td align="center">2013-07-31</td>
<td align="center">user2</td>
<td align="center">Mechanical</td>
<td align="center">DD</td>
<td align="center"></td>
</tr>
<tr>
<td align="center">03</td>
<td align="center">5</td>
<td align="center">Structural Update</td>
<td align="center">2013-08-31</td>
<td align="center">user1</td>
<td align="center">Structural</td>
<td align="center">DD</td>
<td align="center"></td>
</tr>
<tr>
<td align="center">…</td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
</tr>
</tbody>
</table>

<table>
<tr>
<td id="GLOB_CHANGE_SCHEME_gdlglobal" valign="bottom"><b>GLOB_CHANGE_SCHEME</b></td>
<td valign="bottom">list of custom data defined in the Change Scheme&lt;</td>
</tr>

</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Default</td>
<td align="center">–</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">Available in all context. 2-row string array, containing the names of fields defined in the Change Scheme (first row), with the corresponding GUIDs (second row). The first five columns are fixed: Revision ID, Change ID, Change Name, Last Modified Date, Last Modified by.<br/>
For example:</td>
</tr>
</tbody></table>

<table>
<tbody>
<tr>
<td align="center"><strong>Revision ID</strong></td>
<td align="center"><strong>Change ID</strong></td>
<td align="center"><strong>Change Description</strong></td>
<td align="center"><strong>Last Modified</strong></td>
<td align="center"><strong>Last Modified By</strong></td>
<td align="center"><strong>Created by</strong></td>
<td align="center"><strong>Approved by</strong></td>
<td align="center"> … </td>
</tr>
<tr>
<td align="center">{RevIdGUID}</td>
<td align="center">{ChIdGUID}</td>
<td align="center">{ChDescGUID}</td>
<td align="center">{ModiTimeGUID}</td>
<td align="center">{ModiByGUID}</td>
<td align="center">{Custom1GUID}</td>
<td align="center">{Custom2GUID}</td>
<td align="center"> … </td>
</tr>
</tbody>
</table>

<table>
<tr>
<td id="LAYOUT_CHANGE_HISTORY_gdlglobal" valign="bottom"><b>LAYOUT_CHANGE_HISTORY</b></td>
<td valign="bottom">list of the current Layout’s Revision History</td>
</tr>

</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Default</td>
<td align="center">–</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">Available in Layout context only. String array, containing 1 row per Change, in the same structure as GLOB_CHANGE_SCHEME. The first five columns are fixed: Revision ID, Change ID, Change Name, Last Modified Date, Last Modified by.<br/>
For example:</td>
</tr>
</tbody></table>

<table>
<tbody>
<tr>
<td align="center">2</td>
<td align="center">Ch-13</td>
<td align="center">Kitchen</td>
<td align="center">2013-07-13</td>
<td align="center">user1</td>
<td align="center">Architect 1</td>
<td align="center">Lead Architect 1</td>
<td align="center">…</td>
</tr>
<tr>
<td align="center">2</td>
<td align="center">Ch-15</td>
<td align="center">Ventillation</td>
<td align="center">2013-07-16</td>
<td align="center">user2</td>
<td align="center">Architect 2</td>
<td align="center">Lead Architect 1</td>
<td align="center"></td>
</tr>
<tr>
<td align="center">3</td>
<td align="center">Ch-18</td>
<td align="center">Structural Col.</td>
<td align="center">2013-08-03</td>
<td align="center">user2</td>
<td align="center">Architect 1</td>
<td align="center">Lead Architect 2</td>
<td align="center"></td>
</tr>
<tr>
<td align="center">3</td>
<td align="center">Ch-19</td>
<td align="center">Truss Sections</td>
<td align="center">2013-08-12</td>
<td align="center">user1</td>
<td align="center">Architect 3</td>
<td align="center">Lead Architect 2</td>
<td align="center"></td>
</tr>
<tr>
<td align="center">B</td>
<td align="center">Ch-23</td>
<td align="center">Door Numbering</td>
<td align="center">2013-10-01</td>
<td align="center">user3</td>
<td align="center">Architect 2</td>
<td align="center">Lead Architect 1</td>
<td align="center"></td>
</tr>
<tr>
<td align="center">…</td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
<td align="center"></td>
</tr>
</tbody>
</table>

<table>
<tr>
<td id="LAYOUT_CURRENTREVISION_OPEN_gdlglobal" valign="bottom"><b>LAYOUT_CURRENTREVISION_OPEN</b></td>
<td valign="bottom">Work in Progress state of the current Layout (project dependent, do not use in parameter script)</td>
</tr>

</table>

<table>
<tbody>
<tr>
<td align="center">2D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">3D</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">UI</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Parameter</td>
<td align="center"><img alt="GDL_ErrorIcon" src="../../assets/img/GDL_ErrorIcon.png"/></td>
<td align="center">Property</td>
<td align="center"><img alt="GDL_CheckIcon" src="../../assets/img/GDL_CheckIcon.png"/></td>
<td align="center">Default</td>
<td align="center">0</td>
</tr>
</tbody>
</table>

<table>
<tbody>
<tr>
<td colspan="2">Available in Layout context only. 0 – current Layout has no open Revision, 1 – current Layout has an open Revision (it is a Work in Progress Layout)</td>
</tr>
</tbody>
</table>
