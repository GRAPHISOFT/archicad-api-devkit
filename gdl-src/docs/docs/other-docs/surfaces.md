---
title: Surfaces
old_url: https://gdl.graphisoft.com/gdl_other_docs/surfaces/
wp_id: 2075
---

# Surfaces

#

Draft version  
Please consider when you read it.

In Cinema 4D, materials consist of channels. Shaders can be assigned to these channels; shaders may consist of images, effects, or layers that contain additional shaders.

Each channel, and within them the shaders, are represented in GDL script by a compound parameter name. For example, if you wish to create a color shader in the color channel, and then assign a particular color to it, you can do the following:

```
dim color[3]
    color[1] = 0    ! red
    color[2] = 0    ! green
    color[3] = 1    ! blue

define material "c4d_mat" 2,    ! usual material parameters, matte (type = 2)
		1, 0, 0,        ! usual parameters, simply red					
    additional_data C4D_ChCol_State  = 1,       ! turn on the 	channel
                    C4D_ChCol_Texture = "1",    ! add a shader to the channel 
						!   - its params will end with _1
                    C4D_ShColor_Color_1 = color	! set shader parameter(s) 
                                                !   - now it is blue by the color array
```

## Available channels

Each channel – except size and illumination – has a ‘State’ parameter, which represents the channel’s on/off status. The Color and Specular channels are turned on by default, the rest are off.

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
<td>ChAlp</td>
<td>Alpha</td>
<td><a href="../channel-details/#AlphaChannel">AlphaChannel</a></td>
</tr>
<tr>
<td>ChBum</td>
<td>Bump</td>
<td><a href="../channel-details/#BumpChannel">BumpChannel</a></td>
</tr>
<tr>
<td>ChCol</td>
<td>Color</td>
<td><a href="../channel-details/#ColorChannel">ColorChannel</a></td>
</tr>
<tr>
<td>ChDif</td>
<td>Diffusion</td>
<td><a href="../channel-details/#DiffusionChannel">DiffusionChannel</a></td>
</tr>
<tr>
<td>ChDis</td>
<td>Displacement</td>
<td><a href="../channel-details/#DisplacementChannel">DisplacementChannel</a></td>
</tr>
<tr>
<td>ChEnv</td>
<td>Environment</td>
<td><a href="../channel-details/#EnvironmentChannel">EnvironmentChannel</a></td>
</tr>
<tr>
<td>ChFog</td>
<td>Fog</td>
<td><a href="../channel-details/#FogChannel">FogChannel</a></td>
</tr>
<tr>
<td>ChGlo</td>
<td>Glow</td>
<td><a href="../channel-details/#GlowChannel">GlowChannel</a></td>
</tr>
<tr>
<td>ChGra</td>
<td>Grass</td>
<td><a href="../channel-details/#GrassChannel">GrassChannel</a></td>
</tr>
<tr>
<td>ChIll</td>
<td>Illumination</td>
<td><a href="../channel-details/#IlluminationChannel">IlluminationChannel</a></td>
</tr>
<tr>
<td>ChLum</td>
<td>Luminance</td>
<td><a href="../channel-details/#LuminanceChannel">LuminanceChannel</a></td>
</tr>
<tr>
<td>ChNor</td>
<td>Normal</td>
<td><a href="../channel-details/#NormalChannel">NormalChannel</a></td>
</tr>
<tr>
<td>ChRef</td>
<td>Reflection</td>
<td><a href="../channel-details/#ReflectionChannel">ReflectionChannel</a></td>
</tr>
<tr>
<td>ChSize</td>
<td>Size</td>
<td><a href="../channel-details/#SizeChannel">SizeChannel</a></td>
</tr>
<tr>
<td>ChSpe</td>
<td>Specular</td>
<td><a href="../channel-details/#SpecularChannel">SpecularChannel</a></td>
</tr>
<tr>
<td>ChTra</td>
<td>Transparency</td>
<td><a href="../channel-details/#TransparencyChannel">TransparencyChannel</a></td>
</tr>
</tbody>
</table>
