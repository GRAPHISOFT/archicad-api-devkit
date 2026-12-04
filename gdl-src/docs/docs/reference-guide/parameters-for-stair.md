---
title: Parameters for Stair
old_url: https://gdl.graphisoft.com/reference-guide/parameters-for-stair/
wp_id: 4150
---

# Parameters for Stair

Library parts can collaborate with ARCHICAD through values of parameters with predefined name and function.  
The list of such parameters related to the Stair Tool follows below.

### Stair Parameters set and read by ARCHICAD

#### Structure subtype

<table>
<tbody>
<tr>
<td id="ac_stairStructureWidth_gdlglobal"><b>ac_stairStructureWidth</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Width of the structure stringer, as set in the Stair Settings. Value is 0 for beam structure type.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span>
</td>
</tr>
<tr>
<td id="ac_stairStructureThickness_gdlglobal"><b>ac_stairStructureThickness</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Thickness/height of the beam or cantilevered structure, as set in the Stair Settings.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span>
</td>
</tr>
</tbody>
</table>

### Stair Parameters set by ARCHICAD

#### Flight / Landing Side Supported subtypes

<table>
<tbody>
<tr>
<td id="ac_beamPlacement_gdlglobal"><b>ac_beamPlacement</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">This parameter reflects which side of the stair the stringer is placed.</td>
</tr>
<tr>
<td colspan="2">0 – Left (when viewed as going up the stair)</td>
</tr>
<tr>
<td colspan="2">1 – Right</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span><br/>
</td></tr>
</tbody>
</table>

#### Riser Component subtypes

<table>
<tbody>
<tr>
<td id="ac_RiserPosition_gdlglobal"><b>ac_RiserPosition</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">This parameter reflects the current settings of riser and tread connections:</td>
</tr>
<tr>
<td colspan="2">0 – Riser on Tread OFF</td>
</tr>
<tr>
<td colspan="2">1 – Riser on Tread ON</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span><br/>
</td></tr>
</tbody>
</table>

#### Stair 2D Component subtypes

<table>
<tbody>
<tr>
<td id="ac_treadClassifications_gdlglobal"><b>ac_treadClassifications</b></td>
<td>integer, array</td>
</tr>
<tr>
<td colspan="2">Type of each tread (indexed from bottom upwards):</td>
</tr>
<tr>
<td colspan="2">0 – Tread</td>
</tr>
<tr>
<td colspan="2">1 – Landing</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span><br/>
</td></tr>
</tbody>
</table>

### Stair Parameters read by ARCHICAD

#### Structure subtype

<table>
<tbody>
<tr>
<td id="ac_beamProfileID_gdlglobal"><b>ac_beamProfileID</b></td>
<td>profile</td>
</tr>
<tr>
<td colspan="2">Index of the selected profile used for the structure beam. ARCHICAD provides the boundingbox size of the profile by the means of request options.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span>
</td>
</tr>
</tbody>
</table>

#### Flight / Landing Under Supported subtype

<table>
<tbody>
<tr>
<td id="ac_stairStructureHorizThick_gdlglobal"><b>ac_stairStructureHorizThick</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Horizontal thickness of cantilevered structure, ie. the part behind risers.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span><br/>
</td></tr>
<tr>
<td id="ac_stairStructureBoundsRiser_gdlglobal"><b>ac_stairStructureBoundsRiser</b></td>
<td>boolean</td>
</tr>
<tr>
<td colspan="2">This can be used for signalling that the risers should be narrower than the stair boundary.<br/>
	Use together with the four parameters below.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span><br/>
</td></tr>
<tr>
<td id="ac_stairRiserLeftBoundaryFrom_gdlglobal"><b>ac_stairRiserLeftBoundaryFrom</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Stretch left edge of the risers relative to:</td>
</tr>
<tr>
<td colspan="2">-1 – Left boundary of stair</td>
</tr>
<tr>
<td colspan="2">0 – Centerline of stair</td>
</tr>
<tr>
<td colspan="2">1 – Right boundary of stair</td>
</tr>
<tr>
<td colspan="2">These are not necessarily parallel with eachother.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_stairRiserLeftBoundary_gdlglobal"><b>ac_stairRiserLeftBoundary</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Distance of left riser edge measured from the anchor line set in ac_stairRiserLeftBoundaryFrom. Positive direction is to the right</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_stairRiserRightBoundaryFrom_gdlglobal"><b>ac_stairRiserRightBoundaryFrom</b></td>
<td>integer</td>
</tr>
<tr>
<td colspan="2">Stretch right vertical edge of the risers relative to:</td>
</tr>
<tr>
<td colspan="2">-1 – Left boundary of stair</td>
</tr>
<tr>
<td colspan="2">0 – Centerline of stair</td>
</tr>
<tr>
<td colspan="2">1 – Right boundary of stair</td>
</tr>
<tr>
<td colspan="2">These are not necessarily parallel with eachother.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
<tr>
<td id="ac_stairRiserRightBoundary_gdlglobal"><b>ac_stairRiserRightBoundary</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">Distance of right riser edge measured from the anchor line set in ac_stairRiserRightBoundaryFrom.<br/>
	Positive direction is to the right.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 22.</i></span>
</td>
</tr>
</tbody>
</table>

#### Flight Under Supported Cantilever / Landing Cantilever Supported subtypes

<table>
<tbody>
<tr>
<td id="ac_stairWallFixingWidthLeft_gdlglobal"><b>ac_stairWallFixingWidthLeft</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The depth of the cantilever in the wall (on the left side of the stair).<br/>
	Used at drawing the 2D symbol of the cantilever: any drawing beyond this will be cropped.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span>
</td>
</tr>
<tr>
<td id="ac_stairWallFixingWidthRight_gdlglobal"><b>ac_stairWallFixingWidthRight</b></td>
<td>length</td>
</tr>
<tr>
<td colspan="2">The depth of the cantilever in the wall (on the right side of the stair).<br/>
	Used at drawing the 2D symbol of the cantilever: any drawing beyond this will be cropped.</td>
</tr>
<tr>
<td colspan="2"><span><i><strong>Compatibility</strong>: introduced in ARCHICAD 21.</i></span>
</td>
</tr>
</tbody>
</table>
