#!/usr/bin/env python3
"""
Test script to demonstrate the improved prediction system
"""

import requests
import json

def test_multiple_predictions():
    """Test multiple predictions to show variety"""
    url = "http://localhost:5000/api/predict"
    
    print("🧪 Testing Improved Prediction System")
    print("=" * 50)
    
    # Test with the existing test image file
    try:
        with open('test_plant.jpg', 'rb') as f:
            files = {'image': ('test_plant.jpg', f.read(), 'image/jpeg')}
    except FileNotFoundError:
        # Create a minimal valid JPEG if test image doesn't exist
        # This is a minimal JPEG header
        jpeg_data = b'\xff\xd8\xff\xe0\x00\x10JFIF\x00\x01\x01\x01\x00H\x00H\x00\x00\xff\xdb\x00C\x00\x08\x06\x06\x07\x06\x05\x08\x07\x07\x07\t\t\x08\n\x0c\x14\r\x0c\x0b\x0b\x0c\x19\x12\x13\x0f\x14\x1d\x1a\x1f\x1e\x1d\x1a\x1c\x1c $.\' ",#\x1c\x1c(7),01444\x1f\'9=82<.342\xff\xc0\x00\x11\x08\x00\x01\x00\x01\x01\x01\x11\x00\x02\x11\x01\x03\x11\x01\xff\xc4\x00\x14\x00\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x08\xff\xc4\x00\x14\x10\x01\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\xff\xda\x00\x0c\x03\x01\x00\x02\x11\x03\x11\x00\x3f\x00\xaa\xff\xd9'
        files = {'image': ('test.jpg', jpeg_data, 'image/jpeg')}
    
    print("Making 5 predictions to show variety:\n")
    
    for i in range(5):
        try:
            response = requests.post(url, files=files)
            if response.status_code == 200:
                data = response.json()
                print(f"🌿 Prediction {i+1}:")
                print(f"   Scientific Name: {data['scientificName']}")
                print(f"   Common Name: {data['realName']}")
                print(f"   Local Name: {data['localName']}")
                print(f"   Confidence: {data['confidence']}")
                print(f"   Primary Medicine: {data['primaryMedicine']}")
                print(f"   Mock System: {data.get('_mock', False)}")
                print()
            else:
                print(f"❌ Error: {response.status_code}")
                
        except Exception as e:
            print(f"❌ Error: {e}")
    
    print("✅ Test completed! You should now see different plants each time.")
    print("\n💡 Note: This is still a mock system. For truly accurate results,")
    print("   a trained machine learning model would be needed.")

if __name__ == "__main__":
    test_multiple_predictions()
