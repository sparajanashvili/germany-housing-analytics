from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, Text, Index
from database import Base
from datetime import datetime
import uuid

def generate_uuid():
    return str(uuid.uuid4())

class Listing(Base):
    """German housing rental listing model"""
    __tablename__ = 'listings'
    
    id = Column(String(36), primary_key=True, default=generate_uuid)
    
    # Location data
    city = Column(String(100), nullable=True, index=True)
    state = Column(String(100), nullable=True)
    postal_code = Column(String(20), nullable=True)
    district = Column(String(100), nullable=True)
    
    # Rental pricing
    base_rent = Column(Float, nullable=True, index=True)  # Kaltmiete
    total_rent = Column(Float, nullable=True)  # Warmmiete
    service_charge = Column(Float, nullable=True)
    
    # Property details
    living_area = Column(Float, nullable=True, index=True)  # sqm
    rooms = Column(Float, nullable=True)
    bedrooms = Column(Integer, nullable=True)
    bathrooms = Column(Integer, nullable=True)
    
    # Property features
    floor = Column(String(50), nullable=True)
    property_type = Column(String(100), nullable=True)
    property_condition = Column(String(100), nullable=True)
    year_constructed = Column(Integer, nullable=True)
    heating_type = Column(String(100), nullable=True)
    
    # Amenities
    has_kitchen = Column(Boolean, default=False)
    has_balcony = Column(Boolean, default=False)
    has_garden = Column(Boolean, default=False)
    has_parking = Column(Boolean, default=False)
    has_elevator = Column(Boolean, default=False)
    is_furnished = Column(Boolean, default=False)
    pets_allowed = Column(Boolean, default=False)
    
    # Computed fields
    price_per_sqm = Column(Float, nullable=True, index=True)  # base_rent / living_area
    
    # Metadata
    listing_date = Column(DateTime, nullable=True)
    scraped_at = Column(DateTime, default=datetime.utcnow)
    source_url = Column(Text, nullable=True)
    
    # Raw data backup
    raw_data = Column(Text, nullable=True)  # JSON string of original data
    
    # Create composite indexes for common queries
    __table_args__ = (
        Index('idx_city_price', 'city', 'base_rent'),
        Index('idx_city_area', 'city', 'living_area'),
        Index('idx_location_price', 'city', 'district', 'base_rent'),
    )

    def __repr__(self):
        return f"<Listing(city={self.city}, base_rent={self.base_rent}, area={self.living_area})>"
