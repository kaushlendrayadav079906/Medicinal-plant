#!/usr/bin/env python3
"""
Create a simple test image for API testing
"""

from PIL import Image
import requests

def create_test_image():
    """Create a simple green test image"""
    # Create a 100x100 green image (representing a plant leaf)
    img = Image.new('RGB', (100, 100), color='green')
    img.save('test_plant.jpg', 'JPEG')
    print("✅ Created test_plant.jpg")

def test_api_with_image():
    """Test the API with the created image"""
    url = "http://localhost:5000/api/predict"
    
    try:
        with open('test_plant.jpg', 'rb') as f:
            files = {'image': ('test_plant.jpg', f, 'image/jpeg')}
            response = requests.post(url, files=files, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            print("\n🌿 API TEST SUCCESSFUL!")
            print(f"Plant: {result.get('realName', 'Unknown')}")
            print(f"Scientific: {result.get('scientificName', 'Unknown')}")
            print(f"Primary Medicine: {result.get('primaryMedicine', 'Unknown')}")
            print(f"Confidence: {result.get('confidence', 0) * 100:.1f}%")
            
            # Check if comprehensive data is present
            has_description = bool(result.get('description'))
            has_traditional = bool(result.get('traditionalSystems'))
            has_preparation = bool(result.get('preparationMethods'))
            has_safety = bool(result.get('safetyInfo'))
            has_geography = bool(result.get('geographicalDistribution'))
            
            print(f"\n📊 ENHANCED FEATURES:")
            print(f"  Description: {'✅' if has_description else '❌'}")
            print(f"  Traditional Systems: {'✅' if has_traditional else '❌'}")
            print(f"  Preparation Methods: {'✅' if has_preparation else '❌'}")
            print(f"  Safety Info: {'✅' if has_safety else '❌'}")
            print(f"  Geography: {'✅' if has_geography else '❌'}")
            
            return True
        else:
            print(f"❌ API Error: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Creating test image and testing enhanced API...")
    create_test_image()
    success = test_api_with_image()
    
    if success:
        print(f"\n🎉 Enhanced API is working perfectly!")
        print(f"🌐 Frontend: http://localhost:5174")
        print(f"📱 Try uploading the test_plant.jpg file in the browser!")
    else:
        print(f"\n💥 Test failed.")
