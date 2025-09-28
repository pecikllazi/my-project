#!/usr/bin/env python3
'''
Social Media Analytics System - Master Run Script
Execute the complete pipeline
'''

import sys
import os
import subprocess
import time

def run_step(script_name, description):
    '''Run a pipeline step'''
    print(f"\n{'='*60}")
    print(f"RUNNING: {description}")
    print('='*60)
    
    try:
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"✅ SUCCESS: {description}")
            if result.stdout:
                print("Output:", result.stdout[-500:])  # Show last 500 chars
        else:
            print(f"❌ FAILED: {description}")
            print("Error:", result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False
    
    return True

def main():
    '''Run the complete pipeline'''
    print("Social Media Analytics System - Complete Pipeline")
    print("=" * 60)
    
    steps = [
        ("data_collection.py", "Data Collection & Generation"),
        ("data_preprocessing.py", "Data Preprocessing & ETL"),
        ("database_loader.py", "Database Loading"),
        ("data_analysis.py", "Data Analysis & ML")
    ]
    
    success_count = 0
    
    for script, description in steps:
        if os.path.exists(script):
            if run_step(script, description):
                success_count += 1
            else:
                print(f"\n❌ Pipeline failed at: {description}")
                break
        else:
            print(f"\n⚠️  Script not found: {script}")
    
    print(f"\n{'='*60}")
    print(f"PIPELINE COMPLETE: {success_count}/{len(steps)} steps successful")
    print('='*60)
    
    if success_count == len(steps):
        print("🎉 All steps completed successfully!")
        print("\nNext steps:")
        print("1. Check the data/ directory for generated files")
        print("2. Launch the visualization dashboard")
        print("3. Open notebooks/interactive_analysis.ipynb for detailed analysis")
    else:
        print("⚠️  Some steps failed. Check the error messages above.")

if __name__ == "__main__":
    main()
