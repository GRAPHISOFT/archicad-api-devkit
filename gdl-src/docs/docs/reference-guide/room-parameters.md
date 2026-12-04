---
title: Room Parameters
old_url: https://gdl.graphisoft.com/reference-guide/room-parameters/
wp_id: 1662
---

# Room Parameters

<table>
<colgroup>
<col/>
<col/>
<col/>
<col/></colgroup>
<thead>
<tr>
<th>Name</th>
<th>Type</th>
<th>Default</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>ROOM_NAME</td>
<td>String</td>
<td>“”</td>
<td>Zone name</td>
</tr>
<tr>
<td>ROOM_NUMBER</td>
<td>String</td>
<td>“”</td>
<td>Zone number</td>
</tr>
<tr>
<td>ROOM_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>Area of gross/net polygon</td>
</tr>
<tr>
<td>ROOM_PERIM</td>
<td>Length</td>
<td>0.0</td>
<td>Perimeter of gross/net polygon</td>
</tr>
<tr>
<td>ROOM_HOLES_PRM</td>
<td>Length</td>
<td>0.0</td>
<td>Perimeter of net polygon holes</td>
</tr>
<tr>
<td>ROOM_WALLS_PRM</td>
<td>Length</td>
<td>0.0</td>
<td>Perimeter of net polygon (with holes) but only where bordered by wall</td>
</tr>
<tr>
<td>ROOM_CORNERS</td>
<td>Integer</td>
<td>0</td>
<td>Corners of net polygon (with holes)</td>
</tr>
<tr>
<td>ROOM_CONCAVES</td>
<td>Integer</td>
<td>0</td>
<td>Concave corners of net polygon (with holes)</td>
</tr>
<tr>
<td>ROOM_WALLS_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Bordering walls’ surfaces (bordering parts)</td>
</tr>
<tr>
<td>ROOM_DOORS_WID</td>
<td>Real</td>
<td>0.0</td>
<td>Doors’ lengths at border</td>
</tr>
<tr>
<td>ROOM_DOORS_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Doors’ surfaces at border</td>
</tr>
<tr>
<td>ROOM_WINDS_WID</td>
<td>Length</td>
<td>0.0</td>
<td>Windows’ lengths at border</td>
</tr>
<tr>
<td>ROOM_WINDS_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Windows’ surfaces at border</td>
</tr>
<tr>
<td>ROOM_BASELEV</td>
<td>Length</td>
<td>0.0</td>
<td>Zone level</td>
</tr>
<tr>
<td>ROOM_FL_THICK</td>
<td>Length</td>
<td>0.0</td>
<td>Zone subfloor thickness</td>
</tr>
<tr>
<td>ROOM_HEIGHT</td>
<td>Length</td>
<td>0.0</td>
<td>Zone height</td>
</tr>
<tr>
<td>ROOM_NET_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>Area of net polygon (with holes)</td>
</tr>
<tr>
<td>ROOM_NET_PERIMETER</td>
<td>Length</td>
<td>0.0</td>
<td>Perimeter of net polygon (with holes)</td>
</tr>
<tr>
<td>ROOM_WALL_EXTR_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>Reducing area by walls inside zone (not zone boundary type!)</td>
</tr>
<tr>
<td>ROOM_COLUMN_EXTR_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>Reducing area by columns inside zone (not zone boundary type!)</td>
</tr>
<tr>
<td>ROOM_FILL_EXTR_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>Reducing area by hatches inside zone (considering percentage!)</td>
</tr>
<tr>
<td>ROOM_LOW_EXTR_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>Reducing area by low parts (trimmed) (considering preferences!)</td>
</tr>
<tr>
<td>ROOM_TOTAL_EXTR_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>Sum of previous values (total extraction)</td>
</tr>
<tr>
<td>ROOM_REDUCED_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>ROOM_NET_AREA – ROOM_TOTAL_EXTR_AREA</td>
</tr>
<tr>
<td>ROOM_AREA_FACTOR</td>
<td>Real</td>
<td>0.0</td>
<td>1 – Reduced_by_in_dialog / 100</td>
</tr>
<tr>
<td>ROOM_CALC_AREA</td>
<td>Real</td>
<td>0.0</td>
<td>ROOM_REDUCED_AREA * ROOM_AREA_FACTOR</td>
</tr>
<tr>
<td>ROOM_VOLUME</td>
<td>Real</td>
<td>0.0</td>
<td>Calculated from trimmed room upon net polygon</td>
</tr>
<tr>
<td>ROOM_BOUNDARY_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of boundary side pages</td>
</tr>
<tr>
<td>ROOM_TOP_SURFACE</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of zone top</td>
</tr>
<tr>
<td>ROOM_BOT_SURFACE</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of zone bottom</td>
</tr>
<tr>
<td>ROOM_ROOF_TOP_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of zone top where trimmed by a Roof</td>
</tr>
<tr>
<td>ROOM_ROOF_BOT_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of zone bottom where trimmed by a Roof</td>
</tr>
<tr>
<td>ROOM_SLAB_TOP_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of zone top where trimmed by a Slab</td>
</tr>
<tr>
<td>ROOM_SLAB_BOT_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of zone bottom where trimmed by a Slab</td>
</tr>
<tr>
<td>ROOM_BEAM_TOP_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of zone top where trimmed by a Beam</td>
</tr>
<tr>
<td>ROOM_BEAM_BOT_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Surface of zone bottom where trimmed by a Beam</td>
</tr>
<tr>
<td>ROOM_WALL_IN_TOP_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Sum of top surfaces of wall insets (or recess or niche)</td>
</tr>
<tr>
<td>ROOM_WALL_IN_BACK_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Sum of back surfaces of wall insets (facing to window)</td>
</tr>
<tr>
<td>ROOM_WALL_IN_SIDE_SURF</td>
<td>Real</td>
<td>0.0</td>
<td>Sum of side surfaces of wall insets</td>
</tr>
<tr>
<td>ROOM_POLY_STATUS</td>
<td>Integer</td>
<td>0</td>
<td>0:manual, 1:Auto, 2:Auto-refline</td>
</tr>
</tbody>
</table>
