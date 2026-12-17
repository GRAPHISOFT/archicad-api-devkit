---
title: "Point Clouds"
docbook_id: PointClouds_section
---

# Point Clouds

<a id="POINTCLOUD_gdlcommand"></a>

## POINTCLOUD

```
POINTCLOUD "data_file_name"
```

Generates a point cloud in the 3D model. A point cloud is a set of 3D points with color and other possible metadata stored per each point.

<code><b>data&#95;file&#95;name: </b></code>the name of the loaded library part containing the point cloud data. Must be a string expression.

Point clouds are not displayed by the Internal 3D Engine. The 2D is projected, using cutplanes to filter the unnecessary points.
