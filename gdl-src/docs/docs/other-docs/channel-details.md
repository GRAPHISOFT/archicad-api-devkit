---
title: Channel details
old_url: https://gdl.graphisoft.com/gdl_other_docs/channel-details/
wp_id: 2077
---

# Channel details

#

Draft version  
Please consider when you read it.

### <a id="AlphaChannel"></a>Alpha Channel (ChAlp)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Delta</td>
<td>Delta</td>
<td>RGB</td>
<td>0.1, 0.1, 0.1</td>
<td></td>
</tr>
<tr>
<td>Invert</td>
<td>Invert</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Soft</td>
<td>Soft</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>ImageAlpha</td>
<td>Image Alpha</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>PreMultiplied</td>
<td>Pre-Multiplied</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="BumpChannel"></a>Bump Channel (ChBum)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Strength</td>
<td>Strength</td>
<td>Percent</td>
<td>0.2</td>
<td>-10000…10000</td>
</tr>
<tr>
<td>MipFalloff</td>
<td>MIP Falloff</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="ColorChannel"></a>Color Channel (ChCol)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>0.8, 0.8, 0.8</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0…100</td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixMode</td>
<td>Mix Mode</td>
<td><a href="../possible-values-for-predefined-types/#MixModeEnum">MixModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixStrength</td>
<td>Mix Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
</tbody>
</table>

### <a id="DiffusionChannel"></a>Diffusion Channel (ChDif)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Luminance</td>
<td>Affect Luminance</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Specular</td>
<td>Affect Specular</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Reflection</td>
<td>Affect Reflection</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixMode</td>
<td>Mix Mode</td>
<td><a href="../possible-values-for-predefined-types/#MixModeEnum">MixModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixStrength</td>
<td>Mix Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
</tbody>
</table>

### <a id="DisplacementChannel"></a>Displacement Channel (ChDis)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Strength</td>
<td>Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Height</td>
<td>Height</td>
<td>Length</td>
<td>0.05</td>
<td></td>
</tr>
<tr>
<td>Type</td>
<td>Type</td>
<td><a href="../possible-values-for-predefined-types/#DisplacementTypeEnum">DisplacementTypeEnum </a></td>
<td>IntensityCentered</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Subdivision</td>
<td>Subpolygon Displacement</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Level</td>
<td>Subdivision Level</td>
<td>Integer</td>
<td>4</td>
<td>1…12</td>
</tr>
<tr>
<td>RoundGeometry</td>
<td>Round Geometry</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>RoundContour</td>
<td>Round Contour</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>MapRounded</td>
<td>Map Rounded Geometry</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>MapResult</td>
<td>Map Resulting Geometry</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>KeepEdges</td>
<td>Keep Original Edges</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>BestDistribution</td>
<td>Best Distribution</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="EnvironmentChanel"></a>Environment Channel (ChEnv)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0…100</td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixMode</td>
<td>Mix Mode</td>
<td><a href="../possible-values-for-predefined-types/#MixModeEnum">MixModeEnum</a></td>
<td>Multiply</td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixStrength</td>
<td>Mix Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…100</td>
</tr>
<tr>
<td>TilesX</td>
<td>Tiles X</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>TilesY</td>
<td>Tiles Y</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Exclusive</td>
<td>Exclusive</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="FogChannel"></a>Fog Channel (ChFog)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Distance</td>
<td>Distance</td>
<td>Length</td>
<td>10.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="GlowChannel"></a>Glow Channel (ChGlo)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
<tr>
<td>InnerStrenght</td>
<td>Inner Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…100</td>
</tr>
<tr>
<td>OuterStrength</td>
<td>Outer Strength</td>
<td>Percent</td>
<td>5.0</td>
<td>0…100</td>
</tr>
<tr>
<td>Radius</td>
<td>Radius</td>
<td>Float</td>
<td>10.0</td>
<td></td>
</tr>
<tr>
<td>Random</td>
<td>Random</td>
<td>Percent</td>
<td>0.1</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>UseMatColor</td>
<td>Use Surface Color</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="GrassChannel"></a>Grass Channel (ChGra)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>ColTexture</td>
<td>Color Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixStrength</td>
<td>Mix Strength</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Density</td>
<td>Density</td>
<td>Percent</td>
<td>0.15</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>DenTexture</td>
<td>Density Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Length</td>
<td>Length</td>
<td>Length</td>
<td>0.25</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Width</td>
<td>Width</td>
<td>Length</td>
<td>0.02</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Crinkle</td>
<td>Crinkle</td>
<td>Percent</td>
<td>0.1</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Bend</td>
<td>Bend</td>
<td>Percent</td>
<td>0.6</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Wetness</td>
<td>Wetness</td>
<td>Percent</td>
<td>0.05</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id="IlluminationChannel"></a>Illumination Channel (ChIll)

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
<td>GenerateGI</td>
<td>Generate GI</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>GenGIStrength</td>
<td>Generate GI Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0….100</td>
</tr>
<tr>
<td>GenGISaturat</td>
<td>Generate GI Saturation</td>
<td>Percent</td>
<td>1.0</td>
<td>0….100</td>
</tr>
<tr>
<td>ReceiveGI</td>
<td>Receive GI</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>RecGIStrength</td>
<td>Receive GI Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0….100</td>
</tr>
<tr>
<td>RecGISaturat</td>
<td>Receive GI Saturation</td>
<td>Percent</td>
<td>1.0</td>
<td>0….10.0</td>
</tr>
<tr>
<td>GIPortal</td>
<td>GI Portal</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>GILight</td>
<td>GI Area Light</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>GenerateCaustics</td>
<td>Generate Caustics</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>GenCausticsStrength</td>
<td>Generate Caustics Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1000</td>
</tr>
<tr>
<td>ReceiveCaustics</td>
<td>Receive Caustics</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>RecCausticsStrength</td>
<td>Receive Caustics Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1000</td>
</tr>
<tr>
<td>Radius</td>
<td>Radius</td>
<td>Length</td>
<td>0.1</td>
<td></td>
</tr>
<tr>
<td>CausticsSamples</td>
<td>Caustics Samples</td>
<td>Integer</td>
<td>100</td>
<td>0…10000</td>
</tr>
<tr>
<td>Model</td>
<td>Model</td>
<td><a href="../possible-values-for-predefined-types/#IlluminationModelEnum">IlluminationModelEnum</a></td>
<td>Blinn</td>
<td>Click on type…</td>
</tr>
<tr>
<td>DiffuseFalloff</td>
<td>Diffuse Falloff</td>
<td>Percent</td>
<td>0.0</td>
<td>-10.0…10.0</td>
</tr>
<tr>
<td>DiffuseLevel</td>
<td>Diffuse Level</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Roughness</td>
<td>Roughness</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…2.0</td>
</tr>
</tbody>
</table>

### <a id="LuminanceChannel"></a>Luminance Channel (ChLum)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0…100</td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixMode</td>
<td>Mix Mode</td>
<td><a href="../possible-values-for-predefined-types/#MixModeEnum">MixModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixStrength</td>
<td>Mix Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
</tbody>
</table>

### <a id="NormalChannel"></a>Normal Channel (ChNor)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Strength</td>
<td>Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1000</td>
</tr>
<tr>
<td>Method</td>
<td>Method</td>
<td><a href="../possible-values-for-predefined-types/#NormalMethodEnum">NormalMethodEnum</a></td>
<td>Tangent</td>
<td>Click on type…</td>
</tr>
<tr>
<td>FlipX</td>
<td>Flip X (Red)</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>FlipY</td>
<td>Flip Y (Green)</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>FlipZ</td>
<td>Flip Z (Blue)</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>SwapYZ</td>
<td>Swap Y/Z (Y up)</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="ReflectionChannel"></a>Reflection Channel (ChRef)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0…100</td>
</tr>
<tr>
<td>Additive</td>
<td>Additive</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixMode</td>
<td>Mix Mode</td>
<td><a href="../possible-values-for-predefined-types/#MixModeEnum">MixModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixStrength</td>
<td>Mix Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Blurriness</td>
<td>Blurriness</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>MinSamples</td>
<td>Min Samples</td>
<td>Integer</td>
<td>5</td>
<td>1…10000</td>
</tr>
<tr>
<td>MaxSamples</td>
<td>Max Samples</td>
<td>Integer</td>
<td>128</td>
<td>1…10000</td>
</tr>
<tr>
<td>Accuracy</td>
<td>Accuracy</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id="SizeChannel"></a>Size Channel (ChSize)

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
<td>HorSize</td>
<td>Horizontal Size</td>
<td>Length</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>VerSize</td>
<td>Vertical Size</td>
<td>Length</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>DepSize</td>
<td>Depth</td>
<td>Length</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Angle</td>
<td>Angle</td>
<td>Angle</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>KeepProp</td>
<td>Lock Proportion</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>RandomOrig</td>
<td>Random Origin</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="SpecularChannel"></a>Specular Channel (ChSpe)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixMode</td>
<td>Mix Mode</td>
<td><a href="../possible-values-for-predefined-types/#MixModeEnum">MixModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixStrength</td>
<td>Mix Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Mode</td>
<td>Mode</td>
<td><a href="../possible-values-for-predefined-types/#SpecularModeEnum">SpecularModeEnum</a></td>
<td>Plastic</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Width</td>
<td>Width</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Height</td>
<td>Height</td>
<td>Percent</td>
<td>0.2</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>Falloff</td>
<td>Falloff</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>InnerWidth</td>
<td>Inner Width</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id="TransparencyChannel"></a>Transparency Channel (ChTra)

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
<td>State</td>
<td></td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Refraction</td>
<td>Refraction</td>
<td>Float</td>
<td>1.0</td>
<td>0.25…4.0</td>
</tr>
<tr>
<td>InternalReflections</td>
<td>Total Internal Reflection</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>ExitReflection</td>
<td>Exit Reflections</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>FresnelReflectivity</td>
<td>Fresnel Reflectivity</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
<tr>
<td>Additive</td>
<td>Additive</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixMode</td>
<td>Mix Mode</td>
<td><a href="../possible-values-for-predefined-types/#MixModeEnum">MixModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>MixStrength</td>
<td>Mix Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0…1.0</td>
</tr>
<tr>
<td>AbsorptionColor</td>
<td>Absorption Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>AbsorptionDistance</td>
<td>Absorption Distance</td>
<td>Length</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Blurriness</td>
<td>Blurriness</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>MinSamples</td>
<td>Min Samples</td>
<td>Integer</td>
<td>5</td>
<td>1…10000</td>
</tr>
<tr>
<td>MaxSamples</td>
<td>Max Samples</td>
<td>Integer</td>
<td>128</td>
<td>1…10000</td>
</tr>
<tr>
<td>Accuracy</td>
<td>Accuracy</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""LightSettings'"></a> Light Settings

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
</tr>
</thead>
<tbody>
<tr>
<td>GEN</td>
<td>General</td>
<td><a href="../channel-details/#LightGeneral">LightGeneral</a></td>
</tr>
<tr>
<td>DET</td>
<td>Detail</td>
<td><a href="../channel-details/#LightDetail">LightDetail</a></td>
</tr>
<tr>
<td>VIS</td>
<td>Visibility</td>
<td><a href="../channel-details/#LightVisibility">LightVisibility</a></td>
</tr>
<tr>
<td>PHO</td>
<td>Photometric</td>
<td><a href="../channel-details/#LightPhotometric">LightPhotometric</a></td>
</tr>
<tr>
<td>CAU</td>
<td>Caustics</td>
<td><a href="../channel-details/#LightCaustics">LightCaustics</a></td>
</tr>
<tr>
<td>NOI</td>
<td>Noise</td>
<td><a href="../channel-details/#LightNoise">LightNoise</a></td>
</tr>
<tr>
<td>SHA</td>
<td>Shadow</td>
<td><a href="../channel-details/#LightShadow">LightShadow</a></td>
</tr>
<tr>
<td>LEN</td>
<td>Lens</td>
<td><a href="../channel-details/#LightLens">LightLens</a></td>
</tr>
</tbody>
</table>

### <a id=""LightCaustics'"></a>Light Caustics (CAU)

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
<td>Surface</td>
<td>Surface Caustics</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>SurfaceEnergy</td>
<td>Energy</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>SurfacePhotons</td>
<td>Photons</td>
<td>Integer</td>
<td>10000</td>
<td>10…10000000</td>
</tr>
<tr>
<td>Volume</td>
<td>Volume Caustics</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>VolumeEnergy</td>
<td>Energy</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>VolumePhotons</td>
<td>Photons</td>
<td>Integer</td>
<td>10000</td>
<td>10…2000000</td>
</tr>
<tr>
<td>Falloff</td>
<td>Falloff</td>
<td><a href="../possible-values-for-predefined-types/#CausticsFalloffEnum">CausticsFalloffEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NoneCausticsFalloffEnum">None</a></td>
<td></td>
</tr>
<tr>
<td>InnerDistance</td>
<td>Inner Distance</td>
<td>Length</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>OuterDistance</td>
<td>Outer Distance</td>
<td>Length</td>
<td>10.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""LightDetail'"></a>Light Detail (DET)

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
<td>UseInner</td>
<td>Use Inner</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>InnerAngle</td>
<td>Inner Angle</td>
<td>Angle</td>
<td>0.0</td>
<td>0.0…175.0</td>
</tr>
<tr>
<td>OuterAngle</td>
<td>Outer Angle</td>
<td>Angle</td>
<td>30.0</td>
<td>0.0…175.0</td>
</tr>
<tr>
<td>AspectRatio</td>
<td>Aspect Ratio</td>
<td>Float</td>
<td>1.0</td>
<td>0.01…100.0</td>
</tr>
<tr>
<td>Contrast</td>
<td>Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>-10.0…10.0</td>
</tr>
<tr>
<td>ShadowCaster</td>
<td>Shadow Caster</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>AreaShape</td>
<td>Area Shape</td>
<td><a href="../possible-values-for-predefined-types/#AreaShapeEnum">AreaShapeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#RectangleAreaShapeEnum">Rectangle</a></td>
<td></td>
</tr>
<tr>
<td>AreaX</td>
<td>Area X Size</td>
<td>Length</td>
<td>2</td>
<td></td>
</tr>
<tr>
<td>AreaY</td>
<td>Area Y Size</td>
<td>Length</td>
<td>2</td>
<td></td>
</tr>
<tr>
<td>AreaZ</td>
<td>Area Z Size</td>
<td>Length</td>
<td>2</td>
<td></td>
</tr>
<tr>
<td>Samples</td>
<td>Samples</td>
<td>Integer</td>
<td>40</td>
<td>16…1000</td>
</tr>
<tr>
<td>OnlyZ</td>
<td>Only Z direction</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>ShowinRender</td>
<td>Show in render</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>ShowinReflection</td>
<td>Show in reflection</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>VisibilityMultiplier</td>
<td>Visibility Multiplier</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…100000.0</td>
</tr>
<tr>
<td>Falloff</td>
<td>Falloff</td>
<td><a href="../possible-values-for-predefined-types/#FalloffEnum">FalloffEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NoneFalloffEnum">None</a></td>
<td></td>
</tr>
<tr>
<td>InfinitAngle</td>
<td>Infinite Angle</td>
<td>Angle</td>
<td>0.5</td>
<td>0.0…90.0</td>
</tr>
<tr>
<td>AddGrain</td>
<td>Add Grain (Slow)</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>IdenticalNoise</td>
<td>Identical Noise distribution</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>FalloffAngle</td>
<td>Falloff Angle</td>
<td>Angle</td>
<td>180</td>
<td>0…180</td>
</tr>
<tr>
<td>InnerRadius</td>
<td>Inner Radius</td>
<td>Length</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>Radius</td>
<td>Radius/Decay</td>
<td>Length</td>
<td>5.0</td>
<td></td>
</tr>
<tr>
<td>UseGradient</td>
<td>Use Gradient</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>LightGRRGB</td>
<td></td>
</tr>
<tr>
<td>NearClip</td>
<td>Near Clip</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>FarClip</td>
<td>Far Clip</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>NearFrom</td>
<td>Near Clip From</td>
<td>Length</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>NearTo</td>
<td>Near Clip To</td>
<td>Length</td>
<td>0.1</td>
<td></td>
</tr>
<tr>
<td>FarFrom</td>
<td>Far Clip From</td>
<td>Length</td>
<td>0.9</td>
<td></td>
</tr>
<tr>
<td>FarTo</td>
<td>Far Clip To</td>
<td>Length</td>
<td>1.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""LightGeneral'"></a>Light General (GEN)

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
<td>Type</td>
<td>Type</td>
<td><a href="../possible-values-for-predefined-types/#LightTypeEnum">LightTypeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#OmniLightTypeEnum">Omni</a></td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Intensity</td>
<td>Intensity</td>
<td>Percent</td>
<td>1.0</td>
<td>-100000.0…100000.0</td>
</tr>
<tr>
<td>ShadowType</td>
<td>Shadow Type</td>
<td><a href="../possible-values-for-predefined-types/#ShadowTypeEnum">ShadowTypeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NoneShadowTypeEnum">None</a></td>
<td></td>
</tr>
<tr>
<td>Visibility</td>
<td>Visible Light</td>
<td><a href="../possible-values-for-predefined-types/#VisibleLightEnum">VisibleLightEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NoneVisibleLightEnum">None</a></td>
<td></td>
</tr>
<tr>
<td>NoiIlumination</td>
<td>No Illumination</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>AmbientOnly</td>
<td>Ambient Illumination</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Diffuse</td>
<td>Diffuse</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Specular</td>
<td>Specular</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>GIIllumination</td>
<td>GI Illumination</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""LightLens'"></a>Light Lens (LEN)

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
<td>Glow</td>
<td>Glow</td>
<td><a href="../possible-values-for-predefined-types/#LightLensGlowEnum">LightLensGlowEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#InactiveLightLensGlowEnum">Inactive</a></td>
<td></td>
</tr>
<tr>
<td>GlowBrightness</td>
<td>Glow Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>GlowAspectRatio</td>
<td>Glow Aspect Ratio</td>
<td>Float</td>
<td>1.0</td>
<td>0.1…10.0</td>
</tr>
<tr>
<td>Reflexes</td>
<td>Reflexes</td>
<td><a href="../possible-values-for-predefined-types/#LightLensReflexEnum">LightLensReflexEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#InactiveLightLensReflexEnum">Inactive</a></td>
<td></td>
</tr>
<tr>
<td>ReflexBrightness</td>
<td>Reflexes Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>ReflexAspectRatio</td>
<td>Reflexes Aspect Ratio</td>
<td>Float</td>
<td>1.0</td>
<td>0.1…10.0</td>
</tr>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Rotation</td>
<td>Rotation</td>
<td>Angle</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>UseLightParams</td>
<td>Use Light Parameters</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>FadeBehindObjects</td>
<td>Fade behind objects</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>FadeNearBorders</td>
<td>Fade Near Borders</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>FadeApproachingObjs</td>
<td>Fade Approaching Objects</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>GlowDistantScale</td>
<td>Glow Distance Scale</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>ReflexDistantScale</td>
<td>Reflexes Distance Scale</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""LightNoise'"></a>Light Noise (NOI)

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
<td>Kind</td>
<td>Kind</td>
<td><a href="../possible-values-for-predefined-types/#LightNoiseKindEnum">LightNoiseKindEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NoneLightNoiseKindEnum">None</a></td>
<td></td>
</tr>
<tr>
<td>Type</td>
<td>Type</td>
<td><a href="../possible-values-for-predefined-types/#LightNoiseTypeEnum">LightNoiseTypeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#SoftTurbulenceLightNoiseTypeEnum">SoftTurbulence</a></td>
<td></td>
</tr>
<tr>
<td>Octaves</td>
<td>Octaves</td>
<td>Integer</td>
<td>4</td>
<td>1…8</td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>0</td>
<td>-10.0…10.0</td>
</tr>
<tr>
<td>Contrast</td>
<td>Contrast</td>
<td>Percent</td>
<td>1.0</td>
<td>-10.0…10.0</td>
</tr>
<tr>
<td>VisibilityScale</td>
<td>Visibility Scale</td>
<td>LengthVector</td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>IlluminationScale</td>
<td>Illumination Scale</td>
<td>Float</td>
<td>4.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""LightPhotometric'"></a>Light Photometric (PHO)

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
<td>UseIES</td>
<td>Use Photometric File</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>File</td>
<td>IES File</td>
<td>String</td>
<td></td>
<td></td>
</tr>
<tr>
<td>UseIESSize</td>
<td>Photometric Size</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Photometric</td>
<td>Use Photometric Intensity</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Intensity</td>
<td>Intensity</td>
<td>Float</td>
<td>1000.0</td>
<td>0.0…10000000.0</td>
</tr>
<tr>
<td>Unit</td>
<td>Unit</td>
<td><a href="../possible-values-for-predefined-types/#PhotometricUnitEnum">PhotometricUnitEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#cdPhotometricUnitEnum">cd</a></td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""LightShadow'"></a>Light Shadow (SHA)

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
<td>Density</td>
<td>Density</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>0,0,0</td>
<td></td>
</tr>
<tr>
<td>Transparency</td>
<td>Transparency</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>ClippingInfluence</td>
<td>Clipping Influence</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>ShadowMapSize</td>
<td>Shadow Map Size</td>
<td><a href="../possible-values-for-predefined-types/#PhotometricUnitEnum#LightShadowMapSizeEnum">LightShadowMapSizeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#PhotometricUnitEnum#250LightShadowMapSizeEnum">250</a></td>
<td></td>
</tr>
<tr>
<td>ShadowMapX</td>
<td>Shadow Map Size X</td>
<td>Integer</td>
<td>250</td>
<td>40…10000</td>
</tr>
<tr>
<td>ShadowMapY</td>
<td>Shadow Map Size Y</td>
<td>Integer</td>
<td>250</td>
<td>40…10000</td>
</tr>
<tr>
<td>SampleRadius</td>
<td>Sample Radius</td>
<td>Integer</td>
<td>3</td>
<td>1…20</td>
</tr>
<tr>
<td>AbsoluteBias</td>
<td>Absolute Bias</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>RelBias</td>
<td>Bias (Rel)</td>
<td>Percent</td>
<td>0.01</td>
<td>0…1</td>
</tr>
<tr>
<td>AbsBias</td>
<td>Bias (Abs)</td>
<td>Length</td>
<td>0.02</td>
<td></td>
</tr>
<tr>
<td>ParalellWidth</td>
<td>Parallel Width</td>
<td>Length</td>
<td>5</td>
<td></td>
</tr>
<tr>
<td>OutlineShadow</td>
<td>Outline Shadow</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>ShadowCone</td>
<td>Shadow Cone</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Angle</td>
<td>Angle</td>
<td>Angle</td>
<td>90</td>
<td>0…170</td>
</tr>
<tr>
<td>SoftCone</td>
<td>Soft Cone</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Accuracy</td>
<td>Accuracy</td>
<td>Percent</td>
<td>0.75</td>
<td>0…1</td>
</tr>
<tr>
<td>MinsSmples</td>
<td>Minimum Samples</td>
<td>Integer</td>
<td>8</td>
<td>2…10000</td>
</tr>
<tr>
<td>MaxsSmples</td>
<td>Maximum Samples</td>
<td>Integer</td>
<td>100</td>
<td>2…10000</td>
</tr>
</tbody>
</table>

### <a id=""LightVisibility'"></a> Light Visibility (VIS)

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
<td>UseFalloff</td>
<td>Use Falloff</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Falloff</td>
<td>Falloff</td>
<td>Percent</td>
<td>1</td>
<td>0…1</td>
</tr>
<tr>
<td>UseEdgeFalloff</td>
<td>Use Edge Falloff</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>EdgeFalloff</td>
<td>Edge Falloff</td>
<td>Percent</td>
<td>0.5</td>
<td>0…1</td>
</tr>
<tr>
<td>ColoredEdge</td>
<td>Colored Edge Falloff</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>InnerDistance</td>
<td>Inner Distance</td>
<td>Length</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>OuterDistance</td>
<td>Outer Distance</td>
<td>Length</td>
<td>5.0</td>
<td></td>
</tr>
<tr>
<td>RelativeScale</td>
<td>Relative Scale</td>
<td><a href="#PercentVector">PercentVector</a></td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>SampleDistance</td>
<td>Sample Distance</td>
<td>Length</td>
<td>0.25</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>Dust</td>
<td>Dust</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Dithering</td>
<td>Dithering</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>UseGradient</td>
<td>Use Gradient</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>LightGRRGB</td>
<td></td>
</tr>
<tr>
<td>Additive</td>
<td>Additive</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>AdaptBrightness</td>
<td>Adapt Brightness</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Folder'"></a> Folder

Type: [BlendBaseShader](#BlendBaseShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
</tr>
<tr>
<td>Shaders</td>
<td>Shaders</td>
<td><a href="../shader-details/#BaseShader">BaseShader</a></td>
</tr>
</thead>
</table>

### <a id=""Ambient"></a> Ambient Occlusion

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Gradient</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>GRGBBW</td>
<td></td>
</tr>
<tr>
<td>MinRayLength</td>
<td>Min Ray Length</td>
<td>Length</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>MaxRayLength</td>
<td>Max Ray Length</td>
<td>Length</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Dispersion</td>
<td>Dispersion</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Accuracy</td>
<td>Accuracy</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>MinSamples</td>
<td>Min Samples</td>
<td>Integer</td>
<td>10</td>
<td>1…10000</td>
</tr>
<tr>
<td>MaxSamples</td>
<td>Max Samples</td>
<td>Integer</td>
<td>64</td>
<td>1…10000</td>
</tr>
<tr>
<td>Contrast</td>
<td>Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>UseSkyEnvironment</td>
<td>Use Sky Environment</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>EvaluateTransp</td>
<td>Evaluate Transparency</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>SelfShadowingOnly</td>
<td>Self Shadowing Only</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Art'"></a> Art

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Space</td>
<td>Space</td>
<td><a href="../possible-values-for-predefined-types/#ArtSpaceEnum">ArtSpaceEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#WorldArtSpaceEnum">World</a></td>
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
<td>Rotate</td>
<td>Rotate</td>
<td>Angle</td>
<td>0.0</td>
<td>-360.0…360.0</td>
</tr>
<tr>
<td>ScaleU</td>
<td>Scale U</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>ScaleV</td>
<td>Scale V</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>UseShadows</td>
<td>Use Shadows</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>ShadowText</td>
<td>Shadow Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>UseBackface</td>
<td>Use BackFace</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>BackfaceText</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Backlight'"></a> Backlight

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Algorithm</td>
<td>Algorithm</td>
<td><a href="../possible-values-for-predefined-types/#BacklightAlgorithmEnum">BacklightAlgorithmEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#InternalBacklightAlgorithmEnum">Internal</a></td>
<td></td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>Illum</td>
<td>Illumination</td>
<td>Percent</td>
<td>0.8</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Roughness</td>
<td>Roughness</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…2.0</td>
</tr>
<tr>
<td>ShadowInt</td>
<td>Shadow Intensity</td>
<td>Percent</td>
<td>0.6</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Clip</td>
<td>Clip</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Contrast</td>
<td>Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>-5.0…5.0</td>
</tr>
</tbody>
</table>

### <a id=""Brick'"></a> Brick

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>0.25</td>
<td></td>
</tr>
<tr>
<td>Width</td>
<td>Brick Width</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>Height</td>
<td>Brick Height</td>
<td>Percent</td>
<td>0.25</td>
<td></td>
</tr>
<tr>
<td>Shift</td>
<td>Shift</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>ResetNth</td>
<td>Reset nth Row</td>
<td>Integer</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>HalfWNth</td>
<td>Half Width Every nth Row</td>
<td>Integer</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>HalfShift</td>
<td>Shift Half Width</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>Balance</td>
<td>Balance Alt Color Period</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>BrickColor</td>
<td>Brick Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>Brick1GRRGB</td>
<td></td>
</tr>
<tr>
<td>BrickTexture</td>
<td>Brick Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>BrickTextureDet</td>
<td>Brick Texture Details</td>
<td><a href="../possible-values-for-predefined-types/#BrTexDet">BrTexDet</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>AltBrickCol</td>
<td>Alt. Brick Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>Brick2GRRGB</td>
<td></td>
</tr>
<tr>
<td>AltBrickText</td>
<td>Alt. Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>AltBrickTextDet</td>
<td>Alt. Texture Details</td>
<td><a href="../possible-values-for-predefined-types/#AltTexDet">AltTexDet</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>AltColNthRow</td>
<td>Alt. Color nth Row</td>
<td>Integer</td>
<td>7</td>
<td></td>
</tr>
<tr>
<td>AltColNthCol</td>
<td>Alt. Color nth Col</td>
<td>Integer</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>BrickNoiseScale</td>
<td>Brick Noise Scale</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>BrickDetail</td>
<td>Brick Detail</td>
<td>Percent</td>
<td>0.025</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>BrickDetScale</td>
<td>Brick Detail Scale</td>
<td>Percent</td>
<td>0.75</td>
<td></td>
</tr>
<tr>
<td>GapColor</td>
<td>Gap Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>Brick3GRRGB</td>
<td></td>
</tr>
<tr>
<td>GapTexture</td>
<td>Gap Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>GapTextureDet</td>
<td>Gap Texture Details</td>
<td><a href="../possible-values-for-predefined-types/#GapTexDet">GapTexDet</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>GapNoiseScale</td>
<td>Gap Noise Scale</td>
<td>Percent</td>
<td>0.005</td>
<td></td>
</tr>
<tr>
<td>GapSize</td>
<td>Gap Size</td>
<td>Percent</td>
<td>0.025</td>
<td></td>
</tr>
<tr>
<td>GapDepth</td>
<td>Gap Depth</td>
<td>Percent</td>
<td>0.05</td>
<td></td>
</tr>
<tr>
<td>GapGroove</td>
<td>Gap Groove</td>
<td>Percent</td>
<td>0.2</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>GapSizeVar</td>
<td>Gap Size Variation</td>
<td>Percent</td>
<td>0.9</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>GapSizeVarScale</td>
<td>Gap Size Variation Scale</td>
<td>Percent</td>
<td>0.25</td>
<td></td>
</tr>
<tr>
<td>EnableDirt</td>
<td>Enable Dirt</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>EnableBrickDirt</td>
<td>Enable Brick Dirt</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>EnableGapDirt</td>
<td>Enable Gap Dirt</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>DirtOpacity</td>
<td>Dirt Opacity</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>DirtBrickBlend</td>
<td>Dirt Brick Blend</td>
<td>Percent</td>
<td>-0.5</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>DirtGapBlend</td>
<td>Dirt Gap Blend</td>
<td>Percent</td>
<td>-0.5</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>DirtColor</td>
<td>Dirt Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGBA">GradientRGBA</a></td>
<td>BrickDirtRGBA</td>
<td></td>
</tr>
<tr>
<td>DirtColScale</td>
<td>Dirt Color Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>DirtShift</td>
<td>Dirt Shift</td>
<td><a href="#PercentVector">PercentVector</a></td>
<td>0.0,0.0,0.0</td>
<td></td>
</tr>
<tr>
<td>DirtOpScale</td>
<td>Dirt Opacity Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>DirtOctaves</td>
<td>Dirt Octaves</td>
<td>Float</td>
<td>8.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>DirtTexture</td>
<td>Dirt Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>DirtColText</td>
<td>Dirt Color Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>DirtColTextDet</td>
<td>Dirt Texture Details</td>
<td><a href="../possible-values-for-predefined-types/#DirtTexDet">DirtTexDet</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>DirtRain</td>
<td>Rain</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>DirtRainSampl</td>
<td>Rain Samples</td>
<td>Integer</td>
<td>8</td>
<td></td>
</tr>
<tr>
<td>DirtBlurColor</td>
<td>Blur Color Texture</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Cel'"></a> Cel

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Shadow</td>
<td>Shadow</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>Cel1GRRGB</td>
</tr>
<tr>
<td>Diffuse</td>
<td>Diffuse</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>Cel2GRRGB</td>
</tr>
<tr>
<td>Specular</td>
<td>Specular</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>Cel3GRRGB</td>
</tr>
<tr>
<td>Illumination</td>
<td>Illumination</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td>Cel1GRGS</td>
</tr>
<tr>
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>UseBackface</td>
<td>Use Backfacing</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>UseCamera</td>
<td>Use Camera</td>
<td>Boolean</td>
<td>1</td>
</tr>
<tr>
<td>UseLights</td>
<td>Use Lights</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>UseSpecular</td>
<td>Use Specular</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>UseIllum</td>
<td>Use Illumination</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>UseLightColor</td>
<td>Use Light Color</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>UseShadows</td>
<td>Use Shadows</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>ShadowType</td>
<td>Shadows Type</td>
<td><a href="../possible-values-for-predefined-types/#CelShadowTypeEnum">CelShadowTypeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#MultiplyCelShadowTypeEnum">Multiply</a></td>
</tr>
<tr>
<td>ShadowMode</td>
<td>Shadows Mode</td>
<td><a href="../possible-values-for-predefined-types/#CelShadowModeEnum">CelShadowModeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NormalCelShadowModeEnum">Normal</a></td>
</tr>
<tr>
<td>InvertSha</td>
<td>Invert Shadow</td>
<td>Boolean</td>
<td>0</td>
</tr>
</thead>
</table>

### <a id=""ChanLum'"></a> Chan Lum

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Samples</td>
<td>Samples</td>
<td>Integer</td>
<td>8</td>
<td>1…1024</td>
</tr>
<tr>
<td>InitialOffset</td>
<td>Initial Offset</td>
<td>Length</td>
<td>0.01</td>
<td></td>
</tr>
<tr>
<td>SampleRadius</td>
<td>Sample Radius</td>
<td>Length</td>
<td>0.2</td>
<td></td>
</tr>
<tr>
<td>SampleType</td>
<td>Sample Type</td>
<td><a href="../possible-values-for-predefined-types/#ChanLumSampleTypeEnum">ChanLumSampleTypeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#AreaChanLumSampleTypeEnum">Area</a></td>
<td></td>
</tr>
<tr>
<td>Stochastic</td>
<td>Stochastic</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Gaussian</td>
<td>Gaussian</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Shadows</td>
<td>Shadows</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Seed</td>
<td>Seed</td>
<td>Integer</td>
<td>100000</td>
<td>-100000…100000</td>
</tr>
</tbody>
</table>

### <a id=""Checkerboard'"></a> Checkerboard

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color1</td>
<td>Color 1</td>
<td>RGB</td>
<td>1.0,1.0,1.0</td>
</tr>
<tr>
<td>Color2</td>
<td>Color 2</td>
<td>RGB</td>
<td>0.0,0.0,0.0</td>
</tr>
<tr>
<td>UFrequency</td>
<td>U Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>VFrequency</td>
<td>V Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
</thead>
</table>

### <a id=""Cloud'"></a> Cloud

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>CloudGRRGB</td>
<td></td>
</tr>
<tr>
<td>UFrequency</td>
<td>U Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>VFrequency</td>
<td>V Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Level</td>
<td>Level</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""Color'"></a> Color

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…100</td>
</tr>
</tbody>
</table>

### <a id=""Colorizer'"></a> Colorizer

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Input</td>
<td>Input</td>
<td><a href="../possible-values-for-predefined-types/#ColorizerInputEnum">ColorizerInputEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#LuminanceColorizerInputEnum">Luminance</a></td>
</tr>
<tr>
<td>Cycle</td>
<td>Cycle</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
</tr>
<tr>
<td>Gradient</td>
<td>Gradient</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>ColorizerGRRGB</td>
</tr>
</thead>
</table>

### <a id=""Cyclone'"></a> Cyclone

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Rotation</td>
<td>Rotation</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Level</td>
<td>Level</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""Distorter'"></a> Distorter

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Type</td>
<td>Type</td>
<td><a href="../possible-values-for-predefined-types/#DistorterTypeEnum">DistorterTypeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#DirectionalDistorterTypeEnum">Directional</a></td>
<td></td>
</tr>
<tr>
<td>Wrap</td>
<td>Wrap</td>
<td><a href="../possible-values-for-predefined-types/#DistorterWrapEnum">DistorterWrapEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#CycleDistorterWrapEnum">Cycle</a></td>
<td></td>
</tr>
<tr>
<td>Amount</td>
<td>Amount</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>X</td>
<td>X</td>
<td>Percent</td>
<td>0.1</td>
<td></td>
</tr>
<tr>
<td>Y</td>
<td>Y</td>
<td>Percent</td>
<td>0.1</td>
<td></td>
</tr>
<tr>
<td>Z</td>
<td>Z</td>
<td>Percent</td>
<td>0.1</td>
<td></td>
</tr>
<tr>
<td>Delta</td>
<td>Delta</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Step</td>
<td>Step</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Distorter</td>
<td>Distorter</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Earth'"></a> Earth

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>SeaLevel</td>
<td>Sea Level</td>
<td>RGB</td>
<td>0.0,0.5,1.0</td>
<td></td>
</tr>
<tr>
<td>LandLevel</td>
<td>Land Level</td>
<td>RGB</td>
<td>0.0,0.5,0.0</td>
<td></td>
</tr>
<tr>
<td>MountainLevel</td>
<td>Mountain Level</td>
<td>RGB</td>
<td>0.75,0.75,0.75</td>
<td></td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Level</td>
<td>Level</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""Falloff'"></a> Falloff

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Direction</td>
<td>Direction</td>
<td>Vector</td>
<td>0.0,1.0,0.0</td>
</tr>
<tr>
<td>Space</td>
<td>Space</td>
<td><a href="../possible-values-for-predefined-types/#FalloffSpaceEnum">FalloffSpaceEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#ObjectFalloffSpaceEnum">Object</a></td>
</tr>
<tr>
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>1</td>
</tr>
<tr>
<td>Gradient</td>
<td>Gradient</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>ColorizerGRRGB</td>
</tr>
</thead>
</table>

### <a id=""Filter'"></a> Filter

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>HUE</td>
<td>HUE</td>
<td>Angle</td>
<td>0.0</td>
<td>0.0…360.0</td>
</tr>
<tr>
<td>Saturation</td>
<td>Saturation</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Lightness</td>
<td>Lightness</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Colorize</td>
<td>Colorize</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Contrast</td>
<td>Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Gamma</td>
<td>Gamma</td>
<td>Float</td>
<td>1.0</td>
<td>0.1…100.0</td>
</tr>
<tr>
<td>Clip</td>
<td>Enable Clipping</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>LowClip</td>
<td>Low Clip</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>HighClip</td>
<td>High Clip</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…100.0</td>
</tr>
</tbody>
</table>

### <a id=""Fire'"></a> Fire

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>FireGRRGB</td>
</tr>
<tr>
<td>UFrequency</td>
<td>U Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>VFrequency</td>
<td>V Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>TFrequency</td>
<td>T Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>Turbulence</td>
<td>Turbulence</td>
<td>Float</td>
<td>1.0</td>
</tr>
</thead>
</table>

### <a id=""Flame'"></a> Flame

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>FireGRRGB</td>
</tr>
<tr>
<td>TFrequency</td>
<td>T Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>Turbulence</td>
<td>Turbulence</td>
<td>Float</td>
<td>1.0</td>
</tr>
</thead>
</table>

### <a id=""Fresnel'"></a> Fresnel

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>1</td>
</tr>
<tr>
<td>Render</td>
<td>Render</td>
<td><a href="../possible-values-for-predefined-types/#FresnelRenderEnum">FresnelRenderEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#FrontAndBackFresnelRenderEnum">FrontAndBack</a></td>
</tr>
<tr>
<td>Gradient</td>
<td>Gradient</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
</tr>
<tr>
<td>Physical</td>
<td>Physical</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>Preset</td>
<td>Preset</td>
<td><a href="../possible-values-for-predefined-types/#PhysicalFresnelPresetEnum">PhysicalFresnelPresetEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#WaterPhysicalFresnelPresetEnum">Water</a></td>
</tr>
<tr>
<td>IOR</td>
<td>IOR</td>
<td>Float</td>
<td>1.33283</td>
</tr>
<tr>
<td>Invert</td>
<td>Invert</td>
<td>Boolean</td>
<td>0</td>
</tr>
</thead>
</table>

### <a id=""Fusion'"></a> Fusion

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Mode</td>
<td>Mode</td>
<td><a href="../possible-values-for-predefined-types/#FusionModeEnum">FusionModeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NormalFusionModeEnum">Normal</a></td>
<td></td>
</tr>
<tr>
<td>Blend</td>
<td>Blend</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>UseMask</td>
<td>Use Mask</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>InvMask</td>
<td>Invert Mask</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>InvOutput</td>
<td>Invert Output</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>BlendTxt</td>
<td>Blend Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>MaskTxt</td>
<td>Mask Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>BaseTxt</td>
<td>Base Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Galaxy'"></a> Galaxy

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
</tr>
<tr>
<td>Angle</td>
<td>Angle</td>
<td>Angle</td>
<td>360.0</td>
</tr>
<tr>
<td>SpiralArms</td>
<td>Spiral Arms</td>
<td>Float</td>
<td>4.0</td>
</tr>
</thead>
</table>

### <a id=""Gradient'"></a> Gradient

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Gradient</td>
<td>Gradient</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>GRGBBW</td>
<td></td>
</tr>
<tr>
<td>Type</td>
<td>Type</td>
<td><a href="../possible-values-for-predefined-types/#GradientTypeEnum">GradientTypeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#2D_UGradientTypeEnum">2D_U</a></td>
<td></td>
</tr>
<tr>
<td>Cycle</td>
<td>Cycle</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Start</td>
<td>Start</td>
<td>LengthVector</td>
<td>-1.0,0.0,0.0</td>
<td></td>
</tr>
<tr>
<td>End</td>
<td>End</td>
<td>LengthVector</td>
<td>1.0,0.0,0.0</td>
<td></td>
</tr>
<tr>
<td>Radius</td>
<td>Radius</td>
<td>Length</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Turbulence</td>
<td>Turbulence</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Octaves</td>
<td>Octaves</td>
<td>Float</td>
<td>5.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Float</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>Seed</td>
<td>Seed</td>
<td>Integer</td>
<td>0</td>
<td>-2147483647…2147483647</td>
</tr>
<tr>
<td>Angle</td>
<td>Angle</td>
<td>Angle</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>Absolute</td>
<td>Absolute</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Space</td>
<td>Space</td>
<td><a href="../possible-values-for-predefined-types/#GradientSpaceEnum">GradientSpaceEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#ObjectGradientSpaceEnum">Object</a></td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Hatch'"></a> Hatch

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>TileUV</td>
<td>Tile UV</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Rotational</td>
<td>Rotational</td>
<td>Boolean</td>
<td>0</td>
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
<td>RotateUV</td>
<td>Rotate UV</td>
<td>Angle</td>
<td>0.0</td>
<td>-360.0…360</td>
</tr>
<tr>
<td>OffsetU</td>
<td>Offset U</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>OffsetV</td>
<td>Offset V</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>Density</td>
<td>Density</td>
<td>Percent</td>
<td>0.6</td>
<td></td>
</tr>
<tr>
<td>DensityU</td>
<td>Density U</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>DensityV</td>
<td>Density V</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>ScatterU</td>
<td>Scatter U</td>
<td>Percent</td>
<td>0.1</td>
<td></td>
</tr>
<tr>
<td>ScatterV</td>
<td>Scatter V</td>
<td>Percent</td>
<td>0.1</td>
<td></td>
</tr>
<tr>
<td>SpacingU</td>
<td>Spacing U</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>SpacingUVar</td>
<td>Spacing U Variation</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>SpacingV</td>
<td>Spacing V</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>SpacingVVar</td>
<td>Spacing V Variation</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>ScaleU</td>
<td>Scale U</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>ScaleUVar</td>
<td>Scale U Variation</td>
<td>Percent</td>
<td>0.1</td>
<td></td>
</tr>
<tr>
<td>ScaleV</td>
<td>Scale V</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>ScaleVVar</td>
<td>Scale V Variation</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>Rotate</td>
<td>Rotate</td>
<td>Angle</td>
<td>0.0</td>
<td>0.0…360.0</td>
</tr>
<tr>
<td>Crosses</td>
<td>Crosses</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>CrossRotation</td>
<td>Cross Rotation</td>
<td>Angle</td>
<td>90.0</td>
<td>-360.0…360.0</td>
</tr>
<tr>
<td>DarkStrokeCol</td>
<td>Dark Stroke Color</td>
<td>RGB</td>
<td>0.0,0.0,0.0</td>
<td></td>
</tr>
<tr>
<td>LightStrokeCol</td>
<td>Light Stroke Color</td>
<td>RGB</td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>BackgroundCol</td>
<td>Background Color</td>
<td>RGB</td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>ShowDStrokes</td>
<td>Show Dark Strokes</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>ShowLStrokes</td>
<td>Show Light Strokes</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>ShadeLevels</td>
<td>Shade Levels</td>
<td>Integer</td>
<td>1</td>
<td>1…20</td>
</tr>
<tr>
<td>Threshold</td>
<td>Threshold</td>
<td>Percent</td>
<td>0.8</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Shadow</td>
<td>Shadow</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Diffuse</td>
<td>Diffuse</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Specular</td>
<td>Specular</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Illumination</td>
<td>Illumination</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseCamera</td>
<td>Use Camera</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseLights</td>
<td>Use Lights</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseSpecular</td>
<td>Use Specular</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseIllum</td>
<td>Use Illumination</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseShadow</td>
<td>Use Shadow</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>ModContrast</td>
<td>Modifies Contrast</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Image'"></a> Image

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>File</td>
<td>File Name</td>
<td>String</td>
<td></td>
<td></td>
</tr>
<tr>
<td>Sampling</td>
<td>Sampling</td>
<td><a href="../possible-values-for-predefined-types/#SamplingEnum">SamplingEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#MIPSamplingEnum">MIP</a></td>
<td></td>
</tr>
<tr>
<td>Exposure</td>
<td>Exposure</td>
<td>Float</td>
<td>0.0</td>
<td>-25.0…25.0</td>
</tr>
<tr>
<td>HDRGamma</td>
<td>HDR Gamma</td>
<td>Float</td>
<td>1.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>BlackPoint</td>
<td>Black Point</td>
<td>Float</td>
<td>0.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>WhitePoint</td>
<td>White Point</td>
<td>Float</td>
<td>1.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>AlphaOnly</td>
<td>Use Alpha Channel Only</td>
<td>Boolean</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>MirrorX</td>
<td>Mirror On X axis</td>
<td>Boolean</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>MirrorY</td>
<td>Mirror On Y axis</td>
<td>Boolean</td>
<td>0.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Layer'"></a> Layer

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
</tr>
<tr>
<td>Shaders</td>
<td>Shaders</td>
<td><a href="../shader-details/#BaseShader">BaseShader</a></td>
</tr>
</thead>
</table>

### <a id=""Lumas'"></a> Lumas

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>DiffActive</td>
<td>Diffuse Active</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>DiffColor</td>
<td>Diffuse Color</td>
<td>RGB</td>
<td>0.8,0.8,0.8</td>
<td></td>
</tr>
<tr>
<td>DiffAlgorithm</td>
<td>Diffuse Algorithm</td>
<td><a href="../possible-values-for-predefined-types/#LumasAlgorithmEnum">LumasAlgorithmEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#InternalLumasAlgorithmEnum">Internal</a></td>
<td></td>
</tr>
<tr>
<td>DiffRoughness</td>
<td>Diffuse Roughness</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…2.0</td>
</tr>
<tr>
<td>DiffIllum</td>
<td>Diffuse Illumination</td>
<td>Percent</td>
<td>0.6</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>DiffContrast</td>
<td>Diffuse Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>-10.0…10.0</td>
</tr>
<tr>
<td>Spec1Active</td>
<td>Specular 1 Active</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Spec1Color</td>
<td>Specular 1 Color</td>
<td>RGB</td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>Spec1Intensity</td>
<td>Specular 1 Intensity</td>
<td>Percent</td>
<td>1.25</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Spec1Size</td>
<td>Specular 1 Size</td>
<td>Percent</td>
<td>0.005</td>
<td>0.0…2.0</td>
</tr>
<tr>
<td>Spec1Contrast</td>
<td>Specular 1 Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Spec1Glare</td>
<td>Specular 1 Glare</td>
<td>Percent</td>
<td>2.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Spec1Falloff</td>
<td>Specular 1 Falloff</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Spec2Active</td>
<td>Specular 2 Active</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Spec2Color</td>
<td>Specular 2 Color</td>
<td>RGB</td>
<td>0.5,0.5,0.5</td>
<td></td>
</tr>
<tr>
<td>Spec2Intensity</td>
<td>Specular 2 Intensity</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Spec2Size</td>
<td>Specular 2 Size</td>
<td>Percent</td>
<td>0.05</td>
<td>0.0…2.0</td>
</tr>
<tr>
<td>Spec2Contrast</td>
<td>Specular 2 Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Spec2Glare</td>
<td>Specular 2 Glare</td>
<td>Percent</td>
<td>2.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Spec2Falloff</td>
<td>Specular 2 Falloff</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>Spec3Active</td>
<td>Specular 3 Active</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Spec3Color</td>
<td>Specular 3 Color</td>
<td>RGB</td>
<td>0.2,0.2,0.2</td>
<td></td>
</tr>
<tr>
<td>Spec3Intensity</td>
<td>Specular 3 Intensity</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Spec3Size</td>
<td>Specular 3 Size</td>
<td>Percent</td>
<td>0.85</td>
<td>0.0…2.0</td>
</tr>
<tr>
<td>Spec3Contrast</td>
<td>Specular 3 Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Spec3Glare</td>
<td>Specular 3 Glare</td>
<td>Percent</td>
<td>0.75</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>Spec3Falloff</td>
<td>Specular 3 Falloff</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>Anisotropy</td>
<td>Anisotropy</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Projection</td>
<td>Projection</td>
<td><a href="../possible-values-for-predefined-types/#LumasProjectionEnum">LumasProjectionEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#ShrinkWarpLumasProjectionEnum">ShrinkWarp</a></td>
<td></td>
</tr>
<tr>
<td>ProjScale</td>
<td>Projection Scale</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…10.0</td>
</tr>
<tr>
<td>RoughnessX</td>
<td>X Roughness</td>
<td>Percent</td>
<td>7.0</td>
<td></td>
</tr>
<tr>
<td>RoughnessY</td>
<td>Y Roughness</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>RoughSpecular1</td>
<td>Specular 1</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>RoughSpecular2</td>
<td>Specular 2</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>RoughSpecular3</td>
<td>Specular 3</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Amplitude</td>
<td>Amplitude</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>Length</td>
<td>Length</td>
<td>Percent</td>
<td>5.0</td>
<td></td>
</tr>
<tr>
<td>Attenuation</td>
<td>Attenuation</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>AttenSpecular1</td>
<td>Specular 1</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>AttenSpecular2</td>
<td>Specular 2</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>AttenSpecular3</td>
<td>Specular 3</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Marble'"></a> Marble

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Vector</td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>Turbulence</td>
<td>Turbulence</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""Metal'"></a> Metal

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>MetalGRGB</td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
</thead>
</table>

### <a id=""Noise'"></a> Noise

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Color1</td>
<td>Color 1</td>
<td>RGB</td>
<td>0.0,0.0,0.0</td>
<td></td>
</tr>
<tr>
<td>Color2</td>
<td>Color 2</td>
<td>RGB</td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>Seed</td>
<td>Seed</td>
<td>Integer</td>
<td>665</td>
<td>-100000…100000</td>
</tr>
<tr>
<td>Noise</td>
<td>Noise</td>
<td><a href="../possible-values-for-predefined-types/#NoiseShaderNoisesEnum">NoiseShaderNoisesEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NoiseNoiseShaderNoisesEnum">Noise</a></td>
<td></td>
</tr>
<tr>
<td>Octaves</td>
<td>Octaves</td>
<td>Float</td>
<td>5.0</td>
<td>0.0…20.0</td>
</tr>
<tr>
<td>Space</td>
<td>Space</td>
<td><a href="../possible-values-for-predefined-types/#NoiseSpaceEnum">NoiseSpaceEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#TextureNoiseSpaceEnum">Texture</a></td>
<td>-100000…100000</td>
</tr>
<tr>
<td>GlobalScale</td>
<td>Global Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>RelativeScale</td>
<td>Relative Scale</td>
<td><a href="#PercentVector">PercentVector</a></td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>DetailAtt</td>
<td>Detail Attenuation</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Delta</td>
<td>Delta</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Absolute</td>
<td>Absolute</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Cycles</td>
<td>Cycles</td>
<td>Float</td>
<td>0.0</td>
<td>0.0…10000000.0</td>
</tr>
<tr>
<td>LowClip</td>
<td>Low Clip</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>HighClip</td>
<td>High Clip</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Contrast</td>
<td>Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""NormalDirection'"></a> Normal Direction

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color1</td>
<td>Color 1</td>
<td>RGB</td>
<td>1.0,1.0,1.0</td>
</tr>
<tr>
<td>Color2</td>
<td>Color 2</td>
<td>RGB</td>
<td>0.0,0.0,0.0</td>
</tr>
</thead>
</table>

### <a id=""Normalizer'"></a> Normalizer

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
</tr>
<tr>
<td>Strength</td>
<td>Strength</td>
<td>Float</td>
<td>0.5</td>
</tr>
<tr>
<td>Filter</td>
<td>Filter</td>
<td><a href="../possible-values-for-predefined-types/#NormFilterEnum">NormFilterEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#CondensedNormFilterEnum">Condensed</a></td>
</tr>
<tr>
<td>Invert</td>
<td>Invert</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>Delta</td>
<td>Delta</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>ClampUV</td>
<td>Clamp UV</td>
<td>Boolean</td>
<td>0</td>
</tr>
</thead>
</table>

### <a id=""Pavement'"></a> Pavement

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Seed</td>
<td>Seed</td>
<td>Integer</td>
<td>333</td>
<td>0…2147483647</td>
</tr>
<tr>
<td>GapSize</td>
<td>Gap Size</td>
<td>Percent</td>
<td>0.08</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>GapSoft</td>
<td>Gap Soft</td>
<td>Percent</td>
<td>0.15</td>
<td>0.0…2.0</td>
</tr>
<tr>
<td>Crookedness</td>
<td>Crookedness</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>CrookScale</td>
<td>Crookedness Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>StoneColor</td>
<td>Stone Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>PaveBrown1GRRGB</td>
<td></td>
</tr>
<tr>
<td>RoughStruct</td>
<td>Rough Structure</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>FineStruct</td>
<td>Fine Structure</td>
<td>Percent</td>
<td>0.15</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>GapColor</td>
<td>Gap Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>PaveBrown2GRRGB</td>
<td></td>
</tr>
<tr>
<td>GrainyGaps</td>
<td>Grainy Gaps</td>
<td>Percent</td>
<td>0.3</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>ContGrain</td>
<td>Contrast Grain</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>SmudgyColor</td>
<td>Smudgy Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>PaveBrown3GRRGB</td>
<td></td>
</tr>
<tr>
<td>SmudgyEdges</td>
<td>Smudgy Edges</td>
<td>Percent</td>
<td>0.8</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>SmudgySize</td>
<td>Smudgy Edges Size</td>
<td>Percent</td>
<td>0.45</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""Pixel'"></a> Pixel

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
</tr>
<tr>
<td>Smooth</td>
<td>Smooth</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>TilesU</td>
<td>Tiles U</td>
<td>Float</td>
<td>10.0</td>
</tr>
<tr>
<td>TilesV</td>
<td>Tiles V</td>
<td>Float</td>
<td>10.0</td>
</tr>
</thead>
</table>

### <a id=""Planet'"></a> Planet

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Type</td>
<td>Type</td>
<td><a href="../possible-values-for-predefined-types/#PlanetTypeEnum">PlanetTypeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#SaturnPlanetTypeEnum">Saturn</a></td>
</tr>
</thead>
</table>

### <a id=""Posterizer'"></a> Posterizer

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Levels</td>
<td>Levels</td>
<td>Integer</td>
<td>5</td>
<td>1…40</td>
</tr>
<tr>
<td>Filter</td>
<td>Filter Width</td>
<td>Float</td>
<td>0.1</td>
<td>0.0…2.0</td>
</tr>
</tbody>
</table>

### <a id=""Projector'"></a> Projector

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
</tr>
<tr>
<td>Projection</td>
<td>Projection</td>
<td><a href="../possible-values-for-predefined-types/#ProjectorProjectionEnum">ProjectorProjectionEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#SphericalProjectorProjectionEnum">Spherical</a></td>
</tr>
<tr>
<td>OffsetX</td>
<td>Offset X</td>
<td>Percent</td>
<td>0.0</td>
</tr>
<tr>
<td>OffsetY</td>
<td>Offset Y</td>
<td>Percent</td>
<td>0.0</td>
</tr>
<tr>
<td>LengthX</td>
<td>Length X</td>
<td>Percent</td>
<td>1.0</td>
</tr>
<tr>
<td>LengthY</td>
<td>Length Y</td>
<td>Percent</td>
<td>1.0</td>
</tr>
<tr>
<td>Tile</td>
<td>Tile</td>
<td>Boolean</td>
<td>1</td>
</tr>
<tr>
<td>Seamless</td>
<td>Seamless</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>Position</td>
<td>Position</td>
<td>LengthVector</td>
<td>0.0,0.0,0.0</td>
</tr>
<tr>
<td>Size</td>
<td>Size</td>
<td><a href="#PercentVector">PercentVector</a></td>
<td>1.0,1.0,1.0</td>
</tr>
<tr>
<td>Rotation</td>
<td>Rotation</td>
<td><a href="#AngleVector">AngleVector</a></td>
<td>0.0,0.0,0.0</td>
</tr>
</thead>
</table>

### <a id=""Rust'"></a> Rust

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>RustGRRGB</td>
<td></td>
</tr>
<tr>
<td>Rust</td>
<td>Rust</td>
<td>Percent</td>
<td>0.4</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Simple"></a> Simple Noise

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
</tr>
<tr>
<td>UFrequency</td>
<td>U Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>VFrequency</td>
<td>V Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
</thead>
</table>

### <a id=""Simple"></a> Simple Turbulence

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>UFrequency</td>
<td>U Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>VFrequency</td>
<td>V Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Octaves</td>
<td>Octaves</td>
<td>Float</td>
<td>4.0</td>
<td>0.0…10.0</td>
</tr>
</tbody>
</table>

### <a id=""Spectral'"></a> Spectral

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Intensity</td>
<td>Intensity</td>
<td>Percent</td>
<td>2.0</td>
</tr>
<tr>
<td>Variation</td>
<td>Variation</td>
<td>Percent</td>
<td>1.0</td>
</tr>
<tr>
<td>OutOfRange</td>
<td>Out of Range Type</td>
<td><a href="../possible-values-for-predefined-types/#SpectralOutOfRangeEnum">SpectralOutOfRangeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#StopSpectralOutOfRangeEnum">Stop</a></td>
</tr>
<tr>
<td>Spectrum</td>
<td>Spectrum</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>SpectGRRGB</td>
</tr>
<tr>
<td>UseCDeffect</td>
<td>Use CD effect</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>Width</td>
<td>Width</td>
<td>Percent</td>
<td>1.5</td>
</tr>
<tr>
<td>Peak</td>
<td>Peak</td>
<td>Percent</td>
<td>1.0</td>
</tr>
<tr>
<td>WFactor</td>
<td>W Factor</td>
<td>Percent</td>
<td>1.0</td>
</tr>
<tr>
<td>DiffIntens</td>
<td>Diffuse Intensity</td>
<td>Percent</td>
<td>0.3</td>
</tr>
<tr>
<td>DiffVariat</td>
<td>Diffuse Variation</td>
<td>Percent</td>
<td>0.5</td>
</tr>
<tr>
<td>FrontSide</td>
<td>Front Side</td>
<td><a href="../possible-values-for-predefined-types/#SpectralFrontSideEnum">SpectralFrontSideEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#ZXSpectralFrontSideEnum">ZX</a></td>
</tr>
</thead>
</table>

### <a id=""Spot'"></a> Spot

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Shape</td>
<td>Shape</td>
<td><a href="../possible-values-for-predefined-types/#SpotShapeEnum">SpotShapeEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#CircleSpotShapeEnum">Circle</a></td>
<td></td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>GapColor</td>
<td>Gap Color</td>
<td>RGB</td>
<td>1.0,1.0,1.0</td>
<td></td>
</tr>
<tr>
<td>SpotColor</td>
<td>Spot Color</td>
<td>RGB</td>
<td>0.0,0.0,0.0</td>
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
<td>U</td>
<td>U</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>V</td>
<td>V</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Rotate</td>
<td>Rotate</td>
<td>Angle</td>
<td>0.0</td>
<td>0.0…360.0</td>
</tr>
<tr>
<td>Shadow</td>
<td>Shadow</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Diffuse</td>
<td>Diffuse</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Specular</td>
<td>Specular</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Illumination</td>
<td>Illumination</td>
<td><a href="../shader-details/#GradientGS">GradientGS</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>UseCamera</td>
<td>Use Camera</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>UseLights</td>
<td>Use Lights</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseSpecular</td>
<td>Use Specular</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseIllum</td>
<td>Use Illumination</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseShadows</td>
<td>Use Shadows</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Starfield'"></a> Starfield

Type: [SimpleShader](shader-details.md#SimpleShader)

### <a id=""Sunburst'"></a> Sunburst

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>FireGRRGB</td>
<td></td>
</tr>
<tr>
<td>RFreq</td>
<td>R Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>AFreq</td>
<td>A Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>TFreq</td>
<td>T Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Turbulence</td>
<td>Turbulence</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Radius</td>
<td>Radius</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>Height</td>
<td>Height</td>
<td>Percent</td>
<td>0.5</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""Tiles'"></a> Tiles

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>GroutColor</td>
<td>Grout Color</td>
<td>RGB</td>
<td>0.0,0.0,0.0</td>
<td></td>
</tr>
<tr>
<td>TilesColor1</td>
<td>Tiles Color 1</td>
<td>RGB</td>
<td>0.5,0.0,0.0</td>
<td></td>
</tr>
<tr>
<td>TilesColor2</td>
<td>Tiles Color 2</td>
<td>RGB</td>
<td>0.5,0.5,0.5</td>
<td></td>
</tr>
<tr>
<td>TilesColor3</td>
<td>Tiles Color 3</td>
<td>RGB</td>
<td>0.0,0.0,0.5</td>
<td></td>
</tr>
<tr>
<td>Pattern</td>
<td>Pattern</td>
<td><a href="../possible-values-for-predefined-types/#TilesPatternEnum">TilesPatternEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#SquaresTilesPatternEnum">Squares</a></td>
<td></td>
</tr>
<tr>
<td>GroutWidth</td>
<td>Grout Width</td>
<td>Percent</td>
<td>0.05</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>BevelWidth</td>
<td>Bevel Width</td>
<td>Percent</td>
<td>0.3</td>
<td>0.0…1.0</td>
</tr>
<tr>
<td>SmoothBevel</td>
<td>Smooth Bevel</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>RandomizeColor</td>
<td>Randomize Color</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Orientation</td>
<td>Orientation</td>
<td><a href="../possible-values-for-predefined-types/#TilesOrientationEnum">TilesOrientationEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#UTilesOrientationEnum">U</a></td>
<td></td>
</tr>
<tr>
<td>GlobalScale</td>
<td>Global Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>UScale</td>
<td>U Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>VScale</td>
<td>V Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>RadialScale</td>
<td>Radial Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Rotate</td>
<td>Rotate</td>
<td>Angle</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>Delta</td>
<td>Delta</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""Venus'"></a> Venus

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Vector</td>
<td>1.0,1.0,1.0</td>
</tr>
<tr>
<td>Rotation</td>
<td>Rotation</td>
<td>Angle</td>
<td>30.0</td>
</tr>
</thead>
</table>

### <a id=""Water'"></a> Water

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
</tr>
<tr>
<td>UFrequency</td>
<td>U Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>VFrequency</td>
<td>V Frequency</td>
<td>Float</td>
<td>0.5</td>
</tr>
<tr>
<td>TFrequency</td>
<td>T Frequency</td>
<td>Float</td>
<td>1.0</td>
</tr>
<tr>
<td>Wind</td>
<td>Wind</td>
<td>Float</td>
<td>1.0</td>
</tr>
</thead>
</table>

### <a id=""Weathering'"></a> Weathering

Type: [SimpleShader](shader-details.md#SimpleShader)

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
<td>Texture</td>
<td>Texture</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Direction</td>
<td>Direction</td>
<td><a href="../possible-values-for-predefined-types/#WeathDirEnum">WeathDirEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#PlusUWeathDirEnum">PlusU</a></td>
<td></td>
</tr>
<tr>
<td>Intensity</td>
<td>Intensity</td>
<td>Percent</td>
<td>0.2</td>
<td></td>
</tr>
<tr>
<td>Smoothness</td>
<td>Smoothness</td>
<td>Integer</td>
<td>16</td>
<td>4…1024</td>
</tr>
<tr>
<td>Weighting</td>
<td>Weighting</td>
<td><a href="../possible-values-for-predefined-types/#WeathWeighEnum">WeathWeighEnum</a></td>
<td><a href="#NoneWeathWeighEnum">None</a></td>
<td></td>
</tr>
<tr>
<td>Clamp</td>
<td>Clamp UV coords</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>IntShader</td>
<td>Intensity Shader</td>
<td><a href="../shader-details/#SimpleShader">SimpleShader</a></td>
<td></td>
<td></td>
</tr>
<tr>
<td>Strength</td>
<td>Strength</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""Wood'"></a> Wood

Type: [SimpleShader](shader-details.md#SimpleShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td>WoodGRGB</td>
</tr>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Percent</td>
<td>1.0</td>
</tr>
<tr>
<td>Stretch</td>
<td>Stretch</td>
<td>Float</td>
<td>20.0</td>
</tr>
<tr>
<td>RingScale</td>
<td>Ring Scale</td>
<td>Percent</td>
<td>0.05</td>
</tr>
<tr>
<td>Grainy</td>
<td>Grainy</td>
<td>Percent</td>
<td>0.3</td>
</tr>
<tr>
<td>GrainScale</td>
<td>Grain Scale</td>
<td>Percent</td>
<td>0.01</td>
</tr>
<tr>
<td>Wavy</td>
<td>Wavy</td>
<td>Percent</td>
<td>0.5</td>
</tr>
<tr>
<td>WavyScale</td>
<td>Wavy Scale</td>
<td>Percent</td>
<td>0.5</td>
</tr>
<tr>
<td>Shift</td>
<td>Shift</td>
<td>Float</td>
<td>0.0</td>
</tr>
<tr>
<td>AnnualRings</td>
<td>Annual Rings</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>WavyRings</td>
<td>Wavy Rings</td>
<td>Percent</td>
<td>0.5</td>
</tr>
<tr>
<td>WavyRingsScale</td>
<td>Wavy Rings Scale</td>
<td><a href="#PercentVector">PercentVector</a></td>
<td>0.5,0.5,0.5</td>
</tr>
</thead>
</table>

### <a id=""EffectsBCG'"></a> Effects B C G

Type: [EffectsBaseShader](shader-details.md#EffectsBaseShader)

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
<td>Brightness</td>
<td>Brightness</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Contrast</td>
<td>Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Gamma</td>
<td>Gamma</td>
<td>Float</td>
<td>1.0</td>
<td>0.1…10.0</td>
</tr>
</tbody>
</table>

### <a id=""EffectsClamp'"></a> Effects Clamp

Type: [EffectsBaseShader](shader-details.md#EffectsBaseShader)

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
<td>LowClip</td>
<td>Low Clip</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>HighClip</td>
<td>High Clip</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…100.0</td>
</tr>
</tbody>
</table>

### <a id=""EffectsClip'"></a> Effects Clip

Type: [EffectsBaseShader](shader-details.md#EffectsBaseShader)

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
<td>LowClip</td>
<td>Low Clip</td>
<td>Percent</td>
<td>0.0</td>
<td>0.0…100.0</td>
</tr>
<tr>
<td>HighClip</td>
<td>High Clip</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0…100.0</td>
</tr>
</tbody>
</table>

### <a id=""EffectsColorize'"></a> Effects Colorize

Type: [EffectsBaseShader](shader-details.md#EffectsBaseShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Input</td>
<td>Input</td>
<td><a href="../possible-values-for-predefined-types/#EffectsColorizeInputEnum">EffectsColorizeInputEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#LuminanceEffectsColorizeInputEnum">Luminance</a></td>
</tr>
<tr>
<td>Gradient</td>
<td>Gradient</td>
<td><a href="../possible-values-for-predefined-types/#GradientRGB">GradientRGB</a></td>
<td></td>
</tr>
<tr>
<td>Cycle</td>
<td>Cycle</td>
<td>Boolean</td>
<td>0</td>
</tr>
</thead>
</table>

### <a id=""EffectsDistort'"></a> Effects Distort

Type: [EffectsBaseShader](shader-details.md#EffectsBaseShader)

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
<td>Noise</td>
<td>Noise</td>
<td><a href="../possible-values-for-predefined-types/#NoiseEnum">NoiseEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#NoiseNoiseEnum">Noise</a></td>
<td></td>
</tr>
<tr>
<td>Strength</td>
<td>Strength</td>
<td>Percent</td>
<td>0.1</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Octaves</td>
<td>Octaves</td>
<td>Integer</td>
<td>5</td>
<td>0…20</td>
</tr>
<tr>
<td>TimeScale</td>
<td>Time Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>NoiseScale</td>
<td>Noise Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>3D</td>
<td>3D</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Wrap</td>
<td>Wrap</td>
<td><a href="../possible-values-for-predefined-types/#EffectsDistortWrapEnum">EffectsDistortWrapEnum</a></td>
<td><a href="../possible-values-for-predefined-types/#SeamlessEffectsDistortWrapEnum">Seamless</a></td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""EffectsHSL'"></a> Effects H S L

Type: [EffectsBaseShader](shader-details.md#EffectsBaseShader)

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
<td>Hue</td>
<td>Hue</td>
<td>Angle</td>
<td>0.0</td>
<td>-180.0…180.0</td>
</tr>
<tr>
<td>Saturation</td>
<td>Saturation</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Lightness</td>
<td>Lightness</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0…1.0</td>
</tr>
<tr>
<td>Colorize</td>
<td>Colorize</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id=""EffectsPosterize'"></a> Effects Posterize

Type: [EffectsBaseShader](shader-details.md#EffectsBaseShader)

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
<td>Level</td>
<td>Level</td>
<td>Integer</td>
<td>5</td>
<td>1…255</td>
</tr>
<tr>
<td>Width</td>
<td>Width</td>
<td>Percent</td>
<td>0.1</td>
<td>0.0…1.0</td>
</tr>
</tbody>
</table>

### <a id=""EffectsTransform'"></a> Effects Transform

Type: [EffectsBaseShader](shader-details.md#EffectsBaseShader)

<table>
<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Type</th>
<th>Default</th>
</tr>
<tr>
<td>Angle</td>
<td>Angle</td>
<td>Angle</td>
<td>0.0</td>
</tr>
<tr>
<td>Mirror</td>
<td>Mirror</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>Flip</td>
<td>Flip</td>
<td>Boolean</td>
<td>0</td>
</tr>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Vector</td>
<td>1.0,1.0,1.0</td>
</tr>
<tr>
<td>Move</td>
<td>Move</td>
<td>Vector</td>
<td>0.0,0.0,0.0</td>
</tr>
</thead>
</table>
