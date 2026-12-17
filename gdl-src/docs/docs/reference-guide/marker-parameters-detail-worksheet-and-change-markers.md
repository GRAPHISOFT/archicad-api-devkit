---
title: "Marker parameters (Detail, Worksheet and Change Markers)"
docbook_id: id8482
---

# Marker parameters (Detail, Worksheet and Change Markers)

<a id="MARKER_HEAD_ROT_MODE_gdlglobal"></a>

<table>
<tr><td><b>MARKER_HEAD_ROT_MODE</b></td><td>integer type global, set according to function "Marker Angle: Fixed Angle to Screen/Fixed Angle to Model" on Marker panel of the Settings Dialog</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>1</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            can be used to react to marker head rotation settings of Archicad on GDL symbol side
                        </p>
<p>
                            1 - Fixed Angle to Screen, 2 - Fixed Angle to Model
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
</td></tr>
</table>

<a id="MARKER_HEAD_ANGLE_gdlglobal"></a>

<table>
<tr><td><b>MARKER_HEAD_ANGLE</b></td><td>angle type global, set by the user on Marker panel of the Settings Dialog</td></tr>
<tr colspan="2"><td colspan="2"><div><div><div>2D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>3D</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>UI</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Parameter</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Property</div><div><img alt="" src="../../../assets/gdl-img/GDL_CheckIcon.svg"/></div><div>Default</div><div>0</div></div></div></td></tr>
<tr><td colspan="2">
<p>
                            marker head symbol rotation data for GDL symbol part of the marker 
                        </p>
<p>
<span>Compatibility: introduced in Archicad 22.</span>
</p>
<p>
                            In Detail/Worksheet marker objects, SYMB_ROTANGLE value stays compatible with this new angle data:
                        </p>
<div><ul><li><p>
                                    "Fixed Angle to Screen" mode: 1 - SYMB_ROTANGLE is the opposite of view rotation angle
                                </p></li><li><p>
                                    "Fixed Angle to Model" mode: 2 - SYMB_ROTANGLE equals MARKER_HEAD_ANGLE
                                </p></li></ul></div>
<p>
                            In Change marker objects, SYMB_ROTANGLE value stays 0 as before in all cases.
                        </p>
</td></tr>
</table>
