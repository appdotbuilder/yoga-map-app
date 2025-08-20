from sqlmodel import SQLModel, Field, Relationship, JSON, Column
from datetime import datetime, time
from typing import Optional, List, Dict, Any
from decimal import Decimal
from enum import Enum


# Enums for better type safety
class DayOfWeek(str, Enum):
    MONDAY = "monday"
    TUESDAY = "tuesday"
    WEDNESDAY = "wednesday"
    THURSDAY = "thursday"
    FRIDAY = "friday"
    SATURDAY = "saturday"
    SUNDAY = "sunday"


class DifficultyLevel(str, Enum):
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"
    ALL_LEVELS = "all_levels"


# Persistent models (stored in database)
class Category(SQLModel, table=True):
    __tablename__ = "categories"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=100, unique=True)
    description: str = Field(default="", max_length=500)
    color: str = Field(max_length=7, regex=r"^#[0-9A-Fa-f]{6}$")  # Hex color code
    created_at: datetime = Field(default_factory=datetime.utcnow)

    courses: List["Course"] = Relationship(back_populates="category")


class Location(SQLModel, table=True):
    __tablename__ = "locations"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=200)
    address: str = Field(max_length=300)
    city: str = Field(max_length=100)
    postal_code: str = Field(max_length=20)
    country: str = Field(max_length=100, default="Germany")
    latitude: Decimal = Field(decimal_places=6, max_digits=9)
    longitude: Decimal = Field(decimal_places=6, max_digits=9)
    description: str = Field(default="", max_length=1000)
    facilities: List[str] = Field(default=[], sa_column=Column(JSON))  # e.g., ["parking", "showers", "mats"]
    contact_phone: str = Field(default="", max_length=20)
    contact_email: str = Field(default="", max_length=255, regex=r"^[a-zA-Z0-9_.+-]*@[a-zA-Z0-9-]*\.[a-zA-Z0-9-.]*$")
    website_url: str = Field(default="", max_length=500)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    courses: List["Course"] = Relationship(back_populates="location")


class Professor(SQLModel, table=True):
    __tablename__ = "professors"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    first_name: str = Field(max_length=100)
    last_name: str = Field(max_length=100)
    bio: str = Field(default="", max_length=2000)
    specializations: List[str] = Field(default=[], sa_column=Column(JSON))  # e.g., ["hatha", "vinyasa", "meditation"]
    certifications: List[str] = Field(default=[], sa_column=Column(JSON))
    experience_years: int = Field(default=0, ge=0)
    email: str = Field(max_length=255, regex=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
    phone: str = Field(default="", max_length=20)
    profile_image_url: str = Field(default="", max_length=500)
    is_active: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

    courses: List["Course"] = Relationship(back_populates="professor")


class Course(SQLModel, table=True):
    __tablename__ = "courses"  # type: ignore[assignment]

    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(max_length=200)
    description: str = Field(max_length=2000)
    difficulty_level: DifficultyLevel = Field(default=DifficultyLevel.ALL_LEVELS)
    duration_minutes: int = Field(ge=15, le=240)  # 15 minutes to 4 hours
    max_participants: int = Field(default=20, ge=1, le=100)
    current_participants: int = Field(default=0, ge=0)
    price_per_session: Decimal = Field(default=Decimal("0"), decimal_places=2, max_digits=8, ge=0)
    day_of_week: DayOfWeek
    start_time: time
    end_time: time
    start_date: datetime
    end_date: datetime
    is_recurring: bool = Field(default=True)
    is_active: bool = Field(default=True)
    special_requirements: List[str] = Field(default=[], sa_column=Column(JSON))  # e.g., ["bring_mat", "no_shoes"]
    tags: List[str] = Field(default=[], sa_column=Column(JSON))  # e.g., ["outdoor", "beginner_friendly", "prenatal"]
    image_url: str = Field(default="", max_length=500)
    booking_url: str = Field(default="", max_length=500)
    notes: str = Field(default="", max_length=1000)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None

    # Foreign keys
    category_id: int = Field(foreign_key="categories.id")
    location_id: int = Field(foreign_key="locations.id")
    professor_id: int = Field(foreign_key="professors.id")

    # Relationships
    category: Category = Relationship(back_populates="courses")
    location: Location = Relationship(back_populates="courses")
    professor: Professor = Relationship(back_populates="courses")


# Non-persistent schemas (for validation, forms, API requests/responses)
class CategoryCreate(SQLModel, table=False):
    name: str = Field(max_length=100)
    description: str = Field(default="", max_length=500)
    color: str = Field(max_length=7, regex=r"^#[0-9A-Fa-f]{6}$")


class CategoryUpdate(SQLModel, table=False):
    name: Optional[str] = Field(default=None, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    color: Optional[str] = Field(default=None, max_length=7, regex=r"^#[0-9A-Fa-f]{6}$")


class LocationCreate(SQLModel, table=False):
    name: str = Field(max_length=200)
    address: str = Field(max_length=300)
    city: str = Field(max_length=100)
    postal_code: str = Field(max_length=20)
    country: str = Field(max_length=100, default="Germany")
    latitude: Decimal = Field(decimal_places=6, max_digits=9)
    longitude: Decimal = Field(decimal_places=6, max_digits=9)
    description: str = Field(default="", max_length=1000)
    facilities: List[str] = Field(default=[])
    contact_phone: str = Field(default="", max_length=20)
    contact_email: str = Field(default="", max_length=255)
    website_url: str = Field(default="", max_length=500)


class LocationUpdate(SQLModel, table=False):
    name: Optional[str] = Field(default=None, max_length=200)
    address: Optional[str] = Field(default=None, max_length=300)
    city: Optional[str] = Field(default=None, max_length=100)
    postal_code: Optional[str] = Field(default=None, max_length=20)
    country: Optional[str] = Field(default=None, max_length=100)
    latitude: Optional[Decimal] = Field(default=None, decimal_places=6, max_digits=9)
    longitude: Optional[Decimal] = Field(default=None, decimal_places=6, max_digits=9)
    description: Optional[str] = Field(default=None, max_length=1000)
    facilities: Optional[List[str]] = None
    contact_phone: Optional[str] = Field(default=None, max_length=20)
    contact_email: Optional[str] = Field(default=None, max_length=255)
    website_url: Optional[str] = Field(default=None, max_length=500)
    is_active: Optional[bool] = None


class ProfessorCreate(SQLModel, table=False):
    first_name: str = Field(max_length=100)
    last_name: str = Field(max_length=100)
    bio: str = Field(default="", max_length=2000)
    specializations: List[str] = Field(default=[])
    certifications: List[str] = Field(default=[])
    experience_years: int = Field(default=0, ge=0)
    email: str = Field(max_length=255, regex=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$")
    phone: str = Field(default="", max_length=20)
    profile_image_url: str = Field(default="", max_length=500)


class ProfessorUpdate(SQLModel, table=False):
    first_name: Optional[str] = Field(default=None, max_length=100)
    last_name: Optional[str] = Field(default=None, max_length=100)
    bio: Optional[str] = Field(default=None, max_length=2000)
    specializations: Optional[List[str]] = None
    certifications: Optional[List[str]] = None
    experience_years: Optional[int] = Field(default=None, ge=0)
    email: Optional[str] = Field(
        default=None, max_length=255, regex=r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    )
    phone: Optional[str] = Field(default=None, max_length=20)
    profile_image_url: Optional[str] = Field(default=None, max_length=500)
    is_active: Optional[bool] = None


class CourseCreate(SQLModel, table=False):
    title: str = Field(max_length=200)
    description: str = Field(max_length=2000)
    difficulty_level: DifficultyLevel = Field(default=DifficultyLevel.ALL_LEVELS)
    duration_minutes: int = Field(ge=15, le=240)
    max_participants: int = Field(default=20, ge=1, le=100)
    price_per_session: Decimal = Field(default=Decimal("0"), decimal_places=2, max_digits=8, ge=0)
    day_of_week: DayOfWeek
    start_time: time
    end_time: time
    start_date: datetime
    end_date: datetime
    is_recurring: bool = Field(default=True)
    special_requirements: List[str] = Field(default=[])
    tags: List[str] = Field(default=[])
    image_url: str = Field(default="", max_length=500)
    booking_url: str = Field(default="", max_length=500)
    notes: str = Field(default="", max_length=1000)
    category_id: int
    location_id: int
    professor_id: int


class CourseUpdate(SQLModel, table=False):
    title: Optional[str] = Field(default=None, max_length=200)
    description: Optional[str] = Field(default=None, max_length=2000)
    difficulty_level: Optional[DifficultyLevel] = None
    duration_minutes: Optional[int] = Field(default=None, ge=15, le=240)
    max_participants: Optional[int] = Field(default=None, ge=1, le=100)
    current_participants: Optional[int] = Field(default=None, ge=0)
    price_per_session: Optional[Decimal] = Field(default=None, decimal_places=2, max_digits=8, ge=0)
    day_of_week: Optional[DayOfWeek] = None
    start_time: Optional[time] = None
    end_time: Optional[time] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    is_recurring: Optional[bool] = None
    is_active: Optional[bool] = None
    special_requirements: Optional[List[str]] = None
    tags: Optional[List[str]] = None
    image_url: Optional[str] = Field(default=None, max_length=500)
    booking_url: Optional[str] = Field(default=None, max_length=500)
    notes: Optional[str] = Field(default=None, max_length=1000)
    category_id: Optional[int] = None
    location_id: Optional[int] = None
    professor_id: Optional[int] = None


# Filter schemas for search functionality
class CourseFilter(SQLModel, table=False):
    category_ids: Optional[List[int]] = None
    location_ids: Optional[List[int]] = None
    professor_ids: Optional[List[int]] = None
    days_of_week: Optional[List[DayOfWeek]] = None
    difficulty_levels: Optional[List[DifficultyLevel]] = None
    min_price: Optional[Decimal] = Field(default=None, ge=0)
    max_price: Optional[Decimal] = Field(default=None, ge=0)
    max_duration_minutes: Optional[int] = Field(default=None, ge=15)
    min_duration_minutes: Optional[int] = Field(default=None, ge=15)
    has_availability: Optional[bool] = None  # current_participants < max_participants
    is_active: Optional[bool] = Field(default=True)
    tags: Optional[List[str]] = None
    search_text: Optional[str] = Field(default=None, max_length=200)  # Search in title, description
    city: Optional[str] = Field(default=None, max_length=100)
    within_radius_km: Optional[float] = Field(default=None, ge=0)  # For location-based search
    center_latitude: Optional[Decimal] = Field(default=None, decimal_places=6, max_digits=9)
    center_longitude: Optional[Decimal] = Field(default=None, decimal_places=6, max_digits=9)


# Response schemas for API and UI
class CourseResponse(SQLModel, table=False):
    id: int
    title: str
    description: str
    difficulty_level: DifficultyLevel
    duration_minutes: int
    max_participants: int
    current_participants: int
    price_per_session: Decimal
    day_of_week: DayOfWeek
    start_time: time
    end_time: time
    start_date: datetime
    end_date: datetime
    is_recurring: bool
    is_active: bool
    special_requirements: List[str]
    tags: List[str]
    image_url: str
    booking_url: str
    notes: str
    created_at: datetime
    updated_at: Optional[datetime]

    # Related data
    category_name: str
    category_color: str
    location_name: str
    location_address: str
    location_city: str
    location_latitude: Decimal
    location_longitude: Decimal
    professor_first_name: str
    professor_last_name: str
    professor_specializations: List[str]


class LocationResponse(SQLModel, table=False):
    id: int
    name: str
    address: str
    city: str
    postal_code: str
    country: str
    latitude: Decimal
    longitude: Decimal
    description: str
    facilities: List[str]
    contact_phone: str
    contact_email: str
    website_url: str
    is_active: bool
    course_count: int  # Number of active courses at this location


class MapMarkerData(SQLModel, table=False):
    location_id: int
    latitude: Decimal
    longitude: Decimal
    name: str
    address: str
    city: str
    course_count: int
    categories: List[Dict[str, Any]]  # [{"name": "Hatha", "color": "#FF5722", "count": 3}]
    courses: List[Dict[str, Any]]  # Simplified course data for popup
