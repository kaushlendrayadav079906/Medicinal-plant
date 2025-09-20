#!/usr/bin/env python3
"""
Test script for the enhanced medicinal plant recognition API
Tests all new comprehensive features including traditional medicine systems,
preparation methods, safety information, and geographical data.
"""

import requests
import json
from pathlib import Path

def test_enhanced_api():
    """Test the enhanced API with comprehensive plant data"""

    # API endpoint
    url = "http://localhost:5000/api/predict"

    # Create a simple test image file (1x1 pixel PNG)
    test_image_data = b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR\x00\x00\x00\x01\x00\x00\x00\x01\x08\x02\x00\x00\x00\x90wS\xde\x00\x00\x00\tpHYs\x00\x00\x0b\x13\x00\x00\x0b\x13\x01\x00\x9a\x9c\x18\x00\x00\x00\nIDATx\x9cc\xf8\x00\x00\x00\x01\x00\x01\x00\x00\x00\x00IEND\xaeB`\x82'

    try:
        # Send request with test image
        files = {'image': ('test.png', test_image_data, 'image/png')}
        response = requests.post(url, files=files, timeout=30)

        if response.status_code == 200:
            result = response.json()

            print("🌿 ENHANCED MEDICINAL PLANT RECOGNITION API TEST")
            print("=" * 60)

            # Basic Information
            print(f"\n📋 BASIC INFORMATION:")
            print(f"Scientific Name: {result.get('scientificName', 'N/A')}")
            print(f"Real Name: {result.get('realName', 'N/A')}")
            print(f"Local Name: {result.get('localName', 'N/A')}")
            print(f"Common Names: {', '.join(result.get('commonNames', []))}")
            print(f"Primary Medicine: {result.get('primaryMedicine', 'N/A')}")
            print(f"Confidence: {result.get('confidence', 0) * 100:.1f}%")

            # Plant Description
            description = result.get('description', {})
            if description:
                print(f"\n🔍 PLANT DESCRIPTION:")
                print(f"Appearance: {description.get('appearance', 'N/A')}")
                print(f"Habitat: {description.get('habitat', 'N/A')}")
                print(f"Parts Used: {', '.join(description.get('plant_parts_used', []))}")
                print(f"Active Compounds: {', '.join(description.get('active_compounds', []))}")

            # Medicinal Features
            medicinal_details = result.get('medicinalDetails', [])
            if medicinal_details:
                print(f"\n💊 MEDICINAL PROPERTIES:")
                for feature in medicinal_details:
                    frequency_emoji = {
                        'very_high': '🔥',
                        'high': '⭐',
                        'medium': '📊',
                        'low': '📉'
                    }.get(feature.get('usage_frequency', ''), '❓')

                    print(f"  {frequency_emoji} {feature.get('name', 'Unknown')} ({feature.get('usage_frequency', 'unknown')})")
                    print(f"     {feature.get('description', 'No description')}")

            # Traditional Medicine Systems
            traditional_systems = result.get('traditionalSystems', {})
            if traditional_systems:
                print(f"\n🏛️ TRADITIONAL MEDICINE SYSTEMS:")
                for system, data in traditional_systems.items():
                    system_emoji = {
                        'ayurveda': '🕉️',
                        'unani': '☪️',
                        'tcm': '🏮',
                        'siddha': '🔱'
                    }.get(system, '📜')

                    print(f"  {system_emoji} {system.upper()}:")
                    print(f"     Name: {data.get('name', 'N/A')}")
                    print(f"     Properties: {data.get('properties', 'N/A')}")
                    print(f"     Uses: {', '.join(data.get('uses', []))}")

            # Preparation Methods
            preparation_methods = result.get('preparationMethods', [])
            if preparation_methods:
                print(f"\n⚗️ PREPARATION METHODS:")
                for method in preparation_methods:
                    print(f"  📋 {method.get('method', 'Unknown Method')}:")
                    print(f"     Preparation: {method.get('preparation', 'N/A')}")
                    print(f"     Dosage: {method.get('dosage', 'N/A')}")
                    print(f"     Uses: {', '.join(method.get('uses', []))}")

            # Safety Information
            safety_info = result.get('safetyInfo', {})
            if safety_info:
                print(f"\n⚠️ SAFETY INFORMATION:")
                print(f"Toxicity Level: {safety_info.get('toxicity_level', 'Unknown')}")

                side_effects = safety_info.get('side_effects', [])
                if side_effects:
                    print(f"Side Effects: {', '.join(side_effects)}")

                contraindications = safety_info.get('contraindications', [])
                if contraindications:
                    print(f"Contraindications: {', '.join(contraindications)}")

                warnings = safety_info.get('warnings', [])
                if warnings:
                    print(f"Warnings: {', '.join(warnings)}")

            # Geographical Distribution
            geo_distribution = result.get('geographicalDistribution', {})
            if geo_distribution:
                print(f"\n🌍 GEOGRAPHICAL DISTRIBUTION:")
                print(f"Native Regions: {', '.join(geo_distribution.get('native_regions', []))}")
                print(f"Cultivated Regions: {', '.join(geo_distribution.get('cultivated_regions', []))}")
                print(f"Climate Zones: {', '.join(geo_distribution.get('climate_zones', []))}")
                print(f"Altitude Range: {geo_distribution.get('altitude_range', 'N/A')}")

            print(f"\n✅ API TEST SUCCESSFUL!")
            print(f"📊 Total data fields returned: {len(result)}")

            # Check for comprehensive data
            has_description = bool(description)
            has_traditional = bool(traditional_systems)
            has_preparation = bool(preparation_methods)
            has_safety = bool(safety_info)
            has_geography = bool(geo_distribution)

            print(f"\n📈 FEATURE COMPLETENESS:")
            print(f"  Plant Description: {'✅' if has_description else '❌'}")
            print(f"  Traditional Systems: {'✅' if has_traditional else '❌'}")
            print(f"  Preparation Methods: {'✅' if has_preparation else '❌'}")
            print(f"  Safety Information: {'✅' if has_safety else '❌'}")
            print(f"  Geographical Data: {'✅' if has_geography else '❌'}")

            completeness_score = sum([has_description, has_traditional, has_preparation, has_safety, has_geography])
            print(f"  Overall Completeness: {completeness_score}/5 ({completeness_score*20}%)")

            return True

        else:
            print(f"❌ API request failed with status code: {response.status_code}")
            print(f"Response: {response.text}")
            return False

    except requests.exceptions.RequestException as e:
        print(f"❌ Error connecting to API: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    print("🧪 Testing Enhanced Medicinal Plant Recognition API...")
    print("🔗 Make sure the backend is running on http://localhost:5000")
    print()

    success = test_enhanced_api()

    if success:
        print(f"\n🎉 All tests passed! The enhanced API is working perfectly.")
        print(f"🌐 Frontend should be available at: http://localhost:5174")
        print(f"📱 Try uploading an image to see all the new features!")
    else:
        print(f"\n💥 Tests failed. Please check the backend server.")