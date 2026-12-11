---
title: Shader details
old_url: https://gdl.graphisoft.com/gdl_other_docs/shader-details/
wp_id: 2079
---

# Shader details

#

Draft version  
Please consider when you read it.

# <a id="BaseShader"></a>Base shaders

## <a id="BlendShader"></a>Blend shaders

Available blend shaders:

- [Folder](#FolderShader)

### <a id="FolderShader"></a>Folder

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
<td>Shaders</td>
<td>Shaders</td>
<td><a href="#BaseShader">BaseShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

## <a id="SimpleShader"></a>Simple shaders

Available simple shaders:

- [Ambient Occlusion](#AmbientOcclusionShader)
- [Art](#ArtShader)
- [Backlight](#BacklightShader)
- [Brick](#BrickShader)
- [Cel](#CelShader)
- [Chan Lum](#ChanLumShader)
- [Checkerboard](#CheckerboardShader)
- [Cloud](#CloudShader)
- [Color](#ColorShader)
- [Colorizer](#ColorizerShader)
- [Cyclone](#CycloneShader)
- [Distorter](#DistorterShader)
- [Earth](#EarthShader)
- [Falloff](#FalloffShader)
- [Filter](#FilterShader)
- [Flame](#FireShader)
- [Fresnel](#FresnelShader)
- [Fusion](#FusionShader)
- [Galaxy](#GalaxyShader)
- [Gradient](#GradientShader)
- [Hatch](#HatchShader)
- [Image](#ImageShader)
- [Layer](#LayerShader)
- [Lumas](#LumasShader)
- [Marble](#MarbleShader)
- [Metal](#MetalShader)
- [Noise](#NoiseShader)
- [Normal Direction](#NormalDirectionShader)
- [Normalizer](#NormalizerShader)
- [Pavement](#PavementShader)
- [Pixel](#PixelShader)
- [Planet](#PlanetShader)
- [Posterizer](#PosterizerShader)
- [Projector](#ProjectorShader)
- [Rust](#RustShader)
- [Simple Noise](#SimpleNoiseShader)
- [Simple Turbulence](#SimpleTurbulenceShader)
- [Spectral](#SpectralShader)
- [Spot](#SpotShader)
- [Starfield](#StarfieldShader)
- [Sunburst](#SunburstShader)
- [Tiles](#TilesShader)
- [Venus](#VenusShader)
- [Water](#WaterShader)
- [Weathering](#WeatheringOcclusionShader)
- [Wood](#WoodShader)

### <a id="AmbientOcclusionShader"></a>Ambient Occlusion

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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
<td>EvaulateTransp</td>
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

### <a id="ArtShader"></a>Art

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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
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
<td>World</td>
<td>Click on type…</td>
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
<td>0</td>
<td>-360…360</td>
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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>UseBackFace</td>
<td>Use Back Face</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>BackfaceText</td>
<td>Back Face Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="BacklightShader"></a>Backlight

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
<td>Internal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Color</td>
<td>Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Illum</td>
<td>illumination</td>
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

### <a id="BrickShader"></a>Brick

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
<td>Half Width every nth Row</td>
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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>BrickTexture</td>
<td>Brick Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>BrickTextureDet</td>
<td>Brick Texture Details</td>
<td><a href="../data-structures-for-parameters/#BrTexDet">BrTexDet</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>AltBrickColor</td>
<td>Alt. Brick Color</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>AltBrickText</td>
<td>Alt. Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>AltBrickTextureDet</td>
<td>Alt. Texture Details</td>
<td><a href="../data-structures-for-parameters/#AltTexDet">AltTexDet</a></td>
<td></td>
<td>Click on type…</td>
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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>GapTexture</td>
<td>Gap Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>GapTextureDet</td>
<td>Gap Texture Details</td>
<td><a href="../data-structures-for-parameters/#GapTexDet">GapTexDet</a></td>
<td></td>
<td>Click on type…</td>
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
<td><a href="../data-structures-for-parameters/#GradientRGBA">GradientRGBA</a></td>
<td></td>
<td>Click on type…</td>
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
<td>PercentVector</td>
<td>0.0, 0.0, 0.0</td>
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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>DirtColText</td>
<td>Dirt Color Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>DirtColTextDet</td>
<td>Dirt Texture Details</td>
<td><a href="../data-structures-for-parameters/#DirtTexDet">DirtTexDet</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="CelShader"></a>Cel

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
<td>Shadow</td>
<td>Shadow</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Diffuse</td>
<td>Diffuse</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Specular</td>
<td>Specular</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Illumination</td>
<td>Illumination</td>
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>UseBackface</td>
<td>Use Backfacing</td>
<td>Boolean</td>
<td>0</td>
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
<td>UseLightColor</td>
<td>Use Light Color</td>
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
<tr>
<td>ShadowType</td>
<td>Shadows Type</td>
<td><a href="../possible-values-for-predefined-types/#CelShadowTypeEnum">CelShadowTypeEnum</a></td>
<td>Multiply</td>
<td>Click on type…</td>
</tr>
<tr>
<td>ShadowMode</td>
<td>Shadows Mode</td>
<td><a href="../possible-values-for-predefined-types/#CelShadowModeEnum">CelShadowModeEnum</a></td>
<td>Normal</td>
<td>Click on type…</td>
</tr>
<tr>
<td>InvertSha</td>
<td>Invert Shadow</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="ChanLumShader"></a>Chan Lum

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
<td>Area</td>
<td>Click on type…</td>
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

### <a id="CheckerboardShader"></a>Checkerboard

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
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Color2</td>
<td>Color 2</td>
<td>RGB</td>
<td>0.0, 0.0, 0.0</td>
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
</tbody>
</table>

### <a id="CloudShader"></a>Cloud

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="ColorShader"></a>Color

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
<td>1.0, 1.0, 1.0</td>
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

### <a id="ColorizerShader"></a>Colorizer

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
<td>Input</td>
<td>Input</td>
<td><a href="../possible-values-for-predefined-types/#ColorizerInputEnum">ColorizerInputEnum</a></td>
<td>Luminance</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Cycle</td>
<td>Cycle</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Gradient</td>
<td>Gradient</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="CycloneShader"></a>Cyclone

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="DistorterShader"></a>Distorter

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
<td><a href="../possible-values-for-predefined-types/#DisorterTypeEnum">DisorterTypeEnum</a></td>
<td>Directional</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Wrap</td>
<td>Wrap</td>
<td><a href="../possible-values-for-predefined-types/#DisorterWrapEnum">DisorterWrapEnum</a></td>
<td>Cycle</td>
<td>Click on type…</td>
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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Distorter</td>
<td>Distorter</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="EarthShader"></a>Earth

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
<td>0.0, 0.5, 1.0</td>
<td></td>
</tr>
<tr>
<td>LandLevel</td>
<td>Land Level</td>
<td>RGB</td>
<td>0.0, 0.5, 0.0</td>
<td></td>
</tr>
<tr>
<td>Mountain Level</td>
<td>Mountain Level</td>
<td>RGB</td>
<td>0.75, 0.75, 0.75</td>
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

### <a id="FalloffShader"></a>Falloff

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
<td>Direction</td>
<td>Direction</td>
<td>Vector</td>
<td>0.0, 1.0, 0.0</td>
<td></td>
</tr>
<tr>
<td>Space</td>
<td>Space</td>
<td><a href="../possible-values-for-predefined-types/#FalloffSpaceEnum">FalloffSpaceEnum</a></td>
<td>Object</td>
<td>Click on type…</td>
</tr>
<tr>
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Gradient</td>
<td>Gradient</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="FilterShader"></a>Filter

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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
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
<td>-1.0..1.0</td>
</tr>
<tr>
<td>Lightness</td>
<td>Lightness</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0..1.0</td>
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
<td>-1.0..1.0</td>
</tr>
<tr>
<td>Contrast</td>
<td>Contrast</td>
<td>Percent</td>
<td>0.0</td>
<td>-1.0..1.0</td>
</tr>
<tr>
<td>Gamma</td>
<td>Gamma</td>
<td>Float</td>
<td>1.0</td>
<td>0.1..100.0</td>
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
<td>0.0..100.0</td>
</tr>
<tr>
<td>HighClip</td>
<td>High Clip</td>
<td>Percent</td>
<td>1.0</td>
<td>0.0..100.0</td>
</tr>
</tbody>
</table>

### <a id="FireShader"></a>Fire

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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
<td>TFrequency</td>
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
</tbody>
</table>

### <a id="FlameShader"></a>Flame

TFrequencyT FrequencyFloat1.0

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Turbulence</td>
<td>Turbulence</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="FresnelShader"></a>Fresnel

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
<td>UseBump</td>
<td>Use Bump</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Render</td>
<td>Render</td>
<td><a href="../possible-values-for-predefined-types/#FresnelRenderEnum">FresnelRenderEnum</a></td>
<td>FrontAndBlack</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Gradient</td>
<td>Gradient</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Physical</td>
<td>Physical</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Preset</td>
<td>Preset</td>
<td><a href="../possible-values-for-predefined-types/#PhysicalFresnelPresetEnum">PhysicalFresnelPresetEnum</a></td>
<td>Water</td>
<td>Click on type…</td>
</tr>
<tr>
<td>IOR</td>
<td>IOR</td>
<td>Float</td>
<td>1.33283</td>
<td></td>
</tr>
<tr>
<td>Invert</td>
<td>Invert</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="FusionShader"></a>Fusion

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
<td>Normal</td>
<td>Click on type…</td>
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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>MaskTxt</td>
<td>Mask Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>BaseTxt</td>
<td>Base Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="GalaxyShader"></a>Galaxy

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Angle</td>
<td>Angle</td>
<td>Angle</td>
<td>360.0</td>
<td></td>
</tr>
<tr>
<td>SpiralArms</td>
<td>Spiral Arms</td>
<td>Float</td>
<td>4.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="GradientShader"></a>Gradient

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Type</td>
<td>Type</td>
<td><a href="../possible-values-for-predefined-types/#GradientTypeEnum">GradientTypeEnum</a></td>
<td>2D_U</td>
<td>Click on type…</td>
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
<td>-1.0, 0.0, 0.0</td>
<td></td>
</tr>
<tr>
<td>End</td>
<td>End</td>
<td>LengthVector</td>
<td>1.0, 0.0, 0.0</td>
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
<td>Object</td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="HatchShader"></a>Hatch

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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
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
<td>-360.0…360.0</td>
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
<td>0.1</td>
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
<td>0.0, 0.0, 0.0</td>
<td></td>
</tr>
<tr>
<td>LightStrokeCol</td>
<td>Light Stroke Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>BackgroundCol</td>
<td>Background Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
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
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Diffuse</td>
<td>Diffuse</td>
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Specular</td>
<td>Specular</td>
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Illumination</td>
<td>Illumination</td>
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="ImageShader"></a>Image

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
<td>MIP</td>
<td>Click on type…</td>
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
<td>0</td>
<td></td>
</tr>
<tr>
<td>MirrorX</td>
<td>Mirror on X Axis</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>MirrorY</td>
<td>Mirror on Y Axis</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="LayerShader"></a>Layer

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
<td>Shaders</td>
<td>Shaders</td>
<td><a href="#BaseShader">BaseShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="LumasShader"></a>Lumas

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
<td>0.8, 0.8, 0.8</td>
<td></td>
</tr>
<tr>
<td>DiffAlgorithm</td>
<td>Diffuse Algorithm</td>
<td><a href="../possible-values-for-predefined-types/#LumasAlgorithmEnum">LumasAlgorithmEnum</a></td>
<td>Internal</td>
<td>Click on type…</td>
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
<td>1.0, 1.0, 1.0</td>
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
<td>0.5, 0.5, 0.5</td>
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
<td>0.2, 0.2, 0.2</td>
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
<td><a href="../possible-values-for-predefined-types/#LumasAlgorithmEnum">LumasAlgorithmEnum</a></td>
<td>ShrinkWrap</td>
<td>Click on type…</td>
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
<td>0.0..1.0</td>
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

### <a id="MarbleShader"></a>Marble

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Vector</td>
<td>1.0, 1.0, 1.0</td>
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

### <a id="MetalShader"></a>Metal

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="NoiseShader"></a>Noise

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
<td>0.0, 0.0, 0.0</td>
<td></td>
</tr>
<tr>
<td>Color2</td>
<td>Color 2</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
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
<td>Noise</td>
<td>Click on type…</td>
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
<td>Texture</td>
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
<td>PercentVector</td>
<td>1.0, 1.0, 1.0</td>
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
<td>0.0…100000000.0</td>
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

### <a id="NormalDirectionShader"></a>Normal Direction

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
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Color2</td>
<td>Color 2</td>
<td>RGB</td>
<td>0.0, 0.0, 0.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="NormalizerShader"></a>Normalizer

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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Strength</td>
<td>Strength</td>
<td>Float</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>Filter</td>
<td>Filter</td>
<td><a href="../possible-values-for-predefined-types/#NormFilterEnum">NormFilterEnum</a></td>
<td>Condensed</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Invert</td>
<td>Invert</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Delta</td>
<td>Delta</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>ClampUV</td>
<td>Clamp UV</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="PavementShader"></a>Pavement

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="PixelShader"></a>Pixel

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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Smooth</td>
<td>Smooth</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>TilesU</td>
<td>Tiles U</td>
<td>Float</td>
<td>10.0</td>
<td></td>
</tr>
<tr>
<td>TilesV</td>
<td>Tiles V</td>
<td>Float</td>
<td>10.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="PlanetShader"></a>Planet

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
<td><a href="../possible-values-for-predefined-types/#PlanetTypeEnum">PlanetTypeEnum</a></td>
<td>Saturn</td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="PosterizerShader"></a>Posterizer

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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="ProjectorShader"></a>Projector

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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Projection</td>
<td>Projection</td>
<td><a href="../possible-values-for-predefined-types/#ProjectorProjectionEnum">ProjectorProjectionEnum</a></td>
<td>Spherical</td>
<td>Click on type…</td>
</tr>
<tr>
<td>OffsetX</td>
<td>Offset X</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>OffsetY</td>
<td>Offset Y</td>
<td>Percent</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>LengthX</td>
<td>Length X</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>LengthY</td>
<td>Length Y</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Tile</td>
<td>Tile</td>
<td>Boolean</td>
<td>1</td>
<td></td>
</tr>
<tr>
<td>Seamless</td>
<td>Seamless</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Position</td>
<td>Position</td>
<td>LengthVector</td>
<td>0.0, 0.0, 0.0</td>
<td></td>
</tr>
<tr>
<td>Size</td>
<td>Size</td>
<td>PercentVector</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Rotation</td>
<td>Rotation</td>
<td>AngleVector</td>
<td>0.0, 0.0, 0.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="RustShader"></a>Rust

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="SimpleNoiseShader"></a>Simple Noise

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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
</tbody>
</table>

### <a id="SimpleTurbulanceShader"></a>Simple Turbulance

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="SpectralShader"></a>Spectral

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
<td>Intensity</td>
<td>Intensity</td>
<td>Percent</td>
<td>2.0</td>
<td></td>
</tr>
<tr>
<td>Variation</td>
<td>Variation</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>OutOfRange</td>
<td>Out Of Range Type</td>
<td><a href="../possible-values-for-predefined-types/#SpectralOutOfRangeEnum">SpectralOutOfRangeEnum</a></td>
<td>Stop</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Spectrum</td>
<td>Spectrum</td>
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>UseCDeffect</td>
<td>Use CD effect</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>Width</td>
<td>Width</td>
<td>Percent</td>
<td>1.5</td>
<td></td>
</tr>
<tr>
<td>WFactor</td>
<td>W Factor</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>DiffIntens</td>
<td>Diffuse Intensity</td>
<td>Percent</td>
<td>0.3</td>
<td></td>
</tr>
<tr>
<td>DiffVariat</td>
<td>Diffuse Variation</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>FrontSide</td>
<td>Front Side</td>
<td><a href="../possible-values-for-predefined-types/#SpectralFrontSideEnum">SpectralFrontSideEnum</a></td>
<td>ZX</td>
<td>Click on type…</td>
</tr>
</tbody>
</table>

### <a id="SpotShader"></a>Spot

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
<td>Circle</td>
<td>Click on type…</td>
</tr>
<tr>
<td>Texture</td>
<td>Texture</td>
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>GapColor</td>
<td>Gap Color</td>
<td>RGB</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>SpotColor</td>
<td>Spot Color</td>
<td>RGB</td>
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
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Diffuse</td>
<td>Diffuse</td>
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Specular</td>
<td>Specular</td>
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Illumination</td>
<td>Illumination</td>
<td><a href="../data-structures-for-parameters/#GradientGS">GradientGS</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="StarfieldShader"></a>Starfield

No parameters for this type.

### <a id="SunburstShader"></a>Sunburst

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="TilesShader"></a>Tiles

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
<td>0.0, 0.0, 0.0</td>
<td></td>
</tr>
<tr>
<td>TilesColor1</td>
<td>Tiles Color 1</td>
<td>RGB</td>
<td>0.5, 0.0, 0.0</td>
<td></td>
</tr>
<tr>
<td>TilesColor2</td>
<td>Tiles Color 2</td>
<td>RGB</td>
<td>0.5, 0.5, 0.5</td>
<td></td>
</tr>
<tr>
<td>TilesColor3</td>
<td>Tiles Color 3</td>
<td>RGB</td>
<td>0.0, 0.0, 0.5</td>
<td></td>
</tr>
<tr>
<td>Pattern</td>
<td>Pattern</td>
<td><a href="../possible-values-for-predefined-types/#TilesPatternEnum">TilesPatternEnum</a></td>
<td>Squares</td>
<td>Click on type…</td>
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
<td>U</td>
<td>Click on type…</td>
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

### <a id="VenusShader"></a>Venus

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Frequency</td>
<td>Frequency</td>
<td>Vector</td>
<td>1.0, 1.0, 1.0</td>
<td></td>
</tr>
<tr>
<td>Rotation</td>
<td>Rotation</td>
<td>Angle</td>
<td>30.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="WaterShader"></a>Water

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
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
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>TFrequency</td>
<td>T Frequency</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Wind</td>
<td>Wind</td>
<td>Float</td>
<td>1.0</td>
<td></td>
</tr>
</tbody>
</table>

### <a id="WeatheringShader"></a>Weathering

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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Direction</td>
<td>Direction</td>
<td><a href="../possible-values-for-predefined-types/#WeathDirEnum">WeathDirEnum</a></td>
<td>PlusU</td>
<td>Click on type…</td>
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
<td>None</td>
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
<td><a href="#SimpleShader">SimpleShader</a></td>
<td></td>
<td>Click on type…</td>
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

### <a id="WoodShader"></a>Wood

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
<td><a href="../data-structures-for-parameters/#GradientRGB">GradientRGB</a></td>
<td></td>
<td>Click on type…</td>
</tr>
<tr>
<td>Scale</td>
<td>Scale</td>
<td>Percent</td>
<td>1.0</td>
<td></td>
</tr>
<tr>
<td>Stretch</td>
<td>Stretch</td>
<td>Float</td>
<td>20.0</td>
<td></td>
</tr>
<tr>
<td>RingScale</td>
<td>Ring Scale</td>
<td>Percent</td>
<td>0.05</td>
<td></td>
</tr>
<tr>
<td>Grainy</td>
<td>Grainy</td>
<td>Percent</td>
<td>0.3</td>
<td></td>
</tr>
<tr>
<td>GrainScale</td>
<td>Grain Scale</td>
<td>Percent</td>
<td>0.01</td>
<td></td>
</tr>
<tr>
<td>Wavy</td>
<td>Wavy</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>WavyScale</td>
<td>Wavy Scale</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>Shift</td>
<td>Shift</td>
<td>Float</td>
<td>0.0</td>
<td></td>
</tr>
<tr>
<td>AnnualRings</td>
<td>Annual Rings</td>
<td>Boolean</td>
<td>0</td>
<td></td>
</tr>
<tr>
<td>WavyRings</td>
<td>Wavy Rings</td>
<td>Percent</td>
<td>0.5</td>
<td></td>
</tr>
<tr>
<td>WavyRingsScale</td>
<td>Wavy Rings Scale</td>
<td>PercentVector</td>
<td>0.5, 0.5, 0.5</td>
<td></td>
</tr>
</tbody>
</table>
