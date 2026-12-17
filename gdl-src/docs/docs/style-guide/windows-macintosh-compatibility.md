---
title: Windows-Macintosh compatibility
old_url: https://gdl.graphisoft.com/gdl-style-guide/windows-macintosh-compatibility/
wp_id: 1239
---

# Windows-Macintosh compatibility

Though GDL objects and libraries are considered by GRAPHISOFT as platform independent, the following difficulties occur when objects are manually moved from Windows to a Macintosh:

- Windows fonts will be replaced by the default Macintosh font in objects and list templates and vice-versa.
- Text type listing files (listset.txt, listkey.txt, list templates, etc.) could lose line breaks, therefore listing won’t work (non-utf-8 coded texts, in general)

#### Changing platform with binary libraries

To avoid the above problems, save a .pla archive file of your library on the first platform, then extract it on the second. This way the non-utf-8 files will be converted correctly as well.

#### HDPI image support in GDL

Starting from Archicad 21 real HDPI support is available for OS X devices. To provide this feature, scalable vector graphics (.svg) source images are used to create multi-representation .tif images, containing versions of the same graphic at different resolutions. Archicad decides at runtime which image resolution is the best for the current display device from the available set of 100%, 150%, and 200%. On Windows platform 100% is the default resolution. However, images created from .svg files have a slightly different look on Windows platform as well.

This option is only available via the LP_XMLConverter tool. The .svg source image files are automatically converted to .tif images during library conversion. Archicad cannot handle .svg images, so make sure the image name reference strings in scripts omit the .svg extension.

Always test vector images in all resolutions (the .tif images can be checked by any image editor, resolution-by-resolution) to avoid blurry images after scaling (use lines aligned to full pixels in the source .svg as much as possible. Same recommendation as for .png images.)

The syntax requirements of any .svg **built-in image** (where the image is compiled into the binary library part itself) in GDLPict, Picture, InfoPict .xml sections are the following:

- MIME attribute is “image/svg”. In case the MIME-type and the source image extension is different, the conversion ends with a warning (MIME is “image/svg”, but the image file’s extension is not svg)
- SectionFlags attribute is “1”. This flag triggers the .tif conversion. If the image is an .svg and the flag is different, a warning is displayed during conversion (SectionFlags should be “1” in case of an svg image).

The rest of the image reference in GDLPict, Picture, InfoPict .xml sections have not changed. Make sure to get the extension of the source image right in the path.

**Non-built-in** (aka. external) images, which are directly referred by their name in the object scripts are handled by the LP_XMLConverter tool as well:

- The .svg image should be part of the library source, but not in the folder of built-in images (xml source), outside folders containing libpartdata.xml (hsf source).
- The conversion creates the .tif counterparts of the .svg source images to the exact same location. The .svg source images are also copied to the binary library to a separate folder (external images to source_svg, built-in images to  <libpartname>_svg_source), to support the source to .gsm to source comparison workflow. This extra folder can be avoided by the -excludesvg option of the LP_XMLConverter tool. Any kind of .svg to .tif conversion failure results in a warning or an error during library builds.

Any kind of .svg to .tiff conversion failure results in a warning or an error during library builds.

For tutorials and examples on the subject and the LP_XMLConverter tool, check out [the GDL Center Tips and Tricks](../../tips-and-tricks/how-to-use-the-lp_xmlconverter-tool.md) guides.

#### Dark mode UI support in GDL

Starting from Archicad 29, dark appearance is available for OS X devices. It is not simply the color inversion of the light apperance, so the library has to provide images for both modes. If there is a pair of `<image>` and `<image>_dark` images loaded, Archicad automatically selects the one for the active mode. Nothing has to be (nor can be) specified in GDL code. Images not targeted to appear on the user interface (textures, [PICTURE](../reference-guide/elements-for-visualization.md#PICTURE_gdlcommand), [PICTURE2](../reference-guide/drawing-elements.md#PICTURE2_gdlcommand)) are not subject to light/dark appearance.

LP_XMLConverter automatically creates light and dark .tif images from .svg files in source code. `_dark` is appended to the filename of the dark version. Color conversion of the .svg is done with the help of a predefined color table. Colors not specified in the table are unchanged.

```
original     dark       original     dark       original     dark       original     dark
#06A647    #0CCA59      #686868    #B1B1B5      #C8C8C8    #373737      #E5F3FF    #1A0C00
#14FF73    #8DFFBB      #92989B    #5D5856      #CCCCCC    #333333      #ECECEC    #424242
#262626    #E0E0E0      #94A1AE    #44586C      #D0D0D0    #4B4B4B      #FAFAFA    #424242
#263238    #D9CDC7      #999999    #666666      #DEDEDE    #323232      #FF4114    #FF4114
#404040    #BFBFBF      #B8D8FF    #297FFF      #E4E9EF    #414241      #FFFFFF    #424242
#55677A    #909EB2      #BFBFBF    #404040
```

For bitmaps, the library author has to include dark versions of the image. Built-in images’ dark version has to be in images_dark folder in the source (next to the `images` folder) with the same filename as the light one. They don’t have to be referenced in libpartdata.xml. External images should have a `_dark` filename suffix, their path is not relevant.
