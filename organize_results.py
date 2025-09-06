#!/usr/bin/env python3
"""
Script to help organize LanPaint results for GitHub README
This script copies your ComfyUI output images to a results folder
and generates markdown tables for the README
"""

import os
import shutil
from pathlib import Path

def organize_results():
    """Organize ComfyUI output images into results folder"""
    
    # Create results directory
    results_dir = Path("results")
    results_dir.mkdir(exist_ok=True)
    
    # ComfyUI output directory
    comfyui_output = Path("ComfyUI/output")
    
    if not comfyui_output.exists():
        print("❌ ComfyUI output directory not found!")
        print("   Make sure ComfyUI is installed and you've run some workflows")
        return
    
    # Find all PNG files in ComfyUI output
    output_files = list(comfyui_output.glob("*.png"))
    
    if not output_files:
        print("❌ No output images found in ComfyUI/output")
        print("   Run some LanPaint workflows first to generate images")
        return
    
    print(f"📁 Found {len(output_files)} output images")
    
    # Copy files to results directory
    copied_files = []
    for i, file_path in enumerate(output_files, 1):
        # Create a descriptive name
        new_name = f"result_{i:02d}.png"
        dest_path = results_dir / new_name
        
        # Copy the file
        shutil.copy2(file_path, dest_path)
        copied_files.append((file_path.name, new_name))
        print(f"✅ Copied {file_path.name} → {new_name}")
    
    # Generate markdown table
    generate_markdown_table(copied_files)
    
    print(f"\n🎉 Successfully organized {len(copied_files)} results!")
    print("📝 Check the generated markdown table below:")
    print("   Copy it to your README.md file")

def generate_markdown_table(copied_files):
    """Generate markdown table for README"""
    
    print("\n" + "="*60)
    print("📋 MARKDOWN TABLE FOR README:")
    print("="*60)
    print()
    print("### My LanPaint Results")
    print()
    print("| # | Original Output | Description |")
    print("|---|----------------|-------------|")
    
    for i, (original_name, new_name) in enumerate(copied_files, 1):
        description = f"LanPaint result {i}"
        print(f"| {i} | ![Result {i}](results/{new_name}) | {description} |")
    
    print()
    print("### Before/After Comparison")
    print()
    print("| Example | Original | Mask | My Result |")
    print("|---------|----------|------|-----------|")
    print("| Example 1 | ![Original](examples/Example_1/Original_No_Mask.png) | ![Mask](examples/Example_1/Masked_Load_Me_in_Loader.png) | ![Result](results/result_01.png) |")
    print("| Example 8 | ![Original](examples/Example_8/Original_No_Mask.png) | ![Mask](examples/Example_8/Masked_Load_Me_in_Loader.png) | ![Result](results/result_02.png) |")
    print()
    print("="*60)

if __name__ == "__main__":
    print("🚀 LanPaint Results Organizer")
    print("=" * 40)
    organize_results()
