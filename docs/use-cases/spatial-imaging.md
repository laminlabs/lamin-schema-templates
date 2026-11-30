# Spatial imaging

**Which specimen and tissue section produced this image, and can its segmentation mask be overlaid correctly?** Reuse a Minimal LIMS sample as the specimen identity. Add records for the physical section and slide, then link each acquisition to its source material and image artifacts. [Minimal LIMS](minimal-lims.md)

## Entities and relationships

| Entity | What the plan would define or reuse | Meaning in the starter |
| --- | --- | --- |
| **Samples** | Import the existing `sample` link. | One registered biological specimen can provide many tissue sections. |
| **Slides** | A sheet indexed by `slide_id`, usually the slide barcode. | One physical slide. It can carry several sections. |
| **Sections** | A sheet indexed by `section_id`, with required links to one sample and one slide. Allow section order and position on the slide. | One mounted piece of tissue. Two sections from one sample keep distinct identities even if mounted on the same slide. |
| **Acquisitions** | A sheet indexed by `acquisition_id`, with a section link, imaging modality, and a coordinate frame identifier. Export a typed `acquisition` link for files. | One acquisition of one section in the starter. Rescanning creates another acquisition. Record axis order, coordinate units, and pixel spacing when physical distances will be used. |
| **Images and masks** | Reuse native **Artifact** and **Run**. Define artifact annotations for acquisition, image role (for example, raw image or mask), and coordinate frame. | Register image files and mask files as artifacts. The segmentation run takes the source image as input, preserving the link back to the exact image version. |

## Modeling options

- **Flat image catalog.** A sample link on each image is enough for customers receiving one image per specimen. Use sections and slides when serial sections, multiple mounts, or rescans need to be distinguished.
- **Whole-slide scans.** If one scan covers several sections, link the acquisition to the slide and add **Regions** with section links and geometries in slide coordinates. One image can then be found from every section it contains.
- **Separate files or a spatial dataset.** OME-TIFF images and individual masks work as separate artifacts. A SpatialData artifact can group images, labels, shapes, and coordinate transformations for a curated dataset. Keep the same specimen and acquisition links in either layout. [Lamin spatial data example](https://docs.lamin.ai/spatial)
- **Registration between frames.** A mask computed on a cropped or downsampled image needs a mapping back to its source. Store source and target frames, axis conventions, units, and the transformation with the data. The loader should check spatial dimensions and the pixel-to-frame mapping before labeling a mask as same-grid.

## Example load

Load two sections of specimen `S-001` on slide `SL-01`, with one acquisition per section. Register a raw image and a same-grid mask for the first acquisition. A specimen lookup should find both acquisitions and trace the mask to the first image. Shift the mask origin by one pixel while keeping its dimensions and axis order identical. The overlay check should flag the offset.
