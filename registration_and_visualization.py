#!/usr/bin/env python3
"""
registration_and_visualization.py
Performs 3D medical image registration using SimpleITK and visualizes the result using PyVista.
"""

import os
import argparse
import numpy as np
import nibabel as nib
import SimpleITK as sitk
import pyvista as pv


def load_nifti_as_sitk(path):
    nii = nib.load(path)
    data = nii.get_fdata().astype(np.float32)
    sitk_img = sitk.GetImageFromArray(data)
    return nii, sitk_img


def perform_registration(fixed_sitk, moving_sitk):
    registration_method = sitk.ImageRegistrationMethod()
    registration_method.SetMetricAsCorrelation()
    registration_method.SetOptimizerAsRegularStepGradientDescent(
        learningRate=2.0, minStep=1e-4, numberOfIterations=500
    )
    registration_method.SetInitialTransform(sitk.TranslationTransform(fixed_sitk.GetDimension()))
    registration_method.SetInterpolator(sitk.sitkLinear)

    transform = registration_method.Execute(fixed_sitk, moving_sitk)
    return transform


def resample_image(moving_sitk, fixed_sitk, transform):
    resampled = sitk.Resample(
        moving_sitk,
        fixed_sitk,
        transform,
        sitk.sitkLinear,
        0.0,
        moving_sitk.GetPixelID()
    )
    return resampled


def visualize_volumes(fixed_np, moving_np):
    pv.set_plot_theme("document")
    p = pv.Plotter()

    fixed_mesh = pv.wrap(fixed_np)
    moving_mesh = pv.wrap(moving_np)

    p.add_volume(fixed_mesh, cmap="bone", opacity="sigmoid_5", name="Fixed Volume")
    p.add_volume(moving_mesh, cmap="cool", opacity="sigmoid_5", name="Registered Moving Volume")

    p.show()


def main(args):
    print("Loading volumes...")
    fixed_nii, fixed_sitk = load_nifti_as_sitk(args.fixed)
    moving_nii, moving_sitk = load_nifti_as_sitk(args.moving)

    print("Performing registration...")
    transform = perform_registration(fixed_sitk, moving_sitk)

    print("Resampling moving image...")
    resampled = resample_image(moving_sitk, fixed_sitk, transform)

    print("Saving result...")
    resampled_np = sitk.GetArrayFromImage(resampled)
    output_nii = nib.Nifti1Image(resampled_np, affine=fixed_nii.affine)
    nib.save(output_nii, args.output)

    print(f"Saved registered image to: {args.output}")

    print("Launching 3D visualization...")
    visualize_volumes(fixed_nii.get_fdata(), resampled_np)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="3D MRI Registration & Visualization")
    parser.add_argument("--fixed", type=str, required=True, help="Path to fixed volume (.nii or .nii.gz)")
    parser.add_argument("--moving", type=str, required=True, help="Path to moving volume (.nii or .nii.gz)")
    parser.add_argument("--output", type=str, default="registered_output.nii.gz", help="Output path for registered volume")

    args = parser.parse_args()
    main(args)
