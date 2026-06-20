#!/usr/bin/env python3

"""
Create Apple Wallet Pass for Rehoboth Bay Pride 2026
This script creates the .pkpass file without requiring signing
(for testing purposes - production passes need proper signing)
"""

import os
import json
import hashlib
import zipfile

def create_manifest():
    """Create manifest.json with SHA1 hashes of all files"""
    manifest = {}
    
    # List of files to include in the pass
    files = [
        'pass.json',
        'icon.png',
        'icon@2x.png',  
        'logo.png',
        'logo@2x.png',
        'background.png',
        'background@2x.png'
    ]
    
    # Calculate SHA1 hash for each file
    for filename in files:
        if os.path.exists(filename):
            with open(filename, 'rb') as f:
                sha1 = hashlib.sha1()
                sha1.update(f.read())
                manifest[filename] = sha1.hexdigest()
        else:
            print(f"Warning: {filename} not found")
    
    # Write manifest.json
    with open('manifest.json', 'w') as f:
        json.dump(manifest, f, indent=2)
    
    print("✓ Created manifest.json")
    return manifest

def create_pkpass():
    """Create the .pkpass file"""
    
    # Create manifest
    manifest = create_manifest()
    
    # Files to include in the pass
    pass_files = list(manifest.keys()) + ['manifest.json']
    
    # Create the .pkpass file (ZIP archive)
    pkpass_filename = 'rehoboth-pride-2026-unsigned.pkpass'
    
    with zipfile.ZipFile(pkpass_filename, 'w', zipfile.ZIP_DEFLATED) as pkpass:
        for filename in pass_files:
            if os.path.exists(filename):
                pkpass.write(filename)
                print(f"✓ Added {filename}")
    
    # Clean up
    if os.path.exists('manifest.json'):
        os.remove('manifest.json')
    
    print(f"\n✅ Created: {pkpass_filename}")
    print("\n⚠️  Note: This is an UNSIGNED pass for testing only!")
    print("For production use, you need to:")
    print("1. Export your Pass Type ID certificate with private key as .p12")
    print("2. Download Apple WWDR certificate")
    print("3. Use proper signing tools")
    print("\nFor testing on iOS Simulator, this unsigned pass will work.")
    
    return pkpass_filename

if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    create_pkpass()