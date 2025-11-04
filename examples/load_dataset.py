import pandas as pd
import json
from PIL import Image
import os

class FashionMMDataset:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.images_dir = os.path.join(data_dir, "images")
        self.annotations_dir = os.path.join(data_dir, "annotations")
        
        # Load CSV metadata
        self.metadata = pd.read_csv(os.path.join(self.annotations_dir, "fashion_mm_dataset.csv"))
        
        # Load detailed annotations
        with open(os.path.join(self.annotations_dir, "fashion_mm_annotations.json"), 'r') as f:
            self.annotations = json.load(f)
        
        # Create mapping for quick access
        self.annotation_map = {ann['image_id']: ann for ann in self.annotations}
    
    def get_image(self, image_id):
        """Load image by ID"""
        image_path = os.path.join(self.images_dir, image_id)
        if os.path.exists(image_path):
            return Image.open(image_path)
        else:
            raise FileNotFoundError(f"Image not found: {image_id}")
    
    def get_annotation(self, image_id):
        """Get annotation for image"""
        return self.annotation_map.get(image_id)
    
    def get_samples_by_style(self, style, split='train', n=5):
        """Get samples by fashion style and split"""
        samples = self.metadata[
            (self.metadata['style'] == style) & 
            (self.metadata['split'] == split)
        ].head(n)
        return samples

# Example usage for VK/All Cups competitions
if __name__ == "__main__":
    dataset = FashionMMDataset()
    
    print("🚀 Fashion-MM Dataset loaded successfully!")
    print(f"📊 Total samples: {len(dataset.metadata)}")
    print(f"🎯 Training samples: {len(dataset.metadata[dataset.metadata['split'] == 'train'])}")
    print(f"🏆 Available styles: {dataset.metadata['style'].unique()}")
    
    # Competition-ready example
    sample = dataset.metadata.iloc[0]
    annotation = dataset.get_annotation(sample['image_id'])
    
    print(f"\n📝 Sample for competition:")
    print(f"   Image: {sample['image_id']}")
    print(f"   Style: {annotation['style']}")
    print(f"   Garment: {annotation['garment_type']}")
    print(f"   Description: {annotation['multimodal_annotations']['short_description']}")
