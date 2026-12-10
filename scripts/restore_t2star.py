"""Write a tpl-WHS T2star image with the values of the Waxholm Space T2* template.

The Waxholm Space rat template is distributed on NITRC as WHS_SD_rat_T2star_v1.01.nii.gz
(float32, 512 x 1024 x 512 voxels of 0.0390625 mm). The res-1 T2star of TemplateFlow, on the
same grid, held its values cut to int16 without rounding (trunc), and res-2 (0.1 mm) held a
trilinear sample of it at the res-2 voxel centres, also truncated.

This script keeps the TemplateFlow file's header, with the datatype set to float32 and the sform
and qform codes to 5 (template), and writes:
- on the grid of the NITRC file (res-1): its voxel bytes, unchanged;
- on another grid (res-2): the NITRC values sampled by trilinear interpolation at each voxel
  centre, as float32 (every centre must lie inside the NITRC grid).
The NITRC file must be little-endian float32 without scaling (scl_slope 1, scl_inter 0).

Usage: python restore_t2star.py NITRC_FILE TEMPLATEFLOW_FILE OUT_FILE
"""

import gzip
import struct
import sys

import numpy as np

src, current, out = sys.argv[1:4]


def read(path):
    with gzip.open(path, 'rb') as f:
        raw = f.read()
    if struct.unpack('<i', raw[:4])[0] != 348 or raw[344:348] != b'n+1\0':
        raise SystemExit(f'{path}: not a little-endian single-file NIfTI-1 image')
    dim = struct.unpack('<8h', raw[40:56])
    shape = dim[1 : 1 + dim[0]]
    srow = np.array(struct.unpack('<12f', raw[280:328]), dtype=np.float64).reshape(3, 4)
    affine = np.vstack([srow, [0, 0, 0, 1]])
    return raw, int(struct.unpack('<f', raw[108:112])[0]), shape, affine


up_raw, up_offset, up_shape, up_affine = read(src)
raw, offset, shape, affine = read(current)
if struct.unpack('<hh', up_raw[70:74]) != (16, 32) or struct.unpack('<ff', up_raw[112:120]) != (
    1.0,
    0.0,
):
    raise SystemExit(f'{src}: expected float32 with scl_slope 1 and scl_inter 0')
if len(up_raw) - up_offset != 4 * int(np.prod(up_shape)):
    raise SystemExit(f'{src}: voxel data size does not match its dimensions')

if shape == up_shape and np.array_equal(affine, up_affine):
    data = up_raw[up_offset:]
else:
    from scipy import ndimage

    values = np.frombuffer(up_raw, dtype='<f4', offset=up_offset).reshape(up_shape, order='F')
    vox = np.linalg.inv(up_affine) @ affine  # TemplateFlow voxel -> NITRC voxel
    corners = np.array(np.meshgrid(*[[0, n - 1] for n in shape], indexing='ij')).reshape(3, -1)
    mapped = vox[:3, :3] @ corners + vox[:3, 3:]
    if mapped.min() < 0 or (mapped.max(axis=1) > np.array(up_shape) - 1).any():
        raise SystemExit(f'{current}: voxel centres outside the grid of {src}')
    sampled = ndimage.affine_transform(
        values, vox[:3, :3], offset=vox[:3, 3], output_shape=shape, order=1, output=np.float32
    )
    data = sampled.astype('<f4').tobytes(order='F')

header = bytearray(raw[:offset])
header[70:74] = struct.pack('<hh', 16, 32)
header[112:120] = struct.pack('<ff', 1.0, 0.0)
header[252:256] = struct.pack('<hh', 5, 5)
with open(out, 'wb') as f, gzip.GzipFile(filename='', mode='wb', fileobj=f, mtime=0) as g:
    g.write(bytes(header) + data)
