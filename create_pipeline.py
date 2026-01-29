import pickle
import os
from typing import Dict, Any

def load_pkl_files() -> Dict[str, Any]:
    """
    Load all pkl files and combine them into a single dictionary
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    pkl_files = {
        'df': 'df.pkl',
        'indices': 'indices.pkl',
        'tfidf_matrix': 'tfidf_matrix.pkl',
        'tfidf': 'tfidf.pkl'
    }
    
    pipeline_data = {}
    
    print("Loading pickle files...")
    for key, filename in pkl_files.items():
        filepath = os.path.join(base_dir, filename)
        if os.path.exists(filepath):
            print(f"  Loading {filename}...")
            with open(filepath, 'rb') as f:
                pipeline_data[key] = pickle.load(f)
            print(f"  ✓ {filename} loaded successfully")
        else:
            print(f"  ✗ {filename} not found")
    
    return pipeline_data


def save_pipeline(pipeline_data: Dict[str, Any], output_file: str = 'movie_pipeline.pkl'):
    """
    Save the combined pipeline data to a single pickle file
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(base_dir, output_file)
    
    print(f"\nSaving pipeline to {output_file}...")
    with open(output_path, 'wb') as f:
        pickle.dump(pipeline_data, f)
    
    file_size = os.path.getsize(output_path) / (1024 * 1024)  # MB
    print(f"✓ Pipeline saved successfully!")
    print(f"  File size: {file_size:.2f} MB")
    print(f"  Location: {output_path}")
    
    return output_path


def main():
    print("=" * 60)
    print("Movie Recommender Pipeline Creation")
    print("=" * 60)
    
    # Load all pkl files
    pipeline_data = load_pkl_files()
    
    if not pipeline_data:
        print("\n✗ No pickle files found!")
        return
    
    # Display what was loaded
    print(f"\n📦 Loaded {len(pipeline_data)} components:")
    for key in pipeline_data.keys():
        data_type = type(pipeline_data[key]).__name__
        print(f"  - {key}: {data_type}")
    
    # Save combined pipeline
    output_path = save_pipeline(pipeline_data, 'movie_pipeline.pkl')
    
    # Verify the saved file
    print("\n🔍 Verifying saved pipeline...")
    with open(output_path, 'rb') as f:
        loaded = pickle.load(f)
    
    print(f"✓ Pipeline verified! Contains {len(loaded)} components:")
    for key in loaded.keys():
        print(f"  - {key}")
    
    print("\n" + "=" * 60)
    print("✓ Pipeline creation complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
