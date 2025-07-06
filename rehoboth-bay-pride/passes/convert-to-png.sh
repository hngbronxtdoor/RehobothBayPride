#!/bin/bash

# Script to convert SVG files to PNG format for Apple Wallet Pass
# Requires imagemagick to be installed: brew install imagemagick

echo "Converting SVG files to PNG format for Apple Wallet Pass..."

# Convert icon files
convert -background transparent icon.svg -resize 58x58 icon.png
convert -background transparent icon@2x.svg -resize 116x116 icon@2x.png

# Convert logo files
convert -background transparent logo.svg -resize 320x100 logo.png
convert -background transparent logo@2x.svg -resize 640x200 logo@2x.png

# Convert background files (no transparency)
convert background.svg -resize 360x440 background.png
convert background@2x.svg -resize 720x880 background@2x.png

echo "Conversion complete! PNG files created:"
ls -la *.png

echo ""
echo "Next steps:"
echo "1. Verify the PNG files look correct"
echo "2. Use these files with your Apple Developer certificate to create the .pkpass file"
echo "3. Sign the pass with your Pass Type ID: pass.rehoboth-bay-25"