# Waxholm Space atlas of the Sprague Dawley rat brain

The Waxholm Space (WHS) reference of the rat brain: MRI of the brain of a single adult male Sprague
Dawley rat, scanned ex vivo in its skull at the Duke Center for In Vivo Microscopy, on which the WHS
rat brain atlas is delineated (Papp et al., 2014). The atlas team, at the Neural Systems Laboratory
of the University of Oslo, distributes the images and every version of the atlas in their NITRC
project https://www.nitrc.org/projects/whs-sd-atlas/. TemplateFlow holds the T2*-weighted image, at
its original 39 μm and at 0.1 mm, version 3 of the atlas (Osen et al., 2019), and brain masks and
tissue images. TemplateFlow's RESILIENT templates were registered to this reference to carry the
atlas's tissue classes to them (MacNicol et al., 2022); its other rat template, Fischer344, is
independent of it.

## Participants

One animal: an adult male Sprague Dawley rat (Charles River), 80 days old and weighing 397.6 g (Papp
et al., 2014). It was perfused through the heart with saline and ProHance, a gadolinium contrast
agent, then with ProHance in buffered formalin, to "increase MRI signal to noise ratio while
preserving the tissue". The Duke University Institutional Animal Care and Use Committee approved the
procedures.

The specimen was scanned on a 7 T small-animal system (Magnex Scientific) in a 30 mm solenoid coil.
The T2*-weighted image is a 3D gradient echo: TR 50 ms, TE 8.3 ms, two excitations, flip angle 60°,
matrix 1024 × 512 × 512 over 40 × 20 × 20 mm, 39 μm isotropic. Diffusion-weighted
images (78 μm), which TemplateFlow does not hold, were acquired in the same session.

## Methods

The reference is one specimen, not an average. After reconstruction, every volume was registered to
the T2-weighted b0 image with a 9-parameter affine transform of ANTs, to correct the linear part of
eddy-current distortions, and the diffusion images were resampled without interpolation to the
39 μm voxels of the T2*-weighted image. A brain mask was made by thresholding the diffusion-weighted
volume (Papp et al., 2014).

Waxholm Space, developed for the rodent brain by the INCF Digital Atlasing Task Force, "employs a
continuous three-dimensional Cartesian coordinate system, with its origin set at the decussation of
the anterior commissure". It is defined in the flat skull position, from which the reference
deviates by 4°; Papp et al. (2014) also located bregma and lambda in the reference. Version 1.01 of
the images (Papp et al., 2015) turned every volume from the orientation of the acquisition to RAS,
without changing the delineations, and wrote the metric coordinates of the WHS origin into the NIfTI
headers, so that coordinates read off the images are WHS coordinates in millimetres. TemplateFlow's
`res-1` grid is that of version 1.01.

## Atlases

Osen2019 is version 3 (v3.00, released in May 2019) of the WHS rat brain atlas, drawn by hand on the
reference from its MRI and diffusion contrast. It builds on the 76 structures of version 1 (Papp et
al., 2014) and the hippocampal region of version 2 (Kjonigsen et al., 2015), adding 40 structures of
the auditory system and revising 10, "altogether 118 anatomical delineations" (Osen et al., 2019).
The atlas team has since released v3.01 (October 2021), which sets to 0 the 165 voxels of label 44,
presumably a remnant of the "inner ear" of version 2, which TemplateFlow keeps, and version 4
(Kleven et al., 2023), with 222 structures. TemplateFlow keeps v3.00; version 4 is to come as a
separate atlas. [docs/atlases/Osen2019.md](docs/atlases/Osen2019.md) describes how it was made and
its files.

## Files

The `res-1` images come from the atlas team's NITRC project, on the grid of version 1.01: the
T2*-weighted image (`WHS_SD_rat_T2star_v1.01.nii.gz`), the atlas (`WHS_SD_rat_atlas_v3.nii.gz`) and
the brain mask of version 2 (`WHS_SD_v2_brainmask_bin.nii.gz`); the others are not files of the
NITRC project. Oscar Esteban added them, with the `res-2` files at 0.1 mm, on 2020-03-03 (tpl-WHS
commits a5727cb and 011e9a4). Three brain masks were added then:

- `desc-v2brain_mask` (formerly `atlas-v3_desc-brain`) equals `WHS_SD_v2_brainmask_bin` in every
  voxel. It holds the same voxels as the non-zero part of the authors' v1.01 brain mask, so it is
  presumably the thresholded diffusion mask of Papp et al. (2014); it was not made from version 3.
- `atlas-Osen2019_desc-brain_mask` (formerly `atlas-v3_desc-origBrain`) was made from the labels of
  version 3: it holds at least 87% of the voxels of 103 structures and at most 0.03% of 16 others
  (the nerves, the spinal cord, the inner ear, a few tracts, the periventricular gray and the
  central canal), and lies within the union of the 103 with its holes filled. The exact steps are
  not recorded.
- `desc-brain_mask` contains all of the `atlas-Osen2019` mask, with the same extent, plus 2,550,120
  voxels: parts of structures that mask leaves out (descending corticofugal pathways, periventricular
  gray, optic tract and chiasm) and voxels with no label. How it was made is not recorded.

The three `res-2` brain masks are the `res-1` masks resampled to 0.1 mm, by a method that was not
recorded (they agree with nearest-neighbour or linear resampling in 99.5% to 99.97% of voxels). On
2020-05-12 Oscar Esteban added, for nirodents, "a registration mask, by heavily dilating the
original brain mask" and "a probabilistic brain mask to allow better brain extraction"
(nipreps/nirodents#30). Both follow the `res-2` `desc-brain_mask` (the first contains it, the second
is 0.96 to 1 inside it), but the dilation and smoothing are not recorded. The brain extraction of
nirodents (https://github.com/nipreps/nirodents) asks TemplateFlow, with no atlas, for the
`desc-brain` `probseg` (or else the `desc-brain` `mask`) and the `desc-BrainCerebellumExtraction`
`mask`. In TemplateFlow 2.0 the masks keep their names and the probseg becomes
`label-brain_probseg`, which client 26.0 still returns for the old query, with a FutureWarning
(clients 25.x read the old names). Its registration target is the image of the suffix the user
passes, `T2star` for WHS: client 26.0 returns `T2starw` for it, with the same warning.

`res-2_desc-tissues_dseg` (formerly `atlas-v3_dseg`, although it is not the atlas) is a tissue image
made from version 3: its structures in the classes of RESILIENT's tissue labels, 1 gray matter, 2
white matter and 3 CSF. It is not RESILIENT's image: those labels cover the forebrain and midbrain,
while this one also labels the cerebellum and brainstem (1) and the fourth ventricle (3). Its class
list is not recorded; a class per structure of version 3 reproduces 99.4% of its voxels. The `res-1`
`desc-cerebrum` images hold RESILIENT's region lists instead, from Eilidh MacNicol's
`scripts/cerebrum_dseg.py` (February 2020), from the forebrain and midbrain: 46 gray matter
structures (1), and 22 white matter structures and the ventricular system (2; the script would give
the ventricles 3).

In December 2026 (see `CHANGES`), the two T2*-weighted images were written again, as float32, with
the values of `WHS_SD_rat_T2star_v1.01.nii.gz` (10.2 to 32,766): `res-1` voxel for voxel, `res-2` as
its trilinear sample at the centres of the 0.1 mm voxels (`scripts/restore_t2star.py`). The copies
of 2020 held those values cut to int16 without rounding. TemplateFlow 2.0 names the two images
`T2starw` (formerly `T2star`, which BIDS 1.11 replaces with `T2starw` or `T2starmap`). Every image
now carries NIfTI sform and qform codes 5 (template) instead of 4 (MNI152)
(`scripts/set_xform_codes.py`); the other images keep their data.

| Files | Content |
|---|---|
| `res-1` `T2starw` | The T2*-weighted reference, at 0.039 mm (512 × 1024 × 512 voxels) |
| `res-2` `T2starw` | The same at 0.1 mm (200 × 400 × 200 voxels), made by TemplateFlow |
| `res-{1,2}` `desc-v2brain_mask` | Brain mask of atlas version 2 |
| `atlas-Osen2019` `res-{1,2}` `desc-brain_mask` | Brain mask made from the atlas labels |
| `res-{1,2}` `desc-brain_mask` | Brain mask larger than the `atlas-Osen2019` one (above) |
| `res-2` `desc-BrainCerebellumExtraction_mask`, `label-brain_probseg` | Registration mask and probabilistic brain mask, for brain extraction |
| `res-2` `desc-tissues_dseg` | Tissue image: 1 GM, 2 WM, 3 CSF (`tpl-WHS_desc-tissues_dseg.tsv`) |
| `atlas-Osen2019` `res-1` `dseg`, `desc-cerebrum_dseg`, `desc-cerebrum_mask` | The atlas, and its forebrain and midbrain classes (above) |

## License

The template and its atlas are distributed under CC BY 4.0 (`CC-BY-4.0`, in `LICENSE`): "The atlas
is shared under the CC BY 4.0 licence", says the NITRC project's page. That page gave CC BY-NC-SA
4.0 in 2019 and 2020, when TemplateFlow copied the files, and CC BY-SA 4.0 in January 2022; the
release notes of v4.01 and the link of the citation page still give CC BY-SA 4.0. Before
TemplateFlow 2.0, TemplateFlow gave the license as "CC-by-nc-sa-4.0 International", with the text of
CC BY-NC-SA 4.0. The atlas team asks users to name the atlas by its RRID (SCR_017124) and version,
and to cite Kleven et al. (2023) with the publication of the version they use.

## References

- Kjonigsen LJ, Lillehaug S, Bjaalie JG, Witter MP, Leergaard TB (2015). Waxholm Space atlas of the
  rat brain hippocampal region: Three-dimensional delineations based on magnetic resonance and
  diffusion tensor imaging. NeuroImage 108:441-449. https://doi.org/10.1016/j.neuroimage.2014.12.080
- Kleven H, Bjerke IE, Clascá F, Groenewegen HJ, Bjaalie JG, Leergaard TB (2023). Waxholm Space
  atlas of the rat brain: a 3D atlas supporting data analysis and integration. Nat Methods
  20(11):1822-1829. https://doi.org/10.1038/s41592-023-02034-3
- MacNicol E, Wright P, Kim E, Brusini I, Esteban O, Simmons C, Turkheimer FE, Cash D (2022).
  Age-Specific Adult Rat Brain MRI Templates and Tissue Probability Maps. Front Neuroinform
  15:669049. https://doi.org/10.3389/fninf.2021.669049
- Osen KK, Imad J, Wennberg AE, Papp EA, Leergaard TB (2019). Waxholm Space atlas of the rat brain
  auditory system: Three-dimensional delineations based on structural and diffusion tensor magnetic
  resonance imaging. NeuroImage 199:38-56. https://doi.org/10.1016/j.neuroimage.2019.05.016
- Papp EA, Leergaard TB, Calabrese E, Johnson GA, Bjaalie JG (2014). Waxholm Space atlas of the
  Sprague Dawley rat brain. NeuroImage 97:374-386. https://doi.org/10.1016/j.neuroimage.2014.04.001
- Papp EA, Leergaard TB, Calabrese E, Johnson GA, Bjaalie JG (2015). Addendum to "Waxholm Space atlas
  of the Sprague Dawley rat brain" [NeuroImage 97 (2014) 374-386]. NeuroImage 105:561-562.
  https://doi.org/10.1016/j.neuroimage.2014.10.017
