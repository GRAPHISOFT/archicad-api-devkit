---
title: Data structures for parameters
old_url: https://gdl.graphisoft.com/gdl_other_docs/data-structures-for-parameters/
wp_id: 2083
---

# Data structures for parameters

#

Draft version  
Please consider when you read it.

### <a id="GradientRGB"></a>GradientRGB

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
<th>Range</th>
</tr>
</thead>
<tbody>
<tr>
<td>Interpol</td>
<td>Interpolation</td>
<td><a href="../possible-values-for-predefined-types/#InterpolationEnum">InterpolationEnum</a></td>
<td>SmoothKnot</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Knots</td>
<td>Knot points</td>
<td><a href="../data-structures-for-parameters/#GKRGB">GKRGB</a></td>
<td>GKRGBW, GKRGBBL</td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="GradientRGBA"></a>GradientRGBA

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
<th>Range</th>
</tr>
</thead>
<tbody>
<tr>
<td>Interpol</td>
<td>Interpolation</td>
<td><a href="../possible-values-for-predefined-types/#InterpolationEnum">InterpolationEnum</a></td>
<td>SmoothKnot</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Knots</td>
<td>Knot points</td>
<td><a href="../data-structures-for-parameters/#GKRGB">GKRGB</a></td>
<td>GKRGBBL, GKRGBBR</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Alpha</td>
<td>Alpha</td>
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="GradientGS"></a>GradientGS

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
<th>Range</th>
</tr>
</thead>
<tbody>
<tr>
<td>Interpol</td>
<td>Interpolation</td>
<td><a href="../possible-values-for-predefined-types/#InterpolationEnum">InterpolationEnum</a></td>
<td>SmoothKnot</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Knots</td>
<td>Knot points</td>
<td><a href="../data-structures-for-parameters/#GKGS">GKGS</a></td>
<td>GKGS1, GKGS2</td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="GKRGB"></a>GKRGB (Knots)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
<th>Range</th>
</tr>
</thead>
<tbody>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>0, 0, 0</td>
<td></td>
</tr>
<tr>
<td>Intensity</td>
<td>Intensity</td>
<td>Percent</td>
<td>1.0</td>
<td>0…100</td>
</tr>
<tr>
<td>Position</td>
<td>Position</td>
<td>Percent</td>
<td>0.5</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Bias</td>
<td>Bias</td>
<td>Percent</td>
<td>0.5</td>
<td>0…1.0</td>
</tr>
</tbody>
</table>

### <a id="GKGS"></a>GKGS (Knots)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
<th>Range</th>
</tr>
</thead>
<tbody>
<tr>
<td>Color</td>
<td>Color Intensity</td>
<td>Percent</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Intensity</td>
<td>Intensity</td>
<td>Percent</td>
<td>1.0</td>
<td>0…100</td>
</tr>
<tr>
<td>Position</td>
<td>Position</td>
<td>Percent</td>
<td>0.5</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Bias</td>
<td>Bias</td>
<td>Percent</td>
<td>0.5</td>
<td>0…1.0</td>
</tr>
</tbody>
</table>

### <a id="BrTexDet"></a><a id="AltTexDet"></a>BrTexDet (Brick Texture Details) and AltTexDet (Alt Brick Texture Details)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
<th>Range</th>
</tr>
</thead>
<tbody>
<tr>
<td>Offset</td>
<td>Offset</td>
<td>Percent</td>
<td>0.05</td>
<td></td>
</tr>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Flip</td>
<td>Flip</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Opacity</td>
<td>Opacity</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>BlendMode</td>
<td>Blend Mode</td>
<td><a href="../possible-values-for-predefined-types/#BrickBlendModeEnum">BrickBlendModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Random</td>
<td>Random</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="GapTexDet"></a>GapTexDet (Gap Texture Details)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
<th>Range</th>
</tr>
</thead>
<tbody>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Flip</td>
<td>Flip</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Opacity</td>
<td>Opacity</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>BlendMode</td>
<td>Blend Mode</td>
<td><a href="../possible-values-for-predefined-types/#BrickBlendModeEnum">BrickBlendModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="DirtTexDet"></a>DirtTexDet (Dirt Texture Details)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
<th>Range</th>
</tr>
</thead>
<tbody>
<tr>
<td>Shift</td>
<td>Shift</td>
<td>PercentVector</td>
<td>0.0, 0.0, 0.0</td>
<td></td>
</tr>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Flip</td>
<td>Flip</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Mul</td>
<td>Multiply with Gradient</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Inv</td>
<td>Alpha Invert</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>AlphaCont</td>
<td>Alpha Contrast</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>AlphaBias</td>
<td>Alpha Bias</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
</tbody>
</table>
