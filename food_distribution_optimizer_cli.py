#!/usr/bin/env python3
"""
Food Distribution Optimizer for Global Food Insecurity
This program addresses global food insecurity by optimizing the distribution of food aid to regions with the greatest need.
"""

import math
import json
from datetime import datetime
from typing import List, Dict, Tuple

# Earth's radius in kilometers
EARTH_RADIUS = 6371

def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate the great circle distance between two points on Earth
    """
    # Convert latitude and longitude from degrees to radians
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    
    # Haversine formula
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon/2)**2
    c = 2 * math.asin(math.sqrt(a))
    
    # Distance in kilometers
    return c * EARTH_RADIUS

class FoodDistributionOptimizer:
    def __init__(self):
        self.regions = []
        self.distribution_centers = []
        self.inventory = {}
        self.assignments = []
        
    def add_region(self, region_id: str, name: str, population: int, food_insecurity_level: float, 
                   latitude: float, longitude: float):
        """Add a region with its characteristics"""
        region = {
            'region_id': region_id,
            'name': name,
            'population': population,
            'food_insecurity_level': food_insecurity_level,
            'latitude': latitude,
            'longitude': longitude
        }
        self.regions.append(region)
        
    def add_distribution_center(self, center_id: str, name: str, latitude: float, longitude: float, capacity: float):
        """Add a distribution center"""
        center = {
            'center_id': center_id,
            'name': name,
            'latitude': latitude,
            'longitude': longitude,
            'capacity': capacity
        }
        self.distribution_centers.append(center)
        
    def add_inventory(self, food_type: str, quantity: float, expiration_date: str = None):
        """Add food inventory"""
        self.inventory[food_type] = {
            'quantity': quantity,
            'expiration_date': expiration_date
        }
        
    def calculate_priority_score(self, region: Dict) -> float:
        """Calculate priority score based on population and food insecurity level"""
        # Priority score = population * food_insecurity_level * 1000000
        return region['population'] * region['food_insecurity_level'] * 1000000
        
    def get_high_priority_regions(self) -> List[Dict]:
        """Get regions sorted by priority score"""
        sorted_regions = sorted(self.regions, key=lambda x: self.calculate_priority_score(x), reverse=True)
        return sorted_regions[:5]  # Top 5 regions
        
    def get_medium_priority_regions(self) -> List[Dict]:
        """Get medium priority regions"""
        sorted_regions = sorted(self.regions, key=lambda x: self.calculate_priority_score(x), reverse=True)
        return sorted_regions[5:10]  # Next 5 regions
        
    def get_low_priority_regions(self) -> List[Dict]:
        """Get low priority regions"""
        sorted_regions = sorted(self.regions, key=lambda x: self.calculate_priority_score(x), reverse=True)
        return sorted_regions[10:]  # Remaining regions
        
    def optimize_distribution(self):
        """Optimize distribution assignments"""
        # For this simplified version, we'll assign high priority regions to nearby centers
        self.assignments = []
        
        # Get high priority regions
        high_priority = self.get_high_priority_regions()
        
        # Assign to distribution centers based on proximity
        for i, region in enumerate(high_priority):
            # Find the closest distribution center
            closest_center = None
            min_distance = float('inf')
            
            for center in self.distribution_centers:
                distance = haversine_distance(
                    region['latitude'], 
                    region['longitude'], 
                    center['latitude'], 
                    center['longitude']
                )
                
                if distance < min_distance:
                    min_distance = distance
                    closest_center = center
                    
            # Simple assignment - use 1000 tons per region for now
            assignment = {
                'region': region,
                'center': closest_center,
                'quantity': 1000.0,
                'distance': min_distance
            }
            self.assignments.append(assignment)
            
    def generate_report(self) -> Dict:
        """Generate a comprehensive report"""
        # Calculate total food needed
        total_food_needed = sum([self.calculate_priority_score(region) for region in self.regions])
        
        # Get priority regions
        high_priority = self.get_high_priority_regions()
        medium_priority = self.get_medium_priority_regions()
        low_priority = self.get_low_priority_regions()
        
        report = {
            'generated_at': datetime.now().isoformat(),
            'total_regions': len(self.regions),
            'high_priority_regions': [
                {
                    'region_id': region['region_id'],
                    'name': region['name'],
                    'priority_score': self.calculate_priority_score(region),
                    'population': region['population'],
                    'food_insecurity_level': region['food_insecurity_level']
                } for region in high_priority
            ],
            'medium_priority_regions': [
                {
                    'region_id': region['region_id'],
                    'name': region['name'],
                    'priority_score': self.calculate_priority_score(region),
                    'population': region['population'],
                    'food_insecurity_level': region['food_insecurity_level']
                } for region in medium_priority
            ],
            'low_priority_regions': [
                {
                    'region_id': region['region_id'],
                    'name': region['name'],
                    'priority_score': self.calculate_priority_score(region),
                    'population': region['population'],
                    'food_insecurity_level': region['food_insecurity_level']
                } for region in low_priority
            ],
            'total_food_needed': total_food_needed
        }
        
        return report
        
    def export_report(self, filename: str = 'food_distribution_report.json'):
        """Export report to JSON file"""
        report = self.generate_report()
        with open(filename, 'w') as f:
            json.dump(report, f, indent=2)
        print(f"Report exported to {filename}")

def main():
    print("Food Distribution Optimizer for Global Food Insecurity")
    print("============================================================")
    
    # Create optimizer instance
    optimizer = FoodDistributionOptimizer()
    
    print("Adding sample regions...")
    # Add sample regions with food insecurity data
    regions_data = [
        ('AFG', 'Afghanistan', 38000000, 0.75, 33.9391, 67.7099),
        ('YEM', 'Yemen', 29000000, 0.85, 15.5527, 48.5164),
        ('SOM', 'Somalia', 15000000, 0.70, 5.1520, 46.1996),
        ('SYR', 'Syria', 17000000, 0.65, 34.8020, 38.9968),
        ('ETH', 'Ethiopia', 12000000, 0.60, 9.1450, 40.4865),
        ('SSD', 'South Sudan', 11000000, 0.72, 6.8770, 31.3070),
        ('SUD', 'Sudan', 44000000, 0.55, 15.8900, 30.8300),
        ('IRQ', 'Iraq', 40000000, 0.50, 33.2232, 43.6793),
        ('PAK', 'Pakistan', 220000000, 0.45, 30.3753, 69.5431),
        ('NGA', 'Nigeria', 210000000, 0.40, 9.0765, 8.6753)
    ]
    
    for region_data in regions_data:
        optimizer.add_region(*region_data)
        
    print("Adding distribution centers...")
    # Add distribution centers
    centers_data = [
        ('MID', 'Middle East Distribution Center', 26.2350, 50.5500, 50000.0),
        ('AFR', 'Africa Distribution Center', -8.7833, 34.5000, 40000.0),
        ('ASI', 'Asia Distribution Center', 35.0000, 105.0000, 60000.0),
        ('EUR', 'Europe Distribution Center', 48.8566, 2.3522, 35000.0),
        ('NAM', 'North America Distribution Center', 40.7128, -74.0060, 70000.0)
    ]
    
    for center_data in centers_data:
        optimizer.add_distribution_center(*center_data)
        
    print("Adding food inventory...")
    # Add food inventory
    optimizer.add_inventory('rice', 2000.0)
    optimizer.add_inventory('wheat', 3000.0)
    optimizer.add_inventory('corn', 1500.0)
    optimizer.add_inventory('oats', 800.0)
    
    print("============================================================")
    print("FOOD NEEDS REPORT")
    print("============================================================")
    
    # Generate and display report
    report = optimizer.generate_report()
    
    print(f"Generated at: {report['generated_at']}")
    print(f"Total regions analyzed: {report['total_regions']}")
    print(f"Total food needed: {report['total_food_needed']:,.2f} tons")
    
    print("\nHIGH PRIORITY REGIONS:")
    for region in report['high_priority_regions']:
        print(f"  {region['name']}: Score {region['priority_score']:,.0f}, Insecurity {region['food_insecurity_level']}")
        
    print("\nMEDIUM PRIORITY REGIONS:")
    for region in report['medium_priority_regions']:
        print(f"  {region['name']}: Score {region['priority_score']:,.0f}, Insecurity {region['food_insecurity_level']}")
        
    print("\nLOW PRIORITY REGIONS:")
    for region in report['low_priority_regions']:
        print(f"  {region['name']}: Score {region['priority_score']:,.0f}, Insecurity {region['food_insecurity_level']}")
    
    print("============================================================")
    print("DISTRIBUTION OPTIMIZATION")
    print("============================================================")
    
    # Optimize distribution
    optimizer.optimize_distribution()
    
    print(f"Optimized assignments: {len(optimizer.assignments)}")
    for i, assignment in enumerate(optimizer.assignments, 1):
        print(f"  {i}. {assignment['region']['name']} -> {assignment['center']['name']}: {assignment['quantity']:.2f} tons ({assignment['distance']:.1f} km)")
    
    print("============================================================")
    print("FOOD INVENTORY STATUS")
    print("============================================================")
    
    for food_type, data in optimizer.inventory.items():
        print(f"  {food_type}: {data['quantity']} tons")
    
    print("============================================================")
    print("PROGRAM COMPLETED")
    print("============================================================")
    
    # Export report
    optimizer.export_report()

if __name__ == "__main__":
    main()