---
title: "Opening symbol parameters"
docbook_id: id8316
---

# Opening symbol parameters

<a id="OPENING_SYMBOL_DISPLAY_gdlglobal"></a>

<table>
<tr><td><b>OPENING_SYMBOL_DISPLAY</b></td><td>integer, visibility of the opening symbol according to the Floor Plan Cut Plane (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>1</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
<p>
                            1 - visible, 2 - hidden, 3 - overhead
                        </p>
</td></tr>
</table>

<a id="OPENING_SYMBOL_GEOMETRY_gdlglobal"></a>

<table>
<tr><td><b>OPENING_SYMBOL_GEOMETRY</b></td><td>dictionary, contains the geometry of the symbol (view dependent, do not use in parameter/property scripts)</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_ErrorIcon.svg"/></div><div>Default</div><div>{}</div></div></div></td></tr>
<tr><td colspan="2">
<p>
<span>Compatibility: introduced in Archicad 23.</span>
</p>
<div><ul><li><p>
<code>.boundingBox2D{}</code>: (dictionary) bounding box definition of the opening polygon, always aligned with the opening symbol coordinate system.
                                </p></li><li><p>
<code>.boundingBox2D.xmin</code>
</p></li><li><p>
<code>.boundingBox2D.xmax</code>
</p></li><li><p>
<code>.boundingBox2D.ymin</code>
</p></li><li><p>
<code>.boundingBox2D.ymax</code>
</p></li><li><p>
<code>.polygon2D{}</code>: (dictionary) projected polygon of the opening cut by the geometry of the parent element
                                </p></li><li><p>
<code>.polygon2D.isClosed</code>: (boolean) always 1 in case of a polygon (0 - reserved for future developments)
                                </p></li><li><p>
<code>.polygon2D.contour{}</code>: (dictionary) contains data of the polygon contour. The default polygon corresponds to the rectangle in .boundingBox2D{}
                                </p></li><li><p>
<code>.polygon2D.contour.edges[n]</code>: (array) contains an embedded dictionary for each edge of the polygon
                                </p></li><li><p>
<code>.polygon2D.contour.edges[n].type</code>: (integer) 0 - straight, 1 - curved (circular arc)
                                </p></li><li><p>
<code>.polygon2D.contour.edges[n].begPoint{}</code>: (dictionary) an embedded dictionary for the coordinates of the beginning point of the edge
                                </p></li><li><p>
<code>.polygon2D.contour.edges[n].arcAngle</code>: (angle) central angle of the edge curve, positive counter-clockwise, negative clockwise (not set for straight edges)
                                </p></li><li><p>
<code>.polygon2D.holes[m]</code>: (array) contains data of inner holes, similar to .contour, only set when holes exist
                                </p></li></ul></div>
</td></tr>
</table>

```
OPENING_SYMBOL_GEOMETRY: {
                "boundingBox2D": {
                        "xmin": 0,
                        "xmax": 1,
                        "ymin": 0,
                        "ymax": 1
                },
                "polygon2D": {
                        "isClosed": 1,
                        "contour": {
                                "edges": [
                                        {
                                                "type": 1,
                                                "begPoint": {
                                                        "x": 1,
                                                        "y": 0.5
                                                },
                                                "arcAngle": 90
                                        },
                                        {
                                                "type": 1,
                                                "begPoint": {
                                                        "x": 0.5,
                                                        "y": 1
                                                },
                                                "arcAngle": 90
                                        },
                                        {
                                                "type": 1,
                                                "begPoint": {
                                                        "x": 0,
                                                        "y": 0.5
                                                },
                                                "arcAngle": 90
                                        },
            
```

```
                                        {
                                                "type": 1,
                                                "begPoint": {
                                                        "x": 0.5,
                                                        "y": 0
                                                },
                                                "arcAngle": 90
                                        }
                                ]
                        },
                    "holes": {
                                "edges": [
                                        {
                                                "type": 0,
                                                "begPoint": {
                                                        "x": 0.4,
                                                        "y": 0.4
                                                },
                                        },
                                        {
                                                "type": 0,
                                                "begPoint": {
                                                        "x": 0.4,
                                                        "y": 0.6
                                                },
                                        },
                                        {
                                                "type": 0,
                                                "begPoint": {
                                                        "x": 0.6,
                                                        "y": 0.6
                                                },
                                        },
            
```

```
                                        {
                                                "type": 0,
                                                "begPoint": {
                                                        "x": 0.6,
                                                        "y": 0.4
                                                },
                                        }
                                ]
                        }
                }
             
```
