---
title: 'Reveal options: automatic or scripted'
old_url: https://gdl.graphisoft.com/tips-and-tricks/reveal-options-automatic-or-scripted/
wp_id: 2106
---

# Reveal options: automatic or scripted

When it comes to wall openings, reveal is always a question: is the automatic reveal option enough, provided by ARCHICAD, or is a GDL-scripted reveal needed instead?  
To help you decide whether you need more than the default reveal function, let’s take a look at the details.

### ARCHICAD reveal

Whenever a new door/window object is created under the right subtypes (most under Wall Opening will do), the default settings dialog comes with the All Parameters list, and the built-in Reveal options page:  
[![RevealOptions_default](../assets/img/RevealOptions_default.png)](../assets/img/RevealOptions_default.png "RevealOptions_default")

There is a fix named optional parameter to control the visibility and functioning of the Reveal and its parameters: **[ac_wido_hide_options](../docs/reference-guide/parameters-read-by-archicad.md#AC_WIDO_HIDE_OPTIONS_gdlglobal)**.  
If you do not need the built-in reveal, create an integer parameter with this name in your object (if the subtype doesn’t already contain it), and set its value to 2. This will hide the Reveal page and disable any automatically provided reveal function from your object.

The built-in reveal function comes with the direct acces to global variables (red) and another fix named parameter (green):  
[![RevealOptionsPage](../assets/img/RevealOptionsPage.png)](../assets/img/RevealOptionsPage.png "RevealOptionsPage")

- [WIDO_HEAD_DEPTH](../docs/reference-guide/wall-door-window-and-wall-end-parameters.md#WIDO_HEAD_DEPTH_gdlglobal): the upper size of the reveal
- [WIDO_THRES_DEPTH](../docs/reference-guide/wall-door-window-and-wall-end-parameters.md#WIDO_THRES_DEPTH_gdlglobal): the bottom size of the reveal
- [WIDO_RIGHT_JAMB](../docs/reference-guide/wall-door-window-and-wall-end-parameters.md#WIDO_RIGHT_JAMB_gdlglobal): the right-side size of the reveal
- [WIDO_LEFT_JAMB](../docs/reference-guide/wall-door-window-and-wall-end-parameters.md#WIDO_LEFT_JAMB_gdlglobal): the left-side size of the reveal
- [ac_wido_sill](../docs/reference-guide/parameters-read-by-archicad.md#AC_WIDO_SILL_gdlglobal): the generic sill depth, calculated always from the face of the wall. If it’s added to the object’s parameter list, values and ranges can be assigned to it. The value in the purple rectangle is calculated from it, regarding the set basepoint for the calculated reveal dimension (wall face-wall core).

If you set these values on the Reveal page, the door/window object automatically displays the reveals in 2D and 3D. The built-in reveal doesn’t support profiled walls with partial structure display.  
However, in 2D the wall lines are missing. To make them visible, use the **AC_WallContours** fix named integer parameter with any of the following options (default is 0, no lines):

- **1**: draw all lines of the wallhole
- **2**: draw only the siding lines of the wallhole
- **3**: draw only the lines on the faces of the wall

[![RevealOptions_wallcont](../assets/img/RevealOptions_wallcont-1024x326.png)](../assets/img/RevealOptions_wallcont.png "RevealOptions_wallcont")

***Note**: if the script contains any wallpart-redraw related commands (WALLLINE2, WALLARC2, etc.), or any custom wall cuts (WALLNICHE, WALLHOLE, WALLHOLE2 etc.) the build-in reveal option automatically disables in the corresponding model space.*

### GDL scripted reveal

*Example opening object with simple reveal can be downloaded [here](../assets/files/Examples/Tips-Tricks/Opening with scripted reveal AC19.gsm).*

If the standard rectangular reveal described above is not enough, or you want to take care of it yourself, scripting your own custom wallcuts and wallparts is the way to go.  
There are special related commands to deal with the cuts in 3D and representing them in 2D:

- [WALLHOLE, [WALLNICHE](../docs/reference-guide/doors-and-windows.md#WALLNICHE_gdlcommand) for 3D](../docs/reference-guide/doors-and-windows.md#WALLHOLE_gdlcommand)
- [WALLHOLE2, [WALLNICHE2](../docs/reference-guide/doors-and-windows.md#WALLNICHE2_gdlcommand) for 2D](../docs/reference-guide/doors-and-windows.md#WALLHOLE2_gdlcommand)

The WALLHOLE2 command creates a cover polygon, omitting the wall part underneath. This polygon has no contour options, so the wall contours have to be created separately with [WALLLINE2](../docs/reference-guide/doors-and-windows.md#WALLLINE2_gdlcommand) and [WALLARC2](../docs/reference-guide/doors-and-windows.md#WALLARC2_gdlcommand) commands.

To extend the wallparts into the cover poly, use the [WALLBLOCK2](../docs/reference-guide/doors-and-windows.md#WALLBLOCK2_gdlcommand): the cover polygon of WALLHOLE2 has no effect on wall-parts redrawn with this function.  
***Note**: scripted wall-parts are highlighted with the wall, not the containing opening.*

Interesting thing about wallniche: the cut has a direction. See the example object and the following figure:  
[![RevealOptions_cuttingNiche](../assets/img/RevealOptions_cuttingNiche.png)](../assets/img/RevealOptions_cuttingNiche.png "RevealOptions_cuttingNiche")

Example in 3D:

```

! ================================================================================
! Input parameters:
! revealWidthLeft (Length): the dimension of the left reveal
! revealWidthRight (Length): the dimension of the right reveal
! revealWidthBottom (Length): the dimension of the bottom reveal
! revealWidthTop (Length): the dimension of the top reveal
! ================================================================================

! --------------------------------------------------------------------------------
! Counteract FLIP function, keep reveal on the original side of the wall
! --------------------------------------------------------------------------------
if WIDO_REVEAL_SIDE then
	addz WIDO_FRAME_THICKNESS
else
	mulz -1
endif

! --------------------------------------------------------------------------------
! Reveal is made of 2 cuts
! --------------------------------------------------------------------------------

! First cut: the smaller hole facing reveal side
wallniche 4, 1, 1+2,
		0, 0, 1, 1,
		-A/2 + revealWidthLeft,	revealWidthBottom,	31,
		-A/2 + revealWidthLeft,	B - revealWidthTop,	31,
		A/2 - revealWidthRight,	B - revealWidthTop,	31,
		A/2 - revealWidthRight,	revealWidthBottom,	31

! Second cut: the greater hole facing the opposite side.
wallniche 4, 1, 1+2,
		0,	0, -1, 1,
		-A/2,	0,	31,
		-A/2,	B,	31,
		A/2,	B,	31,
		A/2,	0,	31

del 1
```

This is a simple rectangular reveal cut example, but using the extended function of the commands, it’s possible to create custom shaped reveals for your doors and windows.
