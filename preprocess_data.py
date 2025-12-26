"""
Script to preprocess cybersecurity datasets for IoT Intrusion Detection

This script runs the complete data preprocessing pipeline including:
- Data loading and cleaning
- Train/validation/test splitting
- Feature encoding and scaling
- Feature selection
- Class balancing
- Saving processed data

Usage:
    # Preprocess NSL-KDD dataset
    python preprocess_data.py --dataset NSL-KDD

    # Preprocess UNSW-NB15 with force reload
    python preprocess_data.py --dataset UNSW-NB15 --force-reload

    # Preprocess CICIoT2023 with custom config
    python preprocess_data.py --dataset CICIoT2023 --config config/config.yaml

    # Preprocess with custom random state
    python preprocess_data.py --dataset NSL-KDD --random-state 123
"""

import os
import sys
import argparse
import warnings
warnings.filterwarnings('ignore')

# Add project root to path
project_root = os.path.abspath(os.path.dirname(__file__))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from src.utils.preprocessing import DataPreprocessor


def main():
    parser = argparse.ArgumentParser(
        description='Data Preprocessing Pipeline for IoT Intrusion Detection',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic usage
  python preprocess_data.py --dataset NSL-KDD
  
  # Force reload from raw data
  python preprocess_data.py --dataset UNSW-NB15 --force-reload
  
  # Custom config and random state
  python preprocess_data.py --dataset CICIoT2023 --config config/config.yaml --random-state 42
        """
    )
    
    parser.add_argument(
        '--dataset', 
        type=str, 
        required=True,
        choices=['NSL-KDD', 'UNSW-NB15', 'CICIoT2023'],
        help='Dataset name to preprocess'
    )
    
    parser.add_argument(
        '--config', 
        type=str, 
        default='config/config.yaml',
        help='Path to config.yaml file (default: config/config.yaml)'
    )
    
    parser.add_argument(
        '--random-state', 
        type=int, 
        default=42,
        help='Random seed for reproducibility (default: 42)'
    )
    
    parser.add_argument(
        '--force-reload', 
        action='store_true',
        help='Force reload from raw data even if processed data exists'
    )
    
    parser.add_argument(
        '--no-visualizations',
        action='store_true',
        help='Skip generating visualizations'
    )
    
    args = parser.parse_args()
    
    print("=" * 80)
    print("DATA PREPROCESSING PIPELINE")
    print("=" * 80)
    print(f"Dataset: {args.dataset}")
    print(f"Config: {args.config}")
    print(f"Random State: {args.random_state}")
    print(f"Force Reload: {args.force_reload}")
    print("=" * 80)
    
    # Resolve config path
    config_path = os.path.join(project_root, args.config)
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Config file not found: {config_path}")
    
    try:
        # Initialize preprocessor
        print("\nInitializing preprocessor...")
        preprocessor = DataPreprocessor(
            dataset_name=args.dataset,
            config_path=config_path,
            random_state=args.random_state
        )
        print("✓ Preprocessor initialized")
        
        # Check if preprocessing is already complete
        if not args.force_reload and preprocessor.is_preprocessing_complete():
            print("\n⚠️  Preprocessing already completed!")
            print("   Processed data found. Use --force-reload to reprocess.")
            response = input("   Do you want to continue anyway? (y/n): ").strip().lower()
            if response != 'y':
                print("Preprocessing cancelled.")
                return 0
        
        # Run preprocessing pipeline
        print("\nStarting preprocessing pipeline...")
        success = preprocessor.process_and_save_data(force_reload=args.force_reload)
        
        if success:
            print("\n" + "=" * 80)
            print("PREPROCESSING COMPLETED SUCCESSFULLY! ✅")
            print("=" * 80)
            print(f"Dataset: {args.dataset}")
            print(f"Processed data saved to: data/{args.dataset}/processed/")
            print("=" * 80)
            return 0
        else:
            print("\n" + "=" * 80)
            print("PREPROCESSING FAILED! ❌")
            print("=" * 80)
            return 1
            
    except KeyboardInterrupt:
        print("\n\n⚠️  Preprocessing interrupted by user")
        return 1
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    sys.exit(main())

